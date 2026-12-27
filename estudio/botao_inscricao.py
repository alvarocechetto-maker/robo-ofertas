"""Botão de inscrição padrão de TODOS os canais (pedido do dono em 27/12/2026): cores tradicionais do YouTube.
Vermelho #FF0000 com letra branca -> a mãozinha clica -> cinza-claro "INSCRITO" -> clica no sininho, que toca.

Em outro gerador (Pillow):  import botao_inscricao as B;  B.colar(img, cx, cy, idade, larg=620)
   idade = segundos desde que o botão apareceu; precisa de ~2,4 s para a animação inteira.
Para CapCut ou ffmpeg (fundo transparente):  python3 estudio/botao_inscricao.py botao.mov [largura] [duração] [pt|en]
   Já prontos em estudio/botao-inscricao/. Canal de público estrangeiro (Sunset Lounge) usa "en" (SUBSCRIBE).
Não usa logotipo nenhum. Só para vídeo do YouTube: no TikTok e no Instagram o pedido é "SEGUIR".
"""
import math
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

VERMELHO, BRANCO, CINZA, ESCURO = (255, 0, 0), (255, 255, 255), (242, 242, 242), (15, 15, 15)
TEXTOS = {"pt": ("INSCREVER-SE", "INSCRITO"), "en": ("SUBSCRIBE", "SUBSCRIBED")}
FONTE = Path(__file__).resolve().parents[1] / "fonts" / "Montserrat.ttf"
CLIQUE, SINO, PRONTO = 1.15, 1.8, 2.4   # segundos: clique no botão, clique no sininho, fim da animação
LB, AB, MX, MY = 620, 132, 90, 110      # botão na medida de base e margens em volta dele
S = 2                                   # desenha em dobro e reduz, para a borda ficar lisa


def _fonte(tam):
    f = ImageFont.truetype(str(FONTE), tam)
    f.set_variation_by_name(b"ExtraBold")
    return f


def _sino(cor, ang):
    n = 84 * S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, u = n / 2, n / 84
    d.ellipse((c - 5 * u, 8 * u, c + 5 * u, 18 * u), fill=cor)
    d.pieslice((c - 21 * u, 14 * u, c + 21 * u, 56 * u), 180, 360, fill=cor)
    d.polygon([(c - 21 * u, 34 * u), (c + 21 * u, 34 * u), (c + 23 * u, 54 * u), (c + 30 * u, 62 * u), (c - 30 * u, 62 * u), (c - 23 * u, 54 * u)], fill=cor)
    d.pieslice((c - 9 * u, 58 * u, c + 9 * u, 76 * u), 0, 180, fill=cor)
    return im.rotate(ang, resample=Image.BICUBIC, center=(c, 12 * u))


def _mao():
    n = 120 * S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for cor, g in ((ESCURO, 5), (BRANCO, 0)):  # contorno e depois o branco
        r = lambda x0, y0, x1, y1, q: d.rounded_rectangle(((x0 - g) * S, (y0 - g) * S, (x1 + g) * S, (y1 + g) * S), (q + g) * S, fill=cor)  # noqa
        r(40, 8, 58, 78, 9)
        r(58, 40, 74, 80, 8)
        r(74, 45, 89, 82, 7)
        r(89, 51, 102, 84, 6)
        r(38, 60, 102, 110, 18)
        d.line([((26) * S, 62 * S), (48 * S, 90 * S)], fill=cor, width=(17 + 2 * g) * S)
        d.ellipse(((17.5 - g) * S, (53.5 - g) * S, (34.5 + g) * S, (70.5 + g) * S), fill=cor)
    for x in (58, 74, 89):
        d.line([(x * S, 62 * S), (x * S, 78 * S)], fill=(150, 150, 150), width=2 * S)
    return im


