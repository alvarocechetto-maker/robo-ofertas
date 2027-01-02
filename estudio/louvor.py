"""Louvor com letra (vídeo longo 16:9) do Refúgio de Louvor.
Uso: python3 estudio/louvor.py estudio/refugio-de-louvor/louvores/<slug>.json audio.wav saida_dir [--capa]
Roteiro: titulo, capa {clipe, t, linhas}, cenas [[inicio_s, pexels_id, ponto_do_clipe_s, (y 0-1), (zoom)]], inscricao_em (s),
letra = <slug>.letra.json: palavras com tempo, como o audio-lyrics-alignment do Suno devolve.
O último corte vai até o fim da música. Clipes ficam em cache em /tmp/louvor_clipes.
"""
import json
import subprocess
import sys
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
CACHE = Path("/tmp/louvor_clipes")
X, FPS = 0.6, 30  # transição entre cenas


def sh(*a):
    subprocess.run([str(x) for x in a], check=True)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))


def clipe(i):
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{i}.mp4"
    if f.exists() and f.stat().st_size > 1e5:
        return f
    for s in ("?w=1920&h=1080", "?w=2560&h=1440", ""):
        try:
            r = urllib.request.Request(f"https://www.pexels.com/download/video/{i}/{s}", headers={"User-Agent": "Mozilla/5.0"})
            f.write_bytes(urllib.request.urlopen(r, timeout=180).read())
            return f
        except urllib.error.HTTPError:
            continue
    raise SystemExit(f"clipe {i} indisponível")


def fonte(peso, destino):
    f = instantiateVariableFont(TTFont(RAIZ / "fonts" / "Montserrat.ttf"), {"wght": peso})
    for n in f["name"].names:
        if n.nameID in (1, 4, 16):
            n.string = "LouvorLetra"
        elif n.nameID in (2, 17):
            n.string = "Regular"
        elif n.nameID == 6:
            n.string = "LouvorLetra"
    f["OS/2"].usWeightClass = 400
    f["OS/2"].fsSelection = 0x40
    f["head"].macStyle = 0
    f.save(destino)


def linhas(palavras):
    out = []
    for p in palavras:
        partes = p["word"].split("\n")
        if len(partes) > 1 and partes[-1].strip() or not out:
            out.append([p["start_s"], p["end_s"], ""])
        out[-1][2] += p["word"].replace("\n", "")
        out[-1][1] = p["end_s"]
    return [(a, b, t.strip()) for a, b, t in out]


def tempo(s):
    s = max(0, s)
    return f"{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}"


def capa(r, dest):
    c = r["capa"]
    q = dest.with_suffix(".q.png")
    sh("ffmpeg", "-v", "error", "-y", "-ss", c["t"], "-i", clipe(c["clipe"]), "-frames:v", 1, "-vf",
       "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,eq=saturation=1.15:contrast=1.06", q)
    im = Image.open(q).convert("RGB")
    sombra = Image.new("L", (1280, 720))
    for y in range(720):
        sombra.paste(int(245 * max(0, (y - 250) / 470) ** 0.8), (0, y, 1280, y + 1))
    im.paste(Image.new("RGB", im.size, (10, 8, 14)), (0, 0), sombra)
    d = ImageDraw.Draw(im)
    y = 690
    for txt, cor in reversed(c["linhas"]):
        t = 170
        while True:
            f = ImageFont.truetype(str(RAIZ / "fonts" / "Montserrat.ttf"), t)
            f.set_variation_by_name(b"Black")
            if d.textlength(txt, font=f) <= 1180:
                break
            t -= 2
        x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f, stroke_width=6)
        d.text((640 - (x0 + x1) / 2, y - y1), txt, font=f, fill=cor, stroke_width=6, stroke_fill=(10, 8, 14))
        y -= (y1 - y0) + 18
    im.save(dest, quality=92)
    q.unlink()


