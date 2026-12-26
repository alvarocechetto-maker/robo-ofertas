"""
Modelo "escolha 1, 2 ou 3" para Shorts de curiosidade (roteiro com "modelo": "escolha").
Fase 1 ("status": "candidatos"): "candidatos": {"nome": ["busca:frog", "pexels:123"]} -> folhas de quadros em estudio/<canal>/quadros/
"""
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw


def folhas(arq):
    import render_short as R
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    canal = arq.parent.parent
    out, tmp = canal / "quadros", canal / "_tmp" / "cand"
    out.mkdir(exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    for nome, fontes in r["candidatos"].items():
        ids = []
        for f in fontes:
            if f.startswith("busca:"):
                try:
                    ids += [f"mixkit:{n}" for n in R.mixkit_busca(f.split(":", 1)[1])[:14]]
                except Exception as e:  # noqa
                    print("busca falhou", f, e)
            else:
                ids.append(f)
        linhas = []
        for f in dict.fromkeys(ids):
            p = tmp / (f.replace(":", "_").replace("/", "_")[-60:] + ".mp4")
            try:
                R.baixar_clipe(f, p)
                d = R.duracao(p)
                ln = Image.new("RGB", (1240, 240), (20, 20, 20))
                for k in range(5):
                    q = tmp / "q.jpg"
                    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{d * (k + .3) / 5.2:.2f}", "-i", str(p),
                                    "-frames:v", "1", "-vf", "scale=240:215:force_original_aspect_ratio=decrease", str(q)], check=True)
                    ln.paste(Image.open(q), (k * 248, 24))
                ImageDraw.Draw(ln).text((6, 4), f"{f}  {d:.1f}s", fill=(255, 255, 0))
                linhas.append(ln)
            except Exception as e:  # noqa
                print("sem", f, e)
        if linhas:
            im = Image.new("RGB", (1240, 240 * len(linhas)))
            for k, ln in enumerate(linhas):
                im.paste(ln, (0, 240 * k))
            im.save(out / f"{nome}.jpg", quality=82)
        print(nome, len(linhas))
    r["status"] = "escolhendo"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])


# ================================================================== vídeo
"""
Fase 2 ("status": "novo"). Campos: titulo, descricao, tags, marca, voz, ritmo, legenda_tiktok, cta {youtube, tiktok, sub, botao},
"opcoes": [{"nome": "URSO-POLAR", "fonte": "mixkit:1", "ini": 0, "foco": [x, y]}, ...3], "certa": 1 (índice), "capa": ["QUAL DELES", "[CONGELA]"],
"frases": [{"fala", "cena": cards|revela|gelo|meses|celula|volta|regua|contador|mola|cta, "titulo": ["LINHA", "[DESTAQUE]"], "depois": 0.25,
            "fonte": "mixkit:2", "ini": 0, "foco": [.5, .5]}]
Cenas com dados próprios na frase: regua {"barras": [["CORPO", 1], ["LÍNGUA", 2.5]], "nota": "..."} ; contador {"numero": 264, "rotulo": ["VEZES", "A GRAVIDADE"]}.
fato = clipe em tela cheia + título; opcionais "grande": "4.700 °C" (texto enorme no meio) e "clarao": "palavra" (clarão + estalo nessa palavra).
"contagem": N (no roteiro) = número grande de N até 1 nos últimos N segundos antes da resposta (tempo para escolher).
gelo, meses, celula e volta são do quiz do sapo (26/12/2026); nenhuma cena além de cards, revela e cta é obrigatória.
"""
W, H, FPS = 1080, 1920, 30
CARDS = [(40, 520, 1000, 350), (40, 890, 1000, 350), (40, 1260, 1000, 350)]
AMARELO, VERDE, GELO = (255, 214, 0), (46, 204, 113), (170, 225, 255)


