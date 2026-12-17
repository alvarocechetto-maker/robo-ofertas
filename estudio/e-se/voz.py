"""Narracao da serie E SE: python estudio/e-se/voz.py <pasta do episodio> -> voz_N.mp3 e tempos.json"""
import asyncio, json, sys
from pathlib import Path
import edge_tts
p = Path(sys.argv[1])
async def um(i, txt):
    for _ in range(4):
        try:
            pal, com = [], edge_tts.Communicate(txt, "pt-BR-AntonioNeural", rate="+14%", boundary="WordBoundary")
            with open(p / f"voz_{i}.mp3", "wb") as f:
                async for ch in com.stream():
                    if ch["type"] == "audio": f.write(ch["data"])
                    elif ch["type"] == "WordBoundary": pal.append([ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7, ch["text"]])
            if pal: return pal
        except Exception as e: print("de novo", e)
    raise SystemExit("sem voz")
async def main():
    fs = json.loads((p / "falas.json").read_text())
    (p / "tempos.json").write_text(json.dumps([await um(i, t) for i, t in enumerate(fs)], ensure_ascii=False))
asyncio.run(main())
