"""Sequência de ataque (perfil zero): 9 Reels 1080x1920 do Achados do Garimpo.

Uso: python tools/reels_sequencia.py [r1 r2 ...]  -> docs/reels/seq/<id>.mp4 + capa .jpg
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
FONTE_B = str(RAIZ / "fonts" / "DejaVuSans-Bold.ttf")
FONTE_R = str(RAIZ / "fonts" / "DejaVuSans.ttf")
FOTOS = RAIZ / "arte-fontes" / "seq"
SAIDA = RAIZ / "docs" / "reels" / "seq"
W, H, FPS = 1080, 1920, 20
FUNDO, DOURADO, BRANCO, CINZA, VERM = (20, 20, 20), (232, 182, 72), (255, 255, 255), (170, 170, 170), (220, 45, 45)

CORTES = {  # remove selos/textos do vendedor
    "abridor": (300, 0, 1024, 1024), "copo1200": (440, 0, 1024, 860), "fone": (0, 260, 800, 740),
    "karaoke": (0, 120, 800, 800), "lua": (0, 300, 660, 1024), "kit19": (260, 70, 900, 900),
    "processador": (520, 0, 1024, 1024), "copodigital": (0, 330, 1024, 1024),
}
_fc = {}
def F(t, b=True):
    k = (t, b)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTE_B if b else FONTE_R, t)
    return _fc[k]

def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def foto(nome):
    im = Image.open(FOTOS / f"{nome}.jpg").convert("RGB")
    if nome in CORTES:
        im = im.crop(CORTES[nome])
    return im

def quebra(d, txt, f, larg):
    out = []
    for par in txt.split("\n"):
        atual = ""
        for p in par.split():
            t = f"{atual} {p}".strip()
            if d.textlength(t, font=f) <= larg:
                atual = t
            else:
                out.append(atual); atual = p
        out.append(atual)
    return out

def bloco(d, txt, y, tam, cor, larg=900, negrito=True, esp=1.18, ancora="top"):
    f = F(tam, negrito)
    linhas = quebra(d, txt, f, larg)
    alt = int(tam * esp) * len(linhas)
    y0 = y if ancora == "top" else y - alt // 2
    for i, l in enumerate(linhas):
        d.text((W // 2, y0 + i * int(tam * esp)), l, font=f, fill=cor, anchor="mt")
    return y0 + alt

def cartao(nome, lado):
    c = Image.new("RGB", (lado, lado), BRANCO)
    im = ImageOps.contain(foto(nome), (lado - 30, lado - 30))
    c.paste(im, ((lado - im.width) // 2, (lado - im.height) // 2))
    m = Image.new("L", (lado, lado), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, lado, lado), 36, fill=255)
    return c, m

def base(marca=True):
    img = Image.new("RGB", (W, H), FUNDO)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 12), fill=DOURADO)
    if marca:
        d.text((W // 2, 236), "ACHADOS DO GARIMPO", font=F(34), fill=DOURADO, anchor="mt")
    return img, d

def selo(d, cx, cy, r, txt):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=DOURADO)
    d.text((cx, cy), txt, font=F(int(r * 1.1)), fill=FUNDO, anchor="mm")

# ---------- tipos de cena ----------
def cena_produto(c, s):
    """title, img, label, price, price_at, badge, counter, note"""
    img, d = base()
    y = 300
    if c.get("title"):
        y = bloco(d, c["title"], 300, c.get("tsize", 70), BRANCO, 920)
    if c.get("counter") is not None:
        d.text((W // 2, y + 14), c["counter"], font=F(52), fill=DOURADO, anchor="mt"); y += 80
    lado = 740 if y < 560 else 680
    k = min(1.0, s / 0.25)
    lado_a = int(lado * (0.92 + 0.08 * k))
    card, m = cartao(c["img"], lado_a)
    ty = max(y + 30, 600)
    img.paste(card, ((W - lado_a) // 2, ty + (lado - lado_a) // 2), m)
    if c.get("badge"):
        selo(d, (W - lado) // 2 + 20, ty + 20, 70, c["badge"])
    yb = ty + lado + 30
    if c.get("label"):
        yb = bloco(d, c["label"], yb, 46, BRANCO, 900, negrito=False)
    if c.get("price") and s >= c.get("price_at", 0):
        p = min(1.0, (s - c.get("price_at", 0)) / 0.2)
        tam = int(92 * (0.7 + 0.3 * p) * (1.08 if p < 1 else 1))
        d.text((W // 2, yb + 18), c["price"], font=F(tam), fill=DOURADO, anchor="mt")
        yb += 120
    if c.get("note"):
        d.text((W // 2, yb + 6), c["note"], font=F(32, False), fill=CINZA, anchor="mt")
    return img

def cena_texto(c, s):
    img, d = base(marca=c.get("marca", True))
    y = bloco(d, c["big"], c.get("y", 760), c.get("size", 96), c.get("cor", BRANCO), 940, ancora="mid")
    if c.get("sub") and s >= c.get("sub_at", 0):
        bloco(d, c["sub"], y + 50, c.get("subsize", 58), DOURADO, 920)
    if c.get("thumbs"):
        n = len(c["thumbs"]); lado = 200 if n > 3 else 260; gap = 18
        x0 = (W - (n * lado + (n - 1) * gap)) // 2
        for i, nome in enumerate(c["thumbs"]):
            card, m = cartao(nome, lado)
            img.paste(card, (x0 + i * (lado + gap), 1130), m)
    if c.get("note"):
        d.text((W // 2, 1470), c["note"], font=F(32, False), fill=CINZA, anchor="mt")
    return img

def cena_dupla(c, s):
    img, d = base()
    bloco(d, c["title"], 300, 66, BRANCO, 920)
    lado = 470
    for i, it in enumerate(c["itens"]):
        x = 50 + i * (lado + 40)
        y = 640
        if it.get("img"):
            card, m = cartao(it["img"], lado)
            img.paste(card, (x, y), m)
        else:
            d.rounded_rectangle((x, y, x + lado, y + lado), 36, fill=(48, 48, 48))
            for j, l in enumerate(quebra(d, it["placeholder"], F(40), lado - 60)):
                d.text((x + lado // 2, y + 150 + j * 52), l, font=F(40), fill=BRANCO, anchor="mt")
        selo(d, x + 40, y + 40, 56, str(i + 1))
        if s >= it.get("at", 99):
            d.text((x + lado // 2, y + lado + 30), it["loja"], font=F(38, False), fill=CINZA, anchor="mt")
            d.text((x + lado // 2, y + lado + 90), it["preco"], font=F(72), fill=DOURADO, anchor="mt")
    if c.get("rodape") and s >= c.get("rodape_at", 0):
        bloco(d, c["rodape"], 1330, 46, BRANCO, 920, negrito=False)
    return img

TIPOS = {"produto": cena_produto, "texto": cena_texto, "dupla": cena_dupla}

NOTA = "Preços de hoje na Shopee. Podem mudar."
R = {}
R["r1"] = [
    dict(t="produto", dur=3, title="Parece coisa de\nR$ 200. Não é.", img="temperos", label="Porta-temperos giratório com 6 potes de vidro", price=reais(31.59), price_at=1.6),
    dict(t="produto", dur=3, title="Item 2", img="silicone12", label="Kit 12 utensílios de silicone com cabo de madeira", price=reais(31.80), price_at=1.6),
    dict(t="produto", dur=3, title="Item 3", img="dispenser", label="Dispenser de detergente com porta-bucha", price=reais(23.90), price_at=1.6),
    dict(t="produto", dur=3, title="Os 3 juntos:", img="temperos", label="porta-temperos + utensílios + dispenser", price=reais(87.29), price_at=0.6, note=NOTA),
]
R["r2"] = [
    dict(t="texto", dur=2.5, big="Tem pote aí que não abre nem com reza?", size=92, sub="Isso resolve em 5 segundos.", sub_at=1.0),
    dict(t="produto", dur=3.5, title="Encaixa, aperta e gira.", img="abridor", label="Abridor de tampas ajustável"),
    dict(t="produto", dur=3, title="Serve em tampa pequena e grande.", img="abridor", label="Abridor de tampas ajustável", price=reais(19.90), price_at=0.8, note=NOTA),
]
R["r3"] = [
    dict(t="produto", dur=3, title="Não compre air fryer antes de ver isso", img="airfryer", label="3 erros que fazem você pagar caro"),
    dict(t="texto", dur=4.5, big="1. Capacidade", cor=DOURADO, size=100, sub="Até 2 pessoas: 3 litros resolve.\nFamília: 4 litros ou mais.", sub_at=0.4),
    dict(t="texto", dur=4.5, big="2. Potência", cor=DOURADO, size=100, sub="Procure 1.400 W ou mais.\nMenos que isso demora para assar.", sub_at=0.4),
    dict(t="texto", dur=3.5, big="3. Cesto antiaderente", cor=DOURADO, size=92, sub="Sem ele, lavar vira castigo.", sub_at=0.4),
    dict(t="produto", dur=3.5, title="Exemplo que passa nos 3:", img="airfryer", label="4,2 litros · 1.500 W · cesto antiaderente\n\nSalva pra quando for comprar"),
]
itens4 = [("kit19", "Kit 19 peças: utensílios, facas e tábua", 57.68), ("temperos", "Porta-temperos giratório", 31.59),
          ("dispenser", "Dispenser de detergente", 23.90), ("processador", "Mini processador sem fio", 22.99),
          ("portafrios", "Porta-frios com tampa", 16.90), ("airfryer", "Air fryer 4,2 litros", 254.20)]
R["r4"] = [dict(t="texto", dur=2.5, big="Montei uma cozinha inteira com achados.", size=88, y=640, thumbs=["kit19","temperos","processador","airfryer"], sub="Chuta o valor nos comentários 👇".replace(" 👇", ""), sub_at=0.8)]
acum = 0
for nome, label, preco in itens4:
    acum += preco
    R["r4"].append(dict(t="produto", dur=1.75, img=nome, label=label, price=reais(preco), counter=f"Somando: {reais(acum)}"))
R["r4"].append(dict(t="texto", dur=2.5, big="Total:", size=90, sub=reais(acum), subsize=120, sub_at=0.3, note=NOTA))
R["r5"] = [
    dict(t="dupla", dur=3, title="Mesma função. Um custa 7x mais.", itens=[dict(img="processador"), dict(placeholder="Mini processador de marca")]),
    dict(t="dupla", dur=3.5, title="Os dois picam alho, cebola e legumes.", itens=[dict(img="processador", at=0.5, loja="Shopee", preco=reais(22.99)), dict(placeholder="Mini processador de marca")]),
    dict(t="dupla", dur=3.5, title="Os dois picam alho, cebola e legumes.", itens=[dict(img="processador", at=0, loja="Shopee", preco=reais(22.99)), dict(placeholder="Mondial 300 W", at=0.5, loja="Magazine Luiza", preco=reais(164.99))], rodape="O de marca é mais potente.", rodape_at=1.2),
    dict(t="texto", dur=2.5, big="Qual você levaria?", size=100, sub="Responde 1 ou 2", subsize=80, sub_at=0.3, note="Preços de hoje. Podem mudar."),
]
R["r6"] = [dict(t="texto", dur=2.5, big="Seu amigo secreto vai achar que você gastou mais", size=86, y=640, thumbs=["copodigital","lua","fone","karaoke"], sub="5 presentes até R$ 50", sub_at=0.8)]
for nome, label, preco in [("copodigital", "Copo térmico com temperatura no visor", 29.99), ("lua", "Luminária lua recarregável", 16.99),
                           ("fone", "Fone sem fio com estojo carregador", 26.97), ("karaoke", "Caixinha de som com microfone de karaokê", 31.58),
                           ("copo1200", "Copo térmico de inox 1,2 litro com canudo", 42.99)]:
    R["r6"].append(dict(t="produto", dur=2.2, img=nome, label=label, price=reais(preco), price_at=0.5))
R["r6"].append(dict(t="texto", dur=2.5, big="Manda pra quem tirou você", size=96, sub="(ou pra quem você tirou)", sub_at=0.5, note=NOTA))
R["r7"] = [dict(t="texto", dur=2.5, big="Os 5 mais vendidos da Shopee pra cozinha", size=88, y=640, thumbs=["airfryer","processador","portafrios","temperos"], sub="Do 5º ao 1º", sub_at=0.6)]
for pos, (nome, label, vendas) in zip([5, 4, 3, 2, 1], [("kit19", "Kit 19 peças de utensílios, facas e tábua", "1.625"),
        ("temperos", "Porta-temperos giratório", "2.340"), ("portafrios", "Porta-frios com tampa de silicone", "2.373"),
        ("processador", "Mini processador sem fio", "3.315"), ("airfryer", "Air fryer Britânia 4,2 litros", "3.604")]):
    R["r7"].append(dict(t="produto", dur=2.2, img=nome, badge=f"{pos}º", label=label, price=f"{vendas} vendidos", price_at=0.4))
R["r7"].append(dict(t="texto", dur=2.5, big="Toda semana tem lista nova no grupo", size=88, sub="Link na bio", sub_at=0.4, note="Vendas do anúncio na Shopee, vistas em 11/12/2026."))
R["r8"] = [dict(t="texto", dur=2.5, big="Montando uma cozinha completa só com achados", size=88, y=640, thumbs=["kit19","silicone12","abridor","portafrios"], sub="Parte 1: utensílios", sub_at=0.5)]
for nome, label, preco in [("kit19", "Kit 19 peças: utensílios, facas e tábua", 57.68), ("silicone12", "Kit 12 utensílios de silicone", 31.80),
                           ("abridor", "Abridor de tampas ajustável", 19.90), ("portafrios", "Porta-frios com tampa", 16.90)]:
    R["r8"].append(dict(t="produto", dur=2.5, img=nome, label=label, price=reais(preco), price_at=0.5))
R["r8"].append(dict(t="texto", dur=2.5, big="Parte 2 amanhã: os eletros", size=92, sub="Segue pra não perder", sub_at=0.4, note=NOTA))
R["r9"] = [dict(t="texto", dur=2.5, big="Cozinha completa só com achados", size=92, y=640, thumbs=["airfryer","sanduicheira","mixer","processador"], sub="Parte 2: os eletros", sub_at=0.5)]
for nome, label, preco in [("airfryer", "Air fryer 4,2 litros", 254.20), ("sanduicheira", "Sanduicheira e grill 750 W", 92.13),
                           ("mixer", "Mixer de mão 260 W", 79.98), ("processador", "Mini processador sem fio", 22.99)]:
    R["r9"].append(dict(t="produto", dur=2.5, img=nome, label=label, price=reais(preco), price_at=0.5))
R["r9"].append(dict(t="texto", dur=2.5, big="Qual falta na sua cozinha?", size=92, sub="Comenta aqui", sub_at=0.4, note=NOTA))


def render(rid):
    cenas = R[rid]
    total = sum(c["dur"] for c in cenas)
    SAIDA.mkdir(parents=True, exist_ok=True)
    trilha = RAIZ / "assets" / f"trilha{int(rid[1:]) % 3 + 1}.wav"
    dest = SAIDA / f"{rid}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(trilha), "-map", "0:v", "-map", "1:a", "-t", f"{total:.2f}",
           "-af", f"afade=t=out:st={total - 0.8:.2f}:d=0.8", "-c:a", "aac", "-b:a", "128k",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    primeiro = None
    for c in cenas:
        n = int(round(c["dur"] * FPS))
        for i in range(n):
            q = TIPOS[c["t"]](c, i / FPS + (99 if c["t"] == "produto" and i == 0 and False else 0))
            if primeiro is None:
                primeiro = q
            p.stdin.write(q.tobytes())
    p.stdin.close(); p.wait()
    # capa = gancho completo (primeira cena, já com tudo visível)
    TIPOS[cenas[0]["t"]](cenas[0], 2.0).save(SAIDA / f"{rid}.jpg", quality=88)
    print(rid, f"{total:.1f}s", dest.stat().st_size // 1024, "KB")

if __name__ == "__main__":
    for rid in (sys.argv[1:] or list(R)):
        render(rid)
