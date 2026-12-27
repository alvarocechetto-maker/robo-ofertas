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
    for n in range(5):
        r = requests.get(url, headers=UA, timeout=60, **k)
        if r.status_code != 429:
            r.raise_for_status()
            return r
        print("429", r.headers.get("retry-after"), r.text[:200].replace("\n", " "))
        time.sleep(int(r.headers.get("retry-after") or 5) + 2 + 4 * n)
    r.raise_for_status()


def _info(titulos=None, busca=None, larg=1280):  # o Commons só entrega larguras padrão (330, 960, 1280...)
    p = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata|mime", "iiurlwidth": larg}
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


def _vizinhos(titulo, dest, nome):
    import re
    pg = _get(API, params={"action": "query", "format": "json", "prop": "categories", "cllimit": 50, "titles": titulo}).json()["query"]["pages"]
    cats = [c["title"] for x in pg.values() for c in x.get("categories", []) if "Dor" in c["title"]]
    tit = set()
    for c in cats:
        p = {"action": "query", "format": "json", "list": "categorymembers", "cmtitle": c, "cmtype": "file", "cmlimit": 500}
        for _ in range(4):
            j = _get(API, params=p).json()
            tit |= {m["title"] for m in j["query"]["categorymembers"] if re.match(r"File:\d{3}[A-Z]?\.", m["title"])}
            if "continue" not in j:
                break
            p.update(j["continue"])
    tit = sorted(tit)
    (dest / f"{nome}.txt").write_text("\n".join(["# " + " | ".join(cats)] + tit), encoding="utf-8")
    mini = {}
    for i in range(0, len(tit), 40):
        mini.update({t: u for t, u, _ in _info(titulos=tit[i:i + 40], larg=250)})
    for f in range(0, len(tit), 40):
        folha = Image.new("RGB", (8 * 245, 5 * 330), (25, 25, 25))
        d = ImageDraw.Draw(folha)
        for k, t in enumerate(tit[f:f + 40]):
            try:
                q = dest / "_t.jpg"
                q.write_bytes(_get(mini[t]).content)
                im = Image.open(q).convert("RGB")
                im.thumbnail((240, 305))
                folha.paste(im, (k % 8 * 245, k // 8 * 330 + 20))
            except Exception as e:  # noqa
                print("sem", t, e)
            d.text((k % 8 * 245 + 4, k // 8 * 330 + 4), t[5:42], fill=(255, 255, 0))
            time.sleep(.2)
        folha.save(dest / f"{nome}-{f // 40 + 1}.jpg", quality=80)
    (dest / "_t.jpg").unlink(missing_ok=True)


def gravuras(arq):
    arq = Path(arq).resolve()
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
                achados = _info(busca=termo, larg=330)
            except Exception as e:  # noqa
                print("busca falhou", nome, e)
                continue
            time.sleep(4)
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
                time.sleep(.3)
            d.text((6, li * 270 + 8), nome, fill=(255, 255, 0))
        folha.save(pasta / "_folhas" / f"{arq.stem}-{b // 6 + 1}.jpg", quality=80)
    if lista:
        (pasta / "_folhas" / f"{arq.stem}.txt").write_text("\n".join(lista), encoding="utf-8")
    if r.get("vizinhos_de"):  # todas as gravuras numeradas das categorias desse arquivo
        _vizinhos(r["vizinhos_de"], pasta / "_folhas", arq.stem)
    if r.get("categorias_de"):  # só nomes: arquivos das categorias de Doré em que estes arquivos estão
        lin, vistas = [], set()
        for t in r["categorias_de"]:
            pg = _get(API, params={"action": "query", "format": "json", "prop": "categories", "cllimit": 50, "titles": t}).json()["query"]["pages"]
            time.sleep(5)
            for c in [c["title"] for x in pg.values() for c in x.get("categories", [])]:
                if c in vistas or not ("Dor" in c or "ible" in c):
                    continue
                vistas.add(c)
                j = _get(API, params={"action": "query", "format": "json", "list": "categorymembers", "cmtitle": c, "cmlimit": 500}).json()
                lin += ["# " + c] + [m["title"] for m in j["query"]["categorymembers"]]
                time.sleep(5)
        (pasta / "_folhas" / f"{arq.stem}-categorias.txt").write_text("\n".join(lin), encoding="utf-8")
    fontes = pasta / "FONTES.txt"
    faltam = {n: t for n, t in r.get("baixar", {}).items() if not (pasta / f"{n}.jpg").exists()}
    # o Commons limita muito o arquivo original: pedir sempre uma miniatura de largura padrão menor que ele
    for larg in (1280, 960, 500, 330):
        if not faltam:
            break
        inf = {t.replace("_", " "): (u, lic) for t, u, lic in _info(titulos=list(faltam.values()), larg=larg)}
        for nome, tit in list(faltam.items()):
            u, lic = inf.get(tit.replace("_", " "), ("", ""))
            if "/thumb/" not in u:
                continue
            try:
                q = pasta / "_t.jpg"
                q.write_bytes(_get(u).content)
                Image.open(q).convert("RGB").save(pasta / f"{nome}.jpg", quality=88)
            except Exception as e:  # noqa
                print("sem", nome, e)
                continue
            with open(fontes, "a", encoding="utf-8") as f:
                f.write(f"{nome}.jpg\t{tit}\t{lic}\n")
            del faltam[nome]
            time.sleep(1.5)
        time.sleep(3)
    (pasta / "_t.jpg").unlink(missing_ok=True)
    if faltam:
        print("FALTARAM", faltam)
        r["faltaram"] = faltam
    r["status"] = "feito"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")


# ================================================================== vídeo
"""
Fase "status": "novo". Campos: titulo, descricao, tags, voz, numero (nº do quiz), "folha": ["LINHA", "[DESTAQUE]"] (título na folha),
"abertura": fala curta, "perguntas": [{"p": texto na folha, "fala": opcional, "op": [...], "c": índice certo, "resposta": fala,
"nota": [até 2 linhas à mão; a 1ª é a referência bíblica], "img": gravura, "foco": [x, y], "zoom": 1, "grande": true = gravura larga em cima}],
"pensar": segundos para pensar (2.6), "fim": {"folha": [...], "mao": [...], "fala": ...}.
Teste sem voz (local): QUIZ_TESTE=1 python estudio/render_short.py <roteiro>
"""
W, H, FPS = 1080, 1920, 30
PAPEL, TINTA, VINHO = (250, 245, 232), (24, 30, 58), (158, 38, 44)
VERDE, OURO, AZUL = (22, 140, 72), (255, 199, 44), (30, 74, 170)
X0, X1 = 84, 996          # margens do texto
TOPO = 520                # altura da tela em que fica o topo da pergunta atual


def _fonte_mao(tam, peso=700, _c={}):
    from PIL import ImageFont
    if (tam, peso) not in _c:
        f = ImageFont.truetype(str(Path(__file__).resolve().parent.parent / "fonts" / "Caveat.ttf"), tam)
        f.set_variation_by_axes([peso])
        _c[(tam, peso)] = f
    return _c[(tam, peso)]


def _quebra(d, s, f, larg):
    out, ln = [], ""
    for w in s.split():
        if ln and d.textlength(ln + " " + w, font=f) > larg:
            out.append(ln)
            ln = w
        else:
            ln = (ln + " " + w).strip()
    return out + [ln]


def _gravura(arq, w, h, foco, zoom):
    """Gravura impressa no papel: tons de cinza viram tinta escura sobre a cor da folha."""
    from PIL import ImageOps
    g = ImageOps.autocontrast(Image.open(arq).convert("L"), cutoff=1)
    e = max(w / g.width, h / g.height) * zoom
    g = g.resize((max(w, round(g.width * e)), max(h, round(g.height * e))), Image.LANCZOS)
    x, y = round((g.width - w) * foco[0]), round((g.height - h) * foco[1])
    g = g.crop((x, y, x + w, y + h)).point(lambda v: min(255, int(255 * (v / 255) ** .82)))
    im = ImageOps.colorize(g, (30, 22, 24), PAPEL, mid=(150, 126, 104))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=255)
    return im, m


def _caneta():
    """Marcador verde desenhado, com sombra; devolve (imagem, ponta)."""
    from PIL import ImageFilter
    e = 2
    im = Image.new("RGBA", (190 * e, 900 * e))
    d = ImageDraw.Draw(im)
    c = 95 * e

    def r(a, y0, y1, cor, raio=0):
        d.rounded_rectangle((c - a * e, y0 * e, c + a * e, y1 * e), raio * e, fill=cor)
    d.polygon([(c - 9 * e, 22 * e), (c + 9 * e, 8 * e), (c + 13 * e, 62 * e), (c - 13 * e, 62 * e)], fill=(16, 104, 54))
    d.polygon([(c - 15 * e, 58 * e), (c + 15 * e, 58 * e), (c + 40 * e, 150 * e), (c - 40 * e, 150 * e)], fill=(235, 236, 240))
    r(44, 146, 215, (20, 124, 64), 8)
    r(48, 208, 890, (247, 248, 250), 20)
    r(48, 640, 700, (20, 124, 64))
    d.rectangle((c - 34 * e, 214 * e, c - 20 * e, 880 * e), fill=(255, 255, 255))
    d.rectangle((c + 22 * e, 214 * e, c + 47 * e, 636 * e), fill=(214, 218, 226))
    d.rectangle((c + 22 * e, 704 * e, c + 47 * e, 872 * e), fill=(214, 218, 226))
    im = im.resize((190, 900), Image.LANCZOS)
    tela = Image.new("RGBA", (1900, 1900))
    tela.paste(im, (950 - 95, 950 - 14))
    tela = tela.rotate(38, resample=Image.BICUBIC, center=(950, 950))
    a = tela.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .38))
    s = Image.new("RGBA", tela.size, (20, 16, 10, 0))
    s.putalpha(a)
    fim = Image.new("RGBA", tela.size)
    fim.paste(s, (-26, 34))
    fim = Image.alpha_composite(fim, tela)
    b = fim.getbbox()
    return fim.crop(b), (950 - b[0], 950 - b[1])


def _suave(p):
    p = min(1, max(0, p))
    return p * p * (3 - 2 * p)


def _traco(d, pts, p, cor, esp, dy=0):
    """Desenha a fração p de uma linha de pontos; devolve a ponta atual."""
    seg = [((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5 for a, b in zip(pts, pts[1:])]
    resto, ult = sum(seg) * p, pts[0]
    for (a, b), s in zip(zip(pts, pts[1:]), seg):
        if resto <= 0:
            break
        k = min(1, resto / s) if s else 1
        ult = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        d.line((a[0], a[1] - dy, ult[0], ult[1] - dy), fill=cor, width=esp)
        for q in (a, ult):
            d.ellipse((q[0] - esp / 2, q[1] - dy - esp / 2, q[0] + esp / 2, q[1] - dy + esp / 2), fill=cor)
        resto -= s
    return ult


def _folha(R, r, pasta):
    """Monta a folha inteira e devolve (imagem, blocos). Coordenadas da página."""
    import numpy as np
    rnd = np.random.default_rng(5)
    alt = 9600
    ruido = rnd.normal(0, 2.2, (alt // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    pg = Image.fromarray(np.clip(np.array(PAPEL)[None, None] + ruido, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(pg, "RGBA")
    y = TOPO - 250
    for ln in r["folha"]:
        fx, s = ln.startswith("["), ln.strip("[]")
        f = R.font(112, b"Black")
        while d.textlength(s, font=f) > 930:
            f = R.font(f.size - 3, b"Black")
        if fx:
            l = d.textlength(s, font=f)
            d.rounded_rectangle((W / 2 - l / 2 - 24, y - f.size * .06, W / 2 + l / 2 + 24, y + f.size * 1.16), 14, fill=OURO)
        d.text((W / 2, y + f.size * .55), s, font=f, fill=TINTA if fx else VINHO, anchor="mm")
        y += int(f.size * 1.24)
    y += 34
    bl = []
    for n, q in enumerate(r["perguntas"]):
        b = {"topo": y, "linhas": [], "op": []}
        f = R.font(58, b"ExtraBold")
        for k, ln in enumerate(_quebra(d, f"{n + 1}) {q['p']}", f, X1 - X0)):
            d.text((X0, y), ln, font=f, fill=TINTA)
            b["linhas"].append((X0, X0 + d.textlength(ln, font=f), y + 74))
            y += 86
        y += 22
        ig = pasta / f"{q['img']}.jpg" if q.get("img") else None
        if ig and q.get("grande"):
            w, h = X1 - X0, 560
            im, m = _gravura(ig, w, h, q.get("foco", (.5, .5)), q.get("zoom", 1))
            pg.paste(im, (X0, y), m)
            d.rounded_rectangle((X0, y, X0 + w, y + h), 16, outline=(90, 70, 55), width=4)
            b["num"] = (X1 - 90, y + 90)
            y += h + 26
        elif ig:
            w, h = 410, 350
            im, m = _gravura(ig, w, h, q.get("foco", (.5, .5)), q.get("zoom", 1))
            pg.paste(im, (X1 - w, y), m)
            d.rounded_rectangle((X1 - w, y, X1, y + h), 16, outline=(90, 70, 55), width=4)
            b["num"] = (X1 - w / 2, y + h / 2)
        else:
            b["num"] = (X1 - 150, y + 150)
        y1 = y
        esp = 112 if len(q["op"]) == 3 else 140
        for o in q["op"]:
            fo = R.font(58, b"Bold")
            larg = X1 - X0 - 90 - (430 if ig and not q.get("grande") else 0)
            while d.textlength(o, font=fo) > larg:
                fo = R.font(fo.size - 2, b"Bold")
            cy = y1 + 46
            d.ellipse((X0 + 4, cy - 29, X0 + 62, cy + 29), outline=TINTA, width=6)
            d.text((X0 + 88, cy), o, font=fo, fill=VINHO, anchor="lm")
            b["op"].append((X0 + 33, cy))
            y1 += esp
        y = max(y1, y + (370 if ig and not q.get("grande") else 0)) + 8
        b["nota"] = y
        y += 84 * len(q.get("nota", [])) + 34
        d.line((X0, y, X1, y), fill=(120, 105, 85, 90), width=3)
        y += 40
        bl.append(b)
    fim = {"topo": y}
    for ln in r["fim"]["folha"]:
        f = R.font(88, b"Black")
        while d.textlength(ln, font=f) > 920:
            f = R.font(f.size - 3, b"Black")
        d.text((W / 2, y + 50), ln, font=f, fill=VINHO, anchor="mm")
        y += 108
    fim["mao"] = y + 16
    return pg.crop((0, 0, W, min(alt, y + 1900))), bl, fim


def _narrar(R, fr, tmp, r):
    import os
    if not os.environ.get("QUIZ_TESTE"):
        return R.narrar(fr, tmp, r.get("voz", "edge:pt-BR-ThalitaMultilingualNeural"), r.get("ritmo", "+8%"), .5)
    import wave
    lim, t = [], .25
    for f in fr:
        lim.append((t, t + .35 + len(f["fala"]) * .058))
        t = lim[-1][1] + .5
    with wave.open(str(tmp / "voz.wav"), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(44100)
        w.writeframes(b"\0\0" * int(t * 44100 + 44100))
    return tmp / "voz.wav", [{"text": "", "start": a, "end": b, "frase": k} for k, (a, b) in enumerate(lim)], lim


def _t_nota(ln):
    return min(.75, .016 * len(ln) + .18)


def renderizar(arq):
    import math
    import wave

    import escolha
    import numpy as np
    import render_short as R
    arq = Path(arq).resolve()
    r = json.loads(arq.read_text(encoding="utf-8"))
    canal, slug = arq.parent.parent, arq.stem
    tmp, saida = canal / "_tmp" / slug, canal / "saida"
    tmp.mkdir(parents=True, exist_ok=True)
    saida.mkdir(exist_ok=True)
    ps, pensar = r["perguntas"], r.get("pensar", 2.6)
    fr = [{"fala": r["abertura"], "depois": .12}]
    for q in ps:
        fr += [{"fala": q.get("fala", q["p"]), "depois": q.get("pensar", pensar)}, {"fala": q["resposta"], "depois": .45}]
    fr.append({"fala": r["fim"]["fala"], "depois": 0})
    voz, pal, lim = _narrar(R, fr, tmp, r)
    with wave.open(str(voz)) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    novo, t = [], .1
    for i, (a, b) in enumerate(lim):  # tira o silêncio que o TTS deixa no fim e põe a pausa de cada fala
        ws = [x["end"] for x in pal if x["frase"] == i]
        b = min(b, max(ws) + .15) if ws else b
        if i and i % 2 == 0 and i < len(lim) - 1:  # a nota à mão termina e fica um instante na tela antes de rolar
            nota = ps[i // 2 - 1].get("nota", [])
            fr[i]["depois"] = max(.45, .32 + sum(_t_nota(x) + .05 for x in nota) + .75 - (b - a))
        novo.append((t, t + b - a))
        t += b - a + fr[i]["depois"]
    dur = round(novo[-1][1] + .9, 2)
    tri = np.zeros(int(dur * 44100) + 44100)
    for (a, _), (na, nb) in zip(lim, novo):
        s = v[int(a * 44100):int((a + nb - na) * 44100)].copy()
        if len(s) > 600:
            s[-600:] *= np.linspace(1, 0, 600)
        tri[int(na * 44100):int(na * 44100) + len(s)] += s
    escolha.grava(np, tmp / "voz2.wav", tri[:int(dur * 44100)])
    print(slug, "duração", dur)

    sem = [q["img"] for q in ps if q.get("img") and not (canal / "gravuras" / f"{q['img']}.jpg").exists()]
    if sem:
        raise RuntimeError(f"faltam gravuras: {sem}")
    pg, bl, fim = _folha(R, r, canal / "gravuras")
    d0 = ImageDraw.Draw(pg, "RGBA")
    # ações da caneta: (início, fim, tipo, dados)
    acoes, marcas, risco = [], [], []
    for n, (q, b) in enumerate(zip(ps, bl)):
        (qa, qb), (ra, rb) = novo[1 + 2 * n], novo[2 + 2 * n]
        tot = sum(l[1] - l[0] for l in b["linhas"])
        t0 = qa + .05
        for x0, x1, y in b["linhas"]:
            t1 = t0 + max(.2, (qb - qa) * .92 * (x1 - x0) / tot)
            acoes.append((t0, t1, "risca", [(x0, y), (x0 + (x1 - x0) * .5, y + 4), (x1, y - 1)]))
            risco.append((t0, t1, .5))
            t0 = t1
        cx, cy = b["op"][q["c"]]
        acoes.append((ra - .12, ra + .22, "certo", [(cx - 24, cy - 6), (cx - 4, cy + 20), (cx + 46, cy - 52)]))
        risco.append((ra - .12, ra + .22, 1))
        t0 = ra + .32
        for k, ln in enumerate(q.get("nota", [])):
            f = _fonte_mao(78 if k == 0 else 66)
            while d0.textlength(ln, font=f) > X1 - X0 - 10:
                f = _fonte_mao(f.size - 2)
            tt = _t_nota(ln)
            acoes.append((t0, t0 + tt, "nota", (ln, f, X0 + 6, b["nota"] + 84 * k, d0.textlength(ln, font=f), VERDE if k == 0 else AZUL)))
            risco.append((t0, t0 + tt, .7))
            t0 += tt + .05
        marcas += [("tique", qb + .1 + j * .5) for j in range(int((ra - qb) / .5))] + [("sino", ra - .02)]
    fa, fb = novo[-1]
    t0 = fa + .5
    for k, ln in enumerate(r["fim"]["mao"]):
        f = _fonte_mao(104)
        while d0.textlength(ln, font=f) > 900:
            f = _fonte_mao(f.size - 3)
        l = d0.textlength(ln, font=f)
        acoes.append((t0, t0 + .7, "nota", (ln, f, (W - l) / 2, fim["mao"] + 116 * k, l, VERDE if k == 0 else AZUL)))
        risco.append((t0, t0 + .7, .7))
        t0 += .85
    fx = escolha.efeitos(dur, marcas)
    rng = np.random.default_rng(2)
    for a, b, vol in risco:  # som de caneta no papel
        n = int((b - a) * 44100)
        s = np.diff(rng.normal(size=n + 1)) * (.5 + .5 * np.sin(np.linspace(0, 9 * (b - a) * 6.28, n)) ** 2)
        i = int(a * 44100)
        s = s[:max(0, len(fx) - i)] * .035 * vol
        fx[i:i + len(s)] += s
    escolha.grava(np, tmp / "fx.wav", fx)
    R.musica(tmp / "musica.wav", dur + .5, sum(map(ord, slug)))

    alvos = [(0, 0)] + [(novo[1 + 2 * n][0] - .3, b["topo"] - TOPO) for n, b in enumerate(bl) if n] + [(fa - .25, fim["topo"] - 480)]

    def rolagem(t):
        y = 0
        for k, (ti, a) in enumerate(alvos):
            if t >= ti:
                y = y + (a - y) * _suave((t - ti) / .55)
        return y

    can, ponta = _caneta()
    mesa = Image.new("RGB", (W, H), (18, 24, 46))
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(tmp / "v.mp4")],
                           stdin=subprocess.PIPE)
    prontas, px, py = set(), 900.0, 1500.0
    acoes.sort(key=lambda a: a[0])

    def desenha(dd, a, p, dy):
        _, _, tipo, dado = a
        if tipo == "risca":
            return _traco(dd, dado, p, (*VERDE, 235), 9, dy)
        if tipo == "certo":
            return _traco(dd, dado, p, (*VERDE, 255), 17, dy)
        ln, f, x, y, l, cor = dado
        cam = Image.new("L", (int(l) + 20, 130), 0)
        ImageDraw.Draw(cam).text((4, 4), ln, font=f, fill=255)
        c = max(1, int((l + 20) * p))
        dd._image.paste(cor, (int(x), int(y - dy)), Image.composite(cam, Image.new("L", cam.size, 0),
                        Image.new("L", cam.size, 0) if c <= 1 else _faixa(cam.size, c)))
        return x + l * p, y + 60 + 14 * math.sin(p * len(ln) * 2.2)

    for n in range(int(dur * FPS)):
        t = n / FPS
        for k, a in enumerate(acoes):
            if k not in prontas and t >= a[1]:
                desenha(d0, a, 1, 0)
                prontas.add(k)
        dy = rolagem(t)
        iy = int(round(dy))
        img = pg.crop((0, iy, W, iy + H))
        if iy < 200:  # borda de cima da folha sobre a mesa
            topo = 150 - iy
            if topo > 0:
                img.paste(mesa.crop((0, 0, W, topo)), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, 0, 16, H), fill=(18, 24, 46))
        d.rectangle((W - 16, 0, W, H), fill=(18, 24, 46))
        alvo = None
        for k, a in enumerate(acoes):
            if a[0] <= t < a[1]:
                ax, ay = desenha(d, a, _suave((t - a[0]) / (a[1] - a[0])) if a[2] == "certo" else (t - a[0]) / (a[1] - a[0]), iy)
                alvo = (ax, ay - iy)
        # pergunta atual, contagem e posição de espera da caneta
        q = max([i for i in range(len(ps)) if novo[1 + 2 * i][0] - .3 <= t], default=0)
        qb, ra = novo[1 + 2 * q][1], novo[2 + 2 * q][0]
        if qb <= t < ra - .1:
            b = bl[q]
            falta = ra - t
            k = min(3, math.ceil(falta / ((ra - qb) / 3)))
            u = (falta / ((ra - qb) / 3)) % 1
            cx, cy = b["num"][0], b["num"][1] - iy
            rr = 78 * (1 + .18 * max(0, (u - .75) / .25))
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(*TINTA, 235))
            d.arc((cx - rr + 7, cy - rr + 7, cx + rr - 7, cy + rr - 7), -90, -90 + 360 * falta / (ra - qb), fill=OURO, width=12)
            d.text((cx, cy), str(k), font=R.font(92, b"Black"), fill=(255, 255, 255), anchor="mm")
        fimc = t >= fa - .1
        if alvo:
            vel = .85 if any(a[0] <= t < a[1] for a in acoes) else .22
        else:
            alvo, vel = (940, 1500), .16
        px, py = px + (alvo[0] - px) * vel, py + (alvo[1] - py) * vel
        img.paste(can, (int(px - ponta[0]), int(py - ponta[1])), can)
        # faixa fixa do topo
        d.rounded_rectangle((40, 96, W - 40, 186), 45, fill=(*mesa.getpixel((0, 0)), 245), outline=OURO, width=4)
        d.text((78, 141), f"QUIZ BÍBLICO Nº {r['numero']}", font=R.font(42, b"Black"), fill=(255, 255, 255), anchor="lm")
        d.text((W - 78, 141), "FIM" if fimc else f"{q + 1}/{len(ps)}", font=R.font(48, b"Black"), fill=OURO, anchor="rm")
        if t >= fb - 2.2:
            R.botao(d, {"texto": "INSCREVER-SE", "feito": "INSCRITO"}, 1180, t - (fb - 2.2))
        enc.stdin.write(img.tobytes())
        if n == 6:
            img.save(saida / f"{slug}_capa.jpg", quality=92)
    enc.stdin.close()
    enc.wait()
    R.sh("ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "v.mp4"), "-i", str(tmp / "voz2.wav"), "-i", str(tmp / "musica.wav"),
         "-i", str(tmp / "fx.wav"), "-filter_complex",
         "[2:a]volume=0.12[m];[3:a]volume=0.5[x];[1:a][m][x]amix=inputs=3:normalize=0:duration=first,apad,atrim=0:%.2f,"
         "loudnorm=I=-14:TP=-1.5:LRA=11[a]" % dur,
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart",
         "-shortest", str(saida / f"{slug}.mp4"))
    meta = {"titulo": r["titulo"], "descricao": r["descricao"], "tags": r["tags"], "duracao": dur,
            "tempos": [[round(a, 2), round(b, 2)] for a, b in novo]}
    (saida / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    r["status"] = "renderizado"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])


def _faixa(tam, c):
    m = Image.new("L", tam, 0)
    m.paste(255, (0, 0, c, tam[1]))
    return m
