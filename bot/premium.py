"""Lista PREMIUM do buscador (docs/buscar/produtos_premium.json).

  python bot/premium.py <pasta com as respostas do Afiliou>

Lê as respostas de read_radar_v4 (action "search") do Mercado Livre e da Amazon salvas em arquivos,
filtra e grava a lista. A Shopee fica de fora de propósito: lá "perfume Armani" traz muito contratipo.
Regras: marca da lista MARCAS no título, preço mínimo por marca (barra falsificação e acessório),
ML com nota >= 4.5 e 100+ vendas, Amazon com nota >= 4.3, nada de usado, fração, refil ou "compatível".
Item que não apareceu na rodada fica no máximo 2 dias.
"""
import json
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent / "docs" / "buscar" / "produtos_premium.json"
ML_TAG = "matt_tool=83763357&matt_word=achadosdogarimpo"
AMZ_TAG = "tag=achadosdog00a-20"
MAX_POR_MARCA = 24  # por loja

# (termo, categoria, palavras que precisam estar no título, preço mínimo)
PERFUME = r"(perfume|eau de|parfum|edp|edt|toilette|colonia|elixir)"
MARCAS = [
    ("perfume armani", "Beleza", [r"\b(armani|stronger with you|acqua di gio)", PERFUME], 200),
    ("perfume dior", "Beleza", [r"\b(dior|sauvage)\b", PERFUME], 300),
    ("perfume carolina herrera", "Beleza", [r"\b(carolina herrera|good girl|212)\b", PERFUME], 200),
    ("perfume lancôme", "Beleza", [r"\b(lancome|la vie est belle|idole)\b", PERFUME], 200),
    ("perfume rabanne", "Beleza", [r"\b(rabanne|1 million|invictus|phantom)\b", PERFUME], 200),
    ("perfume yves saint laurent", "Beleza", [r"\b(yves saint laurent|ysl)\b", PERFUME], 250),
    ("perfume versace", "Beleza", [r"\bversace\b", PERFUME], 200),
    ("perfume jean paul gaultier", "Beleza", [r"\b(jean paul gaultier|gaultier)\b", PERFUME], 250),
    ("perfume chanel", "Beleza", [r"\bchanel\b", PERFUME], 450),
    ("kérastase", "Beleza", [r"\bkerastase\b"], 90),
    ("maquiagem mac", "Beleza", [r"\bmac\b", r"(batom|base|po|corretivo|lapis|gloss|blush)"], 60),
    ("dyson", "Beleza", [r"\bdyson\b", r"(airwrap|supersonic|airstrait|secador|aspirador|purificador|modelador)"], 1200),
    ("iphone", "Eletrônicos", [r"\biphone (1[3-9]|2\d|air)"], 2000),
    ("samsung galaxy s", "Eletrônicos", [r"\bgalaxy (s2[3-9]|z )"], 1500),
    ("macbook", "Eletrônicos", [r"\bmacbook\b"], 4500),
    ("apple watch", "Eletrônicos", [r"\bapple watch (se|series|ultra)"], 1300),
    ("ipad", "Eletrônicos", [r"\bipad\b"], 1800),
    ("airpods", "Eletrônicos", [r"\bairpods\b"], 700),
    ("jbl", "Eletrônicos", [r"\bjbl\b", r"(caixa|boombox|partybox|charge|flip|xtreme|clip|go )"], 200),
    ("fone sony", "Eletrônicos", [r"\bsony\b", r"\b(wh|wf)-?\s?\d*"], 200),
    ("playstation 5", "Eletrônicos", [r"\b(playstation ?5|ps5)\b", r"(console|dualsense|controle|slim|pro|unidade de disco)"], 300),
    ("nintendo switch", "Eletrônicos", [r"\bnintendo switch\b", r"(console|bundle|oled|lite|switch 2|joy-con|pro controller)"], 300),
    ("smart tv oled", "Eletrônicos", [r"\b(oled|qned|neo qled)\b", r"\btv\b"], 2500),
    ("kindle", "Eletrônicos", [r"\bkindle\b", r"\bgb\b"], 400),
    ("nespresso", "Cozinha", [r"\bnespresso\b", r"(cafeteira|maquina|essenza|vertuo|inissia|aeroccino)"], 300),
    ("kitchenaid", "Cozinha", [r"\bkitchenaid\b"], 300),
    ("le creuset", "Cozinha", [r"\ble creuset\b"], 150),
    ("stanley", "Cozinha", [r"\bstanley\b", r"(copo|garrafa|caneca|quencher|growler|cooler|termic)"], 100),
    ("roborock", "Limpeza", [r"\broborock\b", r"(robo |aspirador)"], 1000),
    ("óculos ray-ban", "Moda", [r"\bray-?\s?ban\b", r"(oculos|wayfarer|aviador|clubmaster)"], 300),
    ("tênis nike", "Moda", [r"\bnike\b", r"\btenis\b"], 250),
    ("relógio tissot", "Moda", [r"\btissot\b", r"relogio"], 900),
]
# 100 ml ou mais abaixo disto é barato demais para ser original
MINIMO_100ML = {"perfume dior": 600, "perfume chanel": 750, "perfume yves saint laurent": 600}
FORA = re.compile(
    r"6th gen|arandela|tampa do console|hair mist|para (os )?cabelos? (carolina|good)|perfume para (os )?cabelo|seminovo|recondicionad|usado|vitrine|excelente -|open box|fracao|decant|amostra|tester|inspirad|contratipo|"
    r"similar|replica|\btipo\b|compativ|\bpara (iphone|ipad|macbook|apple|airpods|galaxy|roborock|dyson|jbl|kindle|ps5|"
    r"playstation|nintendo|nespresso|kitchenaid|stanley|samsung|sony|echo)|\bcapa\b|capinha|pelicula|\bcase\b|carregador|"
    r"\bcabo\b|suporte|adesivo|\bskin\b|filtro|\brefil\b|\brefill\b|reposicao|tampa para|borracha|escova lateral|"
    r"bolsa para|estojo|pulseira (de|para) |dock|\b([1-9]|1[0-5]) ?ml\b|miniatura|travel size|body splash|hidratante|"
    r"desodorante|shower|\bjogo\b.*(ps5|switch|playstation)|gift card|cartao|porta capsula|capsulas? ")


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())


