#!/usr/bin/env python3
"""Vídeo horizontal (TV) "O que você acha?" do canal Quiz Geleia: pergunta de opinião na folha, 3 ideias desenhadas, todas valem.

É o quiz de folha e caneta do Refúgio de Louvor em versão infantil: a caneta grifa a pergunta, a criança pensa, a caneta
marca as TRÊS respostas e a Geleia pergunta o porquê. Canal infantil não tem comentários: a conversa é com quem está na sala.

Roteiro em estudio/quiz-geleia/roteiros/<slug>.json com "modelo": "quiz-opiniao" e "status": "novo".
Quem chama é o render_short.py (GitHub Actions). Para conferir o visual sem rede:
  QUIZ_SEM_VOZ=1 python estudio/quiz_opiniao.py <roteiro.json> [saida_dir]

Som, voz e montagem vêm do quiz_escolha.py. Desenhos em quiz-geleia/cartas/<nome>.jpg, quase quadrados (446 x 384).
Campos do roteiro (além de titulo, descricao, tags, voz, ritmo, tom):
  abertura {fala, titulo:[azul, rosa], cartas:[arquivo x3]}, final {fala, titulo, sub}
  rodadas [{tema, pergunta:[linha 1, linha 2?], fala, cartas:[[arquivo, rótulo, fala?] x3], porque, tempo?, conversa?}]
    rótulo aceita "\\n" para duas linhas. porque: fala que convida a contar o motivo. conversa: segundos livres para falar (5).
"""
import math
import sys
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter

import quiz_biblia as B
import quiz_escolha as E
from quiz_escolha import (A, CANAL, CORES, FPS, L, NUM_CORES, ROXO, SR, bola, colar, confete, contagem, elastico, fonte,
                          letreiro, mascote, transicao, trilho, _mascara)

AZUL, PAPEL, VERDE, ROSA = (30, 44, 120), (255, 251, 238), (22, 150, 78), (236, 58, 124)
FOTO = (446, 384)
CARTA = (470, 512)
XS, YC = (250, 782, 1314), 340
CENTRO = [x + CARTA[0] / 2 for x in XS]
PAD = 40
TEMAS = {"IMAGINAÇÃO": (124, 77, 255), "AMIZADE": (236, 58, 124), "FAMÍLIA": (240, 130, 0), "ESCOLA": (20, 130, 220),
         "BICHOS": (0, 150, 110), "SENTIMENTOS": (220, 70, 70)}
GRIFO, RISCO = .7, .35  # segundos da caneta para grifar a pergunta e para marcar cada resposta


