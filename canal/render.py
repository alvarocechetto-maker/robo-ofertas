"""
Canal "Por Trás das Coisas" — fábrica de Shorts sem IA paga
  python canal/render.py            -> renderiza todo roteiro com status "novo" em canal/roteiros/
  python canal/render.py <arquivo>  -> renderiza só esse roteiro

Roteiro (canal/roteiros/AAAA-MM-DD-slug.json):
  {"titulo": "...", "pergunta": "POR QUE ...?", "descricao": "...", "tags": [...],
   "cenas": [{"texto": "fala da cena", "busca": "termo em inglês p/ Wikimedia Commons",
              "arquivo": "File:Nome exato.jpg (opcional)"}], "status": "novo"}

Voz: edge-tts (grátis). Imagens: Wikimedia Commons (licenças livres, créditos na descrição).
Saída: canal/saida/<slug>.mp4 + <slug>.json (título, descrição com créditos, tags)
"""
import asyncio
import hashlib
import io
import json
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
ROTEIROS = AQUI / "roteiros"
SAIDA = AQUI / "saida"
TMP = AQUI / "_tmp"
FOTOS = SAIDA / "fotos"  # cache: foto já baixada não é pedida de novo ao Commons
FONTE = str(RAIZ / "fonts" / "Montserrat.ttf")
TRILHA = RAIZ / "assets" / "trilha2.wav"
VOZ = "pt-BR-AntonioNeural"
W, H, FPS = 1080, 1920, 30
UA = {"User-Agent": "PorTrasDasCoisas/1.0 (ofertas.achadosdogarimpo.com.br; canal educativo)"}
COMMONS = "https://commons.wikimedia.org/w/api.php"


# ------------------------------------------------------------------ voz
async def _falar(texto, mp3):
    import edge_tts
    com = edge_tts.Communicate(texto, VOZ, rate="+10%", boundary="WordBoundary")
    palavras = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                palavras.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
    return palavras


def repontuar(texto, palavras):
    """O edge-tts devolve as palavras sem pontuação: recoloca a do texto, para a legenda não juntar duas frases."""
    norm = lambda t: re.sub(r"[^\w]", "", t).lower()
    fichas, pos, saida = [t for t in texto.split() if norm(t)], 0, []
    for a, b, w in palavras:
        for k in range(pos, min(pos + 4, len(fichas))):
            if norm(fichas[k]) == norm(w):
                w, pos = fichas[k], k + 1
                break
        saida.append((a, b, w))
    return saida


def falar(texto, mp3):
    for tentativa in range(3):
        try:
            p = asyncio.run(_falar(texto, mp3))
            if p:
                return repontuar(texto, p)
        except Exception as e:  # noqa
            print("tts falhou, tentando de novo:", e)
    raise RuntimeError("edge-tts não respondeu")


def duracao(arq):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


# ------------------------------------------------------------------ imagens
def _api(params):
    r = None
    for tentativa in range(8):
        try:
            r = requests.get(COMMONS, headers=UA, timeout=30, params=params)
            j = r.json()
            if "error" not in j:
                return j
            print("commons erro:", j["error"].get("code"))
        except Exception as e:
            print("commons falhou:", getattr(r, "status_code", "?"), str(e)[:120])
        time.sleep(8 * (tentativa + 1))  # "cirrussearch-too-busy" passa com espera maior
    return {}


def commons_info(titulos, larg=1280):
    r = _api({
        "action": "query", "format": "json", "titles": "|".join(titulos), "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size", "iiurlwidth": larg})
    return list(r.get("query", {}).get("pages", {}).values())


def commons_busca(termo, n=6):
    r = _api({
        "action": "query", "format": "json", "generator": "search", "gsrsearch": f"{termo} filetype:bitmap",
        "gsrnamespace": 6, "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": 1280})
    pags = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    print(f"busca '{termo}':", " | ".join(p["title"] for p in pags), flush=True)  # p/ conferir no log
    return pags


def url_miniatura(p, ii):
    """Foto com menos de 1280 px: a API devolve o arquivo original, que o Commons recusa (429) para robôs.
    Pede então a maior miniatura de tamanho padrão que cabe na foto."""
    if "/thumb/" in ii["thumburl"]:
        return ii["thumburl"]
    for larg in (960, 500):
        if ii.get("width", 0) > larg:
            q = commons_info([p["title"]], larg)
            u = ((q[0].get("imageinfo") or [{}])[0] if q else {}).get("thumburl", "")
            if "/thumb/" in u:
                return u
    return ii["thumburl"]


