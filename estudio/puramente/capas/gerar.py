"""Capas do PuraMente no estilo aprovado pelo dono (25/12/2026): cena escura + gancho enorme em 3 linhas,
branco com a palavra-chave em vermelho (entre *asteriscos*). Uso: python gerar.py ganchos.json pasta_de_fundos saida
Fundo: nome do arquivo em pasta_de_fundos, ou "preto" (vídeos só de texto). "limpar": [[y0,y1,xmax opcional]] apaga legenda antiga;
"corte": [x0,y0,x1,y1] em fração da imagem; "cx": centro do corte horizontal; "y": centro do texto (0 a 1)."""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

FONTE = str(Path(__file__).resolve().parents[3] / "fonts" / "Montserrat.ttf")
BRANCO, VERM, OURO = (255, 255, 255), (235, 60, 55), (240, 190, 80)


def fnt(s, v=b"Black"):
    f = ImageFont.truetype(FONTE, s); f.set_variation_by_name(v); return f


def limpar(im, faixas):
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    for y0, y1, *x in faixas:
        s = slice(int(y0 * h), int(y1 * h))
        p = hsv[s]
        claro = (p[..., 2] > 175) & (p[..., 1] < 45)
        cor = (p[..., 1] > 130) & (p[..., 2] > 150)
        m[s] = np.where(claro | cor, 255, 0)
        if x:  # só até essa fração da largura
            m[s, int(x[0] * w):] = 0
    k = max(5, int(w * 0.022)) | 1
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    e = 540 / w
    p = cv2.inpaint(cv2.resize(a, None, fx=e, fy=e), cv2.resize(m, None, fx=e, fy=e, interpolation=cv2.INTER_NEAREST), 7, cv2.INPAINT_TELEA)
    p = cv2.resize(p, (w, h), interpolation=cv2.INTER_CUBIC)
    a[m > 0] = p[m > 0]
    return Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))


def fundo(it, pasta, W, H):
    if it["fundo"] == "preto":
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        g = np.exp(-(((xx - W * .5) / (W * .6)) ** 2 + ((yy - H * .3) / (H * .28)) ** 2))[..., None]
        return Image.fromarray(np.uint8(np.clip(g * np.array([74, 52, 18]) + 6, 0, 255)))
    im = Image.open(Path(pasta) / it["fundo"]).convert("RGB")
    if it.get("limpar"):
        im = limpar(im, it["limpar"])
    if it.get("corte"):
        w, h = im.size; c = it["corte"]
        im = im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(it.get("cx", .5), it.get("cy", .5)))
    if it.get("borrar"):
        im = im.filter(ImageFilter.GaussianBlur(it["borrar"]))
    a = np.asarray(im).astype(np.float32)
    a = (a - 128) * 1.08 + 128
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    faixa = 1 - .35 * np.exp(-((yy / H - .47) / .17) ** 2)
    vin = 1 - .45 * np.clip((((xx / W - .5) / .75) ** 2 + ((yy / H - .5) / .7) ** 2), 0, 1)
    return Image.fromarray(np.uint8(np.clip(a * it.get("luz", .72) * (faixa * vin)[..., None], 0, 255)))


def capa(it, pasta, saida):
    larg = it.get("formato") == "16:9"
    W, H = (1280, 720) if larg else (1080, 1920)
    im = fundo(it, pasta, W, H); d = ImageDraw.Draw(im)
    maxw = 800 if larg else 960
    linhas = [[(t.strip("*"), t.startswith("*")) for t in l.split()] for l in it["gancho"]]
    lw = lambda l, f: sum(d.textlength(t + " ", font=f) for t, _ in l) - d.textlength(" ", font=f)
    s = 150
    while max(lw(l, fnt(s)) for l in linhas) > maxw:
        s -= 2
    f = fnt(s); passo = int(s * 1.22)
    y = (H * .5 if larg else H * it.get("y", .47)) - passo * len(linhas) / 2
    for l in linhas:
        x = 60 if larg else (W - lw(l, f)) / 2
        for t, v in l:
            d.text((x, y), t, font=f, fill=VERM if v else BRANCO, stroke_width=max(7, s // 14), stroke_fill=(0, 0, 0))
            x += d.textlength(t + " ", font=f)
        y += passo
    m = fnt(30 if larg else 40, b"Bold"); t = "PURAMENTE"
    d.text((60 if larg else (W - d.textlength(t, font=m)) / 2, 640 if larg else 140), t, font=m, fill=OURO, stroke_width=4, stroke_fill=(0, 0, 0))
    im.save(Path(saida) / f"{it['id']}.jpg", quality=90)


if __name__ == "__main__":
    Path(sys.argv[3]).mkdir(exist_ok=True)
    for it in json.load(open(sys.argv[1], encoding="utf-8")):
        capa(it, sys.argv[2], sys.argv[3])