class Clipe:
    """Lê um clipe em quadros RGB no tamanho pedido (recorta em volta de "foco"); recomeça se acabar."""

    def __init__(self, arq, w, h, ini=0.0, foco=(.5, .5), zoom=1.0):
        self.a = (str(arq), w, h, ini, foco, zoom)
        self.p, self.ult = None, None

    def abre(self, ini):
        arq, w, h, _, (fx, fy), z = self.a
        vf = (f"fps={FPS},scale={int(w * z)}:{int(h * z)}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop={w}:{h}:(iw-{w})*{fx}:(ih-{h})*{fy},eq=contrast=1.06:saturation=1.05")
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{ini:.2f}", "-i", arq, "-vf", vf, "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def quadro(self):
        w, h = self.a[1], self.a[2]
        for tent in range(3):
            if self.p is None:
                self.abre(self.a[3] if tent < 2 else 0)
            b = self.p.stdout.read(w * h * 3)
            if len(b) == w * h * 3:
                self.ult = Image.frombytes("RGB", (w, h), b)
                return self.ult.copy()
            self.p.kill()
            self.p = None
        return self.ult.copy()

    def fecha(self):
        if self.p:
            self.p.kill()


def geada(niveis=10):
    """Cristais de gelo que crescem das bordas para dentro; devolve uma lista de imagens RGBA (0 = nada)."""
    import math
    import random
    rnd = random.Random(7)
    ramos = []

    def ramo(x, y, ang, comp, nivel, t0):
        passos = max(2, int(comp / 14))
        for k in range(passos):
            x2, y2 = x + math.cos(ang) * 14, y + math.sin(ang) * 14
            t = t0 + k / passos * (1 - t0) * (.9 if nivel == 0 else .5)
            ramos.append((t, x, y, x2, y2, max(1, 4 - nivel - k // 9)))
            if nivel < 2 and k % 2:
                for s in (-1, 1):
                    ramo(x2, y2, ang + s * math.pi / 3, comp * .34 * (1 - k / passos) + 10, nivel + 1, t)
            x, y, ang = x2, y2, ang + rnd.uniform(-.07, .07)

    for _ in range(46):
        lado = rnd.randrange(4)
        x, y, a = [(rnd.uniform(0, W), 0, math.pi / 2), (rnd.uniform(0, W), H, -math.pi / 2),
                   (0, rnd.uniform(0, H), 0), (W, rnd.uniform(0, H), math.pi)][lado]
        ramo(x, y, a + rnd.uniform(-.5, .5), rnd.uniform(170, 400), 0, 0)
    out = []
    for n in range(niveis + 1):
        im = Image.new("RGBA", (W, H), (200, 235, 255, 0))
        if n:
            d = ImageDraw.Draw(im)
            for t, x, y, x2, y2, l in ramos:
                if t <= n / niveis:
                    d.line((x, y, x2, y2), fill=(235, 248, 255, 200), width=l)
            br = im.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(9))
            im = Image.alpha_composite(br, im)
        out.append(im)
    return out


def texto(R, d, linhas, y, tam, esp=14):
    """Linhas enormes centradas; "[X]" = faixa amarela com letra preta. Devolve o y final."""
    for ln in linhas:
        fx = ln.startswith("[")
        s = ln.strip("[]")
        f = R.font(tam, b"Black")
        while d.textlength(s, font=f) > 960:
            f = R.font(f.size - 4, b"Black")
        l = d.textlength(s, font=f)
        m = y + f.size * .62
        if fx:
            d.rounded_rectangle((W / 2 - l / 2 - 26, m - f.size * .6, W / 2 + l / 2 + 26, m + f.size * .6), 18, fill=AMARELO)
            d.text((W / 2, m), s, font=f, fill=(10, 10, 10), anchor="mm")
        else:
            d.text((W / 2 + 4, m + 6), s, font=f, fill=(0, 0, 0, 170), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0, 170))
            d.text((W / 2, m), s, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
        y += int(f.size * 1.2) + esp
    return y


def cartoes(R, img, quadros, opc, certa, t, revela=-1.0):
    d = ImageDraw.Draw(img, "RGBA")
    for k, (x, y, w, h) in enumerate(CARDS):
        q = quadros[k]
        if revela >= 0 and k != certa:
            q = Image.blend(q.convert("L").convert("RGB"), Image.new("RGB", q.size, (0, 0, 0)), min(.6, revela * 2))
        masc = Image.new("L", (w, h), 0)
        ImageDraw.Draw(masc).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
        img.paste(q, (x, y), masc)
        cor = VERDE if revela >= 0 and k == certa else (255, 255, 255)
        d.rounded_rectangle((x, y, x + w, y + h), 34, outline=cor, width=16 if cor == VERDE else 7)
        d.ellipse((x + 22, y + 22, x + 152, y + 152), fill=VERDE if cor == VERDE else AMARELO, outline=(0, 0, 0), width=6)
        d.text((x + 87, y + 87), str(k + 1), font=R.font(92, b"Black"), fill=(10, 10, 10), anchor="mm")
        d.text((x + 34, y + h - 44), opc[k]["nome"], font=R.font(58, b"Black"), fill=(255, 255, 255), anchor="lm",
               stroke_width=6, stroke_fill=(0, 0, 0))
        if revela >= 0 and k != certa:
            cx, cy = x + w / 2, y + h / 2
            for s in (-1, 1):
                d.line((cx - 80, cy - 80 * s, cx + 80, cy + 80 * s), fill=(235, 60, 55), width=26)


def monitor(R, d, t, parado, y=1290):
    """Linha de batimentos: bate até "parado" (s) e depois fica reta; parado < 0 = começa reta e volta a bater em -parado."""
    import math
    d.rounded_rectangle((70, y - 130, W - 70, y + 130), 30, fill=(5, 14, 22, 215), outline=(255, 255, 255, 90), width=4)
    volta = parado < 0
    ref = abs(parado)

    def onda(tt):
        viva = tt >= ref if volta else tt < ref
        if tt < 0 or not viva:
            return 0
        f = (tt - (ref if volta else 0)) % .72
        return 95 * math.exp(-((f - .12) / .022) ** 2) - 40 * math.exp(-((f - .18) / .025) ** 2) + 16 * math.exp(-((f - .36) / .05) ** 2)

    viva = t >= ref if volta else t < ref
    cor = VERDE if viva else (255, 70, 60)
    pts = [(100 + k * 5, y - onda(t - 1.7 + 1.7 * k / 176)) for k in range(177)]
    d.line(pts, fill=cor, width=9, joint="curve")
    d.ellipse((pts[-1][0] - 13, pts[-1][1] - 13, pts[-1][0] + 13, pts[-1][1] + 13), fill=cor)


def celula(R, d, t):
    """Desenho: açúcar dentro da célula, gelo do lado de fora."""
    import math
    cx, cy, r = W / 2, 1010, 300
    p = min(1, t / .5)
    d.ellipse((cx - r * p, cy - r * p, cx + r * p, cy + r * p), fill=(255, 150, 120, 235), outline=(255, 235, 225), width=12)
    for k in range(15):
        if t < .35 + k * .07:
            break
        a, rr = k * 2.4 + t * .25, 55 + (k % 5) * 44
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        d.regular_polygon((x, y, 27), 6, rotation=int(k * 20), fill=(255, 224, 70), outline=(120, 80, 0))
    n = 14
    for k in range(n):
        ap = min(1, max(0, (t - 2.0 - k * .05) / .5))
        if ap <= 0:
            continue
        a = k / n * math.tau + .1
        x, y, s = cx + math.cos(a) * (r + 105), cy + math.sin(a) * (r + 105), 62 * ap
        for j in range(3):
            b = j * math.pi / 3 + a
            d.line((x - math.cos(b) * s, y - math.sin(b) * s, x + math.cos(b) * s, y + math.sin(b) * s), fill=GELO, width=11)
    f = R.font(56, b"Black")
    if t > .5:
        d.text((cx, cy), "AÇÚCAR", font=R.font(84, b"Black"), fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    if t > 2.2:
        d.text((cx, cy + r + 215), "GELO SÓ DO LADO DE FORA", font=f, fill=GELO, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))


def regua(R, d, t, barras, nota=""):
    """Barras de comparação; a última dispara como a língua e pega a mosca no fim."""
    import math
    d.rounded_rectangle((50, 930, W - 50, 1440), 40, fill=(5, 14, 22, 225), outline=(255, 255, 255, 110), width=4)
    esc = 800 / max(v for _, v in barras)
    for k, (nome, v) in enumerate(barras):
        y, ult = 1055 + k * 210, k == len(barras) - 1
        p = min(1, max(0, (t - (.9 if ult else .15)) / (.16 if ult else .4)))
        x = 100 + v * esc * p
        d.text((100, y - 62), nome, font=R.font(50, b"Black"), fill=(255, 255, 255), anchor="lm")
        if p <= 0:
            continue
        cor = (255, 92, 130) if ult else VERDE
        d.rounded_rectangle((100, y - 26, max(x, 152), y + 26), 26, fill=cor)
        if ult:
            d.ellipse((x - 40, y - 46, x + 40, y + 46), fill=cor, outline=(255, 190, 205), width=5)
            d.text((W - 100, y - 78), f"{v:g}x".replace(".", ","), font=R.font(84, b"Black"), fill=AMARELO, anchor="rm")
    if t < 1.06:  # mosca
        mx, my = 100 + barras[-1][1] * esc + 10, 1055 + (len(barras) - 1) * 210 + math.sin(t * 9) * 8
        a = 14 * abs(math.sin(t * 40))
        for s in (-1, 1):
            d.ellipse((mx - 14 + s * 20, my - 40 - a, mx + 14 + s * 20, my - 4), fill=(210, 230, 245, 200))
        d.ellipse((mx - 26, my - 18, mx + 26, my + 18), fill=(120, 130, 150), outline=(240, 240, 240), width=4)
    if nota:
        d.text((W / 2, 1385), nota, font=R.font(36, b"Bold"), fill=(215, 225, 235), anchor="mm")


def contador(R, d, t, numero, rotulo):
    v = round(numero * (1 - (1 - min(1, max(0, t - .1) / .9)) ** 3))
    d.text((W / 2, 1060), str(v), font=R.font(400, b"Black"), fill=(255, 255, 255), anchor="mm", stroke_width=16, stroke_fill=(10, 40, 70))
    for k, ln in enumerate(rotulo):
        f = R.font(96, b"Black")
        d.text((W / 2, 1310 + k * 112), ln, font=f, fill=AMARELO, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))


def mola(R, d, t, solta):
    """Mola que aperta até "solta" (s) e lança a ponta da língua para a direita."""
    y = 1130
    d.rounded_rectangle((50, 940, W - 50, 1320), 40, fill=(5, 14, 22, 225), outline=(255, 255, 255, 110), width=4)
    d.rounded_rectangle((90, y - 110, 124, y + 110), 12, fill=(200, 210, 220))
    if t < solta:
        x = 440 - 230 * min(1, max(0, t - .2) / max(.3, solta - .5))
    else:
        x = 210 + 700 * min(1, (t - solta) / .14)
    pts = [(124 + (x - 124) * k / 18, y + (0 if k in (0, 18) else 70 * (-1) ** k * (1 if x < 460 else max(.18, 1 - (x - 460) / 520)))) for k in range(19)]
    d.line(pts, fill=(255, 92, 130), width=20, joint="curve")
    d.ellipse((x - 56, y - 56, x + 56, y + 56), fill=(255, 92, 130), outline=(255, 190, 205), width=6)
    d.text((W / 2, 1275), "APERTA..." if t < solta else "E SOLTA!", font=R.font(54, b"Black"), fill=(255, 255, 255) if t < solta else AMARELO, anchor="mm")


def efeitos(dur, marcas, sr=44100):
    """Tique do tempo, sino da resposta, bipes do coração e estalo do gelo, tudo sintetizado."""
    import numpy as np
    o = np.zeros(int(sr * dur) + sr)

    def poe(t, s, v):
        i = int(t * sr)
        s = s[:max(0, len(o) - i)]
        o[i:i + len(s)] += s * v

    def tom(f, d, q):
        x = np.arange(int(sr * d)) / sr
        return np.sin(2 * np.pi * f * x) * np.exp(-x * q)

    rng = np.random.default_rng(3)
    for tipo, t in marcas:
        if tipo == "tique":
            poe(t, tom(1500, .06, 70), .30)
        elif tipo == "sino":
            for k, f in enumerate((784, 988, 1319)):
                poe(t + k * .07, tom(f, .9, 5), .22)
        elif tipo == "bipe":
            poe(t, tom(880, .12, 18), .22)
        elif tipo == "reto":
            x = np.arange(int(sr * 1.1)) / sr
            poe(t, np.sin(2 * np.pi * 440 * x) * np.clip((1.1 - x) * 3, 0, 1) * np.clip(x * 30, 0, 1), .07)
        elif tipo == "gelo":
            for _ in range(26):
                poe(t + rng.uniform(0, 1.2), rng.normal(size=500) * np.exp(-np.arange(500) / 60), rng.uniform(.05, .2))
        elif tipo == "estalo":
            n = int(sr * .25)
            poe(t, rng.normal(size=n) * np.exp(-np.arange(n) / (sr * .02)), .55)
            poe(t, tom(90, .35, 9), .5)
        elif tipo == "vento":
            n = int(sr * .45)
            poe(t, np.cumsum(rng.normal(size=n)) / 60 * np.hanning(n), .35)
    return o[:int(sr * dur)]


def grava(np, wav, x):
    import wave
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def renderizar(arq):
    import math
    import wave

    import numpy as np
    import render_short as R
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    canal, slug = arq.parent.parent, arq.stem
    tmp, saida = canal / "_tmp" / slug, canal / "saida"
    tmp.mkdir(parents=True, exist_ok=True)
    saida.mkdir(exist_ok=True)
    fr, opc, certa = r["frases"], r["opcoes"], r["certa"]

    # voz com pausa própria depois de cada frase
    voz, pal, lim = R.narrar(fr, tmp, r["voz"], r.get("ritmo", "+3%"), .5)
    with wave.open(str(voz)) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    novo, t, desl = [], .12, []
    for i, (a, b) in enumerate(lim):  # corta o silêncio que o TTS deixa no fim
        ws = [x["end"] for x in pal if x["frase"] == i]
        b = min(b, max(ws) + .18) if ws else b
        novo.append((t, t + b - a))
        desl.append(t - a)
        t += b - a + fr[i].get("depois", .22)
    dur = round(novo[-1][1] + 1.5, 2)
    trilha = np.zeros(int(dur * 44100) + 44100)
    for (a, _), (na, nb) in zip(lim, novo):
        s = v[int(a * 44100):int((a + nb - na) * 44100)].copy()
        s[-600:] *= np.linspace(1, 0, 600)
        i = int(na * 44100)
        trilha[i:i + len(s)] += s
    for x in pal:
        x["start"] += desl[x["frase"]]
        x["end"] += desl[x["frase"]]
    grava(np, tmp / "voz2.wav", trilha[:int(dur * 44100)])
    print(slug, "duração", dur)

    ini = [0.0] + [a - .06 for a, _ in novo[1:]]
    fim = ini[1:] + [dur]
    cenas = [f["cena"] for f in fr]
    rev = ini[cenas.index("revela")]

    def palavra(i, trecho):
        return next((x["start"] for x in pal if x["frase"] == i and trecho in x["text"].lower()), ini[i] + 1.0)

    def onde(c):
        return cenas.index(c) if c in cenas else None

    ig, iv, im, para, liga, solta = onde("gelo"), onde("volta"), onde("meses"), 0, 0, 0
    marcas = [("tique", k * .5) for k in range(3, int(rev * 2))] + [("sino", rev)]
    if ig is not None:
        para = next((x["start"] for x in pal if x["frase"] == ig and x["text"].lower().strip(",.") == "para"), ini[ig] + 1.2)
        marcas += [("vento", ini[ig]), ("gelo", ini[ig] + .2), ("reto", para)]
        marcas += [("bipe", ini[ig] + .12 + k * .72) for k in range(9) if ini[ig] + .12 + k * .72 < para]
    if iv is not None:
        liga = palavra(iv, "coração")
        marcas += [("vento", ini[iv])]
        marcas += [("bipe", liga + .12 + k * .72) for k in range(12) if liga + .12 + k * .72 < fim[iv]]
    if im is not None:
        marcas += [("tique", ini[im] + .15 + k * .2) for k in range(7)]
    if onde("regua") is not None:
        marcas += [("vento", ini[onde("regua")] + .7)]
    if onde("contador") is not None:
        marcas += [("tique", ini[onde("contador")] + .1 + k * .11) for k in range(9)]
    if onde("mola") is not None:
        solta = palavra(onde("mola"), fr[onde("mola")].get("solta", "lança"))
        marcas += [("vento", solta - .15)]
    clar = {i: palavra(i, f["clarao"]) for i, f in enumerate(fr) if f.get("clarao")}
    marcas += [("estalo", t0) for t0 in clar.values()]
    marcas += [("vento", ini[i]) for i, f in enumerate(fr) if f["cena"] == "fato" and not f.get("clarao")]
    cont = r.get("contagem", 0)
    grava(np, tmp / "fx.wav", efeitos(dur, marcas))
    R.musica(tmp / "musica.wav", dur + .5, sum(map(ord, slug)))

    baixados, fontes = {}, []

    def arquivo(f):
        if f not in baixados:
            baixados[f] = tmp / f"k{len(baixados)}.mp4"
            fontes.append(R.baixar_clipe(f, baixados[f]).split("?")[0])
        return baixados[f]

    mini = [Clipe(arquivo(o["fonte"]), CARDS[k][2], CARDS[k][3], o.get("ini", 0), o.get("foco", (.5, .5)), o.get("zoom", 1))
            for k, o in enumerate(opc)]
    cheio = {i: Clipe(arquivo(f["fonte"]), W, H, f.get("ini", 0), f.get("foco", (.5, .5)), f.get("zoom", 1))
             for i, f in enumerate(fr) if f.get("fonte")}
    ge = geada()
    grad = Image.new("RGB", (1, H))
    for y in range(H):
        k = y / H
        grad.putpixel((0, y), (int(8 + 10 * k), int(24 + 40 * k), int(48 + 60 * k)))
    grad = grad.resize((W, H))
    azul = Image.new("RGB", (W, H), (120, 185, 235))
    escuro = Image.new("L", (1, H))
    for y in range(H):
        escuro.putpixel((0, y), int(150 * max(0, 1 - y / 620)))
    escuro = escuro.resize((W, H))
    preto = Image.new("RGB", (W, H))
    cta = r.get("cta") or {}
    encs = {}
    for suf in ("", "_tiktok"):
        encs[suf] = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r",
                                      str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                      str(tmp / f"v{suf}.mp4")], stdin=subprocess.PIPE)
    ultimo, atual, parada, parada_v = None, None, False, False
    for n in range(int(dur * FPS)):
        t = n / FPS
        i = max(k for k in range(len(fr)) if ini[k] <= t + 1e-6)
        c, u = cenas[i], t - ini[i]
        if c in ("cards", "revela"):
            img = grad.copy()
            qs = [m.quadro() for m in mini]
            cartoes(R, img, qs, opc, certa, t, u if c == "revela" else -1)
            d = ImageDraw.Draw(img, "RGBA")
            if c == "cards":  # barra do tempo
                p = min(1, t / rev)
                d.rounded_rectangle((60, 1640, W - 60, 1684), 22, fill=(0, 0, 0, 170), outline=(255, 255, 255), width=4)
                d.rounded_rectangle((66, 1646, max(100, 66 + (W - 132) * (1 - p)), 1678), 16, fill=AMARELO if p < .7 else (235, 60, 55))
                falta = rev - t
                if cont and 0 < falta <= cont:  # contagem regressiva para escolher
                    k = math.ceil(falta - 1e-6)
                    pop = 1 + .25 * max(0, 1 - (k - falta) / .2)
                    rr = int(70 * pop)
                    d.ellipse((W / 2 - rr, 1790 - rr, W / 2 + rr, 1790 + rr), fill=AMARELO if k > 2 else (235, 60, 55), outline=(0, 0, 0), width=7)
                    d.text((W / 2, 1792), str(k), font=R.font(int(100 * pop), b"Black"), fill=(10, 10, 10), anchor="mm")
        else:
            # a imagem congela junto com o coração e só volta a andar quando ele volta a bater
            if i in cheio and not (c == "gelo" and t >= para and parada) and not (c == "volta" and t < liga and parada_v):
                atual = cheio[i].quadro()
                parada, parada_v = c == "gelo" and t >= para, c == "volta"
            img = atual.copy()
            if c in ("gelo", "meses"):
                g = min(1, u / 1.6) if c == "gelo" else 1
            elif c == "celula":
                g = 1
            elif c == "volta":
                g = max(0, 1 - max(0, t - liga + .3) / 1.4)
            else:
                g = 0
            if c == "celula":
                img = Image.blend(img, preto, .72)
            if g > 0:
                img = Image.blend(img, azul, .30 * g if c != "celula" else .12)
                img.paste(ge[int(g * 10)], (0, 0), ge[int(g * 10)])
            img.paste(preto, (0, 0), escuro)
            d = ImageDraw.Draw(img, "RGBA")
            if c == "gelo":
                monitor(R, d, u, para - ini[i])
            elif c == "volta":
                monitor(R, d, u, -(liga - ini[i]))
            elif c == "meses":
                k = min(7, 1 + int(max(0, u - .15) / .2))
                d.text((W / 2, 1010), str(k), font=R.font(520, b"Black"), fill=(255, 255, 255), anchor="mm", stroke_width=16, stroke_fill=(10, 40, 70))
                d.text((W / 2, 1310), "MÊS" if k == 1 else "MESES", font=R.font(130, b"Black"), fill=AMARELO, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
            elif c == "celula":
                celula(R, d, u)
            elif c == "regua":
                regua(R, d, u, fr[i]["barras"], fr[i].get("nota", ""))
            elif c == "contador":
                contador(R, d, u, fr[i]["numero"], fr[i]["rotulo"])
            elif c == "mola":
                mola(R, d, u, solta - ini[i])
            elif c == "fato" and fr[i].get("grande") and u > .25:
                pop = 1 + .3 * max(0, 1 - (u - .25) / .25)
                texto(R, d, ["[" + fr[i]["grande"] + "]"], 880, int(190 * pop))
            if i in clar and 0 <= t - clar[i] < .6:  # clarão
                img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 240)), .85 * (1 - (t - clar[i]) / .6))
                d = ImageDraw.Draw(img, "RGBA")
            if u < .22 and ultimo is not None:  # passagem rápida
                img = Image.blend(ultimo, img, u / .22)
                d = ImageDraw.Draw(img, "RGBA")
        base = img
        for suf in encs:
            im2 = base.copy() if suf == "" and c == "cta" else base
            d = ImageDraw.Draw(im2, "RGBA")
            f = R.font(38, b"Bold")
            d.text((W / 2, 150), r["marca"] if suf == "" or c != "cta" else "", font=f, fill=R.GOLD, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
            if c == "cta":
                y = texto(R, d, fr[i]["titulo"], 780, 104)
                R.botao(d, {"texto": cta["botao"]["tiktok" if suf else "youtube"], "feito": "SEGUINDO" if suf else "INSCRITO"}, y + 40, u)
            elif suf == "":
                texto(R, d, fr[i]["titulo"], 205, 112)
            encs[suf].stdin.write(im2.tobytes())
        if i + 1 < len(fr) and ini[i + 1] - t <= 1.01 / FPS:
            ultimo = base.copy()
        if n == int(FPS * 1.0):  # capa: os três com a pergunta
            cp = grad.copy()
            cartoes(R, cp, qs, opc, certa, t)
            texto(R, ImageDraw.Draw(cp, "RGBA"), r["capa"], 170, 124)
            cp.save(saida / f"{slug}_capa.jpg", quality=92)
    for suf, e in encs.items():
        e.stdin.close()
        e.wait()
        R.sh("ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / f"v{suf}.mp4"), "-i", str(tmp / "voz2.wav"), "-i", str(tmp / "musica.wav"),
             "-i", str(tmp / "fx.wav"), "-filter_complex",
             "[2:a]volume=0.13[m];[3:a]volume=0.55[x];[1:a][m][x]amix=inputs=3:normalize=0:duration=first,apad,atrim=0:%.2f,"
             "loudnorm=I=-14:TP=-1.5:LRA=11[a]" % dur,
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart",
             "-shortest", str(saida / f"{slug}{suf}.mp4"))
    for x in mini + list(cheio.values()):
        x.fecha()
    with open(canal / "clipes_usados.txt", "a") as f:
        f.write("\n".join(fontes) + "\n")
    meta = {"titulo": r["titulo"], "descricao": r["descricao"], "tags": r["tags"], "duracao": dur, "clipes": fontes,
            "legenda_tiktok": r.get("legenda_tiktok", ""), "tempos": [[round(a, 2), round(b, 2)] for a, b in novo]}
    (saida / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    r["status"] = "renderizado"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])
