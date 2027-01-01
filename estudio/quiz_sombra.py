#!/usr/bin/env python3
"""Vídeo horizontal (TV) "Qual é a sombra?" do canal Quiz Geleia: um objeto em cima, três encaixes embaixo, só um serve.

Roteiro em estudio/quiz-geleia/roteiros/<slug>.json com "modelo": "quiz-sombra" e "status": "novo".
Quem chama é o render_short.py (GitHub Actions). Para conferir o visual sem rede:
  QUIZ_SEM_VOZ=1 python estudio/quiz_sombra.py <roteiro.json> [saida_dir]

Desenho, som, voz e montagem vêm do quiz_escolha.py; aqui fica só o que muda: as cenas e os tempos.
Objetos em quiz-geleia/sombras/<nome>.png (fundo transparente). A sombra sai do próprio desenho, por isso encaixa certinho.
Campos do roteiro (além de titulo, descricao, tags, voz, ritmo, tom):
  abertura {fala, titulo:[branco, amarelo], objeto, sombras:[nome x3]}, final {fala, titulo, sub}
  rodadas [{nome, fala, sombras:[nome x3], certa:1|2|3, acerto, nivel, tempo?, erra?:1|2|3}]
  "inverso": true no roteiro = "De quem é a sombra?": uma sombra em cima e 3 objetos coloridos embaixo; o certo voa até a sombra.
    acerto: fala da resposta. erra: antes de acertar, o objeto tenta esta sombra e não cabe.
"""
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import quiz_escolha as E
from quiz_escolha import (A, CANAL, CORES, FPS, L, ROXO, SR, bola, colar, confete, contagem, elastico, fonte,
                          fundo, letreiro, mascote, transicao, trilho, _mascara)

CARTA = (500, 412)
XS, YC = (170, 710, 1250), 528
CAIXA = (400, 318)  # espaço do objeto dentro da carta
ALVO = (960, 268)   # onde o objeto espera
MAIOR = 1.12        # o objeto espera um pouco maior do que a sombra
PAD = 46
VOO, RECUO = .75, .5
VERDE = (20, 190, 90)
NUM_CORES = [(255, 71, 126), (30, 130, 240), (255, 145, 0)]  # sem verde: aqui o verde é só da resposta certa
NIVEL_COR = {"FÁCIL": (20, 184, 120), "MÉDIO": (255, 145, 0), "DIFÍCIL": (240, 60, 80)}


@lru_cache(None)
def objeto(nome, esc=1.0):
    im = Image.open(CANAL / "sombras" / f"{nome}.png").convert("RGBA")
    k = min(CAIXA[0] / im.width, CAIXA[1] / im.height) * esc
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def encaixe(nome):
    """Buraco com a forma exata do objeto: escuro, com sombra por dentro e um fio de luz embaixo."""
    alfa = objeto(nome).getchannel("A")
    w, h = alfa.width + 20, alfa.height + 20
    m = Image.new("L", (w, h), 0)
    m.paste(alfa, (10, 10))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.paste((255, 255, 255, 255), (0, 0), ImageChops.offset(m, 0, 5))
    im.paste((58, 30, 104, 255), (0, 0), m)
    dentro = ImageChops.multiply(ImageChops.invert(ImageChops.offset(m, 0, 14)).filter(ImageFilter.GaussianBlur(7)), m)
    im.paste((24, 8, 52, 255), (0, 0), dentro)
    return im


