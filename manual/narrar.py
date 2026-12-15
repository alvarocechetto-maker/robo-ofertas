"""Narração grátis (edge-tts) do canal Manual do Dia a Dia: manual/roteiros/*.json -> manual/voz/<slug>-NN.mp3 + <slug>.json (tempos)."""
import asyncio, json, hashlib
from pathlib import Path
import edge_tts
A = Path(__file__).resolve().parent
async def fala(txt, mp3, voz):
    for k in range(4):
        pal = []
        try:
            with open(mp3, "wb") as f:
                async for ch in edge_tts.Communicate(txt, voz, rate="+14%", boundary="WordBoundary").stream():
                    if ch["type"] == "audio": f.write(ch["data"])
                    elif ch["type"] == "WordBoundary": pal.append([ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7, ch["text"]])
            if pal: return pal
        except Exception as e: print("de novo", e)
        await asyncio.sleep(3)
    raise RuntimeError("edge-tts não respondeu")
async def main():
    (A/"voz").mkdir(exist_ok=True)
    for r in sorted((A/"roteiros").glob("*.json")):
        d = json.loads(r.read_text(encoding="utf-8")); falas = [c[2] for c in d["cenas"]]
        h = hashlib.md5(("|".join(falas)+d["voz"]).encode()).hexdigest(); out = A/"voz"/f"{r.stem}.json"
        if out.exists() and json.loads(out.read_text())["h"] == h: continue
        ts = [await fala(t, A/"voz"/f"{r.stem}-{i:02d}.mp3", d["voz"]) for i, t in enumerate(falas)]
        out.write_text(json.dumps({"h": h, "palavras": ts}, ensure_ascii=False)); print("ok", r.stem)
asyncio.run(main())
