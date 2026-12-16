#!/usr/bin/env python3
"""
Paz Diária - gerador de vídeos
Lê conteudo.csv e cria, para cada dia:
  saida/diaNN_manha.mp4  -> Short vertical 1080x1920 (card, ~12 s)
  saida/diaNN_noite.mp4  -> vídeo horizontal 1920x1080 (reflexão, ~40-60 s)
  saida/descricoes.md    -> títulos e descrições prontos para colar

Requisitos: Python 3, Pillow (pip install pillow) e ffmpeg instalado.

Uso:
  python3 gerar_paz_diaria.py            # todos os dias do CSV
  python3 gerar_paz_diaria.py --dia 3    # só o dia 3

Opcional:
  - coloque uma fonte serifada como fonte.ttf nesta pasta (ex.: Lora ou Playfair Display, gratuitas no Google Fonts)
  - coloque uma música livre de direitos como musica.mp3 nesta pasta (volume baixo é aplicado sozinho)
"""
import argparse
import csv
import math
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "saida")

BG = (8, 8, 8)
GOLD = (212, 175, 80)
GOLD_TOP = (240, 212, 128)
GOLD_BOT = (184, 138, 30)
TEXTO = (242, 238, 228)
MUTED = (150, 140, 115)

FONTES = [
    os.path.join(AQUI, "fonte.ttf"),
    "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/Library/Fonts/Georgia.ttf",
    "C:/Windows/Fonts/georgia.ttf",
    "C:/Windows/Fonts/times.ttf",
]
FONTES_SANS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/Library/Fonts/Arial.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def achar_fonte(lista):
    for caminho in lista:
        if os.path.exists(caminho):
            return caminho
    return None


FONTE = achar_fonte(FONTES)
FONTE_SANS = achar_fonte(FONTES_SANS) or FONTE


def fonte(tam, sans=False):
    caminho = FONTE_SANS if sans else FONTE
    if caminho:
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def quebrar(draw, texto, fnt, largura):
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = (atual + " " + palavra).strip()
        if draw.textlength(teste, font=fnt) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def centralizado(draw, texto, fnt, cx, y, cor, espaco=0):
    """Desenha texto centralizado com espaçamento entre letras (espaco)."""
    if espaco:
        larg = sum(draw.textlength(c, font=fnt) + espaco for c in texto) - espaco
        x = cx - larg / 2
        for c in texto:
            draw.text((x, y), c, font=fnt, fill=cor)
            x += draw.textlength(c, font=fnt) + espaco
    else:
        larg = draw.textlength(texto, font=fnt)
        draw.text((cx - larg / 2, y), texto, font=fnt, fill=cor)


def icone_sol(img, cx, hy, r):
    d = ImageDraw.Draw(img)
    mascara = Image.new("L", img.size, 0)
    ImageDraw.Draw(mascara).pieslice((cx - r, hy - r, cx + r, hy + r), 180, 360, fill=255)
    gradiente = Image.new("RGB", img.size, BG)
    gd = ImageDraw.Draw(gradiente)
    for i in range(int(r)):
        t = i / max(1, r - 1)
        cor = tuple(int(GOLD_TOP[k] * (1 - t) + GOLD_BOT[k] * t) for k in range(3))
        gd.line((cx - r, hy - r + i, cx + r, hy - r + i), fill=cor)
    img.paste(gradiente, (0, 0), mascara)
    esp = max(2, int(r * 0.05))
    d.rectangle((cx - int(r * 1.55), hy, cx + int(r * 1.55), hy + esp), fill=GOLD)


def criar_card(passagem, texto, destino):
    """Card vertical 1080x1920 (manhã)."""
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    centralizado(d, passagem, fonte(84), W / 2, 520, GOLD)
    d.rectangle((W / 2 - 60, 650, W / 2 + 60, 653), fill=GOLD)
    fnt = fonte(54)
    linhas = quebrar(d, texto, fnt, 840)
    y = 740
    for linha in linhas:
        centralizado(d, linha, fnt, W / 2, y, TEXTO)
        y += 84
    icone_sol(img, W // 2, 1630, 46)
    centralizado(d, "PAZ DIÁRIA", fonte(30, sans=True), W / 2, 1720, MUTED, espaco=10)
    img.save(destino)


def criar_slide(texto, passagem, destino, titulo=False):
    """Slide horizontal 1920x1080 (noite)."""
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    if titulo:
        centralizado(d, "REFLEXÃO DA NOITE", fonte(32, sans=True), W / 2, 330, MUTED, espaco=10)
        fnt = fonte(86)
        y = 420
        for linha in quebrar(d, texto, fnt, 1500):
            centralizado(d, linha, fnt, W / 2, y, TEXTO)
            y += 118
        centralizado(d, passagem, fonte(46), W / 2, y + 40, GOLD)
    else:
        fnt = fonte(58)
        linhas = quebrar(d, texto, fnt, 1400)
        altura = len(linhas) * 92
        y = (H - altura) / 2 - 20
        for linha in linhas:
            centralizado(d, linha, fnt, W / 2, y, TEXTO)
            y += 92
    centralizado(d, "PAZ DIÁRIA", fonte(26, sans=True), W / 2, 980, MUTED, espaco=8)
    img.save(destino)


def ffmpeg(*args):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *args]
    subprocess.run(cmd, check=True)