@lru_cache(maxsize=256)
def _quadro(n, larg, idioma):
    t = n / 30
    antes, depois = TEXTOS[idioma]
    im = Image.new("RGBA", ((LB + 2 * MX) * S, (AB + 2 * MY) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    feito = t >= CLIQUE
    cx, cy = im.width / 2, im.height / 2
    perto = min(abs(t - CLIQUE), abs(t - SINO))
    z = 1 - .07 * max(0, 1 - perto / .12)                       # afunda no clique
    if t < .3:
        z = max(.05, 1.08 * math.sin(min(1, t / .3) * math.pi / 2) if t < .22 else 1.04)
    w, h = LB * S * z, AB * S * z
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    for k in range(6):                                          # sombra macia
        e = (6 - k) * 3 * S
        d.rounded_rectangle((x0 - e, y0 - e + 10 * S, x1 + e, y1 + e + 10 * S), h, fill=(0, 0, 0, 12 + 7 * k))
    d.rounded_rectangle((x0, y0, x1, y1), h / 2, fill=CINZA if feito else VERMELHO)
    f = _fonte(max(8, int(62 * S * z)))
    if feito:
        larg_t = d.textlength(depois, font=f)
        bx = cx + (larg_t + 20 * S) / 2
        d.text((cx - 50 * S * z, cy), depois, font=f, fill=ESCURO, anchor="mm")
        ang = 24 * math.sin((t - SINO) * 26) * math.exp(-(t - SINO) * 3) if t >= SINO else 0
        s = _sino(ESCURO if t >= SINO else (96, 96, 96), ang)
        im.alpha_composite(s, (int(bx - s.width / 2 + 10 * S), int(cy - s.height / 2)))
    else:
        d.text((cx, cy), antes, font=f, fill=BRANCO, anchor="mm")
    if .5 <= t < PRONTO:                                        # mãozinha: chega, clica, vai ao sininho, clica e sai
        p = min(1, (t - .5) / .5)
        p = 1 - (1 - p) ** 3
        ax, ay = cx + (250 - 90 * p) * S, cy + (110 - 98 * p) * S
        if t > CLIQUE + .15:
            q = min(1, (t - CLIQUE - .15) / .4)
            q = q * q * (3 - 2 * q)
            bx = cx + (d.textlength(depois, font=_fonte(62 * S)) + 20 * S) / 2 + 10 * S
            ax += (bx - ax) * q
        m = _mao()
        k = 1 - .12 * max(0, 1 - perto / .12)
        m = m.resize((int(m.width * k), int(m.height * k)), Image.LANCZOS)
        if t > PRONTO - .2:
            m.putalpha(m.getchannel("A").point(lambda v: int(v * (PRONTO - t) / .2)))
        im.alpha_composite(m, (int(ax - 49 * S * k), int(ay - 8 * S * k)))
    esc = larg / LB / S
    return im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)


def quadro(idade, larg=620, idioma="pt"):
    """Imagem RGBA do botão na idade pedida (o botão fica no centro dela)."""
    return _quadro(min(round(max(0, idade) * 30), round((PRONTO + 1.2) * 30)), int(larg), idioma)


def colar(img, cx, cy, idade, larg=620, idioma="pt"):
    """Desenha o botão com o centro em (cx, cy)."""
    if idade < 0:
        return
    b = quadro(idade, larg, idioma)
    x, y = round(cx - b.width / 2), round(cy - b.height / 2)
    if img.mode == "RGBA":
        img.alpha_composite(b, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    else:
        img.paste(b, (x, y), b)


def video(saida, larg=620, dur=4.5, idioma="pt", codec=("-c:v", "qtrle")):
    """Vídeo com fundo transparente: entra, anima e some no fim."""
    q0 = quadro(0, larg, idioma)
    w, h = q0.width // 2 * 2, q0.height // 2 * 2
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", "30", "-i", "-",
                          *codec, str(saida)], stdin=subprocess.PIPE)
    for n in range(round(dur * 30)):
        q = quadro(n / 30, larg, idioma).crop((0, 0, w, h))
        falta = dur - n / 30
        if falta < .3:
            q.putalpha(q.getchannel("A").point(lambda v: int(v * falta / .3)))
        p.stdin.write(q.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg falhou")


if __name__ == "__main__":
    video(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 620, float(sys.argv[3]) if len(sys.argv) > 3 else 4.5,
          sys.argv[4] if len(sys.argv) > 4 else "pt", ("-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le"))
