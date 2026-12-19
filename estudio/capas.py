"""
Capas (thumbnails) verticais 1080x1920 para Shorts já enviados.

  python estudio/capas.py estudio/<canal>/capas/lista.json

lista.json: [{"id": "<video_id>", "texto": ["ELE COME", "[VÔMITO]"], "fonte": "atual" (só baixa a capa atual) | "yt" | "arquivo:<mp4>" | "busca:<termo mixkit>" | "pexels:<id>",
              "t": 1.5 (segundo do quadro; opcional), "feito": false}]
  - Linha entre [ ] sai em faixa amarela com letra preta; as outras, brancas com contorno preto.
  - Itens com "feito": true são pulados.
Saída em estudio/<canal>/capas/: <id>.jpg (capa) e <id>_quadros.jpg (8 quadros com o segundo de cada, para escolher "t").
"""
import json
import subprocess
import sys
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).parent))
from render_short import FONTE, UA, baixar_clipe, duracao  # noqa: E402

W, H = 1080, 1920
YEL = (255, 214, 0)


def fnt(size):
    f = ImageFont.truetype(FONTE, size)
    f.set_variation_by_name(b"Black")
    return f


def quadro(mp4, t, destino):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(mp4), "-frames:v", "1", "-q:v", "2",
                    str(destino)], check=True)
    return Image.open(destino).convert("RGB")


def video_yt(vid, tmp):
    mp4 = tmp / f"{vid}.mp4"
    r = subprocess.run(["yt-dlp", "-q", "-f", "bv*[ext=mp4][height<=1920]/bv*/b", "-o", str(mp4),
                        f"https://www.youtube.com/shorts/{vid}"], capture_output=True, text=True)
    if r.returncode == 0 and mp4.exists():
        return mp4
    print("  yt-dlp falhou:", vid, r.stderr[-300:])
    return None


def foto_yt(vid):
    for nome in ("oardefault", "maxresdefault", "hq720", "hqdefault"):
        q = requests.get(f"https://i.ytimg.com/vi/{vid}/{nome}.jpg", headers=UA, timeout=60)
        if q.ok and len(q.content) > 5000:
            return Image.open(BytesIO(q.content)).convert("RGB")
    return None


def contato(mp4, destino):
    dur = duracao(mp4)
    ts = [round(0.3 + k * (dur - 0.8) / 7, 1) for k in range(8)]
    folha = Image.new("RGB", (4 * 270, 2 * 520), (20, 20, 20))
    d = ImageDraw.Draw(folha)
    for k, t in enumerate(ts):
        im = quadro(mp4, t, destino.with_suffix(f".{k}.jpg")).resize((270, 480))
        folha.paste(im, ((k % 4) * 270, (k // 4) * 520))
        d.text(((k % 4) * 270 + 8, (k // 4) * 520 + 484), f"t={t}", font=fnt(28), fill=YEL)
        destino.with_suffix(f".{k}.jpg").unlink()
    folha.save(destino, quality=80)


def compor(img, linhas, destino, painel=0, cx=0.5):
    img = ImageOps.fit(img, (W, H), centering=(cx, 0.45))
    img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.25)).enhance(1.12)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if painel:  # cobre o texto antigo da imagem com uma faixa escura
        ImageDraw.Draw(camada).rectangle((0, 0, W, painel), fill=(0, 0, 0, 255))
    else:
        dc = ImageDraw.Draw(camada)
        for yy in range(0, 1100, 4):
            dc.rectangle((0, yy, W, yy + 4), fill=(0, 0, 0, int(150 * max(0, 1 - yy / 1100))))
    img = Image.alpha_composite(img.convert("RGBA"), camada).convert("RGB")
    d = ImageDraw.Draw(img)
    y = 300
    for ln in linhas:
        faixa = ln.startswith("[") and ln.endswith("]")
        txt = ln.strip("[]")
        size = 170
        while True:
            f = fnt(size)
            b = d.textbbox((0, 0), txt, font=f, stroke_width=10)
            if b[2] - b[0] <= W - 90 or size <= 60:
                break
            size -= 6
        w, h = b[2] - b[0], b[3] - b[1]
        x = (W - w) / 2 - b[0]
        if faixa:
            d.rectangle(((W - w) / 2 - 30, y - 18, (W + w) / 2 + 30, y + h + 30), fill=YEL)
            d.text((x, y - b[1] + 6), txt, font=f, fill=(0, 0, 0))
        else:
            d.text((x, y - b[1]), txt, font=f, fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
        y += h + 46
    img.save(destino, quality=90, optimize=True)


def main(lista):
    lista = Path(lista)
    pasta = lista.parent
    tmp = pasta / "_tmp"
    tmp.mkdir(exist_ok=True)
    for it in json.loads(lista.read_text(encoding="utf-8")):
        if it.get("feito"):
            continue
        vid, fonte = it["id"], it.get("fonte", "yt")
        print(vid, fonte)
        try:
            mp4 = None
            img = None
            if fonte == "atual":
                img = foto_yt(vid)
            elif fonte == "yt":
                mp4 = video_yt(vid, tmp)
                if not mp4:
                    img = foto_yt(vid)
            elif fonte.startswith("arquivo:") and fonte.endswith((".jpg", ".png")):
                img = Image.open(fonte.split(":", 1)[1]).convert("RGB")
            elif fonte.startswith("arquivo:"):
                mp4 = Path(fonte.split(":", 1)[1])
            elif fonte.startswith("busca:") and ("#" in fonte or it.get("explorar")):
                from render_short import mixkit_busca
                termo, _, k = fonte.split(":", 1)[1].partition("#")
                ids = mixkit_busca(termo)
                if it.get("explorar"):  # folhas de quadros dos 4 primeiros resultados, sem capa
                    for j, n in enumerate(ids[:4]):
                        try:
                            m = tmp / f"{vid}_{j}.mp4"
                            baixar_clipe(f"mixkit:{n}", m)
                            contato(m, pasta / f"{vid}_explorar{j}_mixkit{n}.jpg")
                        except Exception as e:  # noqa
                            print("  explorar falhou", n, e)
                    continue
                mp4 = tmp / f"{vid}_src.mp4"
                baixar_clipe(f"mixkit:{ids[int(k or 0)]}", mp4)
            else:
                mp4 = tmp / f"{vid}_src.mp4"
                baixar_clipe(fonte, mp4)
            if mp4:
                contato(mp4, pasta / f"{vid}_quadros.jpg")
                img = quadro(mp4, it.get("t", 1.0), tmp / "q.jpg")
            if img is None:
                print("  sem imagem:", vid)
                continue
            if not it.get("texto"):  # só baixa a capa atual, para revisar
                img.save(pasta / f"{vid}_atual.jpg", quality=88)
                continue
            compor(img, it["texto"], pasta / f"{vid}.jpg", it.get("painel", 0), it.get("cx", 0.5))
        except Exception as e:  # noqa
            print("  falhou:", vid, e)
    subprocess.run(["rm", "-rf", str(tmp)])


if __name__ == "__main__":
    main(sys.argv[1])