def png_para_mp4(png, duracao, destino, fade=0.8):
    ffmpeg(
        "-loop", "1", "-framerate", "30", "-t", f"{duracao}", "-i", png,
        "-vf", f"fade=t=in:st=0:d={fade},fade=t=out:st={duracao - fade}:d={fade},format=yuv420p",
        "-c:v", "libx264", "-r", "30", "-preset", "medium", "-crf", "20", destino,
    )


def com_musica(video, destino, duracao):
    musica = os.path.join(AQUI, "musica.mp3")
    if not os.path.exists(musica):
        shutil.move(video, destino)
        return
    ffmpeg(
        "-i", video, "-stream_loop", "-1", "-i", musica,
        "-filter_complex", f"[1:a]volume=0.18,afade=t=in:st=0:d=1.5,afade=t=out:st={duracao - 2}:d=2[a]",
        "-map", "0:v", "-map", "[a]", "-t", f"{duracao}",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", destino,
    )


def duracao_slide(texto):
    palavras = len(texto.split())
    return max(5.0, round(palavras / 2.4 + 2.0, 1))


def gerar_dia(linha, tmp):
    n = int(linha["dia"])
    tag = f"dia{n:02d}"
    passagem = linha["passagem"].strip()

    # manhã
    card_png = os.path.join(tmp, f"{tag}_card.png")
    criar_card(passagem, linha["card"].strip(), card_png)
    bruto = os.path.join(tmp, f"{tag}_manha_bruto.mp4")
    png_para_mp4(card_png, 12, bruto, fade=1.2)
    com_musica(bruto, os.path.join(SAIDA, f"{tag}_manha.mp4"), 12)

    # noite
    slides = [s.strip() for s in linha["slides_noite"].split("||") if s.strip()]
    segmentos = []
    p0 = os.path.join(tmp, f"{tag}_s0.png")
    criar_slide(linha["titulo_noite"].strip(), passagem, p0, titulo=True)
    m0 = os.path.join(tmp, f"{tag}_s0.mp4")
    png_para_mp4(p0, 4, m0)
    segmentos.append((m0, 4.0))
    for i, texto in enumerate(slides, start=1):
        p = os.path.join(tmp, f"{tag}_s{i}.png")
        criar_slide(texto, passagem, p)
        dur = duracao_slide(texto)
        m = os.path.join(tmp, f"{tag}_s{i}.mp4")
        png_para_mp4(p, dur, m)
        segmentos.append((m, dur))
    lista = os.path.join(tmp, f"{tag}_lista.txt")
    with open(lista, "w", encoding="utf-8") as f:
        for m, _ in segmentos:
            f.write(f"file '{m}'\n")
    juntado = os.path.join(tmp, f"{tag}_noite_bruto.mp4")
    ffmpeg("-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", juntado)
    total = sum(d for _, d in segmentos)
    com_musica(juntado, os.path.join(SAIDA, f"{tag}_noite.mp4"), total)
    print(f"{tag}: ok ({passagem})")
    return passagem, linha["titulo_noite"].strip(), linha["enfoque"].strip()


def escrever_descricoes(itens):
    caminho = os.path.join(SAIDA, "descricoes.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("# Títulos e descrições prontos\n\n")
        f.write("Troque {LINK_NOITE} e {LINK_MANHA} pelos links reais depois de enviar os vídeos.\n\n")
        for n, (passagem, titulo_noite, enfoque) in itens:
            f.write(f"## Dia {n:02d} - {passagem}\n\n")
            f.write("**Manhã (Short) - 7:00**\n\n")
            f.write(f"Título: `{passagem} | Paz Diária`\n\n")
            f.write(
                "Descrição:\n```\n"
                f"📖 {passagem}\n"
                "Reflexão completa de hoje às 18:30: {LINK_NOITE}\n\n"
                "#biblia #versiculododia #devocional #pazdiaria\n```\n\n"
            )
            f.write("**Noite (vídeo) - 18:30**\n\n")
            f.write(f"Título: `{titulo_noite} ({passagem}) | Paz Diária`\n\n")
            f.write(
                "Descrição:\n```\n"
                f"📖 {passagem}\n"
                "Card da manhã: {LINK_MANHA}\n\n"
                f"Hoje olhamos para esta passagem por outro ângulo: {enfoque.lower()}.\n\n"
                "#biblia #reflexaobiblica #devocional #pazdiaria\n```\n\n"
            )
    print("descricoes.md criado")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dia", type=int, help="gerar apenas este dia")
    ap.add_argument("--csv", default=os.path.join(AQUI, "conteudo.csv"))
    args = ap.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("ffmpeg não encontrado. Instale em https://ffmpeg.org e tente de novo.")
    os.makedirs(SAIDA, exist_ok=True)

    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        linhas = list(csv.DictReader(f))
    if args.dia:
        linhas = [l for l in linhas if int(l["dia"]) == args.dia]
    if not linhas:
        sys.exit("Nenhum dia encontrado no CSV.")

    with tempfile.TemporaryDirectory() as tmp:
        for linha in linhas:
            gerar_dia(linha, tmp)
    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        todas = list(csv.DictReader(f))
    escrever_descricoes([
        (int(l["dia"]), (l["passagem"].strip(), l["titulo_noite"].strip(), l["enfoque"].strip()))
        for l in todas
    ])
    print("Pronto. Arquivos em:", SAIDA)


if __name__ == "__main__":
    main()
