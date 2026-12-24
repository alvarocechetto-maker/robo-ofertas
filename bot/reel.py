"""Gera um Reels 1080x1920 (9 s) da oferta: gancho -> produto -> preço -> chamada PROMO.

Desenha cada quadro com Pillow e entrega ao ffmpeg por pipe (H.264, sem áudio),
formato aceito pela API de Reels do Instagram.
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from imagem import (BRANCO, CINZA, DOURADO, FUNDO, VERMELHO, _fonte, _quebrar, _reais)

W, H = 1080, 1920
FPS = 20
DURACAO = 9.0
TOTAL = int(FPS * DURACAO)


def _suave(t: float) -> float:
    """Aceleração/desaceleração suave (0..1)."""
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def _rampa(seg: float, ini: float, dur: float) -> float:
    return _suave((seg - ini) / dur)


def _texto_central(d, y, texto, fonte, cor, alfa=1.0, fundo=FUNDO):
    """Texto centrado; 'alfa' simula fade misturando a cor com o fundo."""
    c = tuple(int(fundo[i] + (cor[i] - fundo[i]) * alfa) for i in range(3))
    d.text((W // 2, y), texto, font=fonte, fill=c, anchor="mm")


def _quadro(oferta: dict, codigo: int, loja: str, foto: Image.Image, i: int,
            chamada: str = "instagram") -> Image.Image:
    s = i / FPS  # segundo atual
    img = Image.new("RGB", (W, H), FUNDO)
    d = ImageDraw.Draw(img)

    # faixa dourada que respira no topo
    d.rectangle((0, 0, W, 14), fill=DOURADO)

    # --- gancho (0 a 2,2 s) + marca sempre visível
    _texto_central(d, 130, loja.upper(), _fonte(46), DOURADO)
    gancho = _rampa(s, 0.1, 0.5) * (1 - _rampa(s, 2.2, 0.4))
    if gancho > 0.02:
        _texto_central(d, 260, "ACHADO DO DIA", _fonte(88), BRANCO, gancho)
        _texto_central(d, 360, f"{oferta['desconto']}% DE DESCONTO", _fonte(60), DOURADO, gancho)

    # --- cartão do produto: entra com zoom, depois respira lentamente
    entrada = _rampa(s, 0.0, 0.8)
    escala = 0.78 + 0.22 * entrada + 0.04 * (s / DURACAO)
    lado = int(860 * escala)
    cartao = Image.new("RGB", (860, 860), BRANCO)
    ajustada = ImageOps.contain(foto, (820, 820))
    cartao.paste(ajustada, ((860 - ajustada.width) // 2, (860 - ajustada.height) // 2))
    cartao = cartao.resize((lado, lado), Image.LANCZOS)
    y_topo = 470 - (0 if s > 2.2 else int((1 - _rampa(s, 0.0, 0.8)) * -40))
    img.paste(cartao, ((W - lado) // 2, y_topo))

    # selo de desconto "pula" em 1,2 s
    if s >= 1.2 and oferta["desconto"]:
        k = _rampa(s, 1.2, 0.35)
        sobe = 1.15 - 0.15 * _suave((s - 1.55) / 0.3) if s < 1.85 else 1.0
        r = int(130 * k * sobe)
        cx, cy = (W + lado) // 2 - 70, y_topo + 50
        if r > 4:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=VERMELHO)
            if r > 90:
                d.text((cx, cy - 12), f"-{oferta['desconto']}%", font=_fonte(int(r * 0.52)), fill=BRANCO, anchor="mm")
                d.text((cx, cy + int(r * 0.42)), "OFF", font=_fonte(int(r * 0.3)), fill=BRANCO, anchor="mm")

    # --- nome do produto (a partir de 2,4 s)
    a_nome = _rampa(s, 2.4, 0.5)
    if a_nome > 0.02:
        f = _fonte(46, False)
        for n, linha in enumerate(_quebrar(d, oferta["nome"], f, 940)):
            _texto_central(d, 1405 + n * 58, linha, f, BRANCO, a_nome)

    # --- preço (a partir de 3,6 s): "de" riscado + preço grande que cresce
    a_preco = _rampa(s, 3.6, 0.6)
    if a_preco > 0.02:
        if oferta.get("preco_original"):
            de = f"de {_reais(oferta['preco_original'])}"
            f = _fonte(44, False)
            _texto_central(d, 1545, de, f, CINZA, a_preco)
            w = d.textlength(de, font=f)
            d.line((W / 2 - w / 2, 1545, W / 2 + w / 2, 1545), fill=CINZA, width=4)
        tam = int(120 * (0.8 + 0.2 * a_preco))
        _texto_central(d, 1650, _reais(oferta["preco"]), _fonte(tam), DOURADO, a_preco)

    # --- chamada final (a partir de 6 s): cobre a parte de baixo
    a_cta = _rampa(s, 6.0, 0.5)
    if a_cta > 0.02:
        d.rectangle((0, 1380, W, H), fill=FUNDO)
        pulso = 1.0 + 0.04 * (1 if int(s * 3) % 2 == 0 else 0)
        caixa_w, caixa_h = int(900 * pulso), int(200 * pulso)
        x0, y0 = (W - caixa_w) // 2, 1450
        d.rounded_rectangle((x0, y0, x0 + caixa_w, y0 + caixa_h), radius=60, fill=DOURADO)
        if chamada == "whatsapp":  # Facebook: chama para o grupo de WhatsApp (link na legenda)
            d.text((W // 2, y0 + caixa_h // 2 - 22), "GRUPO GRÁTIS", font=_fonte(int(84 * pulso)), fill=FUNDO, anchor="mm")
            d.text((W // 2, y0 + caixa_h // 2 + 55), "de ofertas no WhatsApp", font=_fonte(40, False), fill=FUNDO, anchor="mm")
            _texto_central(d, 1740, "LINK NA LEGENDA", _fonte(54), BRANCO, a_cta)
            _texto_central(d, 1810, f"Oferta #{codigo} · ofertas novas todo dia", _fonte(36, False), CINZA, a_cta)
        else:
            d.text((W // 2, y0 + caixa_h // 2 - 22), "MANDE PROMO", font=_fonte(int(84 * pulso)), fill=FUNDO, anchor="mm")
            d.text((W // 2, y0 + caixa_h // 2 + 55), "no direct e receba o link", font=_fonte(40, False), fill=FUNDO, anchor="mm")
            _texto_central(d, 1740, f"OFERTA #{codigo}", _fonte(54), BRANCO, a_cta)
            _texto_central(d, 1810, "Siga para ver novas ofertas todo dia", _fonte(36, False), CINZA, a_cta)
    return img


def gerar(oferta: dict, codigo: int, loja: str, destino: Path, foto: Image.Image,
          chamada: str = "instagram"):
    destino.parent.mkdir(parents=True, exist_ok=True)
    trilha = Path(__file__).resolve().parent.parent / "assets" / f"trilha{codigo % 3 + 1}.wav"
    audio_in = ["-i", str(trilha)] if trilha.exists() else []
    audio_out = (["-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "128k", "-shortest"]
                 if audio_in else ["-an"])
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        *audio_in, *audio_out, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(destino),
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for i in range(TOTAL):
            p.stdin.write(_quadro(oferta, codigo, loja, foto, i, chamada).tobytes())
    finally:
        p.stdin.close()
        rc = p.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg falhou ({rc}) ao gerar o Reels")


def capa(oferta: dict, codigo: int, loja: str, destino: Path, foto: Image.Image):
    """Capa do Reels (JPEG): quadro em que o gancho, o selo e o produto aparecem juntos."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    _quadro(oferta, codigo, loja, foto, int(1.9 * FPS)).save(destino, quality=88)
