#!/usr/bin/env python3
"""Vídeo horizontal (TV) "Escolha seu..." do canal Quiz Geleia: 3 cartas por rodada, sem resposta certa.

Roteiro em estudio/quiz-geleia/roteiros/<slug>.json com "modelo": "quiz-escolha" e "status": "novo".
Quem chama é o render_short.py (GitHub Actions). Para conferir o visual sem rede:
  QUIZ_SEM_VOZ=1 python estudio/quiz_escolha.py <roteiro.json> [saida_dir]

Tudo aqui é próprio: música e efeitos sintetizados, cartas em quiz-geleia/cartas/, mascote em quiz-geleia/marca/.
Campos do roteiro:
  titulo, descricao, tags, voz, ritmo, tom
  abertura {fala, titulo, cartas:[arquivo x3]}, final {fala, titulo, sub}
  rodadas [{titulo:["ESCOLHA SEU","BELICHE"], fala, cartas:[[arquivo, nome, fala?] x3], tempo, reacao?,
            presentes?:[arquivo x3]}]  com "presentes", as cartas aparecem fechadas e só viram depois do tempo
  inscricao (opcional): false tira o pedido de inscrição; {"abertura": fala, "final": fala} troca as falas.
            Sem o campo, a cena entra sozinha depois da abertura e antes do final. Não repita o pedido na fala final.
  crf (padrão 25): suba nos vídeos longos, o arquivo precisa ficar abaixo de 90 MB (limite do GitHub e da yt-upload)
"""
import asyncio
import itertools
import json
import math
import os
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

AQUI = Path(__file__).resolve().parent
CANAL = AQUI / "quiz-geleia"
L, A, FPS, SR = 1920, 1080, 30, 44100
CARTA = (470, 700)
XS, YC = (195, 725, 1255), 205
BARRA = (195, 968, 1725, 1032)
ROXO = (58, 20, 110)
CORES = [(255, 92, 138), (32, 164, 243), (124, 77, 255), (255, 149, 0), (0, 184, 148), (240, 72, 72), (0, 150, 199)]
NUM_CORES = [(255, 71, 126), (20, 184, 120), (255, 145, 0)]


def sh(*a):
    subprocess.run([str(x) for x in a], check=True)


# ------------------------------------------------------------------ desenho
@lru_cache(None)
def fonte(tam):
    return ImageFont.truetype(str(CANAL / "fonte" / "LilitaOne-Regular.ttf"), tam)