def limpo(html_txt):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_txt or "")).strip()


def _cache(titulo):
    return FOTOS / (hashlib.sha1(titulo.encode("utf-8")).hexdigest()[:16] + ".jpg")


def pegar_imagem(cena, usados):
    arq = cena.get("arquivo")
    if arq and arq not in usados:
        jpg = _cache(arq)
        if jpg.exists() and jpg.with_suffix(".txt").exists():
            usados.add(arq)
            return Image.open(jpg).convert("RGB"), jpg.with_suffix(".txt").read_text(encoding="utf-8")
    cands = commons_info([cena["arquivo"]]) if cena.get("arquivo") else []
    if not cands or not (cands[0].get("imageinfo") and cands[0]["title"] not in usados):
        cands += commons_busca(cena.get("busca") or cena["texto"][:60])
    vistos = {p["title"] for p in cands}
    k = 0
    while k < len(cands) or (cena.get("arquivo") and k == 1 and len(cands) == 1):
        if k >= len(cands):  # a foto escolhida não baixou: procura outra
            cands += [p for p in commons_busca(cena.get("busca") or cena["texto"][:60]) if p["title"] not in vistos]
            if k >= len(cands):
                break
        p = cands[k]
        k += 1
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii.get("thumburl") or p["title"] in usados or "jpeg" not in ii.get("mime", "") and "png" not in ii.get("mime", ""):
            continue
        img, r, url = None, None, url_miniatura(p, ii)
        for tentativa in range(3):
            try:
                time.sleep(1.5)
                r = requests.get(url, headers=UA, timeout=60)
                if r.status_code == 429:
                    espera = r.headers.get("Retry-After", "")
                    espera = min(int(espera), 30) if espera.isdigit() else 15 * (tentativa + 1)
                    print("commons 429:", p["title"], f"espera {espera}s", flush=True)
                    time.sleep(espera)
                    continue
                img = Image.open(io.BytesIO(r.content)).convert("RGBA")
                branco = Image.new("RGBA", img.size, "white")  # PNG transparente ficava com fundo preto
                img = Image.alpha_composite(branco, img).convert("RGB")
                break
            except Exception as e:
                print("imagem falhou:", p["title"], getattr(r, "status_code", "?"), str(e)[:80])
                time.sleep(3 * (tentativa + 1))
        if img is None:
            continue
        if min(img.size) < 300:
            continue
        md = ii.get("extmetadata", {})
        usados.add(p["title"])
        credito = f'{p["title"].replace("File:", "")} — {limpo(md.get("Artist", {}).get("value")) or "autor no Commons"}, ' \
                  f'{limpo(md.get("LicenseShortName", {}).get("value")) or "licença livre"} ' \
                  f'(commons.wikimedia.org/wiki/{p["title"].replace(" ", "_")})'
        cena["arquivo"] = p["title"]  # grava a foto escolhida: re-render não precisa buscar de novo
        FOTOS.mkdir(parents=True, exist_ok=True)
        img.save(_cache(p["title"]), quality=90)
        _cache(p["title"]).with_suffix(".txt").write_text(credito, encoding="utf-8")
        return img, credito
    return None, None


