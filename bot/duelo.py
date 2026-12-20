"""
Duelo do dia: Shopee x Mercado Livre (mesmo produto), como DEMONSTRAÇÃO de que vale comparar.
Aprovado pelo dono em 20/12/2026. Nunca Amazon com preço na imagem (regra do programa de afiliados).

  python bot/duelo.py dados.json     -> gera docs/duelos/<id>_story.jpg (1080x1920) e <id>_feed.jpg (1080x1350)

dados.json: {"id": "air-fryer-x", "titulo": ["Air Fryer Mondial", "4L AFN-40"],
             "foto": "https://...jpg", "shopee": 199.9, "ml": 229.9, "data": "20/12/2026",
             "obs": "Mesmo modelo nas duas lojas"}
Os preços vêm SEMPRE do prepare_offers do Afiliou no dia (nunca inventar).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparacoes import (AMARELO, BG1, BG2, BRANCO, CINZA, ESCURO, _centro, _foto, _pill, f,  # noqa: E402
                         reais)

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "duelos"
LARANJA = (238, 77, 45)      # Shopee
AMARELO_ML = (255, 230, 0)   # Mercado Livre


def _fundo(w, h):
    img = Image.new("RGB", (w, h), BG1)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line((0, y, w, y), fill=tuple(int(BG1[i] * (1 - t) + BG2[i] * t) for i in range(3)))
    return img


def _cartao(d, x0, y0, x1, y1, nome, preco, cor, cor_txt, venceu):
    d.rounded_rectangle((x0, y0, x1, y1), radius=34, fill=cor if venceu else (4, 34, 38),
                        outline=cor, width=6)
    cx = (x0 + x1) / 2
    txt = cor_txt if venceu else BRANCO
    _centro(d, nome, f(42, "Black"), y0 + 26, txt, cx, x1 - x0 - 30)
    fo = f(78, "Black")
    while d.textlength(preco, font=fo) > (x1 - x0 - 40):
        fo = f(fo.size - 4, "Black")
    _centro(d, preco, fo, y0 + 90, txt, cx)
    _centro(d, "VENCEU HOJE" if venceu else "mais caro hoje", f(30, "Bold"), y0 + 190, txt, cx)


def gerar(dados: dict):
    sp, ml = float(dados["shopee"]), float(dados["ml"])
    venc_sp = sp < ml
    dif = reais(abs(ml - sp))
    PASTA.mkdir(parents=True, exist_ok=True)
    foto = _foto(dados["foto"])
    saidas = {}
    for tipo, (W, H) in {"story": (1080, 1920), "feed": (1080, 1350)}.items():
        img = _fundo(W, H)
        d = ImageDraw.Draw(img)
        y = 170 if tipo == "story" else 70
        _pill(d, "DUELO DO DIA", f(46, "Black"), y, 46, 18)
        y += 90
        _centro(d, "Shopee  x  Mercado Livre", f(44, "Bold"), y, CINZA)
        y += 70
        for linha in dados["titulo"]:
            _centro(d, linha, f(54, "Black"), y, BRANCO, larg_max=980)
            y += 64
        caixa = 560 if tipo == "story" else 360
        d.rounded_rectangle((200, y + 10, 880, y + 10 + caixa), radius=40, fill=BRANCO)
        r = min(620 / foto.width, (caixa - 40) / foto.height)
        p = foto.resize((max(1, int(foto.width * r)), max(1, int(foto.height * r))))
        img.paste(p, (int(W / 2 - p.width / 2), int(y + 10 + caixa / 2 - p.height / 2)))
        y += caixa + 40
        _cartao(d, 60, y, 525, y + 250, "Shopee", reais(sp), LARANJA, BRANCO, venc_sp)
        _cartao(d, 555, y, 1020, y + 250, "Mercado Livre", reais(ml), AMARELO_ML, ESCURO, not venc_sp)
        y += 315
        _pill(d, f"DIFERENÇA DE {dif}", f(48, "Black"), y, 46, 20, BRANCO, (200, 40, 40))
        y += 70
        if dados.get("obs"):
            _centro(d, dados["obs"], f(28, "SemiBold"), y, BRANCO, larg_max=1000)
            y += 50
        if tipo == "story":
            _centro(d, "Responda PROMO", f(70, "Black"), y + 60, AMARELO)
            _centro(d, "que te mando o link do grupo", f(40, "Bold"), y + 150, BRANCO)
        else:
            _centro(d, "MANDE PROMO NO DIRECT", f(46, "Black"), y, AMARELO)
        _centro(d, f"Exemplo: preços vistos em {dados['data']}. Podem mudar a qualquer momento.",
                f(26, "Medium"), H - (150 if tipo == "story" else 45), CINZA, larg_max=1000)
        arq = PASTA / f"{dados['id']}_{tipo}.jpg"
        img.save(arq, "JPEG", quality=90)
        saidas[tipo] = str(arq.relative_to(RAIZ))
    return saidas


if __name__ == "__main__":
    print(json.dumps(gerar(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), ensure_ascii=False))
