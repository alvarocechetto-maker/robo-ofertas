"""
Modelo "escolha 1, 2 ou 3" para Shorts de curiosidade (roteiro com "modelo": "escolha").
Fase 1 ("status": "candidatos"): "candidatos": {"nome": ["busca:frog", "pexels:123"]} -> folhas de quadros em estudio/<canal>/quadros/
"""
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw


def folhas(arq):
    import render_short as R
    arq = Path(arq)
    r = json.loads(arq.read_text(encoding="utf-8"))
    canal = arq.parent.parent
    out, tmp = canal / "quadros", canal / "_tmp" / "cand"
    out.mkdir(exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    for nome, fontes in r["candidatos"].items():
        ids = []
        for f in fontes:
            if f.startswith("busca:"):
                try:
                    ids += [f"mixkit:{n}" for n in R.mixkit_busca(f.split(":", 1)[1])[:14]]
                except Exception as e:  # noqa
                    print("busca falhou", f, e)
            else:
                ids.append(f)
        linhas = []
        for f in dict.fromkeys(ids):
            p = tmp / (f.replace(":", "_").replace("/", "_")[-60:] + ".mp4")
            try:
                R.baixar_clipe(f, p)
                d = R.duracao(p)
                ln = Image.new("RGB", (1240, 240), (20, 20, 20))
                for k in range(5):
                    q = tmp / "q.jpg"
                    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{d * (k + .3) / 5.2:.2f}", "-i", str(p),
                                    "-frames:v", "1", "-vf", "scale=240:215:force_original_aspect_ratio=decrease", str(q)], check=True)
                    ln.paste(Image.open(q), (k * 248, 24))
                ImageDraw.Draw(ln).text((6, 4), f"{f}  {d:.1f}s", fill=(255, 255, 0))
                linhas.append(ln)
            except Exception as e:  # noqa
                print("sem", f, e)
        if linhas:
            im = Image.new("RGB", (1240, 240 * len(linhas)))
            for k, ln in enumerate(linhas):
                im.paste(ln, (0, 240 * k))
            im.save(out / f"{nome}.jpg", quality=82)
        print(nome, len(linhas))
    r["status"] = "escolhendo"
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run(["rm", "-rf", str(tmp)])