def carta(nome, n, cor=None):
    w, h = CARTA
    im = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((PAD, PAD + 12, PAD + w, PAD + h + 12), 48, fill=120)
    im.paste((20, 0, 50, 255), (0, 0), m.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(3)).resize(im.size))
    im.paste((*(cor or NUM_CORES[n - 1]), 255), (PAD, PAD), _mascara(w, h, 48))
    im.paste((226, 218, 246, 255), (PAD + 14, PAD + 14), _mascara(w - 28, h - 28, 36))
    b = encaixe(nome)
    im.alpha_composite(b, ((im.width - b.width) // 2, (im.height - b.height) // 2))
    im.alpha_composite(bola(n, cor or NUM_CORES[n - 1], 116), (4, 4))
    return im


def selo_certo(tam=150):
    im = Image.new("RGBA", (tam * 2, tam * 2), (0, 0, 0, 0))
    d, t = ImageDraw.Draw(im), tam * 2
    d.ellipse((0, 0, t - 1, t - 1), fill=ROXO)
    d.ellipse((12, 8, t - 12, t - 20), fill="white")
    d.ellipse((26, 22, t - 26, t - 34), fill=VERDE)
    pts = [(t * .28, t * .48), (t * .43, t * .63), (t * .71, t * .33)]
    d.line(pts, fill="white", width=t // 9, joint="curve")
    for x, y in pts:
        d.ellipse((x - t / 18, y - t / 18, x + t / 18, y + t / 18), fill="white")
    return im.resize((tam, tam), Image.LANCZOS)


def pilula(texto, cor):
    f = fonte(88)
    w = int(f.getlength(texto)) + 96
    im = Image.new("RGBA", (w, 136), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 135), 66, fill=ROXO)
    d.rounded_rectangle((8, 8, w - 9, 121), 58, fill=cor)
    d.text((w / 2, 64), texto, font=f, fill="white", anchor="mm")
    return im.resize((w // 2, 68), Image.LANCZOS)


def suave(p):
    p = min(1, max(0, p))
    return p * p * (3 - 2 * p)


def centro(i):
    return XS[i] + CARTA[0] / 2, YC + CARTA[1] / 2


class Rodada:
    def __init__(self, r, n, t):
        self.t, self.n, self.r = t, n, r
        self.cor = CORES[(n - 1) % len(CORES)]
        self.ant = CORES[(n - 2) % len(CORES)] if n > 1 else (255, 200, 0)
        self.base = fundo(self.cor)
        d = ImageDraw.Draw(self.base, "RGBA")
        d.ellipse((ALVO[0] - 262, ALVO[1] - 232, ALVO[0] + 262, ALVO[1] + 232), fill=(255, 255, 255, 60))
        d.ellipse((ALVO[0] - 232, ALVO[1] - 204, ALVO[0] + 232, ALVO[1] + 204), fill=(255, 255, 255, 215))
        self.base.paste(m := mascote(2, 230), (1640, 60), m)
        selo = letreiro([("QUIZ GELEIA", "white")], 400, 44)
        self.base.paste(selo, (1640 + m.width // 2 - selo.width // 2, 300), selo)
        self.tit = [letreiro([("QUAL É A", "white")], 640, 108), letreiro([("SOMBRA?", (255, 225, 40))], 640, 138)]
        self.nivel = pilula(r["nivel"], NIVEL_COR[r["nivel"]])
        self.num = bola(n, self.cor, 150)
        self.certa = r["certa"] - 1
        self.nome = r["sombras"][self.certa]
        self.cartas = [carta(s, i + 1) for i, s in enumerate(r["sombras"])]
        self.boa = carta(self.nome, r["certa"], VERDE)
        self.obj = objeto(self.nome, MAIOR)
        self.obj1 = objeto(self.nome)
        self.cheio, self.vazio = trilho(False), trilho(True)
        self.masc, self.ok = mascote(1, 104), selo_certo()
        self.rotulo = letreiro([(r["nome"].upper() + "!", (255, 225, 40))], 500, 120)

    def onde(self, t):
        """Posição, tamanho e giro do objeto (1.0 = tamanho exato da sombra)."""
        T, (ax, ay) = self.t, ALVO
        fora = (ax, ay + math.sin(t * 2.4) * 8, MAIOR, math.sin(t * 1.9) * 3)
        if t < T["fim"]:
            return fora
        partes = []
        if T.get("erra"):
            partes.append((T["fim"], centro(self.r["erra"] - 1), True))
        partes.append((T["voa"], centro(self.certa), False))
        for ini, (cx, cy), volta in partes:
            p = (t - ini) / VOO
            if p < 0:
                break
            s = suave(p)
            if not volta or p < 1:
                x, y = ax + (cx - ax) * s, ay + (cy - ay) * s - math.sin(s * math.pi) * 70
                alvo = 1.0 if not volta else MAIOR
                return x, y, MAIOR + (alvo - MAIOR) * s + .12 * math.sin(s * math.pi), math.sin(s * math.pi * 2) * 9
            u = t - ini - VOO
            if u < .7:  # bate, treme e não entra
                return cx + math.sin(u * 42) * 16 * (1 - u / .7), cy - 14, MAIOR, math.sin(u * 30) * 7
            if u < .7 + RECUO:
                s = suave((u - .7) / RECUO)
                return cx + (ax - cx) * s, cy - 14 + (ay - cy + 14) * s, MAIOR, 0
        return fora

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 104, 104, elastico(t / .5))
        colar(q, self.tit[0], 400, 100, elastico((t - .1) / .5))
        colar(q, self.tit[1], 400, 236, elastico((t - .2) / .5))
        colar(q, self.nivel, 400, 372, elastico((t - .35) / .5))
        pouso = t - T["pousa"]
        for i, c in enumerate(self.cartas):
            e, (cx, cy) = elastico((t - T["cartas"][i]) / .45), centro(i)
            if t < T["pousa"]:
                cy += math.sin(t * 2.2 + i * 1.3) * 4 * max(0, min(1, (T["fim"] - t) * 3))
            elif i == self.certa:
                c, e = self.boa, 1 + .09 * math.exp(-pouso * 5) * math.cos(pouso * 16)
            else:
                e = 1 - .1 * suave(pouso / .3)
            colar(q, c, cx, cy, e)
        if pouso >= 0:
            veu = Image.new("L", (L, A), 0)
            dv = ImageDraw.Draw(veu)
            for i in range(3):
                if i != self.certa:
                    cx, cy = centro(i)
                    w, h = CARTA[0] * .45 + 2, CARTA[1] * .45 + 2
                    dv.rounded_rectangle((cx - w, cy - h, cx + w, cy + h), 44, fill=int(130 * suave(pouso / .3)))
            q.paste(self.cor, (0, 0), veu)
        self.barra(q, t)
        ent = elastico((t - .3) / .5)
        if ent > .02:
            x, y, s, g = self.onde(t)
            if pouso >= 0:  # encaixado: mesmo lugar e tamanho da sombra, junto com o pulinho da carta
                im, s = self.obj1, 1 + .09 * math.exp(-pouso * 5) * math.cos(pouso * 16)
                E.brilho(q, x, y, pouso / 1.1) if pouso < 1.1 else None
            else:
                im, s = self.obj, s / MAIOR * ent
            if abs(g) > .2:
                im = im.rotate(g, Image.BICUBIC, expand=True)
            colar(q, im, x, y, s)
        if pouso >= 0:
            cx, cy = centro(self.certa)
            colar(q, self.ok, cx + CARTA[0] / 2 - 26, cy - CARTA[1] / 2 + 22, elastico((pouso - .15) / .45))
            colar(q, self.rotulo, *ALVO, elastico((pouso - .2) / .5))
            confete(q, pouso, self.n)
        return transicao(q, self.ant, t)

    def barra(self, q, t):
        T = self.t
        x0, y0, x1, y1 = E.BARRA
        w, h = x1 - x0, y1 - y0
        if elastico((t - T["barra"] + .5) / .5) <= .05 or t > T["fim"] + .3:
            return
        d = ImageDraw.Draw(q)
        p = min(1, max(0, (t - T["barra"]) / T["tempo"]))
        d.rounded_rectangle((x0 - 12, y0 - 10, x1 + 12, y1 + 16), 44, fill=ROXO)
        d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), 40, fill="white")
        f = self.vazio.copy()
        if corte := int(w * p):
            f.paste(self.cheio.crop((0, 0, corte, h)), (0, 0))
        q.paste(f, (x0, y0), _mascara(w, h, h // 2))
        passo = t * 9 if 0 < p < 1 else 0
        colar(q, self.masc, x0 + 20 + (w - 40) * p, y1 - 44 - abs(math.sin(passo)) * 14, 1.0,
              1 + .07 * math.cos(passo * 2) if 0 < p < 1 else 1.0)
        falta = T["fim"] - t
        if 0 < falta <= 3:
            k = math.ceil(falta)
            colar(q, contagem(k), 1838, 985, 1 + .35 * max(0, falta - k + 1 - .7) / .3)


def carta_cor(nome, n, cor=None):
    """Carta do modo inverso: o objeto colorido, no lugar da sombra."""
    w, h = CARTA
    im = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((PAD, PAD + 12, PAD + w, PAD + h + 12), 48, fill=120)
    im.paste((20, 0, 50, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(10)))
    im.paste((*(cor or NUM_CORES[n - 1]), 255), (PAD, PAD), _mascara(w, h, 48))
    im.paste((255, 250, 236, 255), (PAD + 14, PAD + 14), _mascara(w - 28, h - 28, 36))
    o = objeto(nome)
    im.alpha_composite(o, ((im.width - o.width) // 2, (im.height - o.height) // 2))
    im.alpha_composite(bola(n, cor or NUM_CORES[n - 1], 116), (4, 4))
    return im


class RodadaInversa(Rodada):
    """A sombra fica em cima; o objeto certo sai da carta, voa e encaixa nela."""

    def __init__(self, r, n, t):
        super().__init__(r, n, t)
        self.tit = [letreiro([("DE QUEM É", "white")], 500, 92), letreiro([("A SOMBRA?", (255, 225, 40))], 540, 108)]
        self.buraco = encaixe(self.nome)
        self.cartas = [carta_cor(s, i + 1) for i, s in enumerate(r["sombras"])]
        self.boa = carta_cor(self.nome, r["certa"], VERDE)
        self.objs = [objeto(s) for s in r["sombras"]]
        self.rotulo = letreiro([(r["nome"].upper() + "!", (255, 225, 40))], 1100, 120)

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 104, 104, elastico(t / .5))
        colar(q, self.tit[0], 436, 100, elastico((t - .1) / .5))
        colar(q, self.tit[1], 420, 220, elastico((t - .2) / .5))
        colar(q, self.nivel, 420, 340, elastico((t - .35) / .5))
        pouso, (ax, ay) = t - T["pousa"], ALVO
        pulo = .09 * math.exp(-pouso * 5) * math.cos(pouso * 16) if pouso >= 0 else 0
        colar(q, self.buraco, ax, ay, elastico((t - .3) / .5) + pulo)
        for i, c in enumerate(self.cartas):
            e, (cx, cy) = elastico((t - T["cartas"][i]) / .45), centro(i)
            if t < T["fim"]:
                cy += math.sin(t * 2.2 + i * 1.3) * 4 * max(0, min(1, (T["fim"] - t) * 3))
            elif pouso >= 0:
                if i == self.certa:
                    c, e = self.boa, 1 + pulo
                else:
                    e = 1 - .22 * suave(pouso / .3)
            colar(q, c, cx, cy, e)
        self.barra(q, t)
        voos = [(T["fim"], self.r["erra"] - 1, True)] if T.get("erra") else []
        for ini, i, volta in voos + [(T["voa"], self.certa, False)]:
            u, (cx, cy) = t - ini, centro(i)
            if u < 0 or (volta and u >= VOO + .7 + RECUO) or (not volta and pouso >= 0):
                continue
            g = 0
            if u < VOO:
                s = suave(u / VOO)
                x, y, k, g = cx + (ax - cx) * s, cy + (ay - cy) * s, 1 + .14 * math.sin(s * math.pi), math.sin(s * math.pi * 2) * 9
            elif u < VOO + .7:  # bate, treme e não entra
                v = u - VOO
                x, y, k, g = ax + math.sin(v * 42) * 16 * (1 - v / .7), ay, 1, math.sin(v * 30) * 7
            else:
                s = suave((u - VOO - .7) / RECUO)
                x, y, k = ax + (cx - ax) * s, ay + (cy - ay) * s, 1
            im = self.objs[i].rotate(g, Image.BICUBIC, expand=True) if abs(g) > .2 else self.objs[i]
            colar(q, im, x, y, k)
        if pouso >= 0:
            if pouso < 1.1:
                E.brilho(q, ax, ay, pouso / 1.1)
            colar(q, self.obj1, ax, ay, 1 + pulo)
            cx, cy = centro(self.certa)
            colar(q, self.ok, cx + CARTA[0] / 2 - 26, cy - CARTA[1] / 2 + 22, elastico((pouso - .15) / .45))
            colar(q, self.rotulo, 960, 1010, elastico((pouso - .2) / .5))
            confete(q, pouso, self.n)
        return transicao(q, self.ant, t)


class Abertura:
    def __init__(self, r, t):
        self.base = fundo((255, 176, 0))
        tit = [letreiro([(r["titulo"][0], "white")], 1000, 150), letreiro([(r["titulo"][1], (255, 240, 70))], 1000, 190)]
        for im, y in zip(tit, (130, 310)):
            self.base.paste(im, (540 - im.width // 2, y - im.height // 2), im)
        inv = r.get("inverso")
        self.cartas = [(carta_cor if inv else carta)(s, i + 1) for i, s in enumerate(r["sombras"])]
        self.obj = encaixe(r["objeto"]) if inv else objeto(r["objeto"], 1.3)
        self.m = mascote(2, 250)

    def quadro(self, t):  # o 1º quadro já sai completo
        q = self.base.copy()
        for i, c in enumerate(self.cartas):
            cx, cy = centro(i)
            colar(q, c, cx, cy + 40 + math.sin(t * 2.6 + i * 1.3) * 8)
        colar(q, self.obj, 1330, 262 + math.sin(t * 3) * 10, 1 + .02 * math.sin(t * 5))
        colar(q, self.m, 1720, 330 - abs(math.sin(t * 4.5)) * 18, 1.0, 1 + .035 * math.sin(t * 9))
        return q


def planejar(r, tmp):
    """Mesmo contrato do quiz_escolha.planejar: (cenas, vozes, efeitos, marcas, duração)."""
    q = lambda s: math.ceil(s * FPS) / FPS  # noqa: E731
    falar = E.falar
    cenas, vozes, efs, marcas, t0 = [], [], [], [], 0.0

    def pedir(qual, cor):
        nonlocal t0
        if p := E.inscricao(r, qual, tmp, cor):
            c, vs, es = p
            cenas.append(c)
            vozes.extend((t0 + t, v) for t, v in vs)
            efs.extend((t0 + t, e) for t, e in es)
            t0 += c[4]

    v = falar(r["abertura"]["fala"], tmp, r)
    vozes.append((.25, v))
    dur = q(.25 + len(v) / SR + .4)
    cenas.append(["abertura", r["abertura"], 0, {}, dur])
    t0 += dur
    pedir("abertura", (255, 176, 0))
    for n, rd in enumerate(r["rodadas"], 1):
        T = {"tempo": rd.get("tempo", 5)}
        efs += [(t0, "vum"), (t0 + .3, "pop")]
        v = falar(rd["fala"], tmp, r)
        vozes.append((t0 + .35, v))
        T["cartas"] = [.8 + .3 * i for i in range(3)]
        efs += [(t0 + t, "pop") for t in T["cartas"]]
        T["barra"] = max(1.9, .35 + len(v) / SR + .1)
        for k in range(int(T["tempo"] * 2)):
            falta = T["tempo"] - k / 2
            if falta > 3:
                efs.append((t0 + T["barra"] + k / 2, "tique"))
            elif falta == int(falta):
                efs.append((t0 + T["barra"] + k / 2, "tique3"))
        T["fim"] = T["voa"] = T["barra"] + T["tempo"]
        efs.append((t0 + T["fim"], "vum"))
        if rd.get("erra"):
            T["erra"] = True
            T["voa"] = T["fim"] + VOO + .7 + RECUO
            efs += [(t0 + T["fim"] + VOO, "boing"), (t0 + T["voa"], "vum")]
            vozes.append((t0 + T["fim"] + VOO + .05, falar("Ih, não é essa!" if r.get("inverso") else "Ih, aqui não coube!", tmp, r)))
        T["pousa"] = T["voa"] + VOO
        efs += [(t0 + T["pousa"], "pop"), (t0 + T["pousa"] + .05, "tcharam")]
        v = falar(rd["acerto"], tmp, r)
        vozes.append((t0 + T["pousa"] + .2, v))
        dur = q(T["pousa"] + max(1.9, .2 + len(v) / SR + .5))
        marcas.append((t0, rd["nome"]))
        cenas.append(["rodada", rd, n, T, dur])
        t0 += dur
    pedir("final", CORES[(len(r["rodadas"]) - 1) % len(CORES)])
    v = falar(r["final"]["fala"], tmp, r)
    vozes.append((t0 + .4, v))
    efs.append((t0, "tcharam"))
    dur = q(max(8, len(v) / SR + 3))
    cenas.append(["final", r["final"], len(r["rodadas"]), {"ant": E.AMARELO} if r.get("inscricao") is not False else {}, dur])
    return cenas, vozes, efs, marcas, t0 + dur


def renderizar(arq, saida=None):
    """Usa a montagem do quiz_escolha com as cenas e os tempos deste arquivo, e devolve tudo como estava no fim."""
    inv = json.loads(Path(arq).read_text(encoding="utf-8")).get("inverso")
    troca = {"planejar": planejar, "Rodada": RodadaInversa if inv else Rodada, "Abertura": Abertura}
    antes = {k: getattr(E, k) for k in troca}
    try:
        for k, f in troca.items():
            setattr(E, k, f)
        return E.renderizar(arq, saida)
    finally:
        for k, f in antes.items():
            setattr(E, k, f)


if __name__ == "__main__":
    renderizar(*sys.argv[1:3])
