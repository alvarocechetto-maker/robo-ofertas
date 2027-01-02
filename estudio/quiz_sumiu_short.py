#!/usr/bin/env python3
"""Short vertical do jogo "O que sumiu?" (Quiz Geleia): 3 rodadas dos episódios de TV, redesenhadas em pé (1080x1920), ~50 s.

Roteiro em estudio/quiz-geleia/roteiros/<slug>.json com "modelo": "quiz-sumiu-short" e "status": "novo".
  abertura {fala, titulo:[branco, amarelo], sub, objetos:[nome x4], falta: 0..3}
  rodadas  iguais às do quiz_sumiu.py (mesa, opcoes, certa, mistura, nome, acerto), com "memoria" e "tempo" em segundos
  pedido   fala do pedido de inscrição (cena final, com o botão padrão)
Para conferir o visual sem rede: QUIZ_SEM_VOZ=1 python estudio/quiz_sumiu_short.py <roteiro.json> [saida_dir]
Tudo que importa fica fora da coluna de botões do Shorts (direita) e da faixa do título (embaixo).
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import botao_inscricao as B
import quiz_escolha as E
import quiz_sombra as S
import quiz_sumiu as M
from quiz_escolha import CORES, FPS, ROXO, SR, bola, colar, confete, elastico, letreiro, mascote, _mascara
from quiz_sombra import NUM_CORES, VERDE, selo_certo, suave

L, A = 1080, 1920
X0, Y0, X1, Y1 = 40, 372, 1040, 1000           # prateleira
CARTA, XC, YC = (270, 262), (182, 478, 774), 1178
BARRA = (60, 1372, 900, 1432)
AMARELO = M.AMARELO
VOO, CORTINA, ESCURO = .6, .32, .6


def opcao(nome, n, cor=None):
    im = M.caixa(*CARTA, cor or NUM_CORES[n - 1], (255, 250, 236), 42)
    o = M.objeto(nome, 200, 200)
    im.alpha_composite(o, ((im.width - o.width) // 2 + 6, (im.height - o.height) // 2 + 6))
    im.alpha_composite(bola(n, cor or NUM_CORES[n - 1], 100), (4, 4))
    return im


def estante(andares):
    w, h = X1 - X0, Y1 - Y0
    im = M.caixa(w, h, (255, 255, 255), (255, 243, 214))
    d = ImageDraw.Draw(im)
    for k in range(andares):
        y = M.PAD + round(h * (k + 1) / andares) - 62
        x = M.PAD + 12
        if k == andares - 1:
            d.rounded_rectangle((x, y, M.PAD + w - 12, M.PAD + h - 12), 30, fill=(214, 140, 72))
        else:
            d.rectangle((x, y, M.PAD + w - 12, y + 42), fill=(214, 140, 72))
        d.rectangle((x, y, M.PAD + w - 12, y + 20), fill=(240, 172, 98))
    return im


def lugares(n):
    """Centro e pé de cada objeto: até 3 num andar só; 4 a 6 em dois andares."""
    and_ = 1 if n <= 3 else 2
    h, out = Y1 - Y0, []
    cima = n if and_ == 1 else n // 2
    for a, q in enumerate([cima] if and_ == 1 else [cima, n - cima]):
        for i in range(q):
            out.append((X0 + 30 + (X1 - X0 - 60) * (i + .5) / q, Y0 + round(h * (a + 1) / and_) - 52))
    return and_, out


def pano():
    w, h = X1 - X0, Y1 - Y0
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for x in range(w):
        k = .5 + .5 * math.sin(x / w * 2 * math.pi * 9)
        d.line((x, 0, x, h), fill=(round(120 + 60 * k), round(40 + 40 * k), round(190 + 55 * k)))
    t = letreiro([("SUMIU", "white"), ("UM!", AMARELO)], 940, 170)
    im.paste(t, (w // 2 - t.width // 2, h // 2 + 40), t)
    m = mascote(2, 290)
    im.paste(m, (w // 2 - m.width // 2, h // 2 - 250), m)
    return im


def barra(q, t, ini, dur, cheio, vazio, masc):
    x0, y0, x1, y1 = BARRA
    w, h = x1 - x0, y1 - y0
    if elastico((t - ini + .4) / .4) <= .05:
        return
    p = min(1, max(0, (t - ini) / dur))
    d = ImageDraw.Draw(q)
    d.rounded_rectangle((x0 - 12, y0 - 10, x1 + 12, y1 + 16), 42, fill=ROXO)
    d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), 38, fill="white")
    f = vazio.copy()
    if c := int(w * p):
        f.paste(cheio.crop((0, 0, c, h)), (0, 0))
    q.paste(f, (x0, y0), _mascara(w, h, h // 2))
    colar(q, masc, x0 + 20 + (w - 40) * p, y1 - 46 - (abs(math.sin(t * 9)) * 14 if 0 < p < 1 else 0))


class Rodada:
    def __init__(self, r, n, t):
        self.t, self.n = t, n
        self.cor = CORES[(n + 1) % len(CORES)]
        self.ant = CORES[n % len(CORES)] if n > 1 else (255, 176, 0)
        k = len(r["mesa"])
        and_, self.pos = lugares(k)
        self.base = E.fundo(self.cor)
        es = estante(and_)
        self.base.paste(es, (X0 - M.PAD, Y0 - M.PAD), es)
        self.tit = letreiro([("O QUE", "white"), ("SUMIU?", AMARELO)], 790, 126)
        self.num = bola(n, self.cor, 128)
        alto = (Y1 - Y0) // and_ - 90
        larg = [(X1 - X0 - 60) // (k if and_ == 1 else k // 2 if i < k // 2 else k - k // 2) - 26 for i in range(k)]
        self.objs = [M.objeto(o, min(330, larg[i]), min(400, alto)) for i, o in enumerate(r["mesa"])]
        self.certa = r["certa"] - 1
        self.nome = r["opcoes"][self.certa]
        assert self.nome in r["mesa"] and sum(o in r["mesa"] for o in r["opcoes"]) == 1, r["nome"]
        self.falta = r["mesa"].index(self.nome)
        self.lugar = r.get("mistura") or list(range(k))
        assert sorted(self.lugar) == list(range(k)), r["nome"]
        self.cartas = [opcao(o, i + 1) for i, o in enumerate(r["opcoes"])]
        self.boa = opcao(self.nome, r["certa"], VERDE)
        self.cheio, self.vazio, self.masc, self.ok = E.trilho(False), E.trilho(True), mascote(1, 96), selo_certo()
        self.memo = [letreiro([("GUARDE NA", "white")], 800, 118), letreiro([("MEMÓRIA!", AMARELO)], 800, 140)]
        self.inter = letreiro([("?", (255, 71, 126))], 320, 260)
        self.placa = [letreiro([(x, c)], 860, 130) for x, c in (("OLHE BEM!", "white"), ("CADÊ?", AMARELO), ("ACHOU!", (140, 255, 160)))] if k <= 3 else None
        self.pano, self.pano_m = pano(), _mascara(X1 - X0, Y1 - Y0, 46)
        self.rotulo = letreiro([(r["nome"].upper() + "!", AMARELO)], 820, 130)

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 104, 262, elastico(t / .4))
        colar(q, self.tit, 610, 262, elastico((t - .05) / .4))
        depois, pouso = t > T["fecha"] + CORTINA + ESCURO / 2, t - T["pousa"]
        if self.placa:  # com um andar só sobra parede em cima: a plaquinha ocupa o lugar
            colar(q, self.placa[2 if pouso >= 0 else 1 if depois else 0], 540, 520, elastico((t - .25) / .4) * (1 + .02 * math.sin(t * 6)))
        for i, o in enumerate(self.objs):
            x, pe = self.pos[self.lugar[i] if depois else i]
            y = pe - o.height / 2
            if i == self.falta and depois:
                if pouso >= 0:
                    if pouso < 1:
                        E.brilho(q, x, y, pouso)
                    colar(q, o, x, y, 1 + .12 * math.exp(-pouso * 5) * math.cos(pouso * 16))
                elif t < T["fim"]:
                    colar(q, self.inter, x, pe - 130, 1 + .07 * math.sin(t * 5))
                continue
            colar(q, o, x, y - abs(math.sin(t * 2.6 + i)) * 7, elastico((t - T["objs"][i]) / .4))
        u = t - T["fecha"]
        if 0 < u < 2 * CORTINA + ESCURO:
            p = suave(u / CORTINA) if u < CORTINA + ESCURO else 1 - suave((u - CORTINA - ESCURO) / CORTINA)
            w, h = self.pano.size
            if (a := round(h * p)) > 2:
                q.paste(self.pano.crop((0, h - a, w, h)), (X0, Y0), self.pano_m.crop((0, 0, w, a)))
        if t < T["fecha"] + .2:
            e = elastico((t - T["objs"][-1] - .2) / .4) * (1 - suave((t - T["fecha"]) / .2))
            colar(q, self.memo[0], 480, 1108, e)
            colar(q, self.memo[1], 480, 1244, e * (1 + .03 * math.sin(t * 7)))
            barra(q, t, T["mem"], T["dmem"], self.cheio, self.vazio, self.masc)
        else:
            for i, c in enumerate(self.cartas):
                e = elastico((t - T["cartas"][i]) / .4)
                if pouso >= 0:
                    if i == self.certa:
                        c, e = self.boa, 1 + .08 * math.exp(-pouso * 5) * math.cos(pouso * 16)
                    else:
                        e = 1 - .22 * suave(pouso / .3)
                colar(q, c, XC[i], YC, e)
            if pouso < 0:
                barra(q, t, T["barra"], T["tempo"], self.cheio, self.vazio, self.masc)
        if 0 <= (p := (t - T["fim"]) / VOO) < 1:
            s, o = suave(p), self.objs[self.falta]
            x1, pe = self.pos[self.lugar[self.falta]]
            y1 = pe - o.height / 2
            colar(q, o.rotate(math.sin(s * math.pi * 2) * 10, Image.BICUBIC, expand=True), XC[self.certa] + (x1 - XC[self.certa]) * s,
                  YC + (y1 - YC) * s - math.sin(s * math.pi) * 50, .7 + .3 * s)
        if pouso >= 0:
            colar(q, self.ok, XC[self.certa] + CARTA[0] / 2 - 20, YC - CARTA[1] / 2 + 16, elastico((pouso - .1) / .4))
            colar(q, self.rotulo, 480, 1410, elastico((pouso - .1) / .4))
            confete(q, pouso, self.n)
        return E.transicao(q, self.ant, t, .35)


class Abertura:
    """O 1º quadro já sai completo: vale como capa."""

    def __init__(self, r, t):
        and_, self.pos = lugares(4)
        self.base = E.fundo((255, 176, 0))
        es = estante(and_)
        self.base.paste(es, (X0 - M.PAD, Y0 - M.PAD), es)
        t1, t2 = letreiro([(r["titulo"][0], "white")], 1000, 130), letreiro([(r["titulo"][1], (255, 240, 70))], 1000, 150)
        self.base.paste(t1, (540 - t1.width // 2, 178 - t1.height // 2), t1)
        self.base.paste(t2, (540 - t2.width // 2, 302 - t2.height // 2), t2)
        self.sub = letreiro([(r["sub"][0], "white")], 860, 128), letreiro([(r["sub"][1], (255, 71, 126))], 860, 150)
        self.objs = [M.objeto(o, 300, (Y1 - Y0) // 2 - 84) for o in r["objetos"]]
        self.falta, self.inter, self.m = r["falta"], letreiro([("?", (255, 71, 126))], 400, 280), mascote(2, 260)

    def quadro(self, t):
        q = self.base.copy()
        for i, o in enumerate(self.objs):
            x, pe = self.pos[i]
            if i == self.falta:
                colar(q, self.inter, x, pe - 120, 1 + .08 * math.sin(t * 5))
            else:
                colar(q, o, x, pe - o.height / 2 - abs(math.sin(t * 2.6 + i)) * 10)
        colar(q, self.sub[0], 480, 1100)
        colar(q, self.sub[1], 480, 1240, 1 + .03 * math.sin(t * 7))
        colar(q, self.m, 480, 1445 - abs(math.sin(t * 4.5)) * 16)
        return q


class Inscricao:
    def __init__(self, r, t, cor_ant):
        self.t, self.ant = t, cor_ant
        self.base = E.fundo((124, 77, 255))
        self.tit = letreiro([("ACERTOU", "white")], 980, 170), letreiro([("AS TRÊS?", AMARELO)], 980, 190)
        self.m = mascote(1, 620)

    def quadro(self, t):
        q = self.base.copy()
        colar(q, self.tit[0], 540, 300, elastico((t - .05) / .4))
        colar(q, self.tit[1], 540, 480, elastico((t - .15) / .4))
        colar(q, self.m, 500, 860 - abs(math.sin(t * 4.5)) * 26, elastico((t - .1) / .4), 1 + .03 * math.sin(t * 9))
        if t >= self.t["bot"]:
            b = B.quadro(t - self.t["bot"], 720)
            q.paste(b, (round(500 - b.width / 2), round(1310 - b.height / 2)), b)
        confete(q, t * .8, 77)
        return E.transicao(q, self.ant, t, .35)


def planejar(r, tmp):
    q = lambda s: math.ceil(s * FPS) / FPS  # noqa: E731
    falar = E.falar
    cenas, vozes, efs, marcas, t0 = [], [], [], [], 0.0

    def tiques(ini, dur):
        for k in range(int(dur)):
            efs.append((t0 + ini + k, "tique" if dur - k > 3 else "tique3"))

    v = falar(r["abertura"]["fala"], tmp, r)
    vozes.append((.05, v))
    dur = q(.05 + len(v) / SR + .2)
    cenas.append(["abertura", r["abertura"], 0, {}, dur])
    t0 += dur
    for n, rd in enumerate(r["rodadas"], 1):
        k = len(rd["mesa"])
        T = {"tempo": rd.get("tempo", 3), "dmem": rd.get("memoria", k), "objs": [.3 + .12 * i for i in range(k)]}
        efs += [(t0, "vum")] + [(t0 + t, "pop") for t in T["objs"]]
        v = falar(rd["fala"], tmp, r)
        vozes.append((t0 + .25, v))
        T["mem"] = max(T["objs"][-1] + .35, .25 + len(v) / SR - .6)
        tiques(T["mem"], T["dmem"])
        T["fecha"] = T["mem"] + T["dmem"] + .05
        aberta = T["fecha"] + 2 * CORTINA + ESCURO
        efs += [(t0 + T["fecha"], "vum"), (t0 + T["fecha"] + CORTINA, "boing")]
        v = falar(rd.get("pergunta", "O que sumiu?"), tmp, r)
        vozes.append((t0 + T["fecha"] + .25, v))
        T["cartas"] = [aberta + .12 * i for i in range(3)]
        efs += [(t0 + t, "pop") for t in T["cartas"]]
        T["barra"] = max(T["cartas"][-1] + .3, T["fecha"] + .25 + len(v) / SR)
        tiques(T["barra"], T["tempo"])
        T["fim"] = T["barra"] + T["tempo"]
        T["pousa"] = T["fim"] + VOO
        efs += [(t0 + T["fim"], "vum"), (t0 + T["pousa"] + .02, "tcharam")]
        v = falar(rd["acerto"], tmp, r)
        vozes.append((t0 + T["fim"] + .3, v))
        dur = q(max(T["pousa"] + 1.3, T["fim"] + .3 + len(v) / SR + .2))
        marcas.append((t0, rd["nome"]))
        cenas.append(["rodada", rd, n, T, dur])
        t0 += dur
    v = falar(r["pedido"], tmp, r)
    vozes.append((t0 + .15, v))
    bot = .15 + len(v) / SR * .3
    efs += [(t0, "tcharam"), (t0 + bot + 1.15, "boing"), (t0 + bot + 1.8, "pop")]
    dur = q(max(bot + 2.9, .15 + len(v) / SR + .4))
    cenas.append(["inscricao", {"ant": CORES[(len(r["rodadas"]) + 1) % len(CORES)]}, 0, {"bot": bot}, dur])
    return cenas, vozes, efs, marcas, t0 + dur


def renderizar(arq, saida=None):
    troca = {"L": L, "A": A, "BARRA": BARRA, "planejar": planejar, "planejar_capas": planejar, "Rodada": Rodada, "Abertura": Abertura, "Inscricao": Inscricao}
    antes = {k: getattr(E, k) for k in troca}
    try:
        for k, f in troca.items():
            setattr(E, k, f)
        final = E.renderizar(arq, saida)
        import json
        r = json.loads(Path(arq).read_text(encoding="utf-8"))
        Abertura(r["abertura"], {}).quadro(0).save(Path(final).with_name(Path(arq).stem + "_capa.jpg"), quality=90)
        return final
    finally:
        for k, f in antes.items():
            setattr(E, k, f)


if __name__ == "__main__":
    renderizar(*sys.argv[1:3])