def quadro(img, pergunta):
    """Foto em tela cheia (fundo desfocado só onde a foto não alcança) + pergunta fixa no topo."""
    fundo = img.copy()
    esc = max(W / fundo.width, H / fundo.height)
    fundo = fundo.resize((int(fundo.width * esc) + 1, int(fundo.height * esc) + 1))
    fundo = fundo.crop(((fundo.width - W) // 2, (fundo.height - H) // 2, (fundo.width - W) // 2 + W, (fundo.height - H) // 2 + H))
    fundo = fundo.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.45))
    d = ImageDraw.Draw(fundo)
    f = ImageFont.truetype(FONTE, 66)
    f.set_variation_by_axes([900]) if hasattr(f, "set_variation_by_axes") else None
    palavras, linhas, atual = pergunta.upper().split(), [], ""
    for w in palavras:
        t = (atual + " " + w).strip()
        if d.textlength(t, font=f) > W - 140 and atual:
            linhas.append(atual)
            atual = w
        else:
            atual = t
    linhas = (linhas + [atual])[:3]
    # 20/12: foto em tela (quase) cheia. Antes ocupava só uma faixa no meio e ~60% passava o vídeo.
    # Preenche a tela toda; foto deitada aumenta até no máximo 1,8x a largura (mostra ~55% dela, centro)
    # e o que sobrar em cima/embaixo fica com o fundo desfocado.
    esc = max(W / img.width, min(H / img.height, 1.8 * W / img.width))
    larg, alt = int(img.width * esc) + 1, int(img.height * esc) + 1
    frente = img.resize((larg, alt))
    vis_l, vis_a = min(W, larg), min(H, alt)
    frente = frente.crop(((larg - vis_l) // 2, (alt - vis_a) // 2, (larg - vis_l) // 2 + vis_l, (alt - vis_a) // 2 + vis_a))
    fundo.paste(frente, ((W - vis_l) // 2, (H - vis_a) // 2))
    # sombra suave no topo (pergunta) e embaixo (legenda) para o texto ler sobre a foto
    sombra = Image.new("L", (1, H), 0)
    for yy in range(H):
        a = 0
        if yy < 650:
            a = int(150 * (1 - yy / 650))
        elif yy > H - 800:
            a = int(170 * (yy - (H - 800)) / 800)
        sombra.putpixel((0, yy), a)
    fundo.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sombra.resize((W, H)))
    d = ImageDraw.Draw(fundo)
    y = 250
    for ln in linhas:
        bw = d.textlength(ln, font=f)
        d.rounded_rectangle(((W - bw) / 2 - 22, y - 8, (W + bw) / 2 + 22, y + 80), 14, fill=(255, 214, 0))
        d.text(((W - bw) / 2, y), ln, font=f, fill=(15, 15, 15))
        y += 92
    return fundo


# ------------------------------------------------------------------ legendas
def ass_tempo(t):
    h, r = divmod(max(t, 0), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def legendas(palavras, arq):
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,MontserratLegenda,100,&H00FFFFFF,&H0000D6FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    linhas, grupo = [], []
    for p in palavras:
        grupo.append(p)
        if len(grupo) == 3 or re.search(r"[.,!?;:]$", p[2]):
            linhas.append(grupo)
            grupo = []
    if grupo:
        linhas.append(grupo)
    ev = []
    for i, g in enumerate(linhas):
        ini = g[0][0]
        fim = linhas[i + 1][0][0] if i + 1 < len(linhas) else g[-1][1] + 0.4
        for j, p in enumerate(g):
            p_ini = p[0]
            p_fim = g[j + 1][0] if j + 1 < len(g) else fim
            txt = " ".join(("{\\c&H0000D6FF&}" + q[2].upper() + "{\\c&H00FFFFFF&}") if k == j else q[2].upper()
                           for k, q in enumerate(g))
            ev.append(f"Dialogue: 0,{ass_tempo(p_ini)},{ass_tempo(p_fim)},L,,0,0,0,,{{\\fad(0,0)}}{txt}")
        if ini > fim:
            continue
    Path(arq).write_text(cab + "\n".join(ev) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ montagem
def render(arq_roteiro):
    rot = json.loads(Path(arq_roteiro).read_text(encoding="utf-8"))
    slug = Path(arq_roteiro).stem
    tmp = TMP / slug
    tmp.mkdir(parents=True, exist_ok=True)
    usados, creditos, partes, todas_palavras, t0 = set(), [], [], [], 0.0
    ultimo_img, sem_foto = None, []
    for i, cena in enumerate(rot["cenas"]):
        mp3 = tmp / f"c{i}.mp3"
        pal = falar(cena["texto"], mp3)
        dur = duracao(mp3) + 0.15
        img, cred = pegar_imagem(cena, usados)
        for extra in range(2):  # busca do Commons às vezes fica "too busy": espera e tenta de novo
            if img is not None:
                break
            time.sleep(45)
            img, cred = pegar_imagem(cena, usados)
        if img is None:
            sem_foto.append(i)
        print(f"cena {i}: {'foto ok' if img else 'SEM FOTO'} ({cena.get('busca')})")
        if img is None:
            img = ultimo_img or Image.new("RGB", (W, 1100), (30, 30, 30))
        else:
            creditos.append(cred)
        ultimo_img = img
        png = tmp / f"c{i}.png"
        quadro(img, rot["pergunta"]).save(png)
        # meio da cena: corta para um close da mesma foto (troca visual a cada ~3 s segura a atenção)
        png2 = tmp / f"c{i}b.png"
        cw, ch = int(img.width * 0.7), int(img.height * 0.7)
        cx, cy = (img.width - cw) // 2, (img.height - ch) // 2
        quadro(img.crop((cx, cy, cx + cw, cy + ch)), rot["pergunta"]).save(png2)
        clip = tmp / f"c{i}.mp4"
        frames = int(dur * FPS) + 1
        f1 = frames // 2
        f2 = frames - f1
        zoom = lambda n, z: (f"[{n}]scale={W*2}:{H*2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                             f":d={f1 if n == 0 else f2}:s={W}x{H}:fps={FPS},setsar=1[v{n}];")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-i", str(png2), "-i", str(mp3),
                        "-filter_complex",
                        zoom(0, f"1+0.05*on/{f1}") + zoom(1, f"1.05-0.05*on/{f2}") +
                        f"[v0][v1]concat=n=2:v=1:a=0[v];"
                        f"[2]apad=pad_dur=0.15[a]",
                        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", str(clip)], check=True)
        partes.append(clip)
        todas_palavras += [(a + t0, b + t0, w) for a, b, w in pal]
        t0 += duracao(clip)
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes))
    junto = tmp / "junto.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-c", "copy", str(junto)], check=True)
    ass = tmp / "leg.ass"
    legendas(todas_palavras, ass)
    total = duracao(junto)
    SAIDA.mkdir(parents=True, exist_ok=True)
    final = SAIDA / f"{slug}.mp4"
    fontes = str(AQUI / "fontes")  # versão fixa: no GitHub a fonte variável caía para DejaVu
    filtros = (f"[0:v]ass={ass}:fontsdir={fontes}[s];color=c=0xFFD600:s={W}x16:r={FPS}[b];"
               f"[s][b]overlay=x='-w+w*t/{total:.3f}':y=H-16:shortest=1[v];"
               f"[1:a]volume=0.10,afade=t=out:st={max(total - 1.5, 0):.2f}:d=1.5[m];"
               f"[0:a][m]amix=inputs=2:duration=first:normalize=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(junto), "-stream_loop", "-1", "-i", str(TRILHA),
                    "-filter_complex", filtros, "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(final)], check=True)
    desc = rot.get("descricao", "").strip()
    desc += "\n\nImagens: Wikimedia Commons, licenças livres:\n" + "\n".join("• " + c for c in creditos)
    desc += "\nVoz sintetizada. Trilha original do canal."
    meta = {"titulo": rot["titulo"][:100], "descricao": desc[:4900], "tags": rot.get("tags", []),
            "duracao": round(total, 1), "arquivo": f"canal/saida/{slug}.mp4"}
    (SAIDA / f"{slug}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    # cena sem foto repetiria a imagem anterior: fica "novo" para renderizar de novo no próximo push
    rot["status"] = "renderizado" if not sem_foto else "novo"
    if sem_foto:
        rot["sem_foto"] = sem_foto
        print("ATENÇÃO: cenas sem foto", sem_foto, "- roteiro continua 'novo'")
    else:
        rot.pop("sem_foto", None)
    Path(arq_roteiro).write_text(json.dumps(rot, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok", final, f"{total:.1f}s", f"{final.stat().st_size / 1e6:.1f} MB")


def main():
    alvos = [Path(a) for a in sys.argv[1:]] or sorted(
        p for p in ROTEIROS.glob("*.json") if json.loads(p.read_text(encoding="utf-8")).get("status") == "novo")
    falhas = 0
    for a in alvos:
        try:
            render(a)
        except Exception as e:
            falhas += 1
            print("FALHOU", a, e)
    if falhas == len(alvos) and alvos:
        sys.exit(1)
    if not alvos:
        print("nenhum roteiro novo")


if __name__ == "__main__":
    main()
