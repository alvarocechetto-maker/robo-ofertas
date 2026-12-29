"""Reels e stories do Achados do Garimpo, 1080x1920, com narração, legenda palavra por palavra e trilha.

25/12/2026: refeito a pedido do dono ("mais profissionais, com legendas"). Antes era foto parada em fundo preto, sem voz.
Cenas: gancho -> produto -> prova (nota e vendas) -> preço -> Buscar Produtos -> chamada. Tudo o que é dito vem dos dados da oferta:
nada de depoimento, promessa ou preço inventado.

29/12/2026: a cena "Buscar Produtos" (pedido do dono) entra nos vídeos do Facebook e do Instagram; o TikTok fica como era.

  gerar(...)       vídeo (chamada: "instagram" = PROMO no direct | "whatsapp" = grupo grátis, link na legenda |
                   "tiktok" = grupo grátis, endereço na tela | "grupo_ig" = GRUPO no direct | "story" = responda PROMO)
  capa(...)        capa JPEG do Reels
  story_foto(...)  story em imagem (usado quando o vídeo falhar)

Teste local: python bot/reel.py CODIGO foto.jpg saida.mp4 [chamada]
"""
import asyncio
import math
import subprocess
import sys
import tempfile
import wave
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nomes import extenso, nome_curto, reais_falado, teto, vendidos  # noqa: E402
from pronuncia import falado  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
VERDE1, VERDE2, ESCURO = (16, 92, 86), (4, 34, 36), (6, 40, 42)
AMARELO, BRANCO, CINZA = (247, 197, 30), (255, 255, 255), (186, 205, 204)
VERMELHO, ZAP = (222, 48, 48), (37, 211, 102)
VOZ = "pt-BR-FranciscaNeural"   # a mesma dos vídeos de produto em uso
SITE = "ofertas.achadosdogarimpo.com.br"
SITE_BUSCA = SITE + "/busca"   # /busca abre o buscador e conta a origem como vídeo do Instagram
SITE_ZAP = SITE + "/zap"   # /zap leva ao grupo e conta a origem como TikTok
RITMO = "+3%"   # 26/12/2026: era +12%, rápido demais: a voz engolia o fim das palavras
# área livre dos botões do Instagram/TikTok/Facebook: nada importante acima de 215 nem abaixo de 1530
Y_MARCA, Y_TITULO, Y_CARTAO, LADO = 205, 285, 535, 800
Y_LEGENDA, Y_AVISO = 1450, 1560


# ------------------------------------------------------------------ utilidades
@lru_cache(maxsize=None)
def fonte(tam, peso="ExtraBold"):
    f = ImageFont.truetype(str(RAIZ / "fonts" / "Montserrat.ttf"), int(tam))
    f.set_variation_by_name(peso)
    return f


