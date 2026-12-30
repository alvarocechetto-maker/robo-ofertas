#!/usr/bin/env python3
"""Vídeo horizontal (TV) "O que sumiu?" do canal Quiz Geleia: jogo da memória. Os objetos aparecem na prateleira,
a cortina fecha, um deles some, e a criança escolhe qual foi (1, 2 ou 3).

Roteiro em estudio/quiz-geleia/roteiros/<slug>.json com "modelo": "quiz-sumiu" e "status": "novo".
Quem chama é o render_short.py (GitHub Actions). Para conferir o visual sem rede:
  QUIZ_SEM_VOZ=1 python estudio/quiz_sumiu.py <roteiro.json> [saida_dir]

Desenho, som, voz e montagem vêm do quiz_escolha.py e do quiz_sombra.py. Usa os objetos de quiz-geleia/sombras/, sem imagem nova.
Campos do roteiro (além de titulo, descricao, tags, voz, ritmo, tom):
  abertura {fala, titulo:[branco, amarelo], objetos:[nome x4], falta: 0..3}, final {fala, titulo, sub}
  rodadas [{nome, fala, mesa:[nomes], opcoes:[nome x3], certa:1|2|3, acerto, nivel, memoria?, tempo?, mistura?:[ordem nova]}]
    a opção certa tem de estar na mesa; as outras duas, não. mistura: os que ficam trocam de lugar atrás da cortina.
"""
import math
import sys
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter

import quiz_escolha as E
import quiz_sombra as S
from quiz_escolha import (CANAL, CORES, FPS, ROXO, SR, bola, colar, confete, elastico, fundo, letreiro, mascote, transicao,
                          _mascara)
from quiz_sombra import NIVEL_COR, NUM_CORES, VERDE, pilula, selo_certo, suave

MESA = (120, 196, 1800, 606)
CARTA = (420, 300)
XC, YC = (440, 960, 1480), 784
PAD = 40
VOO, CORTINA, ESCURO = .75, .4, .9
AMARELO = (255, 225, 40)


@lru_cache(None)
def objeto(nome, w, h):
    im = Image.open(CANAL / "sombras" / f"{nome}.png").convert("RGBA")
    k = min(w / im.width, h / im.height)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def caixa(w, h, cor, dentro, raio=46):
    im = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((PAD, PAD + 12, PAD + w, PAD + h + 12), raio, fill=120)
    im.paste((20, 0, 50, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(10)))
    im.paste((*cor, 255), (PAD, PAD), _mascara(w, h, raio))
    im.paste((*dentro, 255), (PAD + 12, PAD + 12), _mascara(w - 24, h - 24, raio - 10))
    return im