def marca(titulo: str, preco: float):
    t = norm(titulo)
    if FORA.search(t):
        return None
    for termo, cat, exige, minimo in MARCAS:
        if all(re.search(e, t) for e in exige):
            if re.search(r"\b(1\d\d|200) ?ml\b", t):
                minimo = max(minimo, MINIMO_100ML.get(termo, 0))
            return (termo, cat) if preco >= minimo else None
    return None


def chave(link: str) -> str:
    m = re.search(r"/(?:p|up)/(MLBU?\d+)|/dp/(\w+)|(MLB-?\d+)", link)
    return next((g for g in m.groups() if g), link) if m else link


def respostas(pasta: Path):
    for f in sorted(pasta.iterdir()):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        d = d.get("result", d) if isinstance(d, dict) else {}
        yield from d.get("items", []) or []


def main():
    agora = datetime.now(timezone.utc) - timedelta(hours=3)
    hoje, limite = agora.strftime("%Y-%m-%d"), (agora - timedelta(days=2)).strftime("%Y-%m-%d")
    novos = {}
    for x in respostas(Path(sys.argv[1])):
        loja = {"mercadolivre": "ml", "amazon": "amz"}.get(x.get("marketplace"))
        preco, nota = (x.get("priceCents") or 0) / 100, x.get("rating") or 0
        if not loja or not preco or not x.get("imageUrl") or not x.get("productUrl"):
            continue
        if nota < (4.5 if loja == "ml" else 4.3) or (loja == "ml" and (x.get("sales") or 0) < 100):
            continue
        if x.get("priceCondition"):  # preço que só vale no Pix, com cupom etc. não entra
            continue
        achou = marca(x["title"], preco)
        if not achou:
            continue
        tag = ML_TAG if loja == "ml" else AMZ_TAG
        link = x["productUrl"] + ("&" if "?" in x["productUrl"] else "?") + tag
        novos[chave(link)] = {
            "n": x["title"][:140], "p": round(preco, 2), "o": None, "d": int(x.get("discountPct") or 0),
            "i": x["imageUrl"], "l": link, "v": (x.get("sales") or 0) if loja == "ml" else None, "r": nota,
            "c": achou[1], "t": achou[0], "s": hoje, "m": loja, "pr": 1}
    if len(novos) < 60:
        print(f"Só {len(novos)} itens: mantendo a lista anterior")
        return
    if SAIDA.exists():
        for x in json.loads(SAIDA.read_text(encoding="utf-8")).get("itens", []):
            if x["s"] >= limite:
                novos.setdefault(chave(x["l"]), x)
    itens, cont = [], {}
    for x in sorted(novos.values(), key=lambda x: (-(x["v"] or 0), -x["r"])):
        k = (x["t"], x["m"])
        cont[k] = cont.get(k, 0) + 1
        if cont[k] <= MAX_POR_MARCA:
            itens.append(x)
    SAIDA.write_text(json.dumps({"atualizado": agora.strftime("%d/%m/%Y %H:%M"), "itens": itens},
                                ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(itens)} produtos premium gravados")
    for termo, *_ in MARCAS:
        print(f"  {termo}: ML {min(cont.get((termo, 'ml'), 0), MAX_POR_MARCA)}, Amazon {min(cont.get((termo, 'amz'), 0), MAX_POR_MARCA)}")


if __name__ == "__main__":
    main()
