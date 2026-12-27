#!/usr/bin/env python3
"""Monta um mix longo do Sunset Lounge: músicas + clipes -> MP4, capítulos e capa.

uso: python3 mix_longo.py projeto.json
projeto.json: {
  "saida": "/caminho/vol2",               # gera vol2.mp4, vol2_capitulos.txt, vol2_capa.jpg
  "faixas": [{"arquivo": "a.wav", "nome": "Nome da Faixa"}, ...],   # na ordem; a 1a e a mais forte
  "clipes": ["1.mp4", ...],               # na ordem do por do sol: dourado -> crepusculo
  "capa": {"fundo": "foto.jpg", "linhas": ["DEEP HOUSE", "SUNSET MIX"], "destaque": "2026"},
  "crossfade": 6, "crf": 20, "maxrate": "5M"
}
O audio so recebe ganho linear (sem compressao) e e codificado uma unica vez em AAC 320k.
"""
import json, math, random, re, subprocess, sys, tempfile
from pathlib import Path

FPS, TR = 24, 2.0   # quadros/s; segundos de transicao entre clipes
# Cada quadro da origem vira um quadro a 24 fps: 24 fica igual, 25/30/60 viram camera lenta, sem quadro repetido.
TELA = "scale=2560:1440:force_original_aspect_ratio=increase:flags=lanczos,crop=2560:1440,setsar=1,format=yuv420p"


def run(*a):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"erro: {' '.join(map(str, a))[:300]}\n{r.stderr[-1500:]}")
    return r


def dur(f):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f).stdout)


def quadros(f):
    return int(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                   "stream=nb_read_packets", "-of", "csv=p=0", f).stdout.strip().strip(","))


def medir(f):
    """LUFS, pico real e silencio no comeco/fim."""
    e = run("ffmpeg", "-nostdin", "-hide_banner", "-i", f, "-af",
            "silencedetect=n=-45dB:d=0.3,ebur128=peak=true", "-f", "null", "-").stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    pico = float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", e)[-1])
    d = dur(f)
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", e)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    a = fim[0] if ini and ini[0] <= 0.05 and fim else 0.0
    b = ini[-1] if ini and (len(fim) < len(ini) or fim[-1] >= d - 0.1) and ini[-1] > a else d
    return lufs, pico, max(0.0, a - 0.02), b


def audio(faixas, xf, tmp, alvo=-14.0):
    entradas, filtros, caps, t = [], [], [], 0.0
    for i, fx in enumerate(faixas):
        lufs, pico, a, b = medir(fx["arquivo"])
        ganho = min(alvo - lufs, -1.0 - pico)      # nunca estoura: sem limitador
        entradas += ["-i", fx["arquivo"]]
        filtros.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,"
                       f"aformat=sample_fmts=fltp:channel_layouts=stereo,volume={ganho:.2f}dB[a{i}]")
        caps.append((t, fx["nome"]))
        t += (b - a) - (xf if i < len(faixas) - 1 else 0)
        print(f"{fx['nome']}: {lufs:.1f} LUFS, pico {pico:.1f}, ganho {ganho:+.1f} dB, {b-a:.1f}s", flush=True)
    ult = "a0"
    for i in range(1, len(faixas)):
        # qsin = potencia constante: sem queda de volume na passagem
        filtros.append(f"[{ult}][a{i}]acrossfade=d={xf}:c1=qsin:c2=qsin[m{i}]")
        ult = f"m{i}"
    # as somas do crossfade podem passar do teto por instantes: limitador so como seguranca
    filtros.append(f"[{ult}]alimiter=limit=0.891:level=disabled:attack=5:release=50,afade=t=out:st={max(0,t-8):.2f}:d=8[fim]")
    Path(tmp, "f.txt").write_text(";\n".join(filtros))
    out = Path(tmp, "audio.m4a")
    run("ffmpeg", "-nostdin", "-y", "-v", "error", *entradas, "-filter_complex_script", Path(tmp, "f.txt"),
        "-map", "[fim]", "-c:a", "aac", "-b:a", "320k", out)
    return out, caps, dur(out)


