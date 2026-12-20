"""
Confere as comparações de preço do Instagram (Shopee x loja que não é de afiliado).
Roda no GitHub Actions a cada 4 dias (.github/workflows/comparacoes.yml).

  python bot/comparacoes.py verificar   -> confere preços; atualiza ou troca posts
  python bot/comparacoes.py teste       -> gera uma arte de exemplo em /tmp (sem APIs)

O que faz com cada post ativo (data/comparacoes.json):
  - preços iguais (até R$ 1,00) e a Shopee ainda mais barata: nada.
  - preço mudou e a Shopee continua mais barata: arte nova + post novo pelo Buffer.
  - a Shopee deixou de ganhar / produto sumiu: troca por um candidato de outro segmento.
Quando um post antigo fica desatualizado, abre uma issue no GitHub pedindo para apagá-lo
(o Buffer não apaga posts já publicados no Instagram).
"""
import io
import json
import math
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shopee  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ARQ = RAIZ / "data" / "comparacoes.json"
PASTA = RAIZ / "docs" / "comparacoes"
FONTE = RAIZ / "fonts" / "Montserrat.ttf"
TOLERANCIA = 1.00          # R$ de diferença que ainda conta como "mesmo preço"
ECONOMIA_MINIMA = 10.00    # abaixo disso a comparação não vale um post
MAX_ATIVOS = 4             # 20/12/2026: dono pediu mais comparações no ar (segmentos diferentes)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}


def hoje():
    return (datetime.now(timezone.utc) - timedelta(hours=3)).date()


def reais(v: float) -> str:
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------- preços ----------------
Q_ITEM = """
query {
  productOfferV2(shopId: %d, itemId: %d, page: 1, limit: 1) {
    nodes { itemId productName price priceMin priceMax imageUrl offerLink shopName sales ratingStar }
  }
}
"""
Q_LINK = """
mutation {
  generateShortLink(input: {originUrl: %s, subIds: ["", "instagramcomparacao"]}) { shortLink }
}
"""


def preco_shopee(cfg: dict) -> dict | None:
    d = shopee.consulta(Q_ITEM % (int(cfg["shop_id"]), int(cfg["item_id"])), {})
    nos = d["productOfferV2"]["nodes"] or []
    if not nos:
        return None
    n = nos[0]
    return {"preco": float(n.get("priceMin") or n.get("price") or 0), "nome": n.get("productName", ""),
            "imagem": n.get("imageUrl"), "link": n.get("offerLink"), "loja": n.get("shopName", "")}


def link_afiliado(cfg: dict, reserva: str | None) -> str:
    url = f"https://shopee.com.br/product/{cfg['shop_id']}/{cfg['item_id']}"
    try:
        d = shopee.consulta(Q_LINK % json.dumps(url), {})
        return d["generateShortLink"]["shortLink"]
    except Exception as e:
        print(f"AVISO: link curto não gerado ({e}); usando o link da oferta")
        return reserva or url


def preco_vtex(cfg: dict) -> dict | None:
    """Lojas VTEX (sites oficiais Max Titanium, Philco, Britânia...): preço à vista no Pix quando houver."""
    url = f"{cfg['base']}/api/catalog_system/pub/products/search/?ft={requests.utils.quote(cfg['busca'])}&_from=0&_to=49"
    r = requests.get(url, headers=UA, timeout=40)
    r.raise_for_status()
    alvo = cfg["nome_produto"].lower().strip()
    for p in r.json():
        nome = p["productName"].strip()
        if nome.lower() != alvo and alvo not in nome.lower():
            continue
        if "outlet" in nome.lower() and "outlet" not in alvo:
            continue
        for it in p["items"]:
            o = it["sellers"][0]["commertialOffer"]
            if not o.get("AvailableQuantity"):
                continue
            pix = [x["Value"] for x in o.get("Installments", []) if "pix" in (x.get("PaymentSystemName") or "").lower()]
            imgs = [i["imageUrl"] for i in it.get("images", [])]
            return {"preco": float(min(pix) if pix else o["Price"]), "cartao": float(o["Price"]),
                    "pix": bool(pix), "nome": nome, "imagem": imgs[0] if imgs else None,
                    "url": f"{cfg['base']}/{p['linkText']}/p"}
    return None


