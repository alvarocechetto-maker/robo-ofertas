"""Gera a arte 1080x1350 do post (foto do produto + preço + selo de desconto)."""
import io
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
FONTE_B = str(RAIZ / "fonts" / "DejaVuSans-Bold.ttf")
FONTE_R = str(RAIZ / "fonts" / "DejaVuSans.ttf")

L, A = 1080, 1350
FUNDO = (20, 20, 20)
DOURADO = (232, 182, 72)
VERMELHO = (220, 45, 45)
BRANCO = (255, 255, 255)
CINZA = (170, 170, 170)


def _fonte(tam, negrito=True):
    return ImageFont.truetype(FONTE_B if negrito else FONTE_R, tam)


def _reais(v: float) -> str:
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {s}"


def _quebrar(draw, texto, fonte, largura, max_linhas=2):
    palavras, linhas, atual = texto.split(), [], ""
    for p in palavras:
        teste = f"{atual} {p}".strip()
        if draw.textlength(teste, font=fonte) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
        if len(linhas) == max_linhas:
            break
    if len(linhas) < max_linhas and atual:
        linhas.append(atual)
    if len(linhas) == max_linhas and " ".join(linhas) != texto:
        while draw.textlength(linhas[-1] + "…", font=fonte) > largura:
            linhas[-1] = linhas[-1][:-1]
        linhas[-1] += "…"
    return linhas


def baixar_foto(url: str) -> Image.Image:
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content)).convert("RGB")


def gerar(oferta: dict, codigo: int, loja: str, destino: Path, foto: Image.Image | None = None):
    foto = foto or baixar_foto(oferta["imagem"])
    img = Image.new("RGB", (L, A), FUNDO)
    d = ImageDraw.Draw(img)

    # Topo
    d.text((L // 2, 60), loja.upper(), font=_fonte(44), fill=DOURADO, anchor="mm")

    # Foto do produto em cartão branco
    cartao = Image.new("RGB", (900, 760), BRANCO)
    ajustada = ImageOps.contain(foto, (860, 720))
    cartao.paste(ajustada, ((900 - ajustada.width) // 2, (760 - ajustada.height) // 2))
    img.paste(cartao, (90, 110))

    # Selo de desconto
    if oferta["desconto"] > 0:
        d.ellipse((800, 80, 1020, 300), fill=VERMELHO)
        d.text((910, 170), f"-{oferta['desconto']}%", font=_fonte(62), fill=BRANCO, anchor="mm")
        d.text((910, 230), "OFF", font=_fonte(36), fill=BRANCO, anchor="mm")

    # Nome
    y = 905
    for linha in _quebrar(d, oferta["nome"], _fonte(40, False), 940):
        d.text((L // 2, y), linha, font=_fonte(40, False), fill=BRANCO, anchor="mm")
        y += 52

    # Preços
    if oferta.get("preco_original"):
        de = f"de {_reais(oferta['preco_original'])}"
        f = _fonte(38, False)
        d.text((L // 2, 1040), de, font=f, fill=CINZA, anchor="mm")
        w = d.textlength(de, font=f)
        d.line((L // 2 - w / 2, 1040, L // 2 + w / 2, 1040), fill=CINZA, width=3)
    d.text((L // 2, 1125), _reais(oferta["preco"]), font=_fonte(96), fill=DOURADO, anchor="mm")

    # Rodapé com código
    d.rounded_rectangle((140, 1210, 940, 1300), radius=45, fill=DOURADO)
    d.text((L // 2, 1255), f"COMENTE PROMO  •  OFERTA #{codigo}", font=_fonte(40), fill=FUNDO, anchor="mm")

    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, "JPEG", quality=90)
    return destino


def gerar_story(arte: Path, codigo: int, destino: Path, link: str = ""):
    """Story 1080x1920: a arte do post + código da oferta + endereço da página de links."""
    img = Image.new("RGB", (1080, 1920), FUNDO)
    d = ImageDraw.Draw(img)
    post = Image.open(arte).convert("RGB")
    img.paste(post, (0, 120))
    # no story o selo do post muda: a ação lá é responder o story, não comentar
    d.rounded_rectangle((140, 1330, 940, 1420), radius=45, fill=DOURADO)
    d.text((540, 1375), f"OFERTA #{codigo}  •  ACHADOS DO GARIMPO", font=_fonte(40), fill=FUNDO, anchor="mm")
    d.rounded_rectangle((60, 1540, 1020, 1810), radius=40, fill=DOURADO)
    d.text((540, 1610), "RESPONDA ESTE STORY COM", font=_fonte(44), fill=FUNDO, anchor="mm")
    d.text((540, 1685), "PROMO", font=_fonte(84), fill=FUNDO, anchor="mm")
    d.text((540, 1760), "e receba o link da oferta no seu direct", font=_fonte(36, False), fill=FUNDO, anchor="mm")
    img.save(destino, "JPEG", quality=92)