def video(clipes, total, p, tmp):
    """Corpos codificados uma vez e transicoes por par; a emenda e por copia (sem recodificar 90 min)."""
    x = ["-an", "-c:v", "libx264", "-preset", p.get("preset", "medium"), "-crf", str(p.get("crf", 20)),
         "-maxrate", p.get("maxrate", "5M"), "-bufsize", "10M", "-g", "48", "-bf", "2", "-pix_fmt", "yuv420p",
         "-profile:v", "high", "-video_track_timescale", "24000", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-colorspace", "bt709"]
    corpo, n = {}, len(clipes)
    for i, c in enumerate(clipes):
        q = quadros(c) - 2
        tr = int(TR * FPS)
        if q < 3 * tr:
            sys.exit(f"clipe curto demais: {c}")
        o = Path(tmp, f"c{i}.mp4")
        run("ffmpeg", "-nostdin", "-y", "-v", "error", "-i", c, "-vf",
            f"trim=start_frame={tr}:end_frame={q-tr},setpts=N/{FPS}/TB,{TELA}", "-r", FPS, *x, o)
        corpo[i] = (o, (q - 2 * tr) / FPS, q)
    # ordem: avanca do dourado ao crepusculo; em cada fase so roda a janela de clipes daquela hora
    rnd, seq, t, ult = random.Random(p.get("semente", 7)), [], 0.0, []
    jan = max(5, min(n, math.ceil(n * 0.5)))
    while t < total + TR:
        ini = round((n - jan) * min(1, t / total))
        op = [i for i in range(ini, ini + jan) if i not in ult[-(jan // 2 + 1):]] or [i for i in range(ini, ini + jan) if i != ult[-1]]
        i = 0 if not seq else rnd.choice(op)
        seq.append(i); ult.append(i); t += corpo[i][1] + TR
    trans, lista = {}, []
    for a, b in zip(seq, seq[1:] + [None]):
        lista.append(corpo[a][0])
        if b is None:
            break
        if (a, b) not in trans:
            o, q, tr = Path(tmp, f"t{a}_{b}.mp4"), corpo[a][2], int(TR * FPS)
            run("ffmpeg", "-nostdin", "-y", "-v", "error", "-i", clipes[a], "-i", clipes[b], "-filter_complex",
                f"[0:v]trim=start_frame={q-tr}:end_frame={q},settb=1/{FPS},setpts=N,{TELA}[a];"
                f"[1:v]trim=start_frame=0:end_frame={tr},settb=1/{FPS},setpts=N,{TELA}[b];"
                f"[a][b]blend=all_expr='A*(1-N/{tr})+B*(N/{tr})',format=yuv420p[v]", "-map", "[v]", "-r", FPS, *x, o)
            trans[(a, b)] = o
        lista.append(trans[(a, b)])
    if p.get("inscricao", True):  # botão SUBSCRIBE no canto, na 1ª tomada e depois a cada ~30 min (dono, 27/12/2026)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        import botao_inscricao as B
        bot, larg = Path(tmp, "bot.mov"), 520
        B.video(bot, larg, 5, p.get("idioma_botao", "en"))
        q = B.quadro(0, larg)
        pos, prox, t, com = [], 0, 0.0, {}
        for k, i in enumerate(seq):
            if t >= prox and corpo[i][1] >= 9:
                pos.append((2 * k, i)); prox = t + 1800
            t += corpo[i][1] + TR
        for k, i in pos:
            if i not in com:
                com[i] = Path(tmp, f"b{i}.mp4")
                run("ffmpeg", "-nostdin", "-y", "-v", "error", "-i", corpo[i][0], "-itsoffset", "3", "-i", bot, "-filter_complex",
                    f"[0:v][1:v]overlay=60-{q.width - larg}/2+20:H-h-10:eof_action=pass,format=yuv420p[v]", "-map", "[v]", "-r", FPS, *x, com[i])
            lista[k] = com[i]
        print(f"botao de inscricao em {len(pos)} pontos", flush=True)
    Path(tmp, "l.txt").write_text("".join(f"file '{f}'\n" for f in lista))
    print(f"video: {len(seq)} tomadas, {len(trans)} transicoes diferentes", flush=True)
    return Path(tmp, "l.txt")


def capa(c, fonte, out):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
    im = Image.open(c["fundo"]).convert("RGB")
    W, H = 1280, 720
    k = max(W / im.width, H / im.height)
    im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width + W) // 2, (im.height + H) // 2))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.2)).enhance(1.05)

    def fnt(t, teto, larg):
        s = teto
        while True:
            f = ImageFont.truetype(str(fonte), s)
            try: f.set_variation_by_axes([900])
            except Exception: pass
            if f.getlength(t) <= larg: return f, s
            s -= 4
    itens = [(t, *fnt(t, 170, 1000), (255, 255, 255)) for t in c["linhas"]]
    if c.get("destaque"): itens.append((c["destaque"], *fnt(c["destaque"], 150, 1000), (255, 176, 46)))
    s, d = Image.new("RGBA", (W, H)), None
    y = 50
    pos = []
    for t, f, z, cor in itens:
        pos.append((t, f, cor, y)); y += int(z * 1.0)
    ds = ImageDraw.Draw(s)
    for t, f, cor, yy in pos: ds.text((58, yy + 6), t, font=f, fill=(0, 0, 0, 200))
    im = im.convert("RGBA"); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(im)
    for t, f, cor, yy in pos: d.text((54, yy), t, font=f, fill=cor)
    im.convert("RGB").save(out, quality=93)


def hms(t):
    t = int(t)
    return f"{t//3600}:{t//60%60:02d}:{t%60:02d}" if t >= 3600 else f"{t//60:02d}:{t%60:02d}"


def main():
    p = json.loads(Path(sys.argv[1]).read_text())
    s = Path(p["saida"]); s.parent.mkdir(parents=True, exist_ok=True)
    if p.get("capa"):
        capa(p["capa"], Path(__file__).resolve().parents[2] / "fonts/Montserrat.ttf", f"{s}_capa.jpg")
    with tempfile.TemporaryDirectory(dir=s.parent) as tmp:
        a, caps, total = audio(p["faixas"], p.get("crossfade", 6), tmp)
        l = video(p["clipes"], total, p, tmp)
        run("ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", l, "-i", a, "-map", "0:v",
            "-map", "1:a", "-c", "copy", "-t", f"{total:.3f}", "-movflags", "+faststart", f"{s}.mp4")
    Path(f"{s}_capitulos.txt").write_text("".join(f"{hms(t)} {n}\n" for t, n in caps))
    print(f"pronto: {s}.mp4  {hms(total)}  {Path(f'{s}.mp4').stat().st_size/1e6:.0f} MB")


main()