# ---------------- arte ----------------
W, H = 1080, 1350
BG1, BG2 = (9, 62, 68), (6, 44, 49)
AMARELO, BRANCO, ESCURO, CINZA = (247, 197, 30), (255, 255, 255), (8, 46, 51), (170, 190, 192)


def f(tam, peso="ExtraBold"):
    fo = ImageFont.truetype(str(FONTE), tam)
    fo.set_variation_by_name(peso)
    return fo


def _fundo():
    img = Image.new("RGB", (W, H), BG1)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=tuple(int(BG1[k] * (1 - t) + BG2[k] * t) for k in range(3)))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((W / 2 - 520, -380, W / 2 + 520, 420), fill=60)
    img.paste(Image.new("RGB", (W, H), (30, 110, 115)), (0, 0), glow.filter(ImageFilter.GaussianBlur(120)))
    return img


def _centro(d, txt, fo, y, cor, cx=W / 2, larg_max=None):
    while larg_max and d.textlength(txt, font=fo) > larg_max and fo.size > 18:
        fo = f(fo.size - 2, "Bold")
    d.text((cx - d.textlength(txt, font=fo) / 2, y), txt, font=fo, fill=cor)


def _pill(d, txt, fo, cy, padx, pady, fundo_cor=AMARELO, cor=ESCURO):
    w, h = d.textlength(txt, font=fo), fo.getbbox("Ag")[3]
    d.rounded_rectangle((W / 2 - w / 2 - padx, cy - h / 2 - pady, W / 2 + w / 2 + padx, cy + h / 2 + pady),
                        radius=(h + 2 * pady) / 2, fill=fundo_cor)
    d.text((W / 2 - w / 2, cy - h / 2 - 4), txt, font=fo, fill=cor)


def _foto(origem) -> Image.Image:
    if isinstance(origem, (str, Path)) and Path(str(origem)).exists():
        return Image.open(origem).convert("RGB")
    r = requests.get(origem, headers=UA, timeout=60)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content)).convert("RGB")


def gerar_arte(destino: Path, foto, titulo, preco_loja, rotulo_loja, preco_sp, rotulo_sp, economia, nota,
               loja="Site oficial", data=None):
    img = _fundo()
    d = ImageDraw.Draw(img)
    _pill(d, "COMPARAMOS PRA VOCÊ", f(36, "Black"), 78, 40, 16)
    yy = 140
    for linha in titulo:
        _centro(d, linha, f(54, "Black"), yy, BRANCO, larg_max=980)
        yy += 66
    cy0 = yy + 20
    d.rounded_rectangle((240, cy0, 840, cy0 + 470), radius=40, fill=BRANCO)
    p = _foto(foto)
    r = min(540 / p.width, 430 / p.height)
    p = p.resize((max(1, int(p.width * r)), max(1, int(p.height * r))), Image.LANCZOS)
    img.paste(p, (int(W / 2 - p.width / 2), int(cy0 + 235 - p.height / 2)))
    by = cy0 + 500
    d.rounded_rectangle((70, by, 525, by + 250), radius=30, fill=(4, 34, 38))
    _centro(d, loja, f(40, "Bold"), by + 25, CINZA, 297, 420)
    fo = f(70, "Black")
    while d.textlength(preco_loja, font=fo) > 420:
        fo = f(fo.size - 4, "Black")
    _centro(d, preco_loja, fo, by + 85, CINZA, 297)
    w = d.textlength(preco_loja, font=fo)
    d.line((297 - w / 2 - 6, by + 128, 297 + w / 2 + 6, by + 128), fill=(230, 80, 70), width=7)
    _centro(d, rotulo_loja, f(26, "SemiBold"), by + 185, CINZA, 297, 430)
    d.rounded_rectangle((555, by, 1010, by + 250), radius=30, fill=AMARELO)
    _centro(d, "Shopee", f(40, "Black"), by + 25, ESCURO, 782)
    fo = f(76, "Black")
    while d.textlength(preco_sp, font=fo) > 430:
        fo = f(fo.size - 4, "Black")
    _centro(d, preco_sp, fo, by + 80, ESCURO, 782)
    _centro(d, rotulo_sp, f(26, "Bold"), by + 185, ESCURO, 782, 430)
    _pill(d, "ECONOMIA DE " + economia, f(52, "Black"), by + 315, 50, 22, BRANCO, (200, 40, 40))
    _centro(d, nota, f(28, "SemiBold"), by + 385, BRANCO, larg_max=1000)
    _centro(d, "LINK NA BIO  •  MANDE PROMO NO DIRECT", f(44, "Black"), by + 440, AMARELO)
    data = data or hoje().strftime("%d/%m/%Y")
    _centro(d, f"Preços consultados em {data} e sujeitos a mudança.", f(24, "Medium"), H - 45, CINZA)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, "PNG")


