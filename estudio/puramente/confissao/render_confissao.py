"""Formato CONFISSÃO do PuraMente (copiado do Short "Eu adiava até arrumar a cama", lL1XRJs_ozA, 23/12/2026).

Uso:  python3 estudio/puramente/confissao/render_confissao.py estudio/puramente/confissao/roteiros/AAAA-MM-DD-slug.json
Saída: estudio/puramente/saida/<slug>.mp4 (1080x1920, ~30 s, só texto + fundo musical suave, SEM voz)
       estudio/puramente/saida/<slug>_capa.jpg (a 1ª tela)

Roteiro JSON:
{
  "slug": "2027-01-12-louca-na-pia",
  "telas": [
    ["Eu deixava a _louça_", "na pia até o dia _seguinte_."],   <- 1ª tela = GANCHO (branco + 1-2 palavras em VERMELHO, letra grande)
    ["..."], ...                                                   <- telas seguintes: branco + palavras-chave em *DOURADO*
    ["*INSCREVA-SE*", "e comece hoje."]                            <- última tela = um único pedido
  ]
}
A linha *INSCREVA-SE* vira sozinha o botão padrão do YouTube, animado (estudio/botao_inscricao.py).
Marcação: *palavra* = dourado; _palavra_ = vermelho. Cada tela dura 3 a 5 s conforme o nº de palavras (até 4,5 s nas primeiras).
Precisa só de Python 3 + Pillow + ffmpeg. Não gasta crédito (sem ElevenLabs, sem clipes).
"""
import json, os, re, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import botao_inscricao as B

