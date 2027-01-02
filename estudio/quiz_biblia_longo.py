#!/usr/bin/env python3
"""
Modelo "quiz-biblia-longo": vídeo horizontal (TV) que reúne as perguntas dos Shorts do Refúgio de Louvor em rodadas.
Não junta os vídeos prontos: refaz cada pergunta em folha deitada, com gravura grande, ordem nova (do fácil ao difícil),
mais tempo para pensar e placar entre as rodadas.

Roteiro em estudio/refugio-de-louvor/roteiros/<slug>.json:
  titulo, descricao ("{capitulos}" vira a lista com minutagem), tags, voz, ritmo, crf,
  "abertura": {"folha": ["82 PERGUNTAS", "[DA BÍBLIA]"], "sub": "...", "img": gravura, "fala": ...}
  "rodadas": [{"nome", "fala", "pensar", "inscreva": true, "perguntas": ["numero.ordem", ...]}]   numero = nº do quiz; ordem começa em 1
  "trocas": {"8.2": {"resposta": ...}}   ajustes de texto de uma pergunta fora do contexto do Short
  "final": {"faixas": [["0 a 20", "APRENDIZ"], ...], "fala": ...}
Teste sem voz: QUIZ_TESTE=1 python estudio/quiz_biblia_longo.py <roteiro> [segundos do teste, ex.: 12,40,80]
"""
import asyncio
import json
import math
import os
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import botao_inscricao as B
import quiz_biblia as Q
import render_short as R

L, A, FPS, SR = 1920, 1080, 24, 44100
PAPEL, TINTA, VINHO, VERDE, OURO, AZUL = Q.PAPEL, Q.TINTA, Q.VINHO, Q.VERDE, Q.OURO, Q.AZUL
MESA = (18, 24, 46)
CORES = [(22, 140, 72), (30, 104, 190), (196, 104, 16), (158, 38, 44)]
GX, GY, GW, GH = 110, 196, 690, 790     # gravura
TX0, TX1 = 860, 1806                    # coluna do texto
# recorte em pé: estas gravuras têm corpos ou nudez embaixo, ficam só com a parte de cima (foco x, foco y, aproximação)
CORTE = {"pomba": (.5, 0, 1.75), "ursas": (.6, 0, 1.6), "raabe": (.5, .08, 1.4)}
SELO = {"vm": "VERDADE OU MENTIRA?", "esta": "ESTÁ NA BÍBLIA?", "comp": "COMPLETE", "mult": "QUAL É A CERTA?"}


def tipo(q):
    if q["op"][0] == "VERDADE":
        return "vm"
    if q["op"][0] == "ESTÁ":
        return "esta"
    return "comp" if "____" in q["p"] else "mult"


def falada(q):
    f = q.get("fala", q["p"]).strip("“”")
    k = tipo(q)
    return f"Verdade ou mentira: {f[0].lower() + f[1:] if f.split()[0] in ('A', 'O', 'Uma') else f}." if k == "vm" else f"Está na Bíblia ou não? {f}." if k == "esta" else f


def negro(t):
    return R.font(t, b"Black")


def centro(d, s, x, y, tam, cor, larg=1600, var=b"Black"):
    f = R.font(tam, var)
    while d.textlength(s, font=f) > larg:
        f = R.font(f.size - 3, var)
    d.text((x, y), s, font=f, fill=cor, anchor="mm")
    return f.size