def legenda(item, sp, lj, link, economia):
    nome = " ".join(item["titulo"])
    pix = "no Pix" if lj.get("pix") else "à vista"
    extra = f" ({reais(lj['cartao'])} no cartão)" if lj.get("pix") and lj["cartao"] - lj["preco"] > 0.5 else ""
    return (f"🔥 Comparamos pra você: {nome}\n\n"
            f"{item['loja']['nome']} ({item['loja']['dominio']}): {reais(lj['preco'])} {pix}{extra}\n"
            f"Shopee: {reais(sp['preco'])}\n\n"
            f"Economia de {economia} no mesmo produto 💪\n\n"
            f"👉 Link da oferta: {link}\n"
            f"💬 Mande PROMO no direct e receba o link na hora.\n"
            f"Mais ofertas no link da bio.\n\n"
            f"Preços consultados em {hoje().strftime('%d/%m/%Y')} e sujeitos a mudança. "
            f"Link de afiliado: podemos receber comissão, sem custo extra pra você.\n\n"
            f"{item.get('hashtags', '#shopee #ofertas #achadosdogarimpo #promocao')}")


# ---------------- avisos (issue no GitHub) ----------------
def avisar(titulo: str, corpo: str):
    print(f"AVISO PARA O DONO: {titulo}\n{corpo}")
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if not (token and repo):
        return
    try:
        requests.post(f"https://api.github.com/repos/{repo}/issues", timeout=30,
                      headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
                      json={"title": titulo, "body": corpo, "labels": ["comparacoes"]})
    except Exception as e:
        print(f"AVISO: issue não criada: {e}")


# ---------------- fluxo ----------------
def descrever_post(item) -> str:
    if item.get("post"):
        return item["post"]
    data = (item.get("publicado") or {}).get("data", "")
    return f"o post \"Comparamos pra você: {' '.join(item['titulo'])}\" publicado em {data} no @achadosdogarimpopromo"

def publicar(item, sp, lj, base_midia=None) -> tuple[str, str]:
    """Gera a arte e a legenda. Devolve (arquivo, legenda); o envio ao Buffer é feito depois do push."""
    economia = reais(lj["preco"] - sp["preco"])
    link = link_afiliado(item["shopee"], sp.get("link"))
    item["shopee"]["link"] = link
    nome_arq = f"{item['id']}_{hoje().isoformat()}.png"
    foto = item.get("foto")
    foto = RAIZ / foto if foto and (RAIZ / foto).exists() else (lj.get("imagem") or sp.get("imagem"))
    gerar_arte(PASTA / nome_arq, foto, item["titulo"], reais(lj["preco"]),
               f"{item['loja']['dominio']} • {'no Pix' if lj.get('pix') else 'à vista'}",
               reais(sp["preco"]), "na Shopee • confira o frete", economia, item["nota"], item["loja"]["nome"])
    return nome_arq, legenda(item, sp, lj, link, economia)


