"""Narração inteira num pedido só: python voz1.py <pasta> -> voz.mp3 e tempos1.json"""
import asyncio, json, sys, time
from pathlib import Path
import edge_tts
p = Path(sys.argv[1]); fs = json.loads((p / "falas.json").read_text())
async def um():
    pal, au = [], b""
    async for ch in edge_tts.Communicate("\n".join(fs), "pt-BR-AntonioNeural", rate="+14%", boundary="WordBoundary").stream():
        if ch["type"] == "audio": au += ch["data"]
        elif ch["type"] == "WordBoundary": pal.append([ch["offset"]/1e7, (ch["offset"]+ch["duration"])/1e7, ch["text"]])
    return pal, au
for n in range(8):
    try:
        pal, au = asyncio.run(asyncio.wait_for(um(), 60))
        if pal:
            (p / "voz.mp3").write_bytes(au); (p / "tempos1.json").write_text(json.dumps(pal, ensure_ascii=False)); print("ok", len(pal)); sys.exit()
    except Exception as e: print("de novo", type(e).__name__, str(e)[:150], flush=True)
    time.sleep(10 + 10*n)
sys.exit("sem voz")
