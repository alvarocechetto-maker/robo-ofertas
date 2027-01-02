"""
Estúdio na nuvem — Shorts verticais com clipes reais, narração e legendas (sem o computador do dono).

  python estudio/render_short.py                 -> renderiza todo roteiro com status "novo" em estudio/*/roteiros/
  python estudio/render_short.py <roteiro.json>  -> só esse

Roteiro (estudio/<canal>/roteiros/AAAA-MM-DD-slug.json):
{
  "titulo": "Quem te irrita, te controla #shorts #estoicismo",
  "descricao": "...", "tags": ["..."],
  "marca": "PURAMENTE",
  "gancho": ["QUEM TE", "IRRITA,", "TE CONTROLA"],          # aparece já no 1º quadro ("gancho_tam": 118 = letra grande)
  "capa": ["QUEM TE IRRITA", "[TE CONTROLA]"],               # opcional: capa à parte, quadro limpo + palavras enormes ("capa_t": segundo do quadro)
  "cores": {"vermelho": ["irrita"], "dourado": ["paz", "controla"]},
  "frases": [                                                  # narração, na ordem
     {"fala": "Quem te irrita, te controla."},
     {"fala": "Epicteto ensinou: ...", "rotulo": "— EPICTETO"},
     {"fala": "Provérbios dezesseis, trinta e dois:", "legenda": "PROVÉRBIOS 16:32"},
     {"fala": "Se inscreve agora: ...", "cta": true}
  ],
  "cta": {"youtube": "INSCREVA-SE", "tiktok": "SIGA O PERFIL", "sub": "agora, antes do próximo vídeo",
          "botao": {"youtube": "INSCREVER-SE", "tiktok": "SEGUIR"}},   # botao: opcional; botão animado com "clique"
  "clipes": ["pexels:18089046", "pexels:15365458", "mixkit:40657", "https://.../x.mp4"],
  "legenda_estilo": "frase" = frase inteira na tela, com pontuação; "sincronizar": "cine" = uma cena por frase, no tom escuro
  (os dois são o padrão do puramente; por isso lá o roteiro precisa de 1 clipe para CADA frase, na mesma ordem)
  (clipes aceita também "foto:<url>" = foto de produto; "tons": "claro" = cores naturais, para vídeos de produto)
  "cenas_em": [0, 2, 4, 6] = opcional; número da frase em que cada clipe começa (cenas longas, trocadas junto com a fala)
  cta: use "\\n" para quebrar o texto final em linhas e "tam" para o tamanho da letra (padrão 90)
  "voz": "edge:pt-BR-AntonioNeural"   ou   "https://... .mp3" (narração pronta; legendas por pausas),
  "status": "novo"
}
Saída: estudio/<canal>/saida/<slug>.mp4 (YouTube), <slug>_tiktok.mp4, <slug>_capa.jpg, <slug>.json (metadados)
"""
import asyncio
import json
import math
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
FONTE = str(RAIZ / "fonts" / "Montserrat.ttf")
W, H, FPS = 1080, 1920, 30
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"}
WHITE, GOLD, RED = (255, 255, 255), (240, 190, 80), (235, 60, 55)
MAXW = 880
PAUSA = 0.42


def sh(*a):
    subprocess.run(a, check=True)


def duracao(arq):
    for ent in ("format=duration", "stream=duration"):
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", ent, "-of", "csv=p=0", str(arq)],
                             capture_output=True, text=True).stdout.split()
        for v in out:
            try:
                return float(v.strip(","))
            except ValueError:
                pass
    raise RuntimeError(f"sem duração: {arq}")


# ------------------------------------------------------------------ voz
# dicionário e regras em bot/pronuncia.py (o mesmo dos Reels automáticos); a legenda continua com a grafia original
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bot"))
from pronuncia import falado  # noqa: E402


async def _edge(texto, mp3, voz, ritmo="+3%"):
    import edge_tts
    original = texto.split()
    ditas = [falado(w) for w in original]
    texto = " ".join(ditas)
    com = edge_tts.Communicate(texto, voz, rate=ritmo, pitch="-6Hz", boundary="WordBoundary")
    pal = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                pal.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
    if ditas != original:  # a legenda volta para a grafia original ("Xó pi" -> "Shopee", "trinta centímetros" -> "30cm")
        conta = [len(d.split()) for d in ditas]
        if len(pal) == sum(conta):
            pos, junto = 0, []
            for w, k in zip(original, conta):
                junto.append((pal[pos][0], pal[pos + k - 1][1], w.strip(".,:;!?")))
                pos += k
            return junto
        volta = {falado(w.strip(".,:;!?")): w.strip(".,:;!?") for w in original}
        pal = [(a, b, volta.get(t, t)) for a, b, t in pal]
    return pal