def folha(cor):
    """Mesa colorida com uma folha de caderno pautada."""
    q = E.fundo(cor)
    s = Image.new("L", (L // 4, A // 4), 0)
    ImageDraw.Draw(s).rounded_rectangle((13, 10, L // 4 - 9, A // 4 - 3), 10, fill=110)
    q.paste((20, 0, 50), (0, 0), s.filter(ImageFilter.GaussianBlur(3)).resize((L, A)))
    f = Image.new("RGB", (L - 80, A - 50), PAPEL)
    d = ImageDraw.Draw(f)
    for y in range(66, f.height, 58):
        d.line((0, y, f.width, y), fill=(214, 230, 246), width=3)
    d.line((112, 0, 112, f.height), fill=(250, 178, 190), width=4)
    q.paste(f, (40, 22), _mascara(f.width, f.height, 36))
    d = ImageDraw.Draw(q)
    for y in range(90, A - 60, 150):
        d.ellipse((68, y, 104, y + 36), fill=tuple(int(c * .8) for c in cor))
    return q


def carta(arq, rotulo, n):
    """Foto colada na folha, com o rótulo embaixo."""
    w, h = CARTA[0], CARTA[1] if rotulo else FOTO[1] + 24
    im = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((PAD, PAD + 9, PAD + w, PAD + h + 9), 34, fill=100)
    im.paste((20, 0, 50, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(9)))
    im.paste((*NUM_CORES[n - 1], 255), (PAD, PAD), _mascara(w, h, 34))
    foto = Image.open(CANAL / "cartas" / f"{arq}.jpg").convert("RGB")
    k = max(FOTO[0] / foto.width, FOTO[1] / foto.height)
    foto = foto.resize((math.ceil(foto.width * k), math.ceil(foto.height * k)), Image.LANCZOS)
    x, y = (foto.width - FOTO[0]) // 2, (foto.height - FOTO[1]) // 5  # corta mais embaixo, para não perder as orelhas
    im.paste(foto.crop((x, y, x + FOTO[0], y + FOTO[1])), (PAD + 12, PAD + 12), _mascara(*FOTO, 24))
    if rotulo:
        ls = rotulo.split("\n")
        tam = 60 if len(ls) == 1 else 46
        while max(fonte(tam).getlength(s) for s in ls) > w - 36:
            tam -= 2
        yc = PAD + FOTO[1] + 12 + (h - FOTO[1] - 12) / 2
        for i, s in enumerate(ls):
            ImageDraw.Draw(im).text((im.width / 2, yc + (i - (len(ls) - 1) / 2) * tam * 1.02), s, font=fonte(tam), fill="white", anchor="mm")
    im.alpha_composite(bola(n, NUM_CORES[n - 1], 112), (2, 2))
    return im


@lru_cache(None)
def caneta():
    im, p = B._caneta()
    return im.resize((round(im.width * .62), round(im.height * .62)), Image.LANCZOS), (p[0] * .62, p[1] * .62)


def por_caneta(q, x, y):
    im, p = caneta()
    q.paste(im, (round(x - p[0]), round(y - p[1])), im)


def visto(i):
    """Pontos do visto da carta i, no canto de cima à direita."""
    x, y = XS[i] + CARTA[0] - 104, YC + 62
    return [(x, y), (x + 34, y + 40), (x + 104, y - 56)]


@lru_cache(None)
def mao(texto, tam, cor):
    f = B._fonte_mao(tam)
    im = Image.new("RGBA", (int(f.getlength(texto)) + 40, int(tam * 1.4)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, im.height / 2), texto, font=f, fill=cor, anchor="lm")
    return im


class Rodada:
    def __init__(self, r, n, t):
        self.t, self.n = t, n
        self.cor, self.ant = TEMAS[r["tema"]], tuple(t["ant"])
        self.base = folha(self.cor)
        d = ImageDraw.Draw(self.base)
        f = fonte(38)
        w = f.getlength(r["tema"]) + 56
        d.rounded_rectangle((L - 96 - w, 46, L - 96, 104), 29, fill=self.cor)
        d.text((L - 96 - w / 2, 74), r["tema"], font=f, fill="white", anchor="mm")
        self.num = bola(n, self.cor, 132)
        ls, tam = r["pergunta"], 92
        while max(fonte(tam).getlength(s) for s in ls) > 1360 or fonte(tam).getlength(ls[0]) > L - 96 - w - 330:
            tam -= 2
        self.perg = Image.new("RGBA", (L, 300), (0, 0, 0, 0))
        dp, self.linhas = ImageDraw.Draw(self.perg), []
        y = 94 if len(ls) > 1 else 150
        for s in ls:
            dp.text((300, y), s, font=fonte(tam), fill=AZUL, anchor="lm")
            self.linhas.append([(300, y + tam * .56), (300 + fonte(tam).getlength(s), y + tam * .53)])
            y += tam * 1.24
        self.cartas = [carta(c[0], c[1], i + 1) for i, c in enumerate(r["cartas"])]
        self.cheio, self.vazio = trilho(False), trilho(True)
        self.masc, self.fala = mascote(1, 112), mascote(2, 200)
        self.valem, self.conte = mao("Todas valem!", 104, VERDE), letreiro([("E POR QUÊ?", "white"), ("CONTE!", (255, 225, 40))], 1200, 92)

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 212, 122, elastico(t / .5))
        q.paste(self.perg, (0, 0), self.perg)
        d = ImageDraw.Draw(q)
        ponta, g = None, (t - T["grifo"]) / GRIFO  # a caneta grifa a pergunta
        for i, pts in enumerate(self.linhas):
            p = min(1, max(0, g * len(self.linhas) - i))
            if p > 0:
                u = B._traco(d, pts, B._suave(p), VERDE, 9)
                if g < 1.15:
                    ponta = u
        fim = t - T["fim"]
        for i, c in enumerate(self.cartas):
            dy = math.sin(t * 2.2 + i * 1.3) * 4 * max(0, min(1, -fim * 3))
            colar(q, c, CENTRO[i], YC + CARTA[1] / 2 + dy, elastico((t - T["cartas"][i]) / .45))
        if fim < .25:
            self.barra(q, t)
        else:
            colar(q, self.fala, 330, 958 - abs(math.sin(t * 5)) * 14, elastico((fim - .25) / .5) * .9, 1 + .03 * math.sin(t * 9))
            if t < T["porque"]:
                colar(q, self.valem, 1017, 962, elastico((fim - .3) / .5))
            else:
                colar(q, self.conte, 1017, 936, elastico((t - T["porque"]) / .5) * (1 + .015 * math.sin(t * 6)))
                p = (t - T["livre"]) / T["conversa"]
                if p > 0:  # bolinhas que se apagam enquanto a criança fala
                    d = ImageDraw.Draw(q)
                    for k in range(10):
                        x, cheia = 1017 + (k - 4.5) * 58, k >= p * 10
                        d.ellipse((x - 17, 1006, x + 17, 1040), fill=ROXO)
                        d.ellipse((x - 12, 1011, x + 12, 1035), fill=(255, 196, 0) if cheia else (226, 218, 240))
        if fim > 0:  # a caneta marca as três
            d = ImageDraw.Draw(q)
            for i in range(3):
                p = (fim - i * RISCO) / (RISCO * .85)
                if p > 0:
                    B._traco(d, visto(i), min(1, p), (255, 255, 255), 34)
                    u = B._traco(d, visto(i), min(1, p), VERDE, 20)
                    if p < 1.18:
                        ponta = u
            confete(q, fim, self.n)
        if ponta:
            por_caneta(q, *ponta)
        return transicao(q, self.ant, t)

    def barra(self, q, t):
        T, (x0, _, x1, _) = self.t, E.BARRA
        y0, y1 = 948, 1006
        w, h = x1 - x0 - 40, y1 - y0
        x0 += 40
        if t < T["barra"] - .3:
            return
        d = ImageDraw.Draw(q)
        p = min(1, max(0, (t - T["barra"]) / T["tempo"]))
        d.rounded_rectangle((x0 - 12, y0 - 10, x1 + 12, y1 + 16), 42, fill=ROXO)
        d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), 38, fill="white")
        f = self.vazio.crop((0, 0, w, h))
        if corte := int(w * p):
            f.paste(self.cheio.crop((0, 0, corte, h)), (0, 0))
        q.paste(f, (x0, y0), _mascara(w, h, h // 2))
        passo = t * 9 if 0 < p < 1 else 0
        colar(q, self.masc, x0 + 20 + (w - 40) * p, y1 - 48 - abs(math.sin(passo)) * 14, 1.0,
              1 + .07 * math.cos(passo * 2) if 0 < p < 1 else 1.0)
        falta = T["fim"] - t
        if 0 < falta <= 3:
            k = math.ceil(falta)
            colar(q, contagem(k), 1806, 976, .92 + .35 * max(0, falta - k + 1 - .7) / .3)


class Abertura:
    def __init__(self, r, t):
        self.base = folha((255, 150, 0))
        self.tit = [letreiro([(r["titulo"][0], "white")], 1560, 150), letreiro([(r["titulo"][1], (255, 225, 40))], 1560, 170)]
        self.cartas = [carta(c, "", i + 1) for i, c in enumerate(r["cartas"])]
        self.m = mascote(2, 250)
        self.marca = letreiro([("QUIZ", "white"), ("GELEIA", (255, 120, 180))], 800, 96)

    def quadro(self, t):  # o 1º quadro já sai completo: serve de capa
        q = self.base.copy()
        for i, c in enumerate(self.cartas):
            colar(q, c, CENTRO[i], 620 + math.sin(t * 2.6 + i * 1.3) * 8)
        for im, y in zip(self.tit, (122, 292)):
            colar(q, im, 1017, y, 1 + .015 * math.sin(t * 5 + y))
        colar(q, self.m, 480, 930 - abs(math.sin(t * 4.5)) * 16, .95, 1 + .035 * math.sin(t * 9))
        colar(q, self.marca, 1090, 962)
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
    pedir("abertura", (255, 150, 0))
    ant = E.AMARELO
    for n, rd in enumerate(r["rodadas"], 1):
        T = {"cartas": [], "tempo": rd.get("tempo", 6), "conversa": rd.get("conversa", 5), "grifo": .5, "ant": ant}
        ant = TEMAS[rd["tema"]]
        efs.append((t0, "vum"))
        v = falar(rd["fala"], tmp, r)
        vozes.append((t0 + .35, v))
        t = max(1.4, .35 + len(v) / SR + .2)
        for i, c in enumerate(rd["cartas"]):
            v = falar(c[2] if len(c) > 2 else f"{('Um', 'Dois', 'Três')[i]}: {c[1].replace(chr(10), ' ').lower()}!", tmp, r)
            T["cartas"].append(t)
            efs.append((t0 + t, "pop"))
            vozes.append((t0 + t + .08, v))
            t += max(1.0, len(v) / SR + .3)
        T["barra"] = t + .1
        for k in range(int(T["tempo"] * 2)):
            falta = T["tempo"] - k / 2
            if falta > 3:
                efs.append((t0 + T["barra"] + k / 2, "tique"))
            elif falta == int(falta):
                efs.append((t0 + T["barra"] + k / 2, "tique3"))
        T["fim"] = T["barra"] + T["tempo"]
        efs.append((t0 + T["fim"], "tcharam"))
        v = falar("Todas valem!", tmp, r)
        vozes.append((t0 + T["fim"] + .3, v))
        T["porque"] = T["fim"] + max(1.7, .3 + len(v) / SR + .35)
        efs.append((t0 + T["porque"], "pop"))
        v = falar(rd["porque"], tmp, r)
        vozes.append((t0 + T["porque"] + .1, v))
        T["livre"] = T["porque"] + .1 + len(v) / SR + .15
        dur = q(T["livre"] + T["conversa"] + .2)
        marcas.append((t0, " ".join(rd["pergunta"])))
        cenas.append(["rodada", rd, n, T, dur])
        t0 += dur
    pedir("final", ant)
    v = falar(r["final"]["fala"], tmp, r)
    vozes.append((t0 + .4, v))
    efs.append((t0, "tcharam"))
    dur = q(max(8, len(v) / SR + 3))
    cenas.append(["final", r["final"], len(r["rodadas"]), {"ant": E.AMARELO if r.get("inscricao") is not False else ant}, dur])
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
