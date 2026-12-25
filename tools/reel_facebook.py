"""Gera o Reels da oferta para o Facebook, com a chamada para o grupo de WhatsApp.

Uso: python tools/reel_facebook.py CODIGO [--preco 12.34] [--desconto 40]
     python tools/reel_facebook.py --auto   (oferta mais nova que ainda não tem Reel do Facebook)
Saída: docs/reels_fb/CODIGO.mp4 (guarda só os 20 mais recentes).
"""
import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "bot"))

import imagem  # noqa: E402
import reel  # noqa: E402

PASTA = RAIZ / "docs" / "reels_fb"
# fora do Facebook: suplemento, remédio, cosmético com promessa, adulto, arma
PROIBIDO = ("creatina", "whey", "suplement", "termog", "pré-treino", "pre-treino", "colágeno", "vitamina",
            "remédio", "emagrec", "anti-idade", "antirrugas", "clareador", "sexual", "erótic", "faca", "canivete",
            "arma", "airsoft", "vape", "cigarro", "cerveja", "vinho")


def escolher(estado: dict) -> int | None:
    pub = RAIZ / "data" / "facebook_reels.json"
    feitos = {x["codigo"] for x in json.loads(pub.read_text(encoding="utf-8"))["publicados"]} if pub.exists() else set()
    for o in estado["ofertas"][:30]:  # já vêm da mais nova para a mais antiga
        nome = o.get("nome", "").lower()
        if o.get("fora") or o["codigo"] in feitos or (PASTA / f"{o['codigo']}.mp4").exists():
            continue
        if any(t in nome for t in PROIBIDO) or not o.get("imagem"):
            continue
        return o["codigo"]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codigo", type=int, nargs="?")
    ap.add_argument("--auto", action="store_true")
    ap.add_argument("--preco", type=float)
    ap.add_argument("--desconto", type=int)
    a = ap.parse_args()
    estado = json.loads((RAIZ / "data" / "estado.json").read_text(encoding="utf-8"))
    if a.auto:
        a.codigo = escolher(estado)
        if a.codigo is None:
            print("Nenhuma oferta nova para Reel do Facebook.")
            return
    elif a.codigo is None:
        sys.exit("informe CODIGO ou --auto")
    o = next((x for x in estado["ofertas"] if x["codigo"] == a.codigo), None)
    if not o:
        sys.exit(f"oferta #{a.codigo} não está em data/estado.json")
    o = dict(o)
    if a.preco is not None:
        o["preco"] = a.preco
    if a.desconto is not None:
        o["desconto"] = a.desconto
    destino = PASTA / f"{a.codigo}.mp4"
    reel.gerar(o, a.codigo, "Achados do Garimpo", destino, imagem.baixar_foto(o["imagem"]), chamada="whatsapp")
    reel.gerar(o, a.codigo, '', PASTA / 't_story.mp4', imagem.baixar_foto(o['imagem']), chamada='story')
    reel.story_foto(o, a.codigo, PASTA / 't_story.jpg', imagem.baixar_foto(o['imagem']))
    antigos = sorted(PASTA.glob("*.mp4"), key=lambda f: f.stat().st_mtime)[:-20]
    for f in antigos:
        f.unlink()
    print(destino)


if __name__ == "__main__":
    main()
