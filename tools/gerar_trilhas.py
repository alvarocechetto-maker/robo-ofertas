"""Gera trilhas curtas originais (sem direitos autorais de terceiros) para os vídeos de oferta."""
import wave
from pathlib import Path

import numpy as np

SR = 44100
DUR = 10.0
BPM = 112


def nota(f, t, env):
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env


def trilha(acordes, semente):
    rng = np.random.default_rng(semente)
    n = int(SR * DUR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    batida = 60 / BPM
    compasso = batida * 4
    for i in range(int(DUR / compasso) + 1):
        raiz = acordes[i % len(acordes)]
        ini = int(i * compasso * SR)
        fim = min(n, int((i + 1) * compasso * SR))
        if ini >= n:
            break
        seg = t[: fim - ini]
        env = np.minimum(1, seg * 8) * np.exp(-seg * 0.6)
        for semi in (0, 4, 7):  # tríade maior
            out[ini:fim] += 0.10 * nota(raiz * 2 ** (semi / 12), seg, env)
        # baixo em colcheias
        for k in range(8):
            a = ini + int(k * batida / 2 * SR)
            b = min(n, a + int(batida / 2 * SR))
            if a >= n:
                break
            s = t[: b - a]
            out[a:b] += 0.22 * np.sin(2 * np.pi * raiz / 2 * s) * np.exp(-s * 6)
    # bumbo e chimbal
    for k in range(int(DUR / (batida / 2))):
        a = int(k * batida / 2 * SR)
        if a >= n:
            break
        s = t[: min(n - a, int(0.25 * SR))]
        if k % 2 == 0:
            out[a:a + len(s)] += 0.5 * np.sin(2 * np.pi * (110 * np.exp(-s * 18)) * s) * np.exp(-s * 12)
        h = s[: int(0.05 * SR)]
        out[a:a + len(h)] += 0.05 * rng.standard_normal(len(h)) * np.exp(-h * 80)
    out[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))
    out /= np.max(np.abs(out)) * 1.15
    return (out * 32767).astype(np.int16)


C, F, G, A, D, E = 261.63, 349.23, 392.0, 440.0, 293.66, 329.63
for nome, ac, sem in [("trilha1", [C, G, A * 0.75, F], 1), ("trilha2", [F, C, G, C], 2), ("trilha3", [D, G, A, G], 3)]:
    dados = trilha(ac, sem)
    with wave.open(str(Path("assets") / f"{nome}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(dados.tobytes())
    print(nome, len(dados) / SR, "s")
