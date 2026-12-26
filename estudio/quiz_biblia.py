"""
Modelo "quiz-biblia" (Shorts de quiz bíblico em folha de papel, com caneta e gravuras de Gustave Doré, domínio público).
Fase "status": "candidatos": {"gravuras": {"nome": "termo de busca no Wikimedia Commons"}} -> folhas de miniaturas em gravuras/_folhas/
                "status": "candidatos" + "baixar": {"nome": "File:....jpg"} -> gravuras/<nome>.jpg
"""
import json
import subprocess
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw

UA = {"User-Agent": "robo-ofertas-estudio/1.0 (github actions; python-requests)"}
API = "https://commons.wikimedia.org/w/api.php"


def _get(url, **k):
    for n in range(6):
        r = requests.get(url, headers=UA, timeout=60, **k)
        if r.status_code != 429:
            r.raise_for_status()
            return r
        time.sleep(8 * (n + 1))
    r.raise_for_status()


def _info(titulos=None, busca=None):
    p = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata|mime", "iiurlwidth": 900}
    if titulos:
        p["titles"] = "|".join(titulos)
    else:
        p.update(generator="search", gsrsearch=busca, gsrnamespace=6, gsrlimit=6)
    pg = _get(API, params=p).json().get("query", {}).get("pages", {}).values()
    out = []
    for x in sorted(pg, key=lambda x: x.get("index", 0)):
        i = (x.get("imageinfo") or [None])[0]
        if i and i["mime"] in ("image/jpeg", "image/png"):
            out.append((x["title"], i["thumburl"], i["extmetadata"].get("LicenseShortName", {}).get("value", "?")))
    return out


def gravuras(arq):
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    pasta = arq.parent.parent / "gravuras"
    (pasta / "_folhas").mkdir(parents=True, exist_ok=True)
    lista = []
    itens = list(r.get("gravuras", {}).items())
    for b in range(0, len(itens), 6):
        folha = Image.new("RGB", (1500, 270 * 6), (25, 25, 25))
        d = ImageDraw.Draw(folha)
        for li, (nome, termo) in enumerate(itens[b:b + 6]):
            try:
                achados = _info(busca=termo)
            except Exception as e:  # noqa
                print("busca falhou", nome, e)
                continue
            for k, (t, u, lic) in enumerate(achados):
                lista.append(f"{nome}\t{k + 1}\t{t}\t{lic}")
                try:
                    q = pasta / "_t.jpg"
                    q.write_bytes(_get(u).content)
                    im = Image.open(q).convert("RGB")
                    im.thumbnail((240, 235))
                    folha.paste(im, (k * 250 + 5, li * 270 + 28))
                except Exception as e:  # noqa
                    print("sem", t, e)
                time.sleep(.6)
            d.text((6, li * 270 + 8), nome, fill=(255, 255, 0))
        folha.save(pasta / "_folhas" / f"{arq.stem}-{b // 6 + 1}.jpg", quality=80)
    if lista:
        (pasta / "_folhas" / f"{arq.stem}.txt").write_text("\n".join(lista), encoding="utf-8")
    fontes = pasta / "FONTES.txt"
    ja = fontes.read_text(encoding="utf-8") if fontes.exists() else ""
    for nome, tit in r.get("baixar", {}).items():
        (t, u, lic), = _info(titulos=[tit])
        q = pasta / "_t.jpg"
        q.write_bytes(_get(u).content)
        Image.open(q).convert("RGB").save(pasta / f"{nome}.jpg", quality=88)
        ja += f"{nome}.jpg\t{t}\t{lic}\n"
        time.sleep(.6)
    if r.get("baixar"):
        fontes.write_text(ja, encoding="utf-8")
    (pasta / "_t.jpg").unlink(missing_ok=True)
    r["status"] = "feito"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