def papel():
    rnd = np.random.default_rng(5)
    im = Image.new("RGB", (L, A), MESA)
    w, h = L - 120, A - 166
    r = rnd.normal(0, 2.2, (h // 2, w // 2, 1)).repeat(2, 0).repeat(2, 1)
    f = Image.fromarray(np.clip(np.array(PAPEL)[None, None] + r, 0, 255).astype(np.uint8))
    m = Image.new("L", f.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, f.width - 1, f.height - 1), 26, fill=255)
    im.paste((8, 11, 24), (68, 142), m)
    im.paste(f, (60, 132), m)
    return im


_FOLHA = None


def folha():
    global _FOLHA
    _FOLHA = _FOLHA or papel()
    return _FOLHA.copy()


def topo(im, rod, cor, n, tot):
    d = ImageDraw.Draw(im)
    d.text((70, 62), "QUIZÃO BÍBLICO", font=negro(46), fill=(255, 255, 255), anchor="lm")
    f = R.font(34, b"ExtraBold")
    l = d.textlength(rod, font=f)
    d.rounded_rectangle((L / 2 - l / 2 - 34, 30, L / 2 + l / 2 + 34, 94), 32, fill=cor)
    d.text((L / 2, 62), rod, font=f, fill=(255, 255, 255), anchor="mm")
    d.text((L - 70, 62), f"{n}/{tot}", font=negro(54), fill=OURO, anchor="rm")
    d.rectangle((0, 112, L, 120), fill=(44, 54, 92))
    d.rectangle((0, 112, L * n / tot, 120), fill=OURO)


class Pergunta:
    def __init__(self, c):
        q, self.T = c["q"], c["T"]
        self.q = q
        im = folha()
        topo(im, c["rod"], c["cor"], c["n"], c["tot"])
        foco = q.get("foco", (.5, .35 if q.get("grande") else .5))
        fx, fy, zm = CORTE.get(q["img"], (*foco, 1))
        g, m = Q._gravura(c["grav"], GW, GH, (fx, fy), zm)
        im.paste(g, (GX, GY), m)
        d = ImageDraw.Draw(im, "RGBA")
        d.rounded_rectangle((GX, GY, GX + GW, GY + GH), 16, outline=(90, 70, 55), width=5)
        fs = R.font(30, b"ExtraBold")
        s = SELO[tipo(q)]
        l = d.textlength(s, font=fs)
        d.rounded_rectangle((TX0, 186, TX0 + l + 44, 240), 27, fill=OURO)
        d.text((TX0 + 22, 213), s, font=fs, fill=TINTA, anchor="lm")
        tam = 66
        while True:  # no máximo 4 linhas
            f = R.font(tam, b"ExtraBold")
            ls = Q._quebra(d, q["p"], f, TX1 - TX0)
            if len(ls) <= (4 if tam <= 52 else 3 if tam <= 60 else 2):
                break
            tam -= 3
        y = 268
        for ln in ls:
            d.text((TX0, y), ln, font=f, fill=TINTA)
            y += int(tam * 1.3)
        y = max(y + 26, 490)
        passo = min(112, (816 - y) // 3) if len(q["op"]) == 3 else 118
        self.op = []
        for o in q["op"]:
            fo = R.font(62, b"Bold")
            while d.textlength(o, font=fo) > TX1 - TX0 - 130:
                fo = R.font(fo.size - 2, b"Bold")
            cy = y + 44
            d.ellipse((TX0 + 4, cy - 32, TX0 + 68, cy + 32), outline=TINTA, width=7)
            d.text((TX0 + 100, cy), o, font=fo, fill=VINHO, anchor="lm")
            self.op.append((TX0 + 36, cy))
            y += passo
        ra = self.T["resp"]
        cx, cy = self.op[q["c"]]
        self.acoes = [(ra - .1, ra + .25, "certo", [(cx - 26, cy - 6), (cx - 4, cy + 22), (cx + 50, cy - 56)])]
        t, yn = ra + .4, min(max(y + 14, 800), 838)
        for k, ln in enumerate(q.get("nota", [])[:2]):
            fm = Q._fonte_mao(84 if k == 0 else 70)
            while d.textlength(ln, font=fm) > TX1 - TX0 - 10:
                fm = Q._fonte_mao(fm.size - 2)
            tt = Q._t_nota(ln) + .1
            self.acoes.append((t, t + tt, "nota", (ln, fm, TX0 + 6, yn + 82 * k, d.textlength(ln, font=fm), VERDE if k == 0 else AZUL)))
            t += tt + .05
        self.im, self.d = im, d
        self.can, self.ponta = Q._caneta()
        e = .8
        self.can = self.can.resize((round(self.can.width * e), round(self.can.height * e)), Image.LANCZOS)
        self.ponta = (self.ponta[0] * e, self.ponta[1] * e)
        self.feitas, self.px, self.py = set(), 1750.0, 1120.0
        self.num = negro(104)

    def _desenha(self, img, d, a, p):
        _, _, tp, dado = a
        if tp == "certo":
            return Q._traco(d, dado, p, (*VERDE, 255), 19)
        ln, f, x, y, l, cor = dado
        cam = Image.new("L", (int(l) + 20, 130), 0)
        ImageDraw.Draw(cam).text((4, 4), ln, font=f, fill=255)
        c = max(2, int((l + 20) * p))
        img.paste(cor, (int(x), int(y)), Image.composite(cam, Image.new("L", cam.size, 0), Q._faixa(cam.size, c)))
        return x + l * p, y + 60 + 14 * math.sin(p * len(ln) * 2.2)

    def quadro(self, t):
        for k, a in enumerate(self.acoes):
            if k not in self.feitas and t >= a[1]:
                self._desenha(self.im, self.d, a, 1)
                self.feitas.add(k)
        im = self.im.copy()
        d = ImageDraw.Draw(im, "RGBA")
        T, alvo, vel = self.T, (1750, 1120), .2
        if T["fala"] <= t < T["resp"] - .1:
            tot = T["resp"] - T["fala"]
            falta = T["resp"] - t
            k = math.ceil(falta - .1)
            cx, cy, rr = GX + GW - 104, GY + GH - 104, 88 * (1 + .14 * max(0, ((falta - .1) % 1 - .78) / .22))
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(*TINTA, 240))
            d.arc((cx - rr + 8, cy - rr + 8, cx + rr - 8, cy + rr - 8), -90, -90 + 360 * falta / tot, fill=OURO, width=14)
            d.text((cx, cy), str(max(1, k)), font=self.num, fill=(255, 255, 255), anchor="mm")
        for a in self.acoes:
            if a[0] <= t < a[1]:
                p = (t - a[0]) / (a[1] - a[0])
                alvo, vel = self._desenha(im, d, a, Q._suave(p) if a[2] == "certo" else p), .9
        if T["resp"] - .7 < t < T["resp"] - .1:
            cx, cy = self.op[self.q["c"]]
            alvo, vel = (cx - 20, cy + 60), .3
        self.px += (alvo[0] - self.px) * vel
        self.py += (alvo[1] - self.py) * vel
        im.paste(self.can, (int(self.px - self.ponta[0]), int(self.py - self.ponta[1])), self.can)
        return im


class Cartao:
    """Abertura, começo de rodada e placar final."""

    def __init__(self, c):
        self.c = c
        im = folha()
        d = ImageDraw.Draw(im, "RGBA")
        k = c["tipo"]
        if c.get("grav"):
            g, m = Q._gravura(c["grav"], GW, GH, (.5, .4), 1)
            im.paste(g, (GX, GY), m)
            d.rounded_rectangle((GX, GY, GX + GW, GY + GH), 16, outline=(90, 70, 55), width=5)
        mx = (TX0 + TX1) / 2
        if k == "abertura":
            topo(im, "DO FÁCIL AO DIFÍCIL", CORES[3], 0, c["tot"])
            centro(d, c["folha"][0], mx, 340, 150, VINHO, 930)
            s = c["folha"][1].strip("[]")
            f = negro(150)
            while d.textlength(s, font=f) > 880:
                f = negro(f.size - 3)
            l = d.textlength(s, font=f)
            d.rounded_rectangle((mx - l / 2 - 26, 500 - f.size * .62, mx + l / 2 + 26, 500 + f.size * .62), 16, fill=OURO)
            d.text((mx, 500), s, font=f, fill=TINTA, anchor="mm")
            centro(d, c["sub"], mx, 690, 74, TINTA, 930)
            self.mao = [("1 ponto por acerto", 800)]
        elif k == "rodada":
            topo(im, c["rod"], c["cor"], c["n"], c["tot"])
            centro(d, f"RODADA {c['num']}", mx, 330, 92, TINTA, 900)
            f = negro(140)
            while d.textlength(c["nome"], font=f) > 860:
                f = negro(f.size - 3)
            l = d.textlength(c["nome"], font=f)
            d.rounded_rectangle((mx - l / 2 - 30, 490 - f.size * .66, mx + l / 2 + 30, 490 + f.size * .66), 18, fill=c["cor"])
            d.text((mx, 490), c["nome"], font=f, fill=(255, 255, 255), anchor="mm")
            self.mao = [(f"até aqui: ___ de {c['n']}" if c["n"] else "anote os acertos", 620)]
        else:
            topo(im, "FIM", CORES[3], c["tot"], c["tot"])
            centro(d, "QUANTAS VOCÊ ACERTOU?", L / 2, 240, 104, VINHO)
            for i, (a, b) in enumerate(c["faixas"]):
                y = 390 + i * 122
                d.rounded_rectangle((420, y - 50, 800, y + 50), 24, fill=CORES[i])
                centro(d, a, 610, y, 62, (255, 255, 255), 350)
                f = negro(70)
                while d.textlength(b, font=f) > 700:
                    f = negro(f.size - 2)
                d.text((850, y), b, font=f, fill=TINTA, anchor="lm")
            self.mao = [("comente: ___ de %d" % c["tot"], 866)]
        self.mx = L / 2 if k == "final" else mx
        self.im = im

    def quadro(self, t):
        im = self.im.copy()
        d = ImageDraw.Draw(im)
        for s, y in self.mao:
            f = Q._fonte_mao(112)
            l = d.textlength(s, font=f)
            p = min(1, max(0, (t - .6) / .9)) if self.c["tipo"] != "abertura" else 1
            if p > 0:
                cam = Image.new("L", (int(l) + 20, 160), 0)
                ImageDraw.Draw(cam).text((4, 4), s, font=f, fill=255)
                im.paste(VERDE, (int(self.mx - l / 2), y), Image.composite(cam, Image.new("L", cam.size, 0), Q._faixa(cam.size, max(2, int((l + 20) * p)))))
        if self.c.get("botao") is not None and t >= self.c["botao"]:
            b = B.quadro(t - self.c["botao"], 640)
            im.paste(b, (int(self.mx - b.width / 2), 850 - b.height // 2), b)
        return im


def cena(a):
    i, c, tmp, crf = a
    o = Pergunta(c) if c["tipo"] == "pergunta" else Cartao(c)
    arq = tmp / f"c{i:03d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{A}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", str(crf), "-pix_fmt", "yuv420p", "-threads", "1", "-g", "240", str(arq)],
                         stdin=subprocess.PIPE)
    mesa = Image.new("RGB", (L, A - 122), MESA)
    for k in range(round(c["dur"] * FPS)):
        t = k / FPS
        im = o.quadro(t)
        if i and t < .4:  # a folha nova sobe
            dy = int((1 - Q._suave(t / .4)) * 950)
            f = im.crop((0, 122, L, A))
            im.paste(mesa, (0, 122))
            im.paste(f.crop((0, 0, L, A - 122 - dy)), (0, 122 + dy))
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(str(arq))
    return str(arq)


async def _tts(textos, tmp, voz, ritmo):
    import edge_tts
    sem = asyncio.Semaphore(4)

    async def um(k, s):
        for n in range(8):
            try:
                async with sem:
                    await edge_tts.Communicate(s, voz, rate=ritmo).save(str(tmp / f"v{k}.mp3"))
                if (tmp / f"v{k}.mp3").stat().st_size > 1000:
                    return
            except Exception as e:  # noqa
                print("tts de novo", k, e)
            await asyncio.sleep(3 * (n + 1))
        raise RuntimeError("sem voz: " + s)
    await asyncio.gather(*(um(k, s) for k, s in enumerate(textos)))


def vozes(textos, tmp, r):
    textos = list(dict.fromkeys(textos))
    if os.environ.get("QUIZ_TESTE"):
        return {s: np.zeros(int(SR * (.3 + len(s) * .058))) for s in textos}
    asyncio.run(_tts(textos, tmp, r.get("voz", "pt-BR-ThalitaMultilingualNeural"), r.get("ritmo", "+8%")))
    out = {}
    for k, s in enumerate(textos):
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(tmp / f"v{k}.mp3"), "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(pcm, np.int16) / 32768
        f = np.flatnonzero(np.abs(x) > .012)
        x = x[max(0, f[0] - 600):f[-1] + 2500]
        out[s] = x * (.8 / max(.1, np.abs(x).max()))
    return out


def renderizar(arq, fotos=None):
    import escolha
    arq = Path(arq).resolve()
    r = json.loads(arq.read_text(encoding="utf-8"))
    canal, slug = arq.parent.parent, arq.stem
    tmp, saida = canal / "_tmp" / slug, canal / "saida"
    tmp.mkdir(parents=True, exist_ok=True)
    saida.mkdir(exist_ok=True)
    banco = {}
    for p in arq.parent.glob("*.json"):
        j = json.loads(p.read_text(encoding="utf-8"))
        if j.get("modelo") == "quiz-biblia" and j.get("perguntas"):
            for i, q in enumerate(j["perguntas"], 1):
                banco[f"{j['numero']}.{i}"] = q
    for k, v in r.get("trocas", {}).items():
        banco[k] = {**banco[k], **v}
    ids = [i for rd in r["rodadas"] for i in rd["perguntas"]]
    assert len(ids) == len(set(ids)), "pergunta repetida"
    tot = len(ids)
    grav = lambda n: canal / "gravuras" / f"{n}.jpg"  # noqa: E731
    vz = vozes([r["abertura"]["fala"], r["final"]["fala"]] + [x["fala"] for x in r["rodadas"]] +
               [falada(banco[i]) for i in ids] + [banco[i]["resposta"] for i in ids], tmp, r)
    s = lambda x: len(vz[x]) / SR  # noqa: E731
    cenas, trilha, marcas, caps, t0, n = [], [], [], [], 0.0, 0
    q_ = lambda x: math.ceil(x * FPS) / FPS  # noqa: E731

    def poe(c, dur):
        nonlocal t0
        c["dur"] = q_(dur)
        cenas.append(c)
        t0 += c["dur"]

    ab = r["abertura"]
    trilha.append((.15, ab["fala"]))
    caps.append((0, "Começo"))
    poe({"tipo": "abertura", "folha": ab["folha"], "sub": ab["sub"], "grav": grav(ab["img"]), "tot": tot}, .15 + s(ab["fala"]) + .5)
    for k, rd in enumerate(r["rodadas"]):
        cor, rot = CORES[k % 4], f"RODADA {k + 1} · {rd['nome']}"
        caps.append((t0, f"Rodada {k + 1}: {rd['nome'].capitalize()}"))
        trilha.append((t0 + .45, rd["fala"]))
        d = .45 + s(rd["fala"]) + .6
        c = {"tipo": "rodada", "num": k + 1, "nome": rd["nome"], "rod": rot, "cor": cor, "n": n, "tot": tot, "grav": grav(rd["img"])}
        if rd.get("inscreva"):
            c["botao"] = max(.8, .45 + s(rd["fala"]) * rd.get("inscreva_em", .5))
            d = max(d, c["botao"] + 3.2)
        poe(c, d)
        for i in rd["perguntas"]:
            n += 1
            q = banco[i]
            f = falada(q)
            T = {"fala": .4 + s(f)}
            T["resp"] = T["fala"] + .1 + rd.get("pensar", 4)
            trilha += [(t0 + .4, f), (t0 + T["resp"], q["resposta"])]
            marcas += [("tique", t0 + T["fala"] + .1 + j) for j in range(int(rd.get("pensar", 4)))] + [("sino", t0 + T["resp"] - .02)]
            nota = .4 + sum(Q._t_nota(x) + .15 for x in q.get("nota", [])[:2])
            poe({"tipo": "pergunta", "q": q, "T": T, "rod": rot, "cor": cor, "n": n, "tot": tot, "grav": grav(q["img"])},
                T["resp"] + max(s(q["resposta"]), nota) + 1.0)
    fi = r["final"]
    caps.append((t0, "Sua nota"))
    trilha.append((t0 + .45, fi["fala"]))
    poe({"tipo": "final", "faixas": fi["faixas"], "tot": tot}, max(.45 + s(fi["fala"]) + 1.5, 9))
    dur = t0
    print(slug, tot, "perguntas", round(dur, 1), "s", flush=True)
    if fotos:
        ac = np.cumsum([0] + [c["dur"] for c in cenas])
        for t in fotos:
            i = int(np.searchsorted(ac, t, "right") - 1)
            o = Pergunta(cenas[i]) if cenas[i]["tipo"] == "pergunta" else Cartao(cenas[i])
            for z in np.arange(0, t - ac[i], 1 / FPS):
                im = o.quadro(z)
            im.save(tmp / f"foto_{t:g}.jpg", quality=88)
        return dur
    N = int(dur * SR)
    voz = np.zeros(N + SR)
    for t, x in trilha:
        a = int(t * SR)
        voz[a:a + len(vz[x])] += vz[x][:len(voz) - a]
    fx = escolha.efeitos(dur, marcas)
    mus = np.zeros(N)
    bloco, k, a = 150, 0, 0
    while a < dur:  # a trilha muda a cada 2min30, com passagem suave
        d = min(bloco + 3, dur - a + 1)
        R.musica(tmp / "m.wav", d, sum(map(ord, slug)) + k)
        with wave.open(str(tmp / "m.wav")) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        i = int(a * SR)
        x = x[:N - i]
        mus[i:i + len(x)] += x
        a, k = a + bloco, k + 1
    fx = np.asarray(fx, float)[:N]
    mix = voz[:N] + .11 * mus
    mix[:len(fx)] += .45 * fx
    escolha.grava(np, tmp / "som.wav", mix / max(1, np.abs(mix).max()))
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        feitos = list(ex.map(cena, [(i, c, tmp, r.get("crf", 24)) for i, c in enumerate(cenas)]))
    (tmp / "l.txt").write_text("".join(f"file '{x}'\n" for x in feitos))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-i", str(tmp / "som.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
                    "-ac", "2", "-movflags", "+faststart", "-shortest", str(saida / f"{slug}.mp4")], check=True)
    Cartao(cenas[0]).quadro(1).resize((1280, 720), Image.LANCZOS).save(saida / f"{slug}_capa.jpg", quality=90)
    mm = lambda x: f"{int(x) // 60:02d}:{int(x) % 60:02d}"  # noqa: E731
    lista = "\n".join(f"{mm(t)} {x}" for t, x in caps)
    meta = {"titulo": r["titulo"], "descricao": r["descricao"].replace("{capitulos}", lista), "tags": r["tags"], "duracao": round(dur, 2)}
    (saida / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    r["status"] = "renderizado"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])


if __name__ == "__main__":
    renderizar(sys.argv[1], [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None)