def letreiro(linhas, larg, tam=128):
    """Uma linha com pedaços coloridos [(texto, cor)], letras gordas levemente tortas."""
    while True:
        f = fonte(tam)
        w = sum(f.getlength(t) for t, _ in linhas) + (len(linhas) - 1) * tam * .28
        if w <= larg - 40 or tam < 50:
            break
        tam -= 4
    img = Image.new("RGBA", (int(w) + 80, int(tam * 1.7)), (0, 0, 0, 0))
    esp = max(6, tam // 9)
    x, k, pos = 40.0, 0, []
    for t, cor in linhas:
        for ch in t:
            pos.append((ch, cor, x, (-1) ** k * tam * .025))
            x += f.getlength(ch)
            k += ch != " "
        x += tam * .28
    d = ImageDraw.Draw(img)
    base = tam * .25
    for ch, _, x, dy in pos:
        d.text((x, base + dy + tam * .07), ch, font=f, fill=ROXO, stroke_width=esp, stroke_fill=ROXO)
    for ch, _, x, dy in pos:
        d.text((x, base + dy), ch, font=f, fill=ROXO, stroke_width=esp, stroke_fill=ROXO)
    for ch, cor, x, dy in pos:
        d.text((x, base + dy), ch, font=f, fill=cor)
    return img


@lru_cache(None)
def mascote(n, h):
    im = Image.open(CANAL / "marca" / f"geleia-{n}.png").convert("RGBA")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def fundo(cor):
    """Cor lisa com raios suaves e bolinhas."""
    img = Image.new("RGB", (L, A), cor)
    d = ImageDraw.Draw(img)
    claro = tuple(min(255, int(c + (255 - c) * .13)) for c in cor)
    for k in range(0, 360, 24):
        a0, a1 = math.radians(k), math.radians(k + 12)
        d.polygon([(L / 2, 560), (L / 2 + 1500 * math.cos(a0), 560 + 1500 * math.sin(a0)),
                   (L / 2 + 1500 * math.cos(a1), 560 + 1500 * math.sin(a1))], fill=claro)
    img = img.filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(img)
    mais = tuple(min(255, int(c + (255 - c) * .28)) for c in cor)
    for i, (x, y, r) in enumerate([(80, 330, 26), (110, 620, 16), (60, 880, 34), (1850, 420, 18), (1810, 690, 30),
                                   (1868, 930, 20), (690, 940, 10), (1220, 190, 10)]):
        d.ellipse((x - r, y - r, x + r, y + r), fill=mais)
    return img


@lru_cache(None)
def _mascara(w, h, r):
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def bola(n, cor, tam):
    S = 2
    im = Image.new("RGBA", (tam * S, tam * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = tam * S
    d.ellipse((0, 0, t - 1, t - 1), fill=ROXO)
    d.ellipse((6 * S, 4 * S, t - 6 * S, t - 10 * S), fill=(255, 255, 255))
    d.ellipse((14 * S, 12 * S, t - 14 * S, t - 18 * S), fill=cor)
    d.text((t / 2, t / 2 - 3 * S), str(n), font=fonte(int(t * (.56 if len(str(n)) < 2 else .46))), fill="white",
           anchor="mm", stroke_width=3 * S, stroke_fill=ROXO)
    return im.resize((tam, tam), Image.LANCZOS)


PAD = 46  # folga em volta da carta para sombra e número


def carta(arq, nome, n):
    w, h = CARTA
    im = Image.new("RGBA", (w + 2 * PAD, h + 2 * PAD), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((PAD, PAD + 12, PAD + w, PAD + h + 12), 48, fill=120)
    im.paste((20, 0, 50, 255), (0, 0), m.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(3)).resize(im.size))
    im.paste((255, 255, 255, 255), (PAD, PAD), _mascara(w, h, 48))
    b = 12
    foto = Image.open(CANAL / "cartas" / f"{arq}.jpg").convert("RGB").resize((w - 2 * b, h - 2 * b), Image.LANCZOS)
    im.paste(foto, (PAD + b, PAD + b), _mascara(w - 2 * b, h - 2 * b, 38))
    if nome:
        cor = NUM_CORES[n - 1]
        tam = 58
        while fonte(tam).getlength(nome) > w - 110:
            tam -= 2
        lw = int(fonte(tam).getlength(nome)) + 64
        x0, y0 = PAD + (w - lw) // 2, PAD + h - 92
        faixa = Image.new("RGBA", (lw * 2, 80 * 2), (0, 0, 0, 0))
        dd = ImageDraw.Draw(faixa)
        dd.rounded_rectangle((0, 0, lw * 2 - 1, 159), 80, fill=ROXO)
        dd.rounded_rectangle((8, 8, lw * 2 - 9, 147), 72, fill=cor)
        dd.text((lw, 78), nome, font=fonte(tam * 2), fill="white", anchor="mm")
        faixa = faixa.resize((lw, 80), Image.LANCZOS)
        im.alpha_composite(faixa, (x0, y0))
    if n:
        im.alpha_composite(bola(n, NUM_CORES[n - 1], 128), (4, 4))
    return im


def elastico(t):
    """0 -> 1 com um pulinho no fim."""
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    return 1 - math.cos(t * math.pi * 2.2) * (1 - t) ** 2.2


def colar(q, im, cx, cy, esc=1.0, sx=None):
    if esc <= .02:
        return
    if esc != 1.0 or sx:
        im = im.resize((max(1, round(im.width * esc * (sx or 1))), max(1, round(im.height * esc / (sx or 1)))), Image.BILINEAR)
    q.paste(im, (round(cx - im.width / 2), round(cy - im.height / 2)), im)


def trilho(vazio):
    x0, y0, x1, y1 = BARRA
    w, h = x1 - x0, y1 - y0
    im = Image.new("RGB", (w * 2, h * 2), (92, 44, 160) if vazio else (255, 196, 0))
    d = ImageDraw.Draw(im)
    for k in range(-2, w * 2 // 60 + 2):
        d.polygon([(k * 60, h * 2), (k * 60 + 30, h * 2), (k * 60 + 30 + h, 0), (k * 60 + h, 0)],
                  fill=(108, 58, 180) if vazio else (255, 160, 0))
    return im.resize((w, h), Image.LANCZOS)


def confete(q, t, sem):
    r = np.random.default_rng(sem)
    d = ImageDraw.Draw(q)
    for k in range(70):
        x = r.uniform(0, L) + math.sin(t * 5 + k) * 20
        y = -60 + r.uniform(-250, 60) + t * r.uniform(650, 1150)
        s = r.uniform(9, 18)
        a = t * r.uniform(3, 9) + k
        c = [(255, 221, 51), (255, 92, 138), (90, 220, 255), (140, 255, 160), (255, 255, 255)][k % 5]
        pts = [(x + s * math.cos(a + j * math.pi / 2) * (1 if j % 2 else .6), y + s * math.sin(a + j * math.pi / 2)) for j in range(4)]
        d.polygon(pts, fill=c)


def transicao(q, ant, t, dur=.45):
    """A cena nova entra em círculo por cima da cor anterior."""
    if t >= dur or ant is None:
        return q
    r = (t / dur) ** 1.4 * 1150
    m = Image.new("L", (L // 2, A // 2), 0)
    ImageDraw.Draw(m).ellipse((L / 4 - r / 2, A / 4 - r / 2, L / 4 + r / 2, A / 4 + r / 2), fill=255)
    return Image.composite(q, Image.new("RGB", (L, A), ant), m.resize((L, A)))


VIRA = .5  # segundos que a carta leva para virar


def brilho(q, cx, cy, p):
    """Estrelinhas que saem de trás do presente quando ele abre."""
    d = ImageDraw.Draw(q)
    for k in range(18):
        a = k * math.pi / 9 + .2
        r = 230 + 260 * p + (k % 3) * 30
        x, y, s = cx + math.cos(a) * r * .85, cy + math.sin(a) * r * 1.1, (26 + k % 3 * 8) * (1 - p)
        d.polygon([(x + math.cos(j * math.pi / 4) * s * (1 if j % 2 == 0 else .38),
                    y + math.sin(j * math.pi / 4) * s * (1 if j % 2 == 0 else .38)) for j in range(8)],
                  fill=(255, 236, 90) if k % 2 else (255, 255, 255))


class Rodada:
    def __init__(self, r, n, t):
        self.t, self.n = t, n
        self.cor = CORES[(n - 1) % len(CORES)]
        self.ant = CORES[(n - 2) % len(CORES)] if n > 1 else (255, 200, 0)
        self.base = fundo(self.cor)
        self.base.paste(m := mascote(2, 124), (1735, 22), m)
        selo = letreiro([("QUIZ GELEIA", "white")], 400, 34)
        self.base.paste(selo, (1803 - selo.width // 2, 146), selo)
        self.tit = letreiro([(r["titulo"][0], "white"), (r["titulo"][1], (255, 225, 40))], 1500)
        self.num = bola(n, self.cor, 150)
        self.cartas = [carta(c[0], c[1], i + 1) for i, c in enumerate(r["cartas"])]
        self.fechadas = [carta(p, "", i + 1) for i, p in enumerate(r.get("presentes", []))]
        self.cheio, self.vazio = trilho(False), trilho(True)
        self.masc = mascote(1, 118)

    def quadro(self, t):
        q, T = self.base.copy(), self.t
        colar(q, self.num, 100, 102, elastico(t / .5))
        colar(q, self.tit, 960, 104, elastico((t - .1) / .5))
        fim = t - T["fim"]
        for i, c in enumerate(self.cartas):
            e = elastico((t - T["cartas"][i]) / .45)
            fala = (t - T["cartas"][i]) / max(.5, T["dcartas"][i])
            dy = math.sin(t * 2.2 + i * 1.3) * 5
            if .45 < t - T["cartas"][i] and fala < 1:
                e = 1.0
            if 0 < fim < .6:
                dy -= abs(math.sin(fim / .6 * math.pi)) * 34
            cx, cy = XS[i] + CARTA[0] / 2, YC + CARTA[1] / 2 + dy
            if self.fechadas:
                v = (t - T["abre"][i]) / VIRA
                if v < .5:
                    c = self.fechadas[i]
                    if T["fim"] - 3 < t < T["abre"][i]:  # o presente treme antes de abrir
                        cx += math.sin(t * 34 + i * 2) * 5
                if 0 < v < 1:
                    larg = max(.04, abs(math.cos(v * math.pi)))
                    c = c.resize((max(2, round(c.width * larg)), c.height), Image.BILINEAR)
                    e = 1 + .1 * math.sin(v * math.pi)
                if 0 < v < 2.2:
                    brilho(q, cx, cy, v / 2.2)
            colar(q, c, cx, cy, e)
        x0, y0, x1, y1 = BARRA
        w, h = x1 - x0, y1 - y0
        ap = elastico((t - T["barra"] + .5) / .5)
        if ap > .05:
            d = ImageDraw.Draw(q)
            p = min(1, max(0, (t - T["barra"]) / T["tempo"]))
            d.rounded_rectangle((x0 - 12, y0 - 10, x1 + 12, y1 + 16), 44, fill=ROXO)
            d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), 40, fill="white")
            f = self.vazio.copy()
            corte = int(w * p)
            if corte:
                f.paste(self.cheio.crop((0, 0, corte, h)), (0, 0))
            q.paste(f, (x0, y0), _mascara(w, h, h // 2))
            passo = t * 9 if 0 < p < 1 else 0
            pulo = abs(math.sin(passo)) * 16
            sx = 1 + .07 * math.cos(passo * 2) if 0 < p < 1 else 1.0
            colar(q, self.masc, x0 + 20 + (w - 40) * p, y1 - 50 - pulo, 1.0, sx)
            falta = T["barra"] + T["tempo"] - t
            if 0 < falta <= 3:
                k = math.ceil(falta)
                colar(q, contagem(k), 1838, 985, 1 + .35 * max(0, falta - k + 1 - .7) / .3)
        festa = t - T["abre"][-1] - VIRA / 2 if self.fechadas else fim
        if festa > 0:
            confete(q, festa, self.n)
        return transicao(q, self.ant, t)


@lru_cache(None)
def contagem(k):
    return bola(k, (240, 60, 60), 128)


class Abertura:
    def __init__(self, r, t):
        self.t = t
        self.base = fundo((255, 176, 0))
        self.tit = letreiro([(r["titulo"], "white")], 1840, 170)
        self.cartas = [carta(c, "", i + 1) for i, c in enumerate(r["cartas"])]
        self.m = mascote(2, 330)
        self.marca = letreiro([("QUIZ", "white"), ("GELEIA", (255, 120, 180))], 800, 100)

    def quadro(self, t):  # o 1º quadro já sai completo: ele vira a miniatura enquanto não houver capa própria
        q = self.base.copy()
        for i, c in enumerate(self.cartas):
            colar(q, c, (330, 960, 1590)[i], 590 + math.sin(t * 2.6 + i * 1.3) * 9, .98 if i != 1 else 1.0)
        colar(q, self.tit, 960, 110, 1 + .02 * math.sin(t * 5))
        s = 1 + .035 * math.sin(t * 9)
        colar(q, self.m, 640, 905 - abs(math.sin(t * 4.5)) * 18, 1.0, s)
        colar(q, self.marca, 1170, 985)
        return q


PUNHO = 304  # em mao-gigante.png: à esquerda daqui é só braço, que pode esticar
AMARELO = (255, 200, 0)


@lru_cache(None)
def geleia_sem_braco(h):
    """A Geleia sem o bracinho da direita, que dá lugar ao braço gigante."""
    im = mascote(1, h).copy()
    e = h / 450
    borda = [(438, 180), (441, 200), (447, 230), (458, 294), (560, 294), (560, 180)]
    furo = Image.new("L", im.size, 0)
    ImageDraw.Draw(furo).polygon([(x * e, y * e) for x, y in borda], fill=255)
    im.putalpha(ImageChops.subtract(im.getchannel("A"), furo.filter(ImageFilter.GaussianBlur(1.5))))
    return im


def braco(comp):
    """Mão gigante apontando para a direita, com o braço esticado até o comprimento pedido."""
    m = Image.open(CANAL / "marca" / "mao-gigante.png").convert("RGBA") if not hasattr(braco, "im") else braco.im
    braco.im = m
    mao = m.width - PUNHO
    est = max(20, round(comp) - mao)
    im = Image.new("RGBA", (est + mao, m.height), (0, 0, 0, 0))
    im.paste(m.crop((0, 0, PUNHO, m.height)).resize((est, m.height), Image.BILINEAR), (0, 0))
    im.paste(m.crop((PUNHO, 0, m.width, m.height)), (est, 0))
    return im


def botao(texto, cor, larg=700, alt=210):
    im = Image.new("RGBA", (larg + 40, alt + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 24, larg + 32, alt + 46), 64, fill=ROXO)
    d.rounded_rectangle((8, 4, larg + 32, alt + 26), 64, fill="white")
    d.rounded_rectangle((22, 18, larg + 18, alt + 12), 52, fill=cor)
    tam = 112
    while fonte(tam).getlength(texto) > larg - 80:
        tam -= 2
    d.text((im.width / 2, alt / 2 + 14), texto, font=fonte(tam), fill="white", anchor="mm")
    return im


class Inscricao:
    """A Geleia estica um braço enorme e cutuca o botão de inscrição várias vezes."""

    def __init__(self, r, t, cor_ant):
        self.t, self.ant = t, cor_ant
        self.base = fundo(AMARELO)
        self.tit = letreiro([("SE INSCREVA", "white"), ("NO CANAL!", (255, 120, 180))], 1800, 170)
        self.m = geleia_sem_braco(540)
        import botao_inscricao as B  # botão padrão do YouTube: vermelho até o último toque, depois INSCRITO com sininho
        self.bot, self.feito = B.quadro(.45, 760), B.quadro(9, 760)

    def quadro(self, t):
        q = self.base.copy()
        colar(q, self.tit, 960, 120, elastico((t - .05) / .5) * (1 + .02 * math.sin(t * 6)))
        toque = min((abs(t - c) for c in self.t["toques"]), default=9)
        aperta = max(0, 1 - toque / .16)  # 1 no instante em que o dedo encosta
        bx, by = 1490, 610
        if aperta > 0:  # raios em volta do botão
            d = ImageDraw.Draw(q)
            for k in range(20):
                a = k * math.pi / 10
                x, y = math.cos(a), math.sin(a)
                d.line((bx + x * 370, by + y * 175, bx + x * (400 + 70 * aperta), by + y * (205 + 90 * aperta)), fill="white", width=16)
        colar(q, self.feito if self.t["toques"] and t >= self.t["toques"][-1] else self.bot, bx + aperta * 14, by + aperta * 10, elastico((t - .25) / .5) * (1 + .03 * math.sin(t * 5) - .1 * aperta))
        # o braço nasce atrás do corpo, cresce de uma vez e fica indo e vindo
        ini, ponta = 420, 1215
        chega = elastico((t - .75) / .6)
        volta = 1 - aperta if t > self.t["toques"][0] - .2 else 1
        comp = (ponta - ini - 250 * volta - 30 * math.sin(t * 7) * volta) * min(1.12, chega)
        if chega > .05:
            b = braco(max(comp, 500 * min(1, chega)))
            if chega < .5:
                b = b.resize((max(2, round(b.width * chega * 2)), max(2, round(b.height * chega * 2))), Image.BILINEAR)
            q.paste(b, (ini, round(by + 20 - b.height * .545 + 26 * (1 - aperta) * math.sin(t * 7))), b)
        pulo = abs(math.sin(t * 5)) * 22
        colar(q, self.m, 310 + 26 * aperta, 690 - pulo, elastico(t / .5), 1 + .05 * aperta + .03 * math.sin(t * 10))
        return transicao(q, self.ant, t)


FALAS_INSCRICAO = {
    "abertura": "Mas antes, se inscreva no canal! O botão é esse aqui, ó! Aperta, aperta, aperta!",
    "final": "Gostou da brincadeira? Então se inscreva no Quiz Geleia! É esse botão aqui, ó! Aperta, aperta, aperta! "
             "Se precisar, chame um adulto para ajudar.",
}


def inscricao(r, qual, tmp, cor_ant):
    """Cena do pedido de inscrição ("abertura" ou "final"). Devolve (cena, vozes, efeitos), com tempos contados do começo
    da cena, ou None se o roteiro tiver "inscricao": false. Serve para os outros geradores do canal."""
    op = r.get("inscricao", {})
    if op is False:
        return None
    v = falar(op.get(qual) or FALAS_INSCRICAO[qual], tmp, r)
    dur = math.ceil((.35 + len(v) / SR + .6) * FPS) / FPS
    toques = [1.7 + .75 * k for k in range(99) if 1.7 + .75 * k < dur - .3]
    efs = [(0, "vum"), (.75, "vum")] + [(t, "boing") for t in toques]
    return ["inscricao", {"ant": cor_ant}, 0, {"toques": toques}, dur], [(.35, v)], efs


class Final:
    def __init__(self, r, t, cor_ant):
        self.t, self.ant = t, cor_ant
        self.base = fundo((124, 77, 255))
        self.tit = letreiro([(r["titulo"], (255, 225, 40))], 1700, 150)
        self.sub = letreiro([(r["sub"], "white")], 1600, 84)
        self.m = mascote(1, 560)

    def quadro(self, t):
        q = self.base.copy()
        colar(q, self.tit, 960, 130, elastico((t - .1) / .5))
        colar(q, self.m, 960, 545 - abs(math.sin(t * 4)) * 26, elastico((t - .2) / .5), 1 + .03 * math.sin(t * 8))
        colar(q, self.sub, 960, 950, elastico((t - .6) / .5))
        confete(q, t * .8, 99)
        return transicao(q, self.ant, t)


# ------------------------------------------------------------------ som (tudo sintetizado aqui)
def nota(n):
    return 440 * 2 ** ((n - 69) / 12)


def _t(d):
    return np.arange(int(SR * d)) / SR


def _env(n, a, r):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), min(n, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def marimba(n, d=.5):
    t, f = _t(d), nota(n)
    return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 22)) * np.exp(-t * 7) * _env(len(t), .003, .05)


def corda(n, d=.7):
    """Ukulele simples: soma de harmônicos que apagam em ritmos diferentes."""
    t, f = _t(d), nota(n)
    return sum(np.sin(2 * np.pi * f * k * t) / k ** 1.3 * np.exp(-t * (4 + 2.2 * k)) for k in range(1, 7)) * _env(len(t), .002, .05)


def baixo(n, d=.45):
    t, f = _t(d), nota(n)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 4) * _env(len(t), .005, .08)


def chiado(d, corte, rng):
    x = rng.standard_normal(int(SR * d))
    return np.diff(x, prepend=0) if corte else np.convolve(x, np.ones(12) / 12, "same")


def varre(f0, f1, d):
    t = _t(d)
    return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR)


def soma(dst, x, seg, vol=1.0):
    i = int(seg * SR)
    if i < 0 or i >= len(dst):
        return
    x = x[:len(dst) - i]
    dst[i:i + len(x)] += x * vol


def musica(dur, sem):
    """Trilha alegre: 4 acordes, melodia sorteada de uma escala que não erra, muda de tom a cada 16 compassos."""
    rng = np.random.default_rng(sem)
    bpm = 118
    b = 60 / bpm
    out = np.zeros(int(SR * (dur + 2)))
    prog = [[(0, 4, 7), (-3, 0, 4), (5, 9, 12), (7, 11, 14)], [(0, 4, 7), (5, 9, 12), (-3, 0, 4), (7, 11, 14)]]
    penta = [0, 2, 4, 7, 9, 12, 14, 16]
    frase = None
    for comp in range(int(dur / (4 * b)) + 1):
        bloco = comp // 16
        tom = 60 + [0, 2, -3, 5][bloco % 4]
        ac = prog[bloco % 2][comp % 4]
        t0 = comp * 4 * b
        soma(out, baixo(tom - 24 + ac[0]), t0, .5)
        soma(out, baixo(tom - 24 + ac[0] + (7 if comp % 2 else 0)), t0 + 2 * b, .45)
        for k in (.5, 1.5, 2, 2.5, 3.5):
            for j, n in enumerate(ac):
                soma(out, corda(tom + n), t0 + k * b + j * .012, .085)
        if comp % 8 == 0 or frase is None:
            idx, frase = 3, []
            for c in range(4):
                for k in ([0, 1, 1.5, 2, 3] if c % 2 == 0 else [0, .5, 1, 2, 2.5]):
                    idx = int(np.clip(idx + rng.integers(-2, 3), 0, 7))
                    frase.append((c, k, penta[idx]))
        if comp % 16 >= 4 or bloco == 0:
            for c, k, n in frase:
                if c == comp % 4:
                    soma(out, marimba(tom + 12 + n), t0 + k * b, .16)
        for k in range(8):
            soma(out, chiado(.04, True, rng) * np.exp(-_t(.04) * 90), t0 + k * b / 2, .03 if k % 2 else .018)
        for k in (1, 3):
            soma(out, chiado(.09, False, rng) * np.exp(-_t(.09) * 45), t0 + k * b, .22)
        soma(out, varre(130, 48, .16) * np.exp(-_t(.16) * 16), t0, .45)
        soma(out, varre(130, 48, .16) * np.exp(-_t(.16) * 16), t0 + 2 * b, .4)
    return out[:int(SR * dur)]


def efeito(nome):
    rng = np.random.default_rng(5)
    if nome == "pop":
        return varre(320, 980, .11) * _env(int(SR * .11), .004, .06) * .5
    if nome == "boing":
        t = _t(.32)
        return np.sin(2 * np.pi * (260 * t + 9 * np.sin(2 * np.pi * 13 * t) / 13 + 190 * t * t)) * np.exp(-t * 9) * .5
    if nome == "vum":
        x = chiado(.5, False, rng)
        return x * np.sin(np.linspace(0, np.pi, len(x))) ** 2 * .5
    if nome == "tique":
        return np.sin(2 * np.pi * 1250 * _t(.05)) * np.exp(-_t(.05) * 60) * .28
    if nome == "tique3":
        return np.sin(2 * np.pi * 1700 * _t(.12)) * np.exp(-_t(.12) * 26) * .42
    out = np.zeros(int(SR * 1.3))  # "tcharam"
    for k, n in enumerate((72, 76, 79, 84, 88)):
        soma(out, marimba(n, .8), k * .07, .3)
    return out


# ------------------------------------------------------------------ voz
sys.path.insert(0, str(AQUI.parent / "bot"))
from pronuncia import falado  # noqa: E402


async def _fala(texto, mp3, r):
    import edge_tts
    dito = " ".join(falado(w) for w in texto.split())
    await edge_tts.Communicate(dito, r.get("voz", "pt-BR-FranciscaNeural"), rate=r.get("ritmo", "+6%"),
                               pitch=r.get("tom", "+18Hz")).save(str(mp3))


_VOZES = {}


def falar(texto, tmp, r):
    """Cada frase é falada uma vez só, mesmo que o plano seja refeito."""
    if texto not in _VOZES:
        _VOZES[texto] = _falar(texto, tmp, r)
    return _VOZES[texto]


def _falar(texto, tmp, r):
    """Voz em numpy, já sem o silêncio das pontas."""
    if os.environ.get("QUIZ_SEM_VOZ"):
        d = .25 + len(texto) * .062
        return np.sin(2 * np.pi * 220 * _t(d)) * .02
    nome = "%08x" % (sum((i + 1) * ord(c) for i, c in enumerate(texto)) & 0xffffffff)
    mp3, wav = tmp / f"v{nome}.mp3", tmp / f"v{nome}.wav"
    for k in range(6):
        try:
            asyncio.run(_fala(texto, mp3, r))
            if mp3.stat().st_size > 1000:
                break
        except Exception as e:  # noqa
            print("tts falhou, de novo:", e)
            import time
            time.sleep(2 * (k + 1))
    else:
        raise RuntimeError(f"edge-tts não respondeu: {texto}")
    sh("ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-ar", SR, "-ac", 1, wav)
    with wave.open(str(wav)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    forte = np.flatnonzero(np.abs(x) > .012)
    x = x[max(0, forte[0] - 800):forte[-1] + 2500]
    return x * (.75 / max(.1, np.abs(x).max()))


# ------------------------------------------------------------------ montagem
def cena(args):
    tipo, dados, n, t, dur, arq, crf = args
    if tipo == "abertura":
        c = Abertura(dados, t)
    elif tipo == "inscricao":
        c = Inscricao(dados, t, tuple(dados["ant"]))
    elif tipo == "final":
        c = Final(dados, t, tuple(t.get("ant") or CORES[(n - 1) % len(CORES)]))
    else:
        c = Rodada(dados, n, t)
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{A}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", str(crf), "-pix_fmt", "yuv420p",
                          "-g", "300", "-threads", "1", str(arq)], stdin=subprocess.PIPE)
    for k in range(round(dur * FPS)):
        p.stdin.write(c.quadro(k / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(f"ffmpeg falhou em {arq}")
    return str(arq)


def planejar(r, tmp):
    """Fala tudo, calcula os tempos e monta voz + efeitos. Devolve (cenas, voz, efeitos, marcas)."""
    q = lambda s: math.ceil(s * FPS) / FPS  # noqa: E731
    cenas, vozes, efs, marcas, t0 = [], [], [], [], 0.0
    v = falar(r["abertura"]["fala"], tmp, r)
    vozes.append((.25, v))
    dur = q(.25 + len(v) / SR + .4)
    cenas.append(["abertura", r["abertura"], 0, {}, dur])
    t0 += dur

    def pedir(qual, cor_ant):
        nonlocal t0
        x = inscricao(r, qual, tmp, cor_ant)
        if x:
            cenas.append(x[0])
            vozes.extend((t0 + t, v) for t, v in x[1])
            efs.extend((t0 + t, e) for t, e in x[2])
            t0 += x[0][4]
        return bool(x)

    pedir("abertura", (255, 176, 0))
    for n, rd in enumerate(r["rodadas"], 1):
        T = {"cartas": [], "dcartas": [], "tempo": rd.get("tempo", 6)}
        efs.append((t0, "vum"))
        v = falar(rd["fala"], tmp, r)
        vozes.append((t0 + .3, v))
        t = .3 + len(v) / SR + .15
        for i, c in enumerate(rd["cartas"]):
            num = ("Um", "Dois", "Três")[i]
            v = falar(f"{num}!" if rd.get("presentes") else c[2] if len(c) > 2 else f"{num}: {c[1].lower()}!", tmp, r)
            T["cartas"].append(t)
            T["dcartas"].append(len(v) / SR)
            efs.append((t0 + t, "pop"))
            vozes.append((t0 + t + .08, v))
            t += max(.75 if rd.get("presentes") else 1.0, len(v) / SR + .28)
        T["barra"] = t + .1
        for k in range(int(T["tempo"] * 2)):
            falta = T["tempo"] - k / 2
            if falta > 3:
                efs.append((t0 + T["barra"] + k / 2, "tique"))
            elif falta == int(falta):
                efs.append((t0 + T["barra"] + k / 2, "tique3"))
        T["fim"] = T["barra"] + T["tempo"]
        fala_fim = T["fim"] + .3
        if rd.get("presentes"):  # abre um por vez e diz o que tem dentro
            T["abre"], t = [], T["fim"] + .25
            for c in rd["cartas"]:
                v = falar(c[2] if len(c) > 2 else f"{c[1].capitalize()}!", tmp, r)
                T["abre"].append(t)
                efs += [(t0 + t, "vum"), (t0 + t + VIRA / 2, "pop")]
                vozes.append((t0 + t + VIRA * .7, v))
                t += max(1.5, VIRA * .7 + len(v) / SR + .3)
            efs.append((t0 + T["abre"][-1] + VIRA / 2, "tcharam"))
            fala_fim = t
        else:
            efs.append((t0 + T["fim"], "tcharam"))
        dur = fala_fim + .95
        if rd.get("reacao"):
            v = falar(rd["reacao"], tmp, r)
            vozes.append((t0 + fala_fim, v))
            dur = max(dur, fala_fim + len(v) / SR + .4)
        dur = q(dur)
        marcas.append((t0, " ".join(rd["titulo"])))
        cenas.append(["rodada", rd, n, T, dur])
        t0 += dur
    pediu = pedir("final", CORES[(len(r["rodadas"]) - 1) % len(CORES)])
    v = falar(r["final"]["fala"], tmp, r)
    vozes.append((t0 + .4, v))
    efs.append((t0, "tcharam"))
    dur = q(max(8, len(v) / SR + 3))
    cenas.append(["final", r["final"], len(r["rodadas"]), {"ant": AMARELO} if pediu else {}, dur])
    return cenas, vozes, efs, marcas, t0 + dur


PONTOS_CAPA = (.25, .5, .75)


def folga_capa(cenas, total):
    """Menor folga, em segundos, entre os pontos de capa e um quadro ruim (troca de cena, cartas entrando ou confete)."""
    pior = 99.0
    for p in PONTOS_CAPA:
        t0 = 0.0
        for tipo, _, _, T, dur in cenas:
            if t0 <= p * total < t0 + dur:
                t = p * total - t0
                pior = min(pior, min(t - T["barra"], T["fim"] - t) if tipo == "rodada" else -9)
                break
            t0 += dur
    return pior


def planejar_capas(r, tmp):
    """O canal não tem capa própria: o YouTube tira as opções de dentro do vídeo, por qualidade, sem ponto fixo.
    Por precaução, dá 1 s a mais a algumas rodadas para 25%, 50% e 75% não caírem em quadro vazio."""
    rds = r["rodadas"]
    quarto = [min(3, i * 4 // len(rds)) for i in range(len(rds))]
    ordem = [sum(q == k for q in quarto[:i]) for i, k in enumerate(quarto)]  # posição da rodada no seu quarto
    cenas, *_, total = planejar(r, tmp)
    maximo = min(max(4, len(rds) // 4), 12)
    melhor = None
    # só soma os segundos nas durações: rápido mesmo com 50 rodadas
    for extra in sorted(itertools.product(range(maximo + 1), repeat=4), key=sum):
        novas = []
        for c in cenas:
            mais = c[0] == "rodada" and ordem[c[2] - 1] < extra[quarto[c[2] - 1]]
            novas.append((c[0], c[1], c[2], {**c[3], "fim": c[3]["fim"] + 1}, c[4] + 1) if mais else c)
        folga = folga_capa(novas, total + sum(n[4] - c[4] for n, c in zip(novas, cenas)))
        if melhor is None or folga > melhor[0]:
            melhor = (folga, extra)
        if folga >= 1:
            break
    print("folga das capas:", round(melhor[0], 2), "s", flush=True)
    return planejar({**r, "rodadas": [{**rd, "tempo": rd.get("tempo", 6) + (o < melhor[1][k])}
                                      for rd, k, o in zip(rds, quarto, ordem)]}, tmp)


def renderizar(arq, saida=None):
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    slug = arq.stem
    saida = Path(saida) if saida else CANAL / "saida"
    tmp = saida / "_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    cenas, vozes, efs, marcas, dur = planejar_capas(r, tmp)
    print(slug, "duração", round(dur, 1), "s", len(cenas), "cenas", flush=True)

    n = int(SR * dur)
    voz, ef = np.zeros(n), np.zeros(n)
    for t, x in vozes:
        soma(voz, x, t)
    sons = {k: efeito(k) for k in ("pop", "vum", "boing", "tique", "tique3", "tcharam")}
    for t, k in efs:
        soma(ef, sons[k], t)
    # a música abaixa quando alguém fala
    passo = SR // 50
    nivel = np.array([np.abs(voz[i:i + passo]).max() > .02 for i in range(0, n, passo)], float)
    nivel = np.convolve(nivel, np.ones(15) / 15, "same")
    ganho = np.interp(np.arange(n), np.arange(len(nivel)) * passo, 1 - .6 * np.clip(nivel * 1.6, 0, 1))
    mix = voz + ef * .55 + musica(dur, sum(map(ord, slug)))[:n] * .42 * ganho
    fim = int(SR * 1.2)
    mix[-fim:] *= np.linspace(1, 0, fim)
    mix *= .9 / np.abs(mix).max()
    with wave.open(str(tmp / "som.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    with ProcessPoolExecutor(os.cpu_count()) as ex:
        feitos = list(ex.map(cena, [(*c, tmp / f"c{i:03d}.mp4", r.get("crf", 25)) for i, c in enumerate(cenas)]))
    (tmp / "lista.txt").write_text("".join(f"file '{Path(f).resolve()}'\n" for f in feitos))
    final = saida / f"{slug}.mp4"
    sh("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", 0, "-i", tmp / "lista.txt", "-i", tmp / "som.wav",
       "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "128k",
       "-ar", 44100, "-ac", 2, "-movflags", "+faststart", "-shortest", final)
    Abertura(r["abertura"], {}).quadro(0).resize((1280, 720), Image.LANCZOS).save(saida / f"{slug}_capa.jpg", quality=90)
    mm = lambda s: f"{int(s) // 60}:{int(s) % 60:02d}"  # noqa: E731
    meta = {"titulo": r["titulo"], "descricao": r.get("descricao", ""), "tags": r.get("tags", []), "duracao": round(dur, 2),
            "capitulos": [f"0:00 Começo"] + [f"{mm(t)} {x.capitalize()}" for t, x in marcas]}
    (saida / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])
    if saida == CANAL / "saida":
        r["status"] = "renderizado"
        arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return final


if __name__ == "__main__":
    renderizar(*sys.argv[1:3])
