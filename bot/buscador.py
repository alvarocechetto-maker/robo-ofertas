"""
Buscador do Achados do Garimpo (página ofertas.achadosdogarimpo.com.br/buscar/)
  python bot/buscador.py   -> busca ~100 temas de casa na Shopee e grava docs/buscar/produtos.json

A busca da página roda no navegador, sobre este catálogo (sem chave de API no site).
Só entram produtos bem avaliados e muito vendidos; o link já é o de afiliado.
"""
import json
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shopee  # noqa: E402
import requests  # noqa: E402

ML_TAG = "matt_tool=83763357&matt_word=achadosdogarimpo"  # tag de afiliado do Mercado Livre (a mesma do Afiliou)
ML_OK = True


def buscar_ml(termo: str) -> list[dict]:
    """Busca pública do Mercado Livre. Só entra anúncio de loja oficial ou de catálogo (mais confiável)."""
    global ML_OK
    if not ML_OK:
        return []
    r = requests.get("https://api.mercadolibre.com/sites/MLB/search",
                     params={"q": termo, "limit": 50}, timeout=10,
                     headers={"User-Agent": "achadosdogarimpo-buscador/1.0"})
    if r.status_code in (401, 403):
        print(f"Mercado Livre recusou a busca ({r.status_code}): seguindo só com a Shopee")
        ML_OK = False
        return []
    r.raise_for_status()
    out = []
    for x in r.json().get("results", []):
        if x.get("condition") != "new" or not (x.get("official_store_id") or x.get("catalog_listing")):
            continue
        preco = float(x.get("price") or 0)
        orig = x.get("original_price")
        link = x.get("permalink") or ""
        if not link or preco <= 0:
            continue
        link += ("&" if "?" in link else "?") + ML_TAG
        out.append({"id": "ml" + x["id"], "nome": x.get("title", ""), "preco": preco,
                    "preco_original": float(orig) if orig else None,
                    "desconto": int(round((1 - preco / orig) * 100)) if orig and orig > preco else 0,
                    "imagem": (x.get("thumbnail") or "").replace("http://", "https://").replace("-I.jpg", "-O.jpg"),
                    "link": link, "vendas": 0, "nota": 0, "loja": "ml"})
    return out

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "docs" / "buscar" / "produtos.json"

TEMAS = {
    "Cozinha": ["utensílios de cozinha silicone", "jogo de panelas", "frigideira antiaderente", "panela de pressão",
                "potes herméticos", "pote de vidro com tampa", "porta temperos", "escorredor de louça",
                "tábua de corte", "jogo de facas", "descascador", "ralador", "abridor de latas", "espremedor",
                "mini processador", "mixer", "batedeira", "sanduicheira", "air fryer", "forma de silicone air fryer",
                "garrafa térmica", "jogo de copos", "jogo de xícaras", "jogo de pratos", "jogo de talheres",
                "assadeira", "forma de bolo", "fouet", "peneira", "porta frios", "porta ovos geladeira",
                "lixeira cozinha", "pano de prato", "avental", "luva térmica", "dispenser detergente",
                "suporte para esponja", "cesto de frutas", "galheteiro", "jarra de vidro", "porta copos"],
    "Organização": ["organizador de gaveta", "organizador de geladeira", "organizador de armário",
                    "caixa organizadora", "colmeia organizadora", "cabide veludo", "organizador de sapatos",
                    "sapateira", "organizador de porta", "prateleira adesiva", "gancho adesivo",
                    "cesto organizador", "organizador de cabos", "saco a vácuo", "organizador de bolsas",
                    "porta joias", "organizador de pia", "nicho de parede", "estante pequena"],
    "Limpeza": ["mop giratório", "mop spray", "vassoura mágica", "rodo", "escova de limpeza elétrica",
                "esponja de limpeza", "pano microfibra", "balde", "luva de limpeza", "pá de lixo",
                "limpa vidros", "desentupidor", "escova sanitária silicone", "aspirador de pó portátil",
                "percarbonato tira manchas", "saco de lixo"],
    "Lavanderia": ["varal de chão", "varal de teto", "cesto de roupa", "prendedor de roupa",
                   "organizador lavanderia", "tábua de passar", "ferro de passar", "removedor de bolinhas",
                   "saco para lavar roupa", "saco para lavar tênis"],
    "Banheiro": ["suporte de canto banheiro", "porta shampoo", "tapete banheiro", "toalha de banho",
                 "porta escova de dente", "dispenser sabonete", "porta papel higiênico", "cortina de box",
                 "kit banheiro", "chuveiro"],
    "Quarto e sala": ["jogo de lençol", "travesseiro", "edredom", "manta sofá", "capa de sofá",
                      "almofada", "cortina blackout", "luminária led", "fita led", "relógio de parede",
                      "espelho", "tapete sala", "veda porta", "protetor de colchão"],
    "Utilidades": ["fita dupla face", "cola instantânea", "kit ferramentas", "parafusadeira",
                   "trena", "lâmpada led", "extensão elétrica", "pilha recarregável", "fechadura digital",
                   "câmera de segurança", "umidificador", "ventilador", "repelente elétrico", "termômetro"],
    "Eletrônicos": ["fone bluetooth", "fone de ouvido sem fio", "caixa de som bluetooth", "smartwatch",
                    "carregador turbo", "cabo usb c", "power bank", "suporte de celular", "mouse sem fio",
                    "teclado sem fio", "lâmpada inteligente", "ring light", "capinha de celular", "headset gamer"],
    "Beleza": ["secador de cabelo", "prancha alisadora", "escova secadora", "pincel de maquiagem",
               "perfume masculino", "perfume feminino", "barbeador elétrico", "aparador de pelos",
               "hidratante corporal", "necessaire"],
    "Moda": ["tênis", "tênis masculino", "tênis feminino", "chinelo", "mochila", "bolsa feminina", "relógio masculino",
             "óculos de sol", "kit meias", "camiseta básica", "carteira masculina"],
    "Esporte": ["garrafa térmica", "tapete de yoga", "halteres", "elástico de exercício", "corda de pular",
                "balança digital", "creatina", "whey protein"],
    "Pet": ["comedouro pet", "cama pet", "arranhador gato", "coleira cachorro", "tapete higiênico"],
    "Lazer": ["lego", "quebra-cabeça", "controle sem fio", "caderno", "marca texto", "caneta"],
}