def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def suave(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def mola(t):
    """0 -> passa um pouco de 1 -> 1 (entrada com "pulo")."""
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    return 1 + 2.4 * (t - 1) ** 3 + 1.4 * (t - 1) ** 2


def caber(txt, tam, larg, peso="Black"):
    while fonte(tam, peso).getlength(txt) > larg and tam > 20:
        tam -= 2
    return fonte(tam, peso)


def quebrar(txt, tam, larg, peso="Black", linhas=2):
    """Divide em até N linhas equilibradas, diminuindo a letra se preciso. Nunca corta com reticências."""
    ps = txt.split()
    while True:
        f = fonte(tam, peso)
        if f.getlength(txt) <= larg:
            return [txt], f
        if linhas >= 2 and len(ps) > 1:
            i = min(range(1, len(ps)), key=lambda k: max(f.getlength(" ".join(ps[:k])), f.getlength(" ".join(ps[k:]))))
            a, b = " ".join(ps[:i]), " ".join(ps[i:])
            if max(f.getlength(a), f.getlength(b)) <= larg:
                return [a, b], f
        tam -= 2
        if tam < 24:
            return [txt], f


@lru_cache(maxsize=None)
def mascara(w, h, r):
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def placa(w, h, r, cor):
    im = Image.new("RGBA", (w, h), cor + (255,))
    im.putalpha(mascara(w, h, r))
    return im


def com_sombra(im, borr=26, dy=16, forca=120):
    b = borr * 2
    base = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b), (0, 0, 0, 0))
    som = Image.new("L", base.size, 0)
    som.paste(im.getchannel("A").point(lambda v: v * forca // 255), (b, b + dy))
    base.putalpha(som.filter(ImageFilter.GaussianBlur(borr)))
    base.alpha_composite(im, (b, b))
    return base


def por(img, camada, cx, cy, esc=1.0, alfa=1.0, dy=0):
    """Cola a camada RGBA centrada em (cx, cy), com escala e transparência."""
    if alfa <= 0.01 or esc <= 0.02:
        return
    if abs(esc - 1) > 0.002:
        camada = camada.resize((max(1, int(camada.width * esc)), max(1, int(camada.height * esc))), Image.BILINEAR)
    m = camada.getchannel("A")
    if alfa < 0.99:
        m = m.point(lambda v: int(v * alfa))
    img.paste(camada, (int(cx - camada.width / 2), int(cy - camada.height / 2 + dy)), m)


def texto(linhas, f, cor=BRANCO, esp=1.12):
    """Camada com linhas centradas. Cada linha é texto ou lista de (texto, cor)."""
    linhas = [[(ln, cor)] if isinstance(ln, str) else ln for ln in linhas]
    larg = [sum(f.getlength(t) for t, _ in ln) for ln in linhas]
    alt = int(f.size * esp)
    im = Image.new("RGBA", (int(max(larg)) + 40, alt * len(linhas) + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for n, ln in enumerate(linhas):
        x = (im.width - larg[n]) / 2
        for t, c in ln:
            d.text((x, n * alt + alt / 2 + 12), t, font=f, fill=c + (255,), anchor="lm")
            x += f.getlength(t)
    return im


def pilula(txt, f, fundo=AMARELO, cor=ESCURO, px=42, py=20):
    w, h = int(f.getlength(txt)) + 2 * px, int(f.size * 1.1) + 2 * py
    im = placa(w, h, h // 2, fundo)
    ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=f, fill=cor, anchor="mm")
    return im


# ------------------------------------------------------------------ peças fixas
def marca():
    """Sacola AG + nome."""
    f = fonte(40, "Black")
    a, b = "ACHADOS ", "DO GARIMPO"
    im = Image.new("RGBA", (int(f.getlength(a + b)) + 92, 84), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc((17, 2, 51, 40), 180, 360, fill=AMARELO, width=6)
    d.rounded_rectangle((4, 21, 64, 78), 12, fill=AMARELO)
    d.text((34, 50), "AG", font=fonte(28, "Black"), fill=ESCURO, anchor="mm")
    d.text((82, 50), a, font=f, fill=BRANCO, anchor="lm")
    d.text((82 + f.getlength(a), 50), b, font=f, fill=AMARELO, anchor="lm")
    return im


def fundo(foto):
    """Foto do produto desfocada e tingida de verde (maior que a tela, para deslizar devagar)."""
    w, h = W + 80, H + 120
    b = ImageOps.fit(foto, (w // 8, h // 8)).filter(ImageFilter.GaussianBlur(9)).resize((w, h), Image.BICUBIC)
    g = Image.linear_gradient("L").resize((w, h))
    verde = Image.composite(Image.new("RGB", (w, h), VERDE2), Image.new("RGB", (w, h), VERDE1), g)
    im = Image.blend(ImageChops.multiply(b, Image.new("RGB", (w, h), (150, 190, 185))), verde, 0.80)
    luz = Image.new("L", (w // 8, h // 8), 0)
    ImageDraw.Draw(luz).ellipse((10, 50, w // 8 - 10, 175), fill=70)
    luz = luz.filter(ImageFilter.GaussianBlur(22)).resize((w, h), Image.BICUBIC)
    im.paste(Image.new("RGB", (w, h), (60, 165, 150)), (0, 0), luz)
    return im


def _dentro(foto, lado):
    """Foto inteira num quadrado; se não for quadrada, as sobras usam a cor da borda."""
    if abs(foto.width / foto.height - 1) < 0.12:
        return ImageOps.fit(foto, (lado, lado), Image.LANCZOS)
    p = foto.resize((1, 1), Image.BOX, box=(0, 0, max(2, foto.width // 30), max(2, foto.height // 30))).getpixel((0, 0))
    q = Image.new("RGB", (lado, lado), p)
    a = ImageOps.contain(foto, (lado, lado), Image.LANCZOS)
    q.paste(a, ((lado - a.width) // 2, (lado - a.height) // 2))
    return q


def estrela(tam, cor=AMARELO):
    im = Image.new("RGBA", (tam * 3, tam * 3), (0, 0, 0, 0))
    c, R = tam * 1.5, tam * 1.45
    pts = [(c + (R if i % 2 == 0 else R * 0.45) * math.sin(i * math.pi / 5),
            c * 1.05 - (R if i % 2 == 0 else R * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)]
    ImageDraw.Draw(im).polygon(pts, fill=cor + (255,))
    return im.resize((tam, tam), Image.LANCZOS)


# ------------------------------------------------------------------ roteiro
FIM = {"whatsapp": "Entre no grupo grátis do WhatsApp. O link está na legenda.",
       "tiktok": "Entre no grupo grátis do WhatsApp. O endereço está na tela.",
       "grupo_ig": "Mande GRUPO no direct e entre no grupo grátis do WhatsApp.",
       "story": "Responda este story com PROMO e receba o link."}


# Cena "Buscar Produtos": buscas de exemplo (termos do catálogo em docs/buscar), uma por vídeo
EXEMPLOS = ("air fryer", "mochila", "garrafa térmica", "jogo de panelas", "smartwatch", "organizador de gaveta", "ventilador",
            "mop giratório", "potes herméticos", "umidificador")
COM_BUSCA = {"whatsapp": "LINK NA LEGENDA", "instagram": SITE_BUSCA, "grupo_ig": SITE_BUSCA, "story": SITE_BUSCA}


def cena_busca(chamada):
    """Cena que mostra a ferramenta de busca do site. Vazia nas redes que não a usam."""
    if chamada not in COM_BUSCA:
        return []
    fala = "Quer achar outro produto? Use o Buscar Produtos do nosso site. É grátis."
    return [{"id": "busca", "partes": [(p, p) for p in fala.split()]}]


def resultados_busca(codigo):
    """(termo, [(foto, preço, nota)]) com até 3 produtos reais do catálogo. Só o que tem preço de hoje; sem isso, lista vazia."""
    import json

    from imagem import baixar_foto
    termo = EXEMPLOS[codigo % len(EXEMPLOS)]
    hoje = f"{datetime.now(timezone.utc) - timedelta(hours=3):%Y-%m-%d}"
    achados = []
    try:
        itens = json.loads((RAIZ / "docs" / "buscar" / "produtos.json").read_text(encoding="utf-8"))["itens"]
        itens = [x for x in itens if x["t"] == termo and x["s"] == hoje and x.get("r") and termo.split()[0] in x["n"].lower()]
        for x in sorted(itens, key=lambda x: -(x.get("v") or 0))[:8]:
            try:
                achados.append((baixar_foto(x["i"]), x["p"], x["r"]))
            except Exception as e:  # noqa
                print(f"foto da busca falhou ({type(e).__name__})")
            if len(achados) == 3:
                break
    except Exception as e:  # noqa  (a cena de busca nunca derruba o vídeo)
        print(f"AVISO: sem resultados de exemplo na cena de busca: {e}")
    return termo, sorted(achados, key=lambda a: a[1]) if len(achados) == 3 else []


def roteiro(o, codigo, chamada):
    """Lista de cenas. "partes" = [(o que aparece na legenda, o que a voz diz)]."""
    nome = nome_curto(o["nome"], o.get("tema") or "")
    lim, des = teto(o["preco"]), int(o.get("desconto") or 0)
    vend_txt, vend_voz = vendidos(int(o.get("vendas") or 0))
    ganchos = [([("POR MENOS DE", BRANCO)], f"R$ {lim}", f"Por menos de {extenso(lim)} reais.")]
    if des >= 30:
        ganchos.append(([("ACHADO COM", BRANCO)], f"{des}% OFF", f"Achado com {extenso(des)} por cento de desconto."))
    if (o.get("vendas") or 0) >= 5000:
        ganchos.append(([("MAIS DE", BRANCO)], f"{vend_txt[1:].upper()} VENDIDOS", f"{vend_voz.capitalize()} vendidos."))
    g = ganchos[codigo % len(ganchos)]
    cenas = [{"id": "gancho", "cima": g[0][0][0], "baixo": g[1], "partes": [("", g[2])]},
             {"id": "nome", "partes": [(p, p) for p in nome.split()]}]
    prova = []
    if o.get("nota"):
        n = f"{o['nota']:.1f}"
        u, c = n.split(".")
        prova += [("nota", "nota"), (n.replace(".", ","), f"{extenso(int(u))} vírgula {extenso(int(c))}" if c != "0" else extenso(int(u)))]
    if vend_txt and not (g[1].endswith("VENDIDOS")):
        prova += ([("e", "e")] if prova else []) + [("mais de", "mais de"), (vend_txt[1:], vend_voz.replace("mais de ", "")),
                                                    ("vendidos", "vendidos")]
    if prova:
        verbo = "tem" if o.get("nota") else "são"
        cenas.append({"id": "prova", "partes": [("Na", "Na"), ("Shopee", "Shopee"), (verbo, verbo)] + prova})
    preco = []
    if o.get("preco_original") and o["preco_original"] > o["preco"]:
        preco += [("De", "De"), (reais(o["preco_original"]), reais_falado(o["preco_original"]))]
    preco += [("por" if preco else "Por", "por"), (reais(o["preco"]), reais_falado(o["preco"]))]
    cenas.append({"id": "preco", "partes": preco})
    cenas += cena_busca(chamada)
    fim = FIM.get(chamada, "Mande PROMO no direct e receba o link.")
    cenas.append({"id": "fim", "partes": [(p, p) for p in fim.split()]})
    return nome, cenas


async def _edge(txt, mp3):
    import edge_tts
    pal = []
    com = edge_tts.Communicate(txt, VOZ, rate=RITMO, boundary="WordBoundary")
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                pal.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7))
    return pal


def _dur(wav):
    with wave.open(str(wav)) as w:
        return w.getnframes() / w.getframerate()


def narrar(cenas, tmp):
    """Gera a voz de cada cena e marca ini/fim de cada parte. Sem internet para a voz: segue só com legenda e trilha."""
    t, vozes = 0.10, []
    for n, c in enumerate(cenas):
        falas = [falado(v) for _, v in c["partes"]]
        txt, pal, d = " ".join(falas), [], 0
        if vozes is not None:
            for _ in range(3):
                try:
                    pal = asyncio.run(asyncio.wait_for(_edge(txt if txt[-1] in ".!?" else txt + ".", tmp / f"{n}.mp3"), 40))
                    if pal:
                        break
                except Exception as e:  # noqa
                    print(f"voz falhou ({type(e).__name__}); tentando de novo")
            if pal:
                wav = tmp / f"{n}.wav"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / f"{n}.mp3"), "-ar", "44100", "-ac", "1",
                                str(wav)], check=True)
                d = min(_dur(wav), pal[-1][1] + 0.12)
                vozes.append((wav, t))
            else:
                print("AVISO: sem voz; o vídeo sai com legenda e trilha.")
                vozes = None
        if not pal:
            d = max(1.1, len(txt) / 15.5)
        conta = [len(f.split()) for f in falas]
        pos, tempos = 0, []
        for f, k in zip(falas, conta):
            if pal and len(pal) == sum(conta):
                tempos.append((pal[pos][0], pal[pos + k - 1][1]))
                pos += k
            else:  # reparte pelo tamanho
                tot, i0 = sum(len(x) + 1 for x in falas), pos
                pos += len(f) + 1
                tempos.append((d * i0 / tot, d * pos / tot))
        c["ini"] = t - 0.10 if n else 0.0
        c["tempos"] = [(t + a, t + b) for a, b in tempos]
        minimo = {"gancho": 1.5, "nome": 1.3, "prova": 1.8, "preco": 2.3, "busca": 4.2, "fim": 3.2}.get(c["id"], 1.8)
        t += max(d + (0.55 if c["id"] == "preco" else 0.16), minimo)
    total = round(t + 0.7, 2)
    for a, b in zip(cenas, cenas[1:] + [{"ini": total}]):
        a["fim"] = b["ini"]
    return total, vozes or []


# ------------------------------------------------------------------ vídeo
class Video:
    def __init__(self, o, codigo, foto, chamada, cenas, nome, total):
        self.o, self.cenas, self.total, self.chamada = o, {c["id"]: c for c in cenas}, total, chamada
        self.fundo, self.marca = fundo(foto), marca()
        self.foto = _dentro(foto, 1200)
        self.moldura = com_sombra(placa(LADO + 20, LADO + 20, 56, BRANCO), 30, 20, 150)
        g = self.cenas["gancho"]
        self.g1 = texto([g["cima"]], fonte(66, "ExtraBold"))
        self.g2 = pilula(g["baixo"], caber(g["baixo"], 126, 820), px=46, py=14)
        ls, f = quebrar(nome, 74, 900)
        self.nome = texto(ls, f)
        self._prova()
        self._preco()
        self._fim(codigo, nome)
        if "busca" in self.cenas and total:
            self._busca(codigo)
        hoje = datetime.now(timezone.utc) - timedelta(hours=3)
        self.aviso = texto([f"Preço visto em {hoje:%d/%m}, pode mudar · link de afiliado"], fonte(26, "SemiBold"), CINZA)
        self.legendas = self._legendas(cenas)

    def _prova(self):
        o = self.o
        self.estrelas = [estrela(84) for _ in range(5)]
        v = vendidos(int(o.get("vendas") or 0))[0]
        partes = ([(f"{o['nota']:.1f}".replace(".", ","), AMARELO)] if o.get("nota") else [])
        if v:
            partes += ([("  ·  ", CINZA)] if partes else []) + [(f"{v} vendidos", BRANCO)]
        self.prova = texto([partes], fonte(58, "Black")) if partes else None

    def _preco(self):
        o = self.o
        self.de = None
        if o.get("preco_original") and o["preco_original"] > o["preco"]:
            t = f"de {reais(o['preco_original'])}"
            self.de = texto([t], fonte(54, "Bold"), CINZA)
        self.por = pilula(reais(o["preco"]), caber(reais(o["preco"]), 128, 800), px=48, py=12)
        self.selo = None
        if o.get("desconto"):
            s = Image.new("RGBA", (460, 460), (0, 0, 0, 0))
            d = ImageDraw.Draw(s)
            d.polygon([(230 + (226 if i % 2 else 200) * math.cos(i * math.pi / 18), 230 + (226 if i % 2 else 200) * math.sin(i * math.pi / 18))
                       for i in range(36)], fill=VERMELHO)
            d.text((230, 205), f"-{o['desconto']}%", font=fonte(122, "Black"), fill=BRANCO, anchor="mm")
            d.text((230, 300), "OFF", font=fonte(72, "Black"), fill=BRANCO, anchor="mm")
            self.selo = com_sombra(s.resize((230, 230), Image.LANCZOS).rotate(8, Image.BICUBIC), 12, 8, 110)

    def _balao(self, linhas, cor, corf, larg, foto=None):
        """Balão de conversa. linhas = [(texto, fonte, cor)]."""
        x = 190 if foto else 34
        h = max(sum(int(f.size * 1.32) for _, f, _ in linhas) + 48, 180 if foto else 0)
        w = larg or int(max(f.getlength(t) for t, f, _ in linhas)) + x + 34
        im = placa(w, h, 38, cor)
        if foto:
            im.paste(foto.resize((136, 136), Image.LANCZOS), (28, (h - 136) // 2), mascara(136, 136, 24))
        d, y = ImageDraw.Draw(im), (h - sum(int(f.size * 1.32) for _, f, _ in linhas)) / 2
        for t, f, c in linhas:
            d.text((x, y + f.size * 0.66), t, font=f, fill=c or corf, anchor="lm")
            y += int(f.size * 1.32)
        return com_sombra(im, 18, 10, 110)

    def _fim(self, codigo, nome):
        o, ch = self.o, self.chamada
        f_n = caber(nome, 40, 600, "Bold")
        oferta = [(nome, f_n, ESCURO), (reais(o["preco"]) + (f"  ({o['desconto']}% OFF)" if o.get("desconto") else ""),
                                       fonte(44, "Black"), (12, 120, 70))]
        if ch in ("whatsapp", "tiktok", "grupo_ig"):
            botao = {"tiktok": SITE_ZAP, "grupo_ig": "MANDE GRUPO NO DIRECT"}.get(ch, "LINK NA LEGENDA")
            ti = [[("GRUPO ", BRANCO), ("GRÁTIS", ZAP)], [("DE OFERTAS", BRANCO)]]
            self.fim_itens = [
                (0.35, 540, 660, self._balao([("Achados do Garimpo", fonte(34, "Bold"), (12, 120, 70))] + oferta, BRANCO, ESCURO, 860, self.foto)),
                (1.0, 540, 890, self._balao([("Ofertas novas todo dia,", fonte(46, "ExtraBold"), None),
                                             ("direto no seu WhatsApp", fonte(46, "ExtraBold"), None)], (217, 253, 211), ESCURO, 860)),
                (1.6, 540, 1125, com_sombra(pilula(botao, caber(botao, 66, 800), ZAP, ESCURO, 50, 30), 18, 10, 120))]
        else:
            ti = [[("RESPONDA COM", BRANCO)] if ch == "story" else [("MANDE NO DIRECT", BRANCO)]]
            promo = self._balao([("PROMO", fonte(84, "Black"), None)], AMARELO, ESCURO, 0)
            self.fim_itens = [
                (0.3, 1010 - promo.width / 2 + 40, 640, promo),
                (1.1, 540, 880, self._balao(oferta + [("Aqui está o seu link", fonte(38, "Bold"), (70, 95, 95))], BRANCO, ESCURO, 900, self.foto)),
                (1.8, 540, 1130, com_sombra(pilula(f"{SITE}/{codigo}", caber(f"{SITE}/{codigo}", 54, 860), ZAP, ESCURO, 40, 26), 18, 10, 120))]
        self.fim_t = texto(ti, fonte(84, "Black"))

    def _busca(self, codigo):
        """Peças da cena Buscar Produtos: título, campo de busca, três resultados reais e onde achar."""
        self.termo, achados = resultados_busca(codigo)
        self.busca_t = texto([[("BUSCAR ", BRANCO), ("PRODUTOS", AMARELO)], [("GRÁTIS NO NOSSO SITE", BRANCO)]], fonte(76, "Black"))
        w, h = 900, 132
        self.campo = placa(w, h, 40, BRANCO)
        bot = placa(250, h - 24, 30, AMARELO)
        ImageDraw.Draw(bot).text((125, (h - 24) / 2), "Buscar", font=fonte(48, "Black"), fill=ESCURO, anchor="mm")
        self.campo.paste(bot, (w - 262, 12), bot)
        d = ImageDraw.Draw(self.campo)  # lupa
        d.ellipse((36, 38, 78, 80), outline=(12, 120, 110), width=8)
        d.line((73, 75, 94, 96), fill=(12, 120, 110), width=10)
        self.cards = []
        for f, p, r in achados:
            c = placa(284, 400, 34, BRANCO)
            q = _dentro(f, 260)
            c.paste(q, (12, 12), mascara(260, 260, 26))
            d = ImageDraw.Draw(c)
            d.text((142, 312), reais(p), font=caber(reais(p), 46, 250), fill=(12, 120, 70), anchor="mm")
            d.text((142, 367), "nota " + f"{r:.1f}".replace(".", ","), font=fonte(32, "Bold"), fill=(70, 95, 95), anchor="mm")
            self.cards.append(com_sombra(c, 16, 10, 120))
        onde = COM_BUSCA[self.chamada]
        self.busca_onde = com_sombra(pilula(onde, caber(onde, 60, 830), AMARELO, ESCURO, 44, 24), 18, 10, 120)

    def _quadro_busca(self, img, s):
        por(img, self.busca_t, W / 2, Y_TITULO + 110, 1, suave(s / 0.2), 30 * (1 - suave(s / 0.25)))
        campo = self.campo.copy()
        n = int(max(0, s - 0.5) / 0.9 * len(self.termo))  # o termo vai sendo digitado
        d, f = ImageDraw.Draw(campo), caber(self.termo, 50, 490, "Bold")
        d.text((122, 66), self.termo[:n], font=f, fill=ESCURO, anchor="lm")
        if n < len(self.termo) and int(s * 4) % 2 == 0:
            x = 126 + f.getlength(self.termo[:n])
            d.line((x, 40, x, 92), fill=ESCURO, width=4)
        por(img, campo, W / 2, 610, mola((s - 0.15) / 0.35), suave((s - 0.15) * 5))
        for k, c in enumerate(self.cards):
            por(img, c, W / 2 + (k - 1) * 306, 925, mola((s - 1.5 - k * 0.15) / 0.35), suave((s - 1.5 - k * 0.15) * 6))
        k = (s - 2.2) / 0.35
        por(img, self.busca_onde, W / 2, 1255 if self.cards else 860, mola(k) * (1 + 0.025 * math.sin(s * 5) if k > 1 else 1), suave(k * 2))

    def _legendas(self, cenas):
        """Blocos de até 3 palavras (26 letras); a palavra falada fica em destaque."""
        out = []
        for c in cenas:
            if c["id"] == "gancho":  # o próprio gancho já é o texto da fala
                continue
            bl, cur = [], []
            for (txt, _), (a, b) in zip(c["partes"], c["tempos"]):
                if not txt:
                    continue
                if cur and (len(cur) >= 3 or len(" ".join(x[0] for x in cur)) + len(txt) > 20):
                    bl.append(cur)
                    cur = []
                cur.append((txt.strip(".").upper(), a, b))
                if txt[-1] in ".?":
                    bl.append(cur)
                    cur = []
            if cur:
                bl.append(cur)
            if len(bl) > 1 and len(bl[-1]) == 1 and len(bl[-2]) == 3:  # não deixa palavra sozinha no fim
                bl[-1].insert(0, bl[-2].pop())
            for n, b in enumerate(bl):
                out.append({"ini": b[0][1] - 0.05, "fim": bl[n + 1][0][1] - 0.05 if n + 1 < len(bl) else c["fim"], "pal": b, "im": {}})
        return out

    def _bloco(self, b, k):
        if k not in b["im"]:
            esp = 40
            f = fonte(76, "Black")
            while sum(f.getlength(p[0]) for p in b["pal"]) + esp * (len(b["pal"]) - 1) > 900:
                f = fonte(f.size - 2, "Black")
            larg = [f.getlength(p[0]) for p in b["pal"]]
            im = Image.new("RGBA", (int(sum(larg) + esp * (len(larg) - 1)) + 80, 150), (0, 0, 0, 0))
            d, x = ImageDraw.Draw(im), 40
            for n, (p, l) in enumerate(zip(b["pal"], larg)):
                if n == k:
                    d.rounded_rectangle((x - 16, 75 - f.size * 0.62, x + l + 16, 75 + f.size * 0.62), 20, fill=AMARELO)
                    d.text((x, 75), p[0], font=f, fill=ESCURO, anchor="lm")
                else:
                    d.text((x, 75), p[0], font=f, fill=BRANCO, anchor="lm", stroke_width=7, stroke_fill=(3, 26, 28))
                x += l + esp
            b["im"][k] = im
        return b["im"][k]

    def cartao(self, img, t, cena, alfa, esc=1.0):
        """Foto em destaque; cada cena mostra um enquadramento diferente, com aproximação lenta."""
        c = self.cenas[cena]
        p = (t - c["ini"]) / max(0.1, c["fim"] - c["ini"])
        z, fx, fy = {"gancho": (1.0, .5, .5), "nome": (1.30, .5, .42), "prova": (1.42, .5, .68), "preco": (1.0, .5, .5)}[cena]
        z += 0.10 * p
        lado = 1200 / z
        x, y = (1200 - lado) * fx, (1200 - lado) * fy
        q = self.foto.resize((LADO, LADO), Image.BILINEAR, box=(x, y, x + lado, y + lado))
        cy = Y_CARTAO + LADO / 2 + 10
        por(img, self.moldura, W / 2, cy, esc, alfa)
        q = Image.merge("RGBA", (*q.split(), mascara(LADO, LADO, 48)))
        por(img, q, W / 2, cy, esc, alfa)

    def _legenda(self, img, t):
        for b in self.legendas:
            if b["ini"] <= t < b["fim"]:
                k = max([n for n, q in enumerate(b["pal"]) if q[1] - 0.04 <= t], default=0)
                por(img, self._bloco(b, k), W / 2, Y_LEGENDA, 0.9 + 0.1 * suave((t - b["ini"]) / 0.12))

    def quadro(self, t):
        p = t / self.total
        x, y = int(80 * p), int(120 * (1 - p))
        img = self.fundo.crop((x, y, x + W, y + H))
        por(img, self.marca, W / 2, Y_MARCA)
        ids = [i for i in ("gancho", "nome", "prova", "preco", "busca", "fim") if i in self.cenas]
        atual = [i for i in ids if self.cenas[i]["ini"] <= t][-1]
        s = t - self.cenas[atual]["ini"]
        ty = Y_TITULO + 110
        if atual == "gancho":
            # o primeiro quadro já nasce com tudo na tela (é a miniatura e o que segura o dedo)
            self.cartao(img, t, atual, 1, 0.94 + 0.06 * suave(s / 0.35))
            por(img, self.g1, W / 2, Y_TITULO + 32)
            por(img, self.g2, W / 2, Y_TITULO + 150, 0.88 + 0.12 * mola((s + 0.12) / 0.4))
        elif atual == "busca":
            self._quadro_busca(img, s)
        elif atual != "fim":
            self.cartao(img, t, atual, 1, 1 + 0.05 * (1 - suave(s / 0.22)))
            if atual == "nome":
                por(img, self.nome, W / 2, ty, 1, suave(s / 0.2), 30 * (1 - suave(s / 0.25)))
            elif atual == "prova":
                if self.o.get("nota"):
                    for n, e in enumerate(self.estrelas):
                        por(img, e, W / 2 + (n - 2) * 96, ty - 50, mola((s - n * 0.08) / 0.3))
                if self.prova:
                    por(img, self.prova, W / 2, ty + 48, 1, suave((s - 0.3) / 0.25))
            elif atual == "preco":
                if self.de:
                    por(img, self.de, W / 2, ty - 78, 1, suave(s / 0.2))
                    r = suave((s - 0.45) / 0.3)
                    if r > 0:
                        l = (self.de.width - 30) * r
                        x0 = W / 2 - (self.de.width - 30) / 2
                        ImageDraw.Draw(img).line((x0, ty - 74, x0 + l, ty - 84), fill=VERMELHO, width=8)
                ini = self.cenas["preco"]["tempos"][-1][0] - self.cenas["preco"]["ini"] - 0.15
                por(img, self.por, W / 2, ty + 42, mola((s - ini) / 0.4))
            if self.selo and atual in ("preco",):
                por(img, self.selo, W / 2 + LADO / 2 - 50, Y_CARTAO + 70, mola((s - 0.3) / 0.4))
        else:
            por(img, self.fim_t, W / 2, Y_TITULO + 110, 1, suave(s / 0.2), 30 * (1 - suave(s / 0.25)))
            for ini, cx, cy, im in self.fim_itens:
                k = (s - ini) / 0.35
                pulso = 1 + 0.025 * math.sin((s - ini) * 5) if im is self.fim_itens[-1][3] and k > 1 else 1
                por(img, im, cx, cy, mola(k) * pulso, suave(k * 2))
        self._legenda(img, t)
        por(img, self.aviso, W / 2, Y_AVISO)
        return img


def _montar(oferta, codigo, foto, chamada, tmp=None):
    nome, cenas = roteiro(oferta, codigo, chamada)
    if tmp:
        total, vozes = narrar(cenas, tmp)
    else:  # imagem parada: tempos fictícios
        t, vozes = 0.0, []
        for c in cenas:
            c["ini"], c["fim"], c["tempos"] = t, t + 3, [(t, t + 3)] * len(c["partes"])
            t += 3
        total = 0  # sem a cena de busca, que baixaria fotos à toa
    return Video(oferta, codigo, foto.convert("RGB"), chamada, cenas, nome, total), vozes


def gravar(v: Video, vozes: list, destino: Path, codigo: int):
    """Desenha os quadros e junta voz e trilha. Chamar antes de apagar a pasta das vozes."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    trilha = RAIZ / "assets" / f"base{codigo % 3 + 1}.mp3"
    mudo = destino.with_name(destino.stem + "_mudo.mp4")  # só a imagem; o som entra depois, em outro comando
    ent, flt = ["-stream_loop", "-1", "-i", str(trilha)], ""
    for n, (wav, ini) in enumerate(vozes):
        ent += ["-i", str(wav)]
        flt += f"[{n + 2}:a]adelay={int(ini * 1000)}[v{n}];"
    fim = f"afade=t=out:st={v.total - 0.6:.2f}:d=0.6,atrim=0:{v.total:.2f}"
    if vozes:
        flt += "".join(f"[v{n}]" for n in range(len(vozes)))
        flt += (f"amix=inputs={len(vozes)}:normalize=0,apad,atrim=0:{v.total:.2f},asplit=2[voz][chave];"
                f"[1:a]volume=0.42,{fim}[m];[m][chave]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=260[mb];"
                "[voz][mb]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        flt = f"[1:a]{fim},loudnorm=I=-16:TP=-1.5[a]"
    # 26/12/2026: com imagem e som no mesmo ffmpeg, ele às vezes parava de ler os quadros e a geração travava para sempre.
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(mudo)]
    som = ["ffmpeg", "-y", "-nostdin", "-loglevel", "error", "-i", str(mudo), *ent, "-filter_complex", flt, "-map", "0:v", "-map", "[a]",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{v.total:.2f}", "-movflags", "+faststart", str(destino)]
    try:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            for i in range(int(v.total * FPS)):
                p.stdin.write(v.quadro(i / FPS).tobytes())
        finally:
            p.stdin.close()
            rc = p.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg falhou ({rc}) ao gerar o Reels")
        for tentativa in range(3):
            try:
                subprocess.run(som, check=True, timeout=90)
                break
            except subprocess.TimeoutExpired:
                if tentativa == 2:
                    raise
                print("AVISO: o som do vídeo travou; tentando de novo.")
    finally:
        mudo.unlink(missing_ok=True)


def gerar(oferta: dict, codigo: int, loja: str, destino: Path, foto: Image.Image, chamada: str = "instagram"):
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        v, vozes = _montar(oferta, codigo, foto, chamada, Path(td))
        gravar(v, vozes, destino, codigo)
    return v.total


def capa(oferta: dict, codigo: int, loja: str, destino: Path, foto: Image.Image):
    """Capa do Reels (JPEG): o gancho com o produto."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    v, _ = _montar(oferta, codigo, foto, "instagram")
    v.total = 15.0
    v.quadro(1.0).save(destino, quality=90)


def story_foto(oferta: dict, codigo: int, destino: Path, foto: Image.Image):
    """Story em imagem: nome, foto, preço e a chamada para responder PROMO."""
    v, _ = _montar(oferta, codigo, foto, "story")
    img = v.fundo.crop((40, 60, 40 + W, 60 + H))
    por(img, v.marca, W / 2, 205)
    por(img, v.nome, W / 2, 365)
    por(img, v.moldura, W / 2, 835, 0.86)
    q = v.foto.resize((LADO, LADO), Image.LANCZOS)
    por(img, Image.merge("RGBA", (*q.split(), mascara(LADO, LADO, 48))), W / 2, 835, 0.86)
    if v.selo:
        por(img, v.selo, W / 2 + 310, 535)
    if v.de:
        por(img, v.de, W / 2, 1238)
        x0 = W / 2 - (v.de.width - 30) / 2
        ImageDraw.Draw(img).line((x0, 1242, x0 + v.de.width - 30, 1232), fill=VERMELHO, width=7)
    por(img, v.por, W / 2, 1350)
    por(img, texto([[("RESPONDA ", BRANCO), ("PROMO", ZAP)], [("e receba o link no direct", BRANCO)]], fonte(56, "Black")), W / 2, 1515)
    por(img, v.aviso, W / 2, 1615)
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, "JPEG", quality=92)


if __name__ == "__main__":
    import json
    cod = int(sys.argv[1])
    of = next(x for x in json.loads((RAIZ / "data" / "estado.json").read_text(encoding="utf-8"))["ofertas"] if x["codigo"] == cod)
    ft = Image.open(sys.argv[2]).convert("RGB")
    ch = sys.argv[4] if len(sys.argv) > 4 else "instagram"
    print(gerar(of, cod, "", Path(sys.argv[3]), ft, ch), "s")
    story_foto(of, cod, Path(sys.argv[3]).with_suffix(".jpg"), ft)