def main():
    rot, audio, dest = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    r = json.loads(rot.read_text())
    dest.mkdir(parents=True, exist_ok=True)
    capa(r, dest / f"{rot.stem}_capa.jpg")
    if "--capa" in sys.argv:
        return
    fim = dur(audio)
    tmp = Path(tempfile.mkdtemp())
    cenas = r["cenas"]
    partes, fila = [], ThreadPoolExecutor(4)
    feitos = []
    for n, c in enumerate(cenas):
        ate = cenas[n + 1][0] + X if n + 1 < len(cenas) else fim
        d, f = ate - c[0], clipe(c[1])
        if c[2] + d > dur(f) + 0.05:
            raise SystemExit(f"cena {n} ({c[1]}): pede {c[2] + d:.1f}s, o clipe tem {dur(f):.1f}s")
        y, z = c[3] if len(c) > 3 else 0.5, c[4] if len(c) > 4 else 1
        w, h = round(1920 * z / 2) * 2, round(1080 * z / 2) * 2
        feitos.append(fila.submit(sh, "ffmpeg", "-v", "error", "-y", "-ss", c[2], "-i", f, "-t", f"{d + 0.1:.3f}", "-an", "-vf",
           f"scale={w}:{h}:force_original_aspect_ratio=increase,crop=1920:1080:(iw-ow)/2:(ih-oh)*{y},fps={FPS},setsar=1,"
           "eq=saturation=1.05:brightness=-0.03,format=yuv420p,settb=1/30", "-c:v", "libx264", "-preset", "veryfast", "-crf", 15, tmp / f"{n}.mp4"))
        partes.append(tmp / f"{n}.mp4")
    for f in feitos:
        f.result()
    fonte(700, tmp / "letra.ttf")
    ass = ["[Script Info]", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
           "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Italic,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
           "Style: L,LouvorLetra,94,&H00F2FAFF,&H64101018,&H96000000,0,0,1,3,3,2,120,120,96,1",
           "Style: T,LouvorLetra,128,&H009BD7FF,&H64101018,&H96000000,0,0,1,4,4,5,120,120,0,1",
           "Style: S,LouvorLetra,50,&H00F2FAFF,&H64101018,&H96000000,0,0,1,2,2,5,120,120,0,1", "", "[Events]",
           "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
    ev = lambda a, b, e, t: ass.append(f"Dialogue: 0,{tempo(a)},{tempo(b)},{e},,0,0,0,,{t}")
    ls = linhas(json.loads(rot.with_name(rot.stem + ".letra.json").read_text()))
    ev(1, min(7, ls[0][0] - 1), "T", r"{\pos(960,500)\fad(700,700)}" + r["titulo"])
    ev(1.6, min(7, ls[0][0] - 1), "S", r"{\pos(960,610)\fad(700,700)}Refúgio de Louvor · louvor com letra")
    for n, (a, b, t) in enumerate(ls):
        prox = ls[n + 1][0] - 0.3 if n + 1 < len(ls) else fim - 0.5
        ev(a - 0.3, min(b + 1.5, prox), "L", r"{\fad(250,200)}" + t)
    ins = r["inscricao_em"]
    ev(ins - 0.3, ins + 5, "S", r"{\pos(960,675)\fad(250,300)\fs58}" + r.get("inscricao_texto", "Se inscreve agora: toda semana tem louvor novo"))
    (tmp / "l.ass").write_text("\n".join(ass), encoding="utf-8")
    sombra = Image.new("RGBA", (1920, 1080))
    for y in range(620, 1080):
        sombra.paste((8, 6, 12, int(150 * (y - 620) / 460)), (0, y, 1920, y + 1))
    sombra.save(tmp / "s.png")
    ent, g, ant = [], [], "0:v"
    for p in partes:
        ent += ["-i", p]
    for n in range(1, len(partes)):
        g.append(f"[{ant}][{n}:v]xfade=transition=fade:duration={X}:offset={cenas[n][0]:.3f}[x{n}]")
        ant = f"x{n}"
    k = len(partes)
    g.append(f"[{ant}][{k}:v]overlay=0:0[a];[{k + 1}:v]setpts=PTS+{ins}/TB[bt];[a][bt]overlay=(W-w)/2:800-h/2:eof_action=pass[b]")
    g.append(f"[b]ass={tmp}/l.ass:fontsdir={tmp},fade=t=in:d=0.4,fade=t=out:st={fim - 1.5:.2f}:d=1.5,format=yuv420p[v]")
    g.append(f"[{k + 2}:a]volume=-1.2dB,afade=t=out:st={fim - 1.5:.2f}:d=1.5[au]")
    sh("ffmpeg", "-v", "error", "-y", *ent, "-i", tmp / "s.png", "-i", RAIZ / "estudio/botao-inscricao/botao_pt.mov", "-i", audio,
       "-filter_complex", ";".join(g), "-map", "[v]", "-map", "[au]", "-t", f"{fim:.3f}", "-c:v", "libx264", "-preset", "fast", "-crf", 21,
       "-maxrate", "2900k", "-bufsize", "6000k", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", dest / f"{rot.stem}.mp4")


main()
