"""Trilhas de fundo originais (sintetizadas aqui, sem direitos de terceiros): assets/base1..3.mp3, em laço de 8 compassos."""
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 44100
nota = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731


def base(nome, bpm, acordes, sem):
    rng = np.random.default_rng(sem)
    b = 60 / bpm
    n = int(SR * b * 32)
    pad, bat = np.zeros(n), np.zeros(n)

    def soma(buf, t0, s):  # soma em laço, para o fim emendar no começo
        i = (int(t0 * SR) + np.arange(len(s))) % n
        np.add.at(buf, i, s)

    for c in range(8):
        ac, t0 = acordes[c % 4], c * 4 * b
        t = np.arange(int(4.4 * b * SR)) / SR
        env = np.minimum(1, t / 0.05) * np.exp(-t * 0.7) * np.minimum(1, (t[-1] - t) / 0.3)
        for m in ac:  # piano elétrico: fundamental + harmônicos fracos
            f = nota(m)
            soma(pad, t0, 0.11 * env * (np.sin(2 * np.pi * f * t + 0.6 * np.exp(-t * 5) * np.sin(4 * np.pi * f * t))))
        for k, (pos, dur) in enumerate(((0, .9), (1.5, .45), (2.5, .9))):
            t = np.arange(int(dur * b * SR)) / SR
            soma(pad, t0 + pos * b, 0.26 * np.sin(2 * np.pi * nota(ac[0] - 12) * t) * np.minimum(1, t / .008) * np.exp(-t * 3.2))
        for k in range(8):  # arpejo discreto
            t = np.arange(int(.5 * SR)) / SR
            m = ac[(k * 2 + c) % len(ac)] + 12
            soma(pad, t0 + k * b / 2, 0.045 * np.sin(2 * np.pi * nota(m) * t) * np.exp(-t * 9))
        for k in range(16):
            tk = t0 + k * b / 4 + (0.02 * b if k % 2 else 0)
            t = np.arange(int(.05 * SR)) / SR
            h = np.diff(rng.standard_normal(len(t) + 1)) * np.exp(-t * 110)
            soma(bat, tk, (0.045 if k % 4 == 2 else 0.02) * h)
        for pos in (0, 1.75 if c % 2 else 2, 2.5):
            t = np.arange(int(.28 * SR)) / SR
            soma(bat, t0 + pos * b, 0.5 * np.sin(2 * np.pi * (48 * t + 3.2 * (1 - np.exp(-t * 32)))) * np.exp(-t * 13))
        for pos in (1, 3):
            t = np.arange(int(.18 * SR)) / SR
            r = np.convolve(rng.standard_normal(len(t)), [.5, 0, -.5], "same")
            soma(bat, t0 + pos * b, 0.17 * r * np.exp(-t * 26))
    out = np.tanh((pad + bat) * 1.3)
    out = out / np.abs(out).max() * 0.8
    wav = Path("/tmp") / f"{nome}.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)  # noqa: E702
        w.writeframes((out * 32767).astype(np.int16).tobytes())
    dest = Path(__file__).resolve().parent.parent / "assets" / f"{nome}.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "128k", str(dest)], check=True)
    print(dest.name, round(n / SR, 1), "s")


base("base1", 100, [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 60, 64], [55, 59, 62, 65]], 1)
base("base2", 108, [[50, 57, 60, 65], [55, 59, 62, 65], [48, 55, 59, 64], [57, 60, 64, 67]], 2)
base("base3", 96, [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [55, 59, 62, 65]], 3)
