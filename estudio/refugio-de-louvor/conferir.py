"""Transcreve cada vídeo de saida/ que ainda não tem .txt (ou é mais novo), para conferir o que a voz disse."""
import json
from pathlib import Path

from faster_whisper import WhisperModel

SAIDA = Path(__file__).resolve().parent / "saida"
m = None
for v in sorted(SAIDA.glob("*.mp4")):
    alvo, dur = v.with_suffix(".txt"), json.loads(v.with_suffix(".json").read_text(encoding="utf-8"))["duracao"]
    if alvo.exists() and alvo.read_text(encoding="utf-8").startswith(f"duracao {dur}\n"):
        continue
    m = m or WhisperModel("small", device="cpu", compute_type="int8")
    seg, _ = m.transcribe(str(v), language="pt", vad_filter=True)
    alvo.write_text(f"duracao {dur}\n" + "\n".join(f"{s.start:.1f} {s.text.strip()}" for s in seg), encoding="utf-8")
    print(v.name, "ok")