W, H = 1080, 1920
GOLD, WHITE, RED = (212, 175, 55), (245, 245, 245), (225, 45, 45)
FONTES = ["/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf",
          "/usr/share/fonts/truetype/montserrat/Montserrat-Bold.ttf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def fonte(tam, peso="Bold"):
    for f in FONTES:
        if os.path.exists(f):
            ft = ImageFont.truetype(f, tam)
            try:
                ft.set_variation_by_name(peso)
            except Exception:
                pass
            return ft
    raise SystemExit("Nenhuma fonte encontrada")


def fundo():
    bg = Image.new("RGB", (W, H), (0, 0, 0))
    glow = Image.new("L", (W // 4, H // 4), 0)
    ImageDraw.Draw(glow).ellipse((W // 8 - 170, H // 8 - 170, W // 8 + 170, H // 8 + 170), fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(60)).resize((W, H))
    return Image.composite(Image.new("RGB", (W, H), (60, 45, 10)), bg, glow)


def partes(linha):
    """Divide em pedaços (texto, cor) pela marcação *dourado* e _vermelho_."""
    out = []
    for tok in re.split(r"(\*[^*]+\*|_[^_]+_)", linha):
        if not tok:
            continue
        if tok.startswith("*"):
            out.append((tok[1:-1], GOLD))
        elif tok.startswith("_"):
            out.append((tok[1:-1], RED))
        else:
            out.append((tok, WHITE))
    return out


def desenha(linhas, gancho, base):
    im = base.copy()
    d = ImageDraw.Draw(im)
    lab = "P U R A M E N T E"
    fs = fonte(34, "SemiBold")
    d.text(((W - d.textlength(lab, font=fs)) / 2, 250), lab, font=fs, fill=GOLD)
    tam = 118 if gancho else 78
    while True:  # reduz a letra até caber com margem
        f = fonte(tam)
        larg = max(sum(d.textlength(t, font=f) for t, _ in partes(l)) for l in linhas if l) if any(linhas) else 0
        if larg <= W - 120 or tam <= 50:
            break
        tam -= 4
    lh = int(tam * 1.4)
    y0 = (H - lh * len(linhas)) / 2 - 40
    for j, l in enumerate(linhas):
        ps = partes(l)
        x = (W - sum(d.textlength(t, font=f) for t, _ in ps)) / 2
        y = y0 + j * lh
        for t, cor in ps:
            if gancho and cor == GOLD:
                cor = RED  # regra do dono: sem dourado no gancho
            d.text((x + 3, y + 4), t, font=f, fill=(0, 0, 0))
            d.text((x, y), t, font=f, fill=cor)
            x += d.textlength(t, font=f)
    return im


def pede(linhas):
    return any("inscrev" in l.lower() for l in linhas)


def final_com_botao(linhas, base, dd, pasta):
    """Última tela em quadros: a linha INSCREVA-SE vira o botão, e o resto do texto fica logo abaixo."""
    os.makedirs(pasta, exist_ok=True)
    resto = [l for l in linhas if "inscrev" not in l.lower()]
    im = desenha(["", ""] + resto, False, base)
    y = (H - 78 * 1.4 * (len(resto) + 2)) / 2 - 40 + 78 * .7
    for n in range(round(dd * 30)):
        q = im.copy()
        B.colar(q, W / 2, y, n / 30 - .2, 720)
        q.save(os.path.join(pasta, f"{n:04d}.jpg"), quality=95)


def duracao(linhas, i):
    palavras = len(re.sub(r"[*_]", "", " ".join(linhas)).split())
    d = max(3.0, min(5.0, 1.4 + palavras / 3.2))
    return min(d, 4.5) if i < 2 else d


def main(caminho):
    r = json.load(open(caminho, encoding="utf-8"))
    slug, telas = r["slug"], r["telas"]
    assert 6 <= len(telas) <= 10, "use 6 a 10 telas"
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    saida = os.path.join(raiz, "saida")
    tmp = os.path.join(saida, f"_tmp_{slug}")
    os.makedirs(tmp, exist_ok=True)
    base = fundo()
    durs, entradas, filt = [], [], ""
    for i, linhas in enumerate(telas):
        p = os.path.join(tmp, f"s{i}.png")
        desenha(linhas, i == 0, base).save(p)
        if i == 0:
            Image.open(p).convert("RGB").save(os.path.join(saida, f"{slug}_capa.jpg"), quality=90)
        dd = round(duracao(linhas, i), 2)
        if i == len(telas) - 1 and pede(linhas):
            dd = max(dd, 3.6)  # tempo para o clique e o sininho
            final_com_botao(linhas, base, dd, os.path.join(tmp, "fim"))
            p = os.path.join(tmp, "fim", "%04d.jpg")
            entradas += ["-framerate", "30", "-i", p]
            durs.append(dd)
            filt += f"[{i}:v]fade=in:st=0:d=0.3,fade=out:st={dd - 0.3}:d=0.3,format=yuv420p[v{i}];"
            continue
        durs.append(dd)
        entradas += ["-loop", "1", "-t", str(dd), "-framerate", "30", "-i", p]
        fin = "" if i == 0 else "fade=in:st=0:d=0.3,"  # 1ª tela aparece já no 1º quadro
        filt += f"[{i}:v]{fin}fade=out:st={dd - 0.3}:d=0.3,format=yuv420p[v{i}];"
    n, total = len(telas), sum(durs)
    filt += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v];"
    filt += f"[{n}:a]lowpass=f=900,afade=in:d=1.5,afade=out:st={total - 2}:d=2,volume=0.8[a]"
    som = ("aevalsrc=0.12*sin(2*PI*110*t)+0.08*sin(2*PI*164.8*t)+0.07*sin(2*PI*220*t)"
           "+0.05*sin(2*PI*261.6*t)*(0.6+0.4*sin(2*PI*0.2*t)):s=44100")
    mp4 = os.path.join(saida, f"{slug}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-f", "lavfi", "-t", str(total), "-i", som,
                    "-filter_complex", filt, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "28", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", mp4], check=True)
    shutil.rmtree(tmp)
    print(f"{mp4}  {total:.1f}s  telas={n}  duracoes={durs}")


if __name__ == "__main__":
    main(sys.argv[1])