def verificar():
    dados = json.loads(ARQ.read_text(encoding="utf-8"))
    fila = []          # posts a publicar depois do push (arquivo, legenda, id)
    mudou = False
    hist = dados.setdefault("historico", [])
    ativos_novos = []
    usados_segmentos = {a["segmento"] for a in dados["ativos"]}
    for item in dados["ativos"]:
        try:
            sp = preco_shopee(item["shopee"])
            lj = preco_vtex(item["loja"])
        except Exception as e:
            print(f"Falha ao conferir {item['id']}: {e}. Fica para a próxima.")
            ativos_novos.append(item)
            continue
        print(f"{item['id']}: Shopee={sp and sp['preco']} loja={lj and lj['preco']}")
        valido = bool(sp and lj and lj["preco"] - sp["preco"] >= ECONOMIA_MINIMA)
        ref = item.get("referencia_api")
        if valido and not ref:
            # 1ª conferência: guarda a referência da API (o post foi feito olhando o site, com preço no Pix)
            item["referencia_api"] = {"data": hoje().isoformat(), "shopee": sp["preco"], "loja": lj["preco"]}
            hist.append({"data": hoje().isoformat(), "acao": f"{item['id']}: referência de preços registrada."})
            ativos_novos.append(item)
            mudou = True
            continue
        if valido and abs(sp["preco"] - ref["shopee"]) <= TOLERANCIA and abs(lj["preco"] - ref["loja"]) <= TOLERANCIA:
            print("  preços iguais: nada a fazer")
            ativos_novos.append(item)
            continue
        mudou = True
        if valido:
            arq, leg = publicar(item, sp, lj, None)
            item["referencia_api"] = {"data": hoje().isoformat(), "shopee": sp["preco"], "loja": lj["preco"]}
            antigo = descrever_post(item)
            item["post"] = None
            item["publicado"] = {"data": hoje().isoformat(), "shopee": sp["preco"], "loja": lj["preco"]}
            fila.append({"arquivo": arq, "legenda": leg, "id": item["id"], "apagar": antigo,
                         "motivo": f"preços mudaram (Shopee {reais(sp['preco'])}, loja {reais(lj['preco'])})"})
            ativos_novos.append(item)
            hist.append({"data": hoje().isoformat(), "acao": f"{item['id']}: preços mudaram, arte nova publicada."})
            continue
        # a comparação perdeu a validade: troca por um candidato de outro segmento
        motivo = ("produto indisponível" if not (sp and lj) else
                  f"Shopee {reais(sp['preco'])} x loja {reais(lj['preco'])}, economia pequena ou inexistente")
        usados_segmentos.discard(item["segmento"])
        novo = trocar(dados, usados_segmentos | {a["segmento"] for a in ativos_novos})
        if novo:
            n_item, n_sp, n_lj = novo
            arq, leg = publicar(n_item, n_sp, n_lj, None)
            n_item["referencia_api"] = {"data": hoje().isoformat(), "shopee": n_sp["preco"], "loja": n_lj["preco"]}
            n_item["publicado"] = {"data": hoje().isoformat(), "shopee": n_sp["preco"], "loja": n_lj["preco"]}
            n_item["post"] = None
            usados_segmentos.add(n_item["segmento"])
            ativos_novos.append(n_item)
            fila.append({"arquivo": arq, "legenda": leg, "id": n_item["id"], "apagar": descrever_post(item),
                         "motivo": f"{item['id']} perdeu a validade ({motivo}); trocado por {n_item['id']}"})
            hist.append({"data": hoje().isoformat(), "acao": f"{item['id']} saiu ({motivo}); entrou {n_item['id']}."})
        else:
            avisar(f"Apague o post de comparação: {item['id']}",
                   f"A comparação perdeu a validade ({motivo}) e não há candidato de outro segmento "
                   f"que ainda valha a pena.\n\nPost para apagar no Instagram: {item.get('post')}\n\n"
                   f"Para novos candidatos, peça ao Claude ou edite data/comparacoes.json.")
            hist.append({"data": hoje().isoformat(), "acao": f"{item['id']} saiu ({motivo}); sem candidato."})
    # 20/12/2026: completa até MAX_ATIVOS com candidatos (de preferência de segmentos novos) -> posts novos
    while len(ativos_novos) < MAX_ATIVOS:
        novo = trocar(dados, {a["segmento"] for a in ativos_novos}) or trocar(dados, set())
        if not novo:
            break
        n_item, n_sp, n_lj = novo
        arq, leg = publicar(n_item, n_sp, n_lj, None)
        n_item["referencia_api"] = {"data": hoje().isoformat(), "shopee": n_sp["preco"], "loja": n_lj["preco"]}
        n_item["publicado"] = {"data": hoje().isoformat(), "shopee": n_sp["preco"], "loja": n_lj["preco"]}
        n_item["post"] = None
        ativos_novos.append(n_item)
        fila.append({"arquivo": arq, "legenda": leg, "id": n_item["id"], "apagar": None,
                     "motivo": f"comparação nova ({n_item['id']})"})
        hist.append({"data": hoje().isoformat(), "acao": f"{n_item['id']}: comparação nova publicada."})
        mudou = True
    dados["ativos"] = ativos_novos
    dados["historico"] = hist[-60:]
    ARQ.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    (RAIZ / "data" / "comparacoes_fila.json").write_text(json.dumps(fila, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(fila)} post(s) para publicar. Alterações: {mudou}")


def trocar(dados, segmentos_ocupados):
    for i, cand in enumerate(list(dados.get("candidatos", []))):
        if cand["segmento"] in segmentos_ocupados:
            continue
        try:
            sp, lj = preco_shopee(cand["shopee"]), preco_vtex(cand["loja"])
        except Exception as e:
            print(f"Candidato {cand['id']} falhou: {e}")
            continue
        if sp and lj and lj["preco"] - sp["preco"] >= ECONOMIA_MINIMA:
            dados["candidatos"].pop(i)
            return cand, sp, lj
        print(f"Candidato {cand['id']} não vale agora (Shopee={sp and sp['preco']} loja={lj and lj['preco']})")
    return None


def publicar_fila():
    """Depois do push (as imagens já estão no GitHub): envia ao Instagram pelo Buffer."""
    import buffer
    import yaml
    fila_arq = RAIZ / "data" / "comparacoes_fila.json"
    fila = json.loads(fila_arq.read_text(encoding="utf-8")) if fila_arq.exists() else []
    if not fila:
        print("Nada para publicar.")
        return
    base = yaml.safe_load((RAIZ / "config.yaml").read_text(encoding="utf-8"))["midia_base"].rstrip("/")
    for p in fila:
        url = f"{base}/comparacoes/{p['arquivo']}"
        for _ in range(10):  # o raw.githubusercontent pode levar alguns segundos para servir o arquivo novo
            if requests.head(url, timeout=20).status_code == 200:
                break
            time.sleep(15)
        try:
            pid = buffer.publicar_instagram([url], p["legenda"], "post")
            print(f"Post {p['id']} enviado ao Buffer: {pid}")
            if p.get("apagar"):
                avisar(f"Apague o post antigo de comparação ({p['id']})",
                       f"Motivo: {p['motivo']}.\n\nO post novo já foi publicado pelo Buffer. "
                       f"Apague o antigo no Instagram (abrir o post > ... > Excluir), porque o Buffer não apaga "
                       f"posts já publicados:\n{p['apagar']}")
        except Exception as e:
            avisar(f"Falha ao publicar comparação ({p['id']})", f"Erro do Buffer: {e}\nArte: {url}\n\n{p['legenda']}")
    fila_arq.write_text("[]", encoding="utf-8")


def teste():
    gerar_arte(Path("/tmp/teste_comparacao.png"), RAIZ / "docs/comparacoes/fotos/creatina-max-titanium-300g.png",
               ["Creatina Max Titanium", "300g Monohidratada"], "R$ 56,02", "maxtitanium.com.br • no Pix",
               "R$ 41,00", "na Shopee • confira o frete", "R$ 15,02", "Mesmo produto: Creatina Max Titanium pote 300g")
    print("ok /tmp/teste_comparacao.png")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "verificar"
    {"verificar": verificar, "publicar": publicar_fila, "teste": teste}[cmd]()