def narrar(frases, tmp, voz, ritmo="+3%", pausa=PAUSA):
    """Gera a narração frase a frase. Devolve (wav, palavras[{text,start,end,frase}], limites[(ini,fim)])."""
    palavras, limites, partes, t = [], [], [], 0.25
    if voz.startswith("http"):
        mp3 = tmp / "voz_in.mp3"
        mp3.write_bytes(requests.get(voz, headers=UA, timeout=120).content)
        sh("ffmpeg", "-loglevel", "error", "-y", "-i", str(mp3), "-ar", "44100", "-ac", "1", str(tmp / "voz.wav"))
        return tmp / "voz.wav", *alinhar(frases, tmp / "voz.wav", 0.0)
    nome = voz.split(":", 1)[1] if ":" in voz else "pt-BR-AntonioNeural"
    for i, fr in enumerate(frases):
        mp3 = tmp / f"f{i}.mp3"
        pal = []
        for _ in range(4):
            try:
                pal = asyncio.run(_edge(fr["fala"], mp3, nome, ritmo))
                if pal:
                    break
            except Exception as e:  # noqa
                print("tts falhou, de novo:", e)
        if not pal:
            raise RuntimeError("edge-tts não respondeu")
        d = duracao(mp3)
        for a, b, txt in pal:
            palavras.append({"text": txt, "start": t + a, "end": t + b, "frase": i})
        limites.append((t, t + d))
        partes.append((mp3, t))
        t += d + pausa
    ins, flt = [], ""
    for k, (mp3, st) in enumerate(partes):
        ins += ["-i", str(mp3)]
        flt += f"[{k}:a]adelay={int(st * 1000)}|{int(st * 1000)}[a{k}];"
    flt += "".join(f"[a{k}]" for k in range(len(partes))) + f"amix=inputs={len(partes)}:normalize=0,bass=g=2:f=120[o]"
    sh("ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", flt, "-map", "[o]", "-ar", "44100", "-ac", "1",
       str(tmp / "voz.wav"))
    return tmp / "voz.wav", palavras, limites


def alinhar(frases, wav, off):
    """Narração pronta (ex.: ElevenLabs): acha as pausas e reparte as palavras por letras dentro de cada frase."""
    dur = duracao(wav)
    err = subprocess.run(["ffmpeg", "-i", str(wav), "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    fala, cur = [], 0.0
    for a, b in zip(ss, se + [dur] * (len(ss) - len(se))):
        if a - cur > 0.05:
            fala.append([cur, a])
        cur = b
    if dur - cur > 0.1:
        fala.append([cur, dur])
    while len(fala) > len(frases):
        gaps = [fala[i + 1][0] - fala[i][1] for i in range(len(fala) - 1)]
        i = gaps.index(min(gaps))
        fala[i][1] = fala[i + 1][1]
        del fala[i + 1]
    if len(fala) < len(frases):  # divide proporcionalmente ao tamanho das frases
        L = [len(f["fala"]) for f in frases]
        ini, fim = (fala[0][0], fala[-1][1]) if fala else (0, dur)
        fala, c = [], ini
        for n in L:
            d = (fim - ini) * n / sum(L)
            fala.append([c, c + d])
            c += d
    palavras, limites = [], []
    for i, (fr, (a, b)) in enumerate(zip(frases, fala)):
        toks = fr["fala"].split()
        tot = sum(len(w) + 1 for w in toks)
        c = a
        for w in toks:
            d = (b - a) * (len(w) + 1) / tot
            palavras.append({"text": w, "start": c + off, "end": c + d + off, "frase": i})
            c += d
        limites.append((a + off, b + off))
    return palavras, limites


# ------------------------------------------------------------------ música original (sintetizada)
def musica(wav, dur, semente):
    rng = np.random.default_rng(semente)
    sr = 44100
    t = np.arange(int(sr * dur)) / sr
    note = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa
    progs = [[[57, 60, 64], [53, 57, 60], [48, 55, 60], [55, 59, 62]],
             [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55]],
             [[52, 55, 59], [48, 52, 55], [43, 47, 50], [50, 54, 57]]]
    ch = progs[semente % len(progs)]
    out = np.zeros_like(t)
    for k in range(int(dur / 4) + 1):
        c = ch[k % 4]
        s = k * 4.0
        m = (t >= s) & (t < s + 5)
        tt = t[m] - s
        env = np.clip(tt / 1.2, 0, 1) * np.clip((5 - tt) / 1.5, 0, 1)
        for n in c:
            f = note(n)
            out[m] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2 * tt + 0.4)) / len(c)
        for j in range(2):
            st = s + 0.5 + j * 2 + rng.uniform(0, 0.3)
            pm = (t >= st) & (t < st + 3)
            pt = t[pm] - st
            out[pm] += 0.3 * np.exp(-pt * 1.6) * np.sin(2 * np.pi * note(c[rng.integers(0, 3)] + 12) * pt)
    out *= np.clip(t / 2, 0, 1) * np.clip((dur - t) / 2.5, 0, 1)
    d = int(0.35 * sr)
    e = out.copy()
    e[d:] += 0.3 * out[:-d]
    pcm = (e / (np.abs(e).max() + 1e-9) * 0.7 * 32767).astype(np.int16)
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