EXCLUIR = ["réplica", "replica", "remédio", "emagrec", "+18", "adulto", "sexy", "arma", "faca tática", "canivete"]


def passa(p: dict) -> bool:
    nome = p["nome"].lower()
    if any(w in nome for w in EXCLUIR) or not (p.get("link") and p.get("imagem") and p["preco"] > 0):
        return False
    if p.get("loja") == "ml":
        return True  # já filtrado: loja oficial ou catálogo
    return p["nota"] >= 4.5 and p["vendas"] >= 100


def main():
    global ML_OK
    import random
    inicio = time.time()
    hoje = (datetime.now(timezone.utc) - timedelta(hours=3)).strftime("%Y-%m-%d")
    ontem = (datetime.now(timezone.utc) - timedelta(hours=27)).strftime("%Y-%m-%d")
    anteriores = []
    if SAIDA.exists():
        try:
            anteriores = json.loads(SAIDA.read_text(encoding="utf-8")).get("itens", [])
        except Exception:
            anteriores = []
    feitos = set()
    ordem = [(c, t) for c, ts in TEMAS.items() for t in ts]
    random.shuffle(ordem)  # cada dia começa por temas diferentes; o que não der tempo fica com a lista de ontem
    vistos, itens, falhas = set(), [], 0
    total = sum(len(v) for v in TEMAS.values())
    n = 0
    acabou = False
    for cat, termos in [(c, [t]) for c, t in ordem]:
        if acabou:
            break
        for termo in termos:
            n += 1
            if time.time() - inicio > 25 * 60:
                print("Tempo limite de 25 min: gravando o que já tem")
                acabou = True
                break
            if n > 1:
                time.sleep(3)
            try:
                achados = [shopee.normalizar(x) for x in shopee.buscar(termo, 50)]
                try:
                    achados += buscar_ml(termo)
                except Exception as e:
                    ML_OK = False
                    print(f"  ML falhou em '{termo}': {e} -> seguindo só com a Shopee")
            except Exception as e:
                falhas += 1
                print(f"[{n}/{total}] falhou '{termo}': {e}")
                continue
            feitos.add(termo)
            bons = 0
            for p in achados:
                if p["id"] in vistos or not passa(p):
                    continue
                vistos.add(p["id"])
                bons += 1
                itens.append({
                    "n": p["nome"][:140], "p": round(p["preco"], 2),
                    "o": p["preco_original"], "d": p["desconto"], "i": p["imagem"],
                    "l": p["link"], "v": p["vendas"], "r": round(p["nota"], 1),
                    "c": cat, "t": termo, "s": hoje, "m": "ml" if p.get("loja") == "ml" else "sh",
                })
            print(f"[{n}/{total}] {termo}: {bons}")
    for x in anteriores:  # temas que não deu tempo de atualizar hoje
        if x.get("t") not in feitos and ("ml" + "") and x.get("l") and x["l"] not in {i["l"] for i in itens[:0]}:
            # só fica o que foi visto ontem ou hoje; produto mais antigo sai da página
            if x.get("t") in {t for _, t in ordem} and x.get("s", "") >= ontem:
                itens.append(x)
    if len(itens) < 300 and SAIDA.exists():
        print(f"Só {len(itens)} itens ({falhas} falhas): mantendo o catálogo anterior")
        return
    agora = (datetime.now(timezone.utc) - timedelta(hours=3)).strftime("%d/%m/%Y %H:%M")
    SAIDA.write_text(json.dumps({"atualizado": agora, "itens": itens}, ensure_ascii=False,
                                separators=(",", ":")), encoding="utf-8")
    print(f"{len(itens)} produtos gravados ({falhas} buscas falharam)")


if __name__ == "__main__":
    main()