def opcao(nome, n, cor=None):
    im = caixa(*CARTA, cor or NUM_CORES[n - 1], (255, 250, 236))
    o = objeto(nome, 300, 232)
    im.alpha_composite(o, ((im.width - o.width) // 2, (im.height - o.height) // 2))
    im.alpha_composite(bola(n, cor or NUM_CORES[n - 1], 108), (2, 2))
    return im


def mesa():
    """Prateleira: parede clara e tábua de madeira embaixo."""
    w, h = MESA[2] - MESA[0], MESA[3] - MESA[1]
    im = caixa(w, h, (255, 255, 255), (255, 243, 214))
    d = ImageDraw.Draw(im)
    y = PAD + h - 74
    d.rounded_rectangle((PAD + 12, y, PAD + w - 12, PAD + h - 12), 30, fill=(214, 140, 72))
    d.rectangle((PAD + 12, y, PAD + w - 12, y + 26), fill=(240, 172, 98))
    return im


def cortina():
    w, h = MESA[2] - MESA[0], MESA[3] - MESA[1]
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for x in range(w):
        k = .5 + .5 * math.sin(x / w * 2 * math.pi * 14)
        d.line((x, 0, x, h), fill=(round(120 + 60 * k), round(40 + 40 * k), round(190 + 55 * k)))
    tit = letreiro([("SUMIU", "white"), ("UM!", AMARELO)], 1000, 170)
    im.paste(tit, (w // 2 - tit.width // 2 + 110, h // 2 - tit.height // 2), tit)
    m = mascote(2, 300)
    im.paste(m, (w // 2 - tit.width // 2 - m.width + 70, h // 2 - 150), m)
    return im


def lugares(n):
    w = MESA[2] - MESA[0] - 60
    return [MESA[0] + 30 + w * (i + .5) / n for i in range(n)]


BASE_OBJ = MESA[3] - 62  # pé dos objetos na tábua


class Rodada:
    barra_ = S.Rodada.barra

    def __init__(self, r, n, t):
        self.t, self.n, self.r = t, n, r
        self.cor = CORES[(n - 1) % len(CORES)]
        self.ant = CORES[(n - 2) % len(CORES)] if n > 1 else (255, 200, 0)
        self.base = fundo(self.cor)
        self.base.paste(m := mascote(2, 124), (1735, 22), m)
        selo = letreiro([("QUIZ GELEIA", "white")], 400, 34)
        self.base.paste(selo, (1803 - selo.width // 2, 146), selo)
        me = mesa()
        self.base.paste(me, (MESA[0] - PAD, MESA[1] - PAD), me)
        self.tit = letreiro([("O QUE", "white"), ("SUMIU?", AMARELO)], 1100, 128)
        self.nivel = pilula(r["nivel"], NIVEL_COR[r["nivel"]])
        self.num = bola(n, self.cor, 150)
        k = len(r["mesa"])
        self.xs = lugares(k)
        self.tam = (min(300, int(1620 / k) - 24), 288)
        self.objs = [objeto(o, *self.tam) for o in r["mesa"]]
        self.certa = r["certa"] - 1
        self.nome = r["opcoes"][self.certa]
        assert self.nome in r["mesa"] and sum(o in r["mesa"] for o in r["opcoes"]) == 1, r["nome"]
        self.falta = r["mesa"].index(self.nome)
        self.lugar = r.get("mistura") or list(range(k))  # lugar[i] = onde o objeto i fica depois da cortina
        assert sorted(self.lugar) == list(range(k)), r["nome"]
        self.cartas = [opcao(o, i + 1) for i, o in enumerate(r["opcoes"])]
        self.boa = opcao(self.nome, r["certa"], VERDE)
        self.cheio, self.vazio = E.trilho(False), E.trilho(True)
        self.masc, self.ok = mascote(1, 104), selo_certo()
        self.memo = letreiro([("GUARDE NA", "white"), ("MEMÓRIA!", AMARELO)], 1300, 130)
        self.olho = mascote(1, 250)
        self.inter = letreiro([("?", AMARELO)], 300, 210)
        self.pano, self.pano_m = cortina(), _mascara(MESA[2] - MESA[0], MESA[3] - MESA[1], 46)
        self.rotulo = letreiro([(r["nome"].upper() + "!", AMARELO)], 900, 120)

    def barra(self, q, t, ini, dur):
        guarda, self.t = self.t, {"barra": ini, "tempo": dur, "fim": ini + dur}
        self.barra_(q, t)
        self.t = guarda

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 104, 100, elastico(t / .5))
        colar(q, self.tit, 900, 100, elastico((t - .1) / .5))
        colar(q, self.nivel, 1500, 106, elastico((t - .3) / .5))
        depois = t > T["fecha"] + CORTINA + ESCURO / 2
        pouso = t - T["pousa"]
        for i, o in enumerate(self.objs):
            x = self.xs[self.lugar[i] if depois else i]
            y = BASE_OBJ - o.height / 2
            if i == self.falta and depois:
                if pouso >= 0:
                    if pouso < 1.1:
                        E.brilho(q, x, y, pouso / 1.1)
                    colar(q, o, x, y, 1 + .12 * math.exp(-pouso * 5) * math.cos(pouso * 16))
                elif t < T["fim"]:
                    colar(q, self.inter, x, (MESA[1] + BASE_OBJ) / 2 + 10, 1 + .07 * math.sin(t * 5))
                continue
            colar(q, o, x, y - abs(math.sin(t * 2.6 + i)) * 7, elastico((t - T["objs"][i]) / .45))
        self.fecha(q, t)
        if t < T["fecha"] + .2:
            e = elastico((t - T["objs"][-1] - .3) / .5) * (1 - suave((t - T["fecha"]) / .2))
            colar(q, self.memo, 1120, 790, e)
            colar(q, self.olho, 340, 780 - abs(math.sin(t * 4)) * 16, e, 1 + .03 * math.sin(t * 8))
            self.barra(q, t, T["mem"], T["dmem"])
        else:
            for i, c in enumerate(self.cartas):
                e = elastico((t - T["cartas"][i]) / .45)
                y = YC + math.sin(t * 2.2 + i * 1.3) * 4 * max(0, min(1, (T["fim"] - t) * 3))
                if pouso >= 0:
                    if i == self.certa:
                        c, e = self.boa, 1 + .08 * math.exp(-pouso * 5) * math.cos(pouso * 16)
                    else:
                        e = 1 - .22 * suave(pouso / .3)
                colar(q, c, XC[i], y, e)
            self.barra(q, t, T["barra"], T["tempo"])
        if 0 <= (p := (t - T["fim"]) / VOO) < 1:  # sai da carta e volta para a prateleira
            s, o = suave(p), self.objs[self.falta]
            x1, y1 = self.xs[self.lugar[self.falta]], BASE_OBJ - o.height / 2
            im = o.rotate(math.sin(s * math.pi * 2) * 10, Image.BICUBIC, expand=True)
            colar(q, im, XC[self.certa] + (x1 - XC[self.certa]) * s, YC + (y1 - YC) * s - math.sin(s * math.pi) * 60,
                  .8 + .2 * s + .15 * math.sin(s * math.pi))
        if pouso >= 0:
            colar(q, self.ok, XC[self.certa] + CARTA[0] / 2 - 14, YC - CARTA[1] / 2 + 14, elastico((pouso - .15) / .45))
            colar(q, self.rotulo, 960, 1000, elastico((pouso - .2) / .5))
            confete(q, pouso, self.n)
        return transicao(q, self.ant, t)

    def fecha(self, q, t):
        """A cortina desce, tudo muda atrás dela e ela sobe."""
        u = t - self.t["fecha"]
        if not 0 < u < 2 * CORTINA + ESCURO:
            return
        p = suave(u / CORTINA) if u < CORTINA + ESCURO else 1 - suave((u - CORTINA - ESCURO) / CORTINA)
        w, h = self.pano.size
        if (a := round(h * p)) > 2:
            q.paste(self.pano.crop((0, h - a, w, h)), (MESA[0], MESA[1]), self.pano_m.crop((0, 0, w, a)))


class Abertura:
    def __init__(self, r, t):
        self.base = fundo((255, 176, 0))
        me = mesa()
        self.base.paste(me, (MESA[0] - PAD, 420 - PAD), me)
        tit = letreiro([(r["titulo"][0], "white"), (r["titulo"][1], (255, 240, 70))], 1800, 210)
        self.base.paste(tit, (960 - tit.width // 2, 190 - tit.height // 2), tit)
        sub = letreiro([("JOGO DA MEMÓRIA", "white")], 1300, 104)
        self.base.paste(sub, (1060 - sub.width // 2, 955 - sub.height // 2), sub)
        self.objs = [objeto(o, 310, 300) for o in r["objetos"]]
        self.falta, self.xs = r["falta"], lugares(len(self.objs))
        self.inter, self.m = letreiro([("?", (255, 71, 126))], 400, 260), mascote(2, 250)

    def quadro(self, t):  # o 1º quadro já sai completo
        q = self.base.copy()
        pe = BASE_OBJ - MESA[1] + 420
        for i, o in enumerate(self.objs):
            if i == self.falta:
                colar(q, self.inter, self.xs[i], pe - 150, 1 + .07 * math.sin(t * 5))
            else:
                colar(q, o, self.xs[i], pe - o.height / 2 - abs(math.sin(t * 2.6 + i)) * 10)
        colar(q, self.m, 290, 935 - abs(math.sin(t * 4.5)) * 18, 1.0, 1 + .035 * math.sin(t * 9))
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

    def tiques(ini, dur):
        for k in range(int(dur * 2)):
            falta = dur - k / 2
            if falta > 3 or falta == int(falta):
                efs.append((t0 + ini + k / 2, "tique" if falta > 3 else "tique3"))

    v = falar(r["abertura"]["fala"], tmp, r)
    vozes.append((.25, v))
    dur = q(.25 + len(v) / SR + .4)
    cenas.append(["abertura", r["abertura"], 0, {}, dur])
    t0 += dur
    pedir("abertura", (255, 176, 0))
    for n, rd in enumerate(r["rodadas"], 1):
        k = len(rd["mesa"])
        T = {"tempo": rd.get("tempo", 5), "dmem": rd.get("memoria", k + 1), "objs": [.5 + .2 * i for i in range(k)]}
        efs += [(t0, "vum")] + [(t0 + t, "pop") for t in T["objs"]]
        v = falar(rd["fala"], tmp, r)
        vozes.append((t0 + .35, v))
        T["mem"] = max(T["objs"][-1] + .5, .35 + len(v) / SR + .1)
        tiques(T["mem"], T["dmem"])
        T["fecha"] = T["mem"] + T["dmem"] + .1
        aberta = T["fecha"] + 2 * CORTINA + ESCURO
        efs += [(t0 + T["fecha"], "vum"), (t0 + T["fecha"] + CORTINA, "boing"), (t0 + aberta - CORTINA, "vum")]
        v = falar(rd.get("pergunta", "Sumiu um! O que sumiu?"), tmp, r)
        vozes.append((t0 + T["fecha"] + .3, v))
        T["cartas"] = [aberta + .1 + .25 * i for i in range(3)]
        efs += [(t0 + t, "pop") for t in T["cartas"]]
        T["barra"] = max(T["cartas"][-1] + .5, T["fecha"] + .3 + len(v) / SR + .1)
        tiques(T["barra"], T["tempo"])
        T["fim"] = T["barra"] + T["tempo"]
        T["pousa"] = T["fim"] + VOO
        efs += [(t0 + T["fim"], "vum"), (t0 + T["pousa"], "pop"), (t0 + T["pousa"] + .05, "tcharam")]
        v = falar(rd["acerto"], tmp, r)
        vozes.append((t0 + T["pousa"] + .2, v))
        dur = q(T["pousa"] + max(2.2, .2 + len(v) / SR + .5))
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
    troca = {"planejar": planejar, "Rodada": Rodada, "Abertura": Abertura}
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