# ------------------------------------------------------------------ clipes
USADOS = set()


def mixkit_busca(termo):
    """Busca clipes grátis no Mixkit (licença livre p/ YouTube). Devolve IDs ainda não usados neste vídeo."""
    slug = re.sub(r"[^a-z0-9]+", "-", termo.lower()).strip("-")
    html = requests.get(f"https://mixkit.co/free-stock-video/{slug}/", headers=UA, timeout=60).text
    ids = []
    for n in re.findall(r"assets\.mixkit\.co/videos/(\d+)/", html):
        if n not in ids and f"mixkit:{n}" not in USADOS:
            ids.append(n)
    return ids


def clipe_foto(url, destino):
    """"foto:<url da imagem>": vira um clipe com a foto do produto sobre fundo claro (a legenda fica logo abaixo)."""
    from io import BytesIO
    from PIL import ImageFilter, ImageOps
    q = requests.get(url, headers=UA, timeout=60)
    q.raise_for_status()
    foto = ImageOps.exif_transpose(Image.open(BytesIO(q.content))).convert("RGB")
    fundo_img = ImageOps.fit(foto, (W, H)).filter(ImageFilter.GaussianBlur(60))
    fundo_img = Image.blend(fundo_img, Image.new("RGB", (W, H), (255, 255, 255)), 0.55)
    foto = ImageOps.contain(foto, (580, 580))
    cartao = Image.new("RGB", (620, 620), (255, 255, 255))
    cartao.paste(foto, ((620 - foto.width) // 2, (620 - foto.height) // 2))
    masc = Image.new("L", (620, 620), 0)
    ImageDraw.Draw(masc).rounded_rectangle((0, 0, 619, 619), 48, fill=255)
    fundo_img.paste(cartao, (230, 240), masc)
    png = destino.with_suffix(".png")
    fundo_img.save(png)
    sh("ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(png), "-t", "10", "-r", str(FPS),
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", str(destino))


def baixar_clipe(fonte, destino):
    if fonte.startswith("foto:"):
        clipe_foto(fonte.split(":", 1)[1], destino)
        return fonte
    if fonte.startswith("busca:"):
        ids = mixkit_busca(fonte.split(":", 1)[1])
        for n in ids[:8]:
            try:
                f = baixar_clipe(f"mixkit:{n}", destino)
                print("  busca ->", f)
                return f
            except Exception as e:  # noqa
                print("  mixkit falhou:", n, e)
        raise RuntimeError(f"nada no Mixkit para {fonte}")
    USADOS.add(fonte)
    if fonte.startswith("pexels:"):
        url = f"https://www.pexels.com/download/video/{fonte.split(':', 1)[1]}/"
    elif fonte.startswith("mixkit:"):
        n = fonte.split(":", 1)[1]
        url = f"https://assets.mixkit.co/videos/{n}/{n}-1080.mp4"
    else:
        url = fonte
    r = requests.get(url, headers=UA, timeout=300, allow_redirects=True)
    if r.status_code == 403 and "-1080.mp4" in url:
        r = requests.get(url.replace("-1080.mp4", "-720.mp4"), headers=UA, timeout=300)
    r.raise_for_status()
    if not r.headers.get("content-type", "video").startswith(("video", "application/octet")):
        raise RuntimeError(f"não é vídeo: {fonte} {r.headers.get('content-type')}")
    if len(r.content) < 100_000:
        raise RuntimeError(f"clipe vazio: {fonte}")
    destino.write_bytes(r.content)
    return fonte


TOM_CINE = ("eq=brightness=-0.07:contrast=1.05:saturation=0.85,"
            "colorbalance=rs=0.06:gs=0.01:bs=-0.07:rm=0.05:bm=-0.05,vignette=PI/4.5")


def fundo(clipes, dur, saida, tmp, tons=""):
    arqs, fontes = [], []
    for i, c in enumerate(clipes):
        p = tmp / f"c{i}.mp4"
        try:
            f = baixar_clipe(c, p)
            if duracao(p) >= 3:
                arqs.append(p)
                fontes.append(f)
        except Exception as e:  # noqa
            print("clipe ignorado:", c, e)
    if not arqs:
        raise RuntimeError("nenhum clipe baixou")
    n = len(arqs)
    X = 0.5
    seg = (dur + X * (n - 1)) / n
    G = TOM_CINE
    if tons == "claro":  # vídeos de produto: cores naturais
        G = "eq=brightness=-0.02:contrast=1.04:saturation=1.05"
    P = f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    ins, flt = [], ""
    for i, a in enumerate(arqs):
        d = duracao(a)
        ss = max(0.0, min(1.5, d - seg - 0.1))
        ins += ["-stream_loop", "-1" if d < seg + ss else "0", "-ss", f"{ss:.2f}", "-t", f"{seg:.2f}", "-i", str(a)]
        z = f"scale=w='trunc(1080*(1+0.07*t/{seg:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920"
        flt += f"[{i}:v]{P},{z},{G},setsar=1,format=yuv420p[v{i}];"
    ult = "v0"
    for i in range(1, n):
        off = i * (seg - X)
        flt += f"[{ult}][v{i}]xfade=transition=fade:duration={X}:offset={off:.2f}[x{i}];"
        ult = f"x{i}"
    flt += f"[{ult}]trim=0:{dur:.2f},fade=t=out:st={dur - 0.7:.2f}:d=0.7[v]"
    sh("ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", flt, "-map", "[v]", "-an",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(FPS), str(saida))
    return fontes


def fundo_sincronizado(clipes, limites, dur, saida, tmp, cine=False):
    """Uma cena por frase ("sincronizar": true). Clipe = texto ou {"fonte", "ini", "fim"} (trecho, em segundos).
    Trecho mais curto que a frase fica em câmera lenta; mais longo é cortado.
    cine: tom escuro do canal e, se um clipe não baixar, a cena anterior continua."""
    baixados, partes, fontes = {}, [], []
    tom, fim = (TOM_CINE + ",", f",fade=t=out:st={dur - 0.7 - limites[-1][0] + 0.08:.2f}:d=0.7") if cine else ("", "")
    for i, c in enumerate(clipes):
        c = c if isinstance(c, dict) else {"fonte": c}
        f = c["fonte"]
        if f not in baixados:
            try:
                fontes.append(baixar_clipe(f, tmp / f"s{i}.mp4").split("?")[0])
                baixados[f] = tmp / f"s{i}.mp4"
            except Exception as e:  # noqa
                if not cine or not baixados:
                    raise
                print("clipe falhou, a cena anterior continua:", f, e)
                c = {}
                baixados[f] = list(baixados.values())[-1]
        arq = baixados[f]
        a = 0.0 if i == 0 else limites[i][0] - 0.08
        b = dur if i == len(clipes) - 1 else limites[i + 1][0] - 0.08
        seg, ini = b - a, c.get("ini", 0.0)
        trecho = c.get("fim", duracao(arq)) - ini
        k = max(1.0, (seg + 0.1) / trecho)
        out = tmp / f"p{i}.mp4"
        sh("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{ini:.2f}", "-t", f"{trecho:.2f}", "-i", str(arq), "-vf",
           f"setpts={k:.4f}*(PTS-STARTPTS),fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,"
           f"crop=1080:1920,scale=w='trunc(1080*(1+0.05*t/{seg:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920,"
           f"tpad=stop_mode=clone:stop_duration=1,{tom}setsar=1{fim if i == len(clipes) - 1 else ''},format=yuv420p",
           "-frames:v", str(round(b * FPS) - round(a * FPS)), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
           "-r", str(FPS), str(out))
        partes.append(out)
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{q.resolve()}'\n" for q in partes))
    sh("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(saida))
    return fontes


# ------------------------------------------------------------------ texto
_fc = {}


def font(size, var=b"ExtraBold"):
    k = (size, var)
    if k not in _fc:
        f = ImageFont.truetype(FONTE, size)
        f.set_variation_by_name(var)
        _fc[k] = f
    return _fc[k]


def norm(t):
    return t.lower().strip(".,:;!?\"'“”…")


def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


def line_w(d, l, f):
    return sum(tw(d, t + " ", f) for t in l) - tw(d, " ", f)


def draw_lines(d, lines, y, f, cmap, spacing=20, var=b"ExtraBold"):
    widest = max(line_w(d, l, f) for l in lines)
    while widest > MAXW:
        f = font(f.size - 2, var)
        widest = max(line_w(d, l, f) for l in lines)
    for line in lines:
        x = (W - line_w(d, line, f)) / 2
        for t in line:
            d.text((x + 4, y + 5), t, font=f, fill=(0, 0, 0, 160))
            d.text((x, y), t, font=f, fill=cmap(t), stroke_width=5, stroke_fill=(0, 0, 0))
            x += tw(d, t + " ", f)
        y += f.size + spacing
    return y


def small(d, s, y, col=GOLD, size=38):
    f = font(size, b"Bold")
    while tw(d, s, f) > MAXW:
        f = font(f.size - 2, b"Bold")
    d.text(((W - tw(d, s, f)) / 2, y), s, font=f, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))


def botao(d, txt, y, age):
    """Botão do pedido final. Inscrição no YouTube usa estudio/botao_inscricao.py; os outros (SEGUIR): entra crescendo, leva um "clique" e vira cinza com "INSCRITO"."""
    if age < 0:
        return
    if txt["texto"].upper().startswith("INSCREV"):  # YouTube: botão padrão de todos os canais, com sininho
        import botao_inscricao
        return botao_inscricao.colar(d._image, W / 2, y + 66, age)
    clicou = age >= 1.4
    esc = min(1, age / 0.25) * (0.9 if 1.2 <= age < 1.4 else 1)
    label = txt["feito"] if clicou and txt.get("feito") else txt["texto"]
    f = font(max(10, int(64 * esc)), b"Black")
    w, h = tw(d, label, f) + int(110 * esc), int(118 * esc)
    x0, y0 = (W - w) / 2, y + (118 - h) / 2
    cor = (90, 90, 90) if clicou and txt.get("feito") else (230, 33, 23)
    d.rounded_rectangle((x0 + 6, y0 + 8, x0 + w + 6, y0 + h + 8), h // 2, fill=(0, 0, 0, 150))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), h // 2, fill=cor, outline=(255, 255, 255), width=5)
    b = d.textbbox((0, 0), label, font=f)
    d.text(((W - (b[2] - b[0])) / 2 - b[0], y0 + (h - (b[3] - b[1])) / 2 - b[1]), label, font=f, fill=WHITE)
    if 0.8 <= age < 1.6:  # mãozinha/cursor tocando o botão
        cx, cy = x0 + w * 0.72, y0 + h * 0.62 + (1.2 - min(age, 1.2)) * 60
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(255, 255, 255, 220), outline=(0, 0, 0), width=4)


def wrap(toks, f, d, maxw=820):
    lines, cur = [], []
    for t in toks:
        if cur and tw(d, " ".join(cur + [t]), f) > maxw:
            lines.append(cur)
            cur = [t]
        else:
            cur.append(t)
    if cur:
        lines.append(cur)
    return lines


def telas_da_frase(fala, ws, maximo=48):
    """Divide a fala em telas que se entendem sem som: frase inteira, com pontuação. Só corta frase longa,
    de preferência na vírgula. Cada tela herda o tempo da palavra correspondente da narração."""
    toks = fala.split()
    telas, cur = [], []
    for n, w in enumerate(toks):
        cur.append(n)
        if w[-1] in ".!?…":
            telas.append(cur)
            cur = []
    if cur:
        telas.append(cur)
    larg = lambda ns: len(" ".join(toks[n] for n in ns))  # noqa
    prontas = []
    while telas:
        ns = telas.pop(0)
        if larg(ns) <= maximo or len(ns) < 4:
            prontas.append(ns)
            continue
        cortes = range(2, len(ns) - 1)  # nunca deixa uma palavra sozinha na tela
        ponto = [k for k in cortes if toks[ns[k - 1]][-1] in ",;:"]
        k = min(ponto or cortes, key=lambda k: abs(larg(ns[:k]) - larg(ns[k:])))
        telas[:0] = [ns[:k], ns[k:]]
    escala = (lambda n: n) if len(ws) == len(toks) else (lambda n: min(len(ws) - 1, n * len(ws) // len(toks)))
    return [[{"text": toks[n], "start": ws[escala(n)]["start"]} for n in ns] for ns in prontas]


class Legendas:
    def __init__(self, r, palavras, limites, dur):
        self.r = r
        cores = r.get("cores", {})
        self.red = {norm(x) for x in cores.get("vermelho", [])}
        self.gold = {norm(x) for x in cores.get("dourado", [])}
        self.marca = r.get("marca", "")
        # 25/12/2026, Achados: legenda maior, abaixo do produto, com a palavra falada em destaque; gancho no alto
        self.novo = r.get("legenda_estilo") == "destaque"
        self.frase = r.get("legenda_estilo") == "frase"  # 26/12/2026, PuraMente: frase inteira, entendida sem som
        self.gancho = [l.split() for l in r["gancho"]]
        self.dur = dur
        frases = r["frases"]
        self.hook_end = min(3.0, limites[0][1] + 0.2)
        if self.frase and len(limites) > 1:  # o gancho fica até a 2ª frase começar (sem tela vazia)
            self.hook_end = min(4.5, limites[1][0])
        ic = [i for i, f in enumerate(frases) if f.get("cta")]
        self.cta_start = limites[ic[0]][0] if ic else dur + 1
        self.rotulos = [(limites[i][0], limites[i][1] + 0.3, f["rotulo"]) for i, f in enumerate(frases) if f.get("rotulo")]
        chunks, cur = [], []
        for i, fr in enumerate(frases):
            ws = [w for w in palavras if w["frase"] == i]
            if not ws or fr.get("cta"):
                continue
            if self.frase and fr.get("legenda") and not fr["fala"].rstrip().endswith(":"):
                # a fala traz o versículo inteiro: ele também vai para a tela, não só a referência
                toks = fr["fala"].split()
                k = next((n for n, w in enumerate(toks) if w.endswith(":")), -1) + 1
                if k and len(ws) == len(toks) and norm(toks[0])[:4] == norm(fr["legenda"])[:4]:
                    chunks.append([{"text": fr["legenda"], "start": ws[0]["start"], "fixo": True}])
                    chunks += telas_da_frase(" ".join(toks[k:]), ws[k:])
                else:
                    if not fr.get("rotulo"):
                        self.rotulos.append((limites[i][0], limites[i][1] + 0.3, fr["legenda"]))
                    chunks += telas_da_frase(fr["fala"], ws)
                continue
            if fr.get("legenda"):
                if cur:
                    chunks.append(cur)
                    cur = []
                chunks.append([{"text": fr["legenda"], "start": ws[0]["start"], "fixo": True}])
                continue
            if self.frase:
                chunks += telas_da_frase(fr["fala"], ws)
                continue
            for w in ws:
                cur.append(w)
                if len(cur) >= 3 or w["text"][-1] in ".,:;!?":
                    chunks.append(cur)
                    cur = []
            if cur:
                chunks.append(cur)
                cur = []
        chunks = [c for c in chunks if c[0]["start"] >= self.hook_end - 0.01] or chunks
        for k, c in enumerate(chunks):
            c[0]["cs"] = c[0]["start"]
            c[0]["ce"] = chunks[k + 1][0]["start"] if k + 1 < len(chunks) else self.cta_start
        if self.frase and chunks and chunks[0][0]["cs"] - self.hook_end < 0.5:
            chunks[0][0]["cs"] = self.hook_end
        self.chunks = chunks

    def cor(self, palavra):
        n = norm(palavra)
        return RED if n in self.red else GOLD if n in self.gold else WHITE

    def destaque(self, d, c, toks, t, cmap):
        """Bloco de legenda com caixa amarela na palavra que está sendo dita."""
        fixo = c[0].get("fixo")
        f = font(84, b"Black")
        while not fixo and max(tw(d, w, f) for w in toks) > 820:
            f = font(f.size - 4, b"Black")
        ativo = -1 if fixo else max([n for n, w in enumerate(c) if w["start"] - 0.05 <= t], default=0)
        lines, n = wrap(toks, f, d, 840), 0
        y = 1330 - len(lines) * (f.size + 30) / 2
        for ln in lines:
            esp = 34
            x = (W - sum(d.textlength(w, font=f) for w in ln) - esp * (len(ln) - 1)) / 2
            if fixo:  # frase fixa (ex.: preço): uma caixa só por linha
                m = y + f.size / 2
                d.rounded_rectangle((x - 24, m - f.size * 0.6, W - x + 24, m + f.size * 0.6), 20, fill=(247, 197, 30))
            for w in ln:
                l, m = d.textlength(w, font=f), y + f.size / 2
                if fixo:
                    d.text((x, m), w, font=f, fill=(6, 40, 42), anchor="lm")
                elif n == ativo:
                    d.rounded_rectangle((x - 17, m - f.size * 0.6, x + l + 17, m + f.size * 0.6), 20, fill=(247, 197, 30))
                    d.text((x, m), w, font=f, fill=(6, 40, 42), anchor="lm")
                else:
                    d.text((x + 3, m + 5), w, font=f, fill=(0, 0, 0, 150), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0, 150))
                    d.text((x, m), w, font=f, fill=cmap(w), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
                x += l + esp
                n += 1
            y += f.size + 30

    def desenhar(self, img, t, cta):
        d = ImageDraw.Draw(img, "RGBA")
        if self.marca:
            small(d, self.marca, 140)
        if self.r.get("aviso"):
            small(d, self.r["aviso"], 192, WHITE, 26)
        if t < self.hook_end:
            tam = self.r.get("gancho_tam", 78)  # gancho_tam: letra do gancho (ex.: 118 = gancho grande no 1º quadro)
            y0 = 760 if tam == 78 else 900 - len(self.gancho) * (tam + 20) / 2
            if self.novo:
                tam, y0 = max(tam, 112), 290
            draw_lines(d, self.gancho, y0, font(tam, b"Black"), self.cor, 20, b"Black")
            return img
        for a, b, txt in self.rotulos:
            if a <= t < b:
                small(d, txt, 960 + 270)
        if t >= self.cta_start and cta:
            p = 1 + 0.04 * math.sin((t - self.cta_start) * 5)
            y = draw_lines(d, [l.split() for l in cta["texto"].split("\n")], 905 if self.r.get("sincronizar") is True else 800, font(int(cta.get("tam", 90) * p), b"Black"), lambda w: GOLD, 20, b"Black")
            if cta.get("sub"):
                small(d, cta["sub"], y + 20, WHITE)
                y += 70
            if cta.get("botao"):
                botao(d, cta["botao"], y + 50, t - self.cta_start)
            return img
        act = [c for c in self.chunks if c[0]["cs"] <= t < c[0]["ce"]]
        if act:
            c = act[0]
            if c[0].get("fixo"):
                toks = c[0]["text"].split()
                cmap = lambda w: GOLD  # noqa
            else:
                tira = "" if self.frase else ",;"
                toks = [w["text"].upper().strip(tira) for w in c]
                cm = {w["text"].upper().strip(tira): self.cor(w["text"]) for w in c}
                cmap = lambda w: cm.get(w, WHITE)  # noqa
            age = t - c[0]["cs"]
            if self.novo:
                self.destaque(d, c, toks, t, cmap)
                return img
            sz = int(72 * (0.88 + 0.12 * min(1, age / 0.12)))
            f = font(sz)
            lines = wrap(toks, f, d)
            h = len(lines) * (sz + 16)
            draw_lines(d, lines, 960 - h / 2, f, cmap)
        return img


def queimar(bg, saida, leg, dur, cta):
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(bg), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                            "-pix_fmt", "yuv420p", str(saida)], stdin=subprocess.PIPE)
    fs = W * H * 3
    for k in range(int(dur * FPS)):
        raw = dec.stdout.read(fs)
        if len(raw) < fs:
            break
        enc.stdin.write(leg.desenhar(Image.frombytes("RGB", (W, H), raw), k / FPS, cta).tobytes())
    enc.stdin.close()
    enc.wait()
    dec.kill()


def renderizar(arq):
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    if r.get("modelo") == "escolha":  # Short "escolha 1, 2 ou 3": tudo em estudio/escolha.py
        import escolha
        return escolha.folhas(arq) if r.get("status") == "candidatos" else escolha.renderizar(arq)
    if r.get("modelo") == "quiz-biblia":  # Shorts do Refúgio de Louvor: tudo em estudio/quiz_biblia.py
        import quiz_biblia
        return quiz_biblia.gravuras(arq) if r.get("status") == "candidatos" else quiz_biblia.renderizar(arq)
    if r.get("modelo") == "quiz-escolha":  # vídeo de TV do Quiz Geleia: tudo em estudio/quiz_escolha.py
        import quiz_escolha
        return quiz_escolha.renderizar(arq)
    if r.get("modelo") == "quiz-sombra":  # "Qual é a sombra?" do Quiz Geleia: tudo em estudio/quiz_sombra.py
        import quiz_sombra
        return quiz_sombra.renderizar(arq)
    if r.get("modelo") == "quiz-sumiu":  # "O que sumiu?" (jogo da memória) do Quiz Geleia: tudo em estudio/quiz_sumiu.py
        import quiz_sumiu
        return quiz_sumiu.renderizar(arq)
    if r.get("modelo") == "quiz-sumiu-short":  # Short vertical do jogo da memória: tudo em estudio/quiz_sumiu_short.py
        import quiz_sumiu_short
        return quiz_sumiu_short.renderizar(arq)
    if r.get("modelo") == "quiz-opiniao":  # perguntas de opinião do Quiz Geleia: tudo em estudio/quiz_opiniao.py
        import quiz_opiniao
        return quiz_opiniao.renderizar(arq)
    canal = arq.parent.parent
    if canal.name == "achados":
        r.setdefault("legenda_estilo", "destaque")
    if canal.name == "puramente":  # aprovado pelo dono em 26/12/2026: legenda por frase e uma cena por frase
        r.setdefault("legenda_estilo", "frase")
        if len(r["clipes"]) == len(r.get("cenas_em") or r["frases"]):
            r.setdefault("sincronizar", "cine")
        elif not r.get("sincronizar"):
            print(f"AVISO: {len(r['clipes'])} clipes para {len(r['frases'])} frases; as cenas não vão seguir a fala")
    slug = arq.stem
    tmp = canal / "_tmp" / slug
    tmp.mkdir(parents=True, exist_ok=True)
    saida = canal / "saida"
    saida.mkdir(exist_ok=True)

    voz_wav, palavras, limites = narrar(r["frases"], tmp, r.get("voz", "edge:pt-BR-AntonioNeural"),
                                     r.get("ritmo", "+3%"), r.get("pausa", PAUSA))
    dur = round(limites[-1][1] + 1.6, 2)
    print(slug, "duração", dur)
    musica(tmp / "musica.wav", dur + 0.5, sum(map(ord, slug)))
    usados_arq = canal / "clipes_usados.txt"
    USADOS.clear()
    USADOS.update(usados_arq.read_text().split() if usados_arq.exists() else [])
    if r.get("sincronizar"):
        cenas = [limites[i] for i in r["cenas_em"]] if r.get("cenas_em") else limites
        fontes = fundo_sincronizado(r["clipes"], cenas, dur, tmp / "bg.mp4", tmp, r["sincronizar"] == "cine")
    else:
        fontes = fundo(r["clipes"], dur, tmp / "bg.mp4", tmp, r.get("tons", ""))
    with open(usados_arq, "a") as f:
        f.write("\n".join(fontes) + "\n")
    leg = Legendas(r, palavras, limites, dur)
    cta = r.get("cta") or {}
    versoes = {"": cta.get("youtube"), "_tiktok": cta.get("tiktok") or cta.get("youtube")}
    for suf, txt in versoes.items():
        bt = (cta.get("botao") or {}).get("tiktok" if suf else "youtube")
        if not bt and not suf and "inscrev" in (txt or "").lower():
            bt = "INSCREVER-SE"  # pedido de inscrição no YouTube sempre leva o botão (dono, 27/12/2026)
        cc = {"texto": txt, "sub": cta.get("sub"), "tam": cta.get("tam", 90),
              "botao": {"texto": bt, "feito": "SEGUINDO" if suf else "INSCRITO"} if bt else None} if txt else None
        mudo = tmp / f"v{suf}.mp4"
        queimar(tmp / "bg.mp4", mudo, leg, dur, cc)
        sh("ffmpeg", "-loglevel", "error", "-y", "-i", str(mudo), "-i", str(voz_wav), "-i", str(tmp / "musica.wav"),
           "-filter_complex", "[2:a]volume=0.13[m];[1:a]adelay=0|0[v];[v][m]amix=inputs=2:normalize=0:duration=first,"
                              "apad,atrim=0:%.2f,loudnorm=I=-14:TP=-1.5:LRA=11[a]" % dur,
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
           "-movflags", "+faststart", "-shortest", str(saida / f"{slug}{suf}.mp4"))
    sh("ffmpeg", "-loglevel", "error", "-y", "-ss", "0.5", "-i", str(saida / f"{slug}.mp4"), "-frames:v", "1",
       "-q:v", "3", str(saida / f"{slug}_capa.jpg"))
    if r.get("capa"):  # capa que choca: quadro limpo (sem legenda) + 3 a 5 palavras enormes; "[PALAVRA]" = faixa amarela
        try:
            from capas import compor
            sh("ffmpeg", "-loglevel", "error", "-y", "-ss", str(r.get("capa_t", 0.5)), "-i", str(tmp / "bg.mp4"),
               "-frames:v", "1", "-q:v", "2", str(tmp / "capa_bg.jpg"))
            compor(Image.open(tmp / "capa_bg.jpg").convert("RGB"), r["capa"], saida / f"{slug}_capa.jpg")
        except Exception as e:  # noqa
            print("capa nova falhou, fica o 1º quadro:", e)
    meta = {"titulo": r["titulo"], "descricao": r.get("descricao", ""), "tags": r.get("tags", []),
            "duracao": dur, "clipes": fontes, "legenda_tiktok": r.get("legenda_tiktok", ""),
            "tempos": [[round(a, 2), round(b, 2)] for a, b in limites],
            "palavras": [[w["text"], round(w["start"], 2)] for w in palavras]}
    (saida / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    r["status"] = "renderizado"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])


if __name__ == "__main__":
    alvos = sys.argv[1:] or [p for p in sorted(AQUI.glob("*/roteiros/*.json"))
                             if json.loads(p.read_text(encoding="utf-8")).get("status") in ("novo", "candidatos")]
    falhas = 0
    for a in alvos:
        try:
            renderizar(a)
        except Exception as e:  # noqa
            falhas += 1
            print("FALHOU", a, e)
    sys.exit(1 if falhas and falhas == len(alvos) else 0)
