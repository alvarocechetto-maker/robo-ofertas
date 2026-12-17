import numpy as np, json, sys
from scipy.signal import butter, lfilter
from scipy.io import wavfile

SR = 44100
rng = np.random.default_rng(11)
def t_(d): return np.arange(int(SR * d)) / SR
def env(n, a=0.005, r=0.1):
    e = np.ones(n); na = max(1, min(n, int(a * SR))); nr = max(1, min(n, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), 'high'); return lfilter(b, a, x)
def bp(x, f1, f2): b, a = butter(2, [f1 / (SR / 2), f2 / (SR / 2)], 'band'); return lfilter(b, a, x)
def sine(f, d): return np.sin(2 * np.pi * f * t_(d))
def sweep(f0, f1, d, wave='sine'):
    t = t_(d); f = f0 * (f1 / f0) ** (t / d); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) if wave == 'sine' else np.sign(np.sin(ph)) * .5
def tri(f, d): t = t_(d); return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
def sq(f, d): return np.sign(sine(f, d)) * .5
def note(n): return 440 * 2 ** ((n - 69) / 12)
def noise(d): return rng.standard_normal(int(SR * d))
def cat(parts):
    n = max(int(a * SR) + len(s) for a, s in parts); o = np.zeros(n)
    for a, s in parts: i = int(a * SR); o[i:i + len(s)] += s
    return o
def arp(notes, step=.1, wave=tri, vol=.25, d=.22):
    return cat([(i * step, wave(note(n), d) * env(int(SR * d), .003, .08) * vol) for i, n in enumerate(notes)])

def steps(d=3, rate=3.2, v=.35):
    return cat([(k / rate, lp(noise(.06), 500) * env(int(SR * .06), .002, .05) * v) for k in range(int(d * rate))])
def birds(d=3):
    parts = []
    for k in range(int(d * 2)):
        bt = rng.uniform(0, d - .4); f0 = rng.uniform(2200, 3800)
        for r in range(rng.integers(2, 4)):
            tt = t_(.09); parts.append((bt + r * .13, np.sin(2 * np.pi * (f0 + 900 * np.sin(tt * 40)) * tt) * env(len(tt), .005, .04) * .12))
    return cat(parts)
def snore():
    n = noise(1.1); e = np.sin(np.linspace(0, np.pi, len(n))) ** 2
    return (lp(n, 260) * 1.4 + sine(85, 1.1) * .25 * (1 + np.sin(t_(1.1) * 2 * np.pi * 28))) * e * .5
LIB = {
 'jingle': lambda: arp([72, 76, 79, 84, 79, 84, 88], .11, tri, .28, .25),
 'whoosh': lambda: bp(noise(.6), 600, 3000) * np.sin(np.linspace(0, np.pi, int(SR * .6))) ** 2 * .6,
 'traffic': lambda: lp(noise(4.5), 300) * env(int(SR * 4.5), .5, .8) * .4,
 'horn': lambda: lp(sq(370, .35) + sq(440, .35), 1500) * env(int(SR * .35), .01, .05) * .15,
 'creak': lambda: bp(sweep(180, 420, .7, 'sq'), 200, 1500) * env(int(SR * .7), .02, .2) * .35,
 'tada': lambda: arp([72, 76, 79, 84], .09, sq, .14, .35),
 'plim': lambda: sine(note(96), .4) * env(int(SR * .4), .002, .35) * .25,
 'steps': lambda: steps(3.2),
 'tum': lambda: (sine(70, .35) * .9 + lp(noise(.35), 200) * .5) * env(int(SR * .35), .003, .3) * .7,
 'uhoh': lambda: cat([(0, sweep(500, 380, .18) * env(int(SR * .18)) * .25), (.22, sweep(420, 300, .25) * env(int(SR * .25)) * .25)]),
 'birds': lambda: birds(3),
 'snore': snore,
 'question': lambda: cat([(0, sine(note(76), .12) * env(int(SR * .12)) * .2), (.12, sweep(note(76), note(83), .25) * env(int(SR * .25)) * .2)]),
 'rumble': lambda: lp(noise(1.5), 120) * env(int(SR * 1.5), .1, .5) * 1.4,
 'thud': lambda: (sine(90, .3) + lp(noise(.3), 300) * .6) * env(int(SR * .3), .002, .25) * .6,
 'monkey': lambda: cat([(k * .13, sweep(700, 1300, .1, 'sq') * env(int(SR * .1)) * .12) for k in range(4)]),
 'vine': lambda: cat([(0, bp(noise(1.0), 400, 2600) * np.sin(np.linspace(0, np.pi, int(SR * 1.0))) ** 2 * .7), (0, arp([72, 79], .3, tri, .12, .4))]),
 'crickets': lambda: sum(np.sin(2 * np.pi * 4300 * t_(4.5)) * (np.sin(2 * np.pi * 30 * t_(4.5)) > .3) * (np.sin(2 * np.pi * 1.5 * t_(4.5) + k) > 0) for k in range(2)) * .04,
 'runsteps': lambda: steps(3.6, 6, .35),
 'hiss': lambda: hp(noise(.9), 3500) * env(int(SR * .9), .1, .4) * .35,
 'paper': lambda: bp(noise(.5), 1500, 6000) * env(int(SR * .5), .01, .2) * .3,
 'sparkle': lambda: arp([96, 100, 103, 108, 103], .07, sine, .12, .3),
 'roll': lambda: cat([(k * .33, (sine(70, .2) + lp(noise(.2), 200) * .4) * env(int(SR * .2)) * .5) for k in range(3)]),
 'plink': lambda: arp([84, 88], .08, sine, .2, .3),
 'powerup': lambda: sweep(300, 1400, .6, 'sq') * env(int(SR * .6), .01, .1) * .12,
 'chip': lambda: arp([60, 64, 67, 72], .09, sq, .12, .14),
 'tick': lambda: cat([(k * .5, (sine(1800 if k % 2 else 1300, .04) * env(int(SR * .04), .001, .03)) * .25) for k in range(14)]),
 'endjingle': lambda: arp([79, 76, 72, 74, 76, 79, 84], .16, tri, .25, .3),
 'jump': lambda: sweep(420, 900, .2, 'sq') * env(int(SR * .2)) * .12,
 'splash': lambda: bp(noise(.5), 400, 2200) * env(int(SR * .5), .005, .4) * .8,
 'yay': lambda: arp([72, 76, 79, 84, 88, 91], .08, tri, .22, .3),
}
EXTRA = {  # scene-specific extra sounds (scene, ep) -> [(t, name)]
 ('recap', 2): [(0, 'steps'), (2.05, 'jump'), (2.6, 'tada')], ('recap', 3): [(0, 'steps'), (2.7, 'jump'), (.4, 'snore')],
 ('recap', 4): [(.8, 'vine'), (.4, 'monkey')], ('recap', 5): [(0, 'runsteps'), (1.5, 'hiss'), (3.2, 'jump')],
 ('game', 1): [(.3, 'roll')], ('game', 5): [(.3, 'roll')], ('game', 2): [(.4, 'snore')], ('game', 3): [(.4, 'monkey')], ('game', 4): [(.4, 'hiss')],
 ('win', 1): [(0, 'steps'), (1.4, 'jump'), (2.8, 'yay')], ('win', 5): [(0, 'steps'), (1.4, 'jump'), (2.8, 'creak'), (2.9, 'yay'), (3.2, 'sparkle')],
 ('win', 2): [(1.25, 'jump'), (2.65, 'jump'), (2.9, 'yay')], ('win', 3): [(.6, 'vine'), (2.0, 'thud'), (2.6, 'yay')],
 ('win', 4): [(0, 'runsteps'), (1.0, 'hiss'), (1.4, 'jump'), (2.6, 'yay')], ('problem', 2): [(.6, 'snore')],
}
def main(tl_path, out, vodir='/home/claude/serie/vo'):
    info = json.load(open(tl_path)); DUR = info['DUR'] + .3; N = int(SR * DUR)
    L = np.zeros(N); V = np.zeros(N)
    def add(buf, s, at, vol=1.0):
        i = int(at * SR); j = min(N, i + len(s))
        if j > i: buf[i:j] += s[:j - i] * vol
    for ev in info['EVENTS']:
        if 'vo' in ev:
            sr, x = wavfile.read(f"{vodir}/{ev['vo']}.wav"); x = x.astype(float) / 32768
            add(V, x, ev['t'], .95)
        else:
            add(L, LIB[ev['sfx']](), ev['t'], .8)
    for s in info['TL']:
        for a, n in EXTRA.get((s['id'], s['ep']), []): add(L, LIB[n](), s['t0'] + a, .8)
        # soft music bed in story scenes
        if s['id'] not in ('intro', 'game', 'end', 'plea'):
            bass = [48, 53, 55, 48]; k0 = 0; d = s['d']; k = 0; tt = 0
            while tt < d - .3:
                n = bass[k % 4] + (2 if s['ep'] == 4 else 0)
                add(L, tri(note(n), .7) * env(int(SR * .7), .05, .4) * .07, s['t0'] + tt)
                add(L, sine(note(n + 24 + [0, 4, 7, 4][k % 4]), .35) * env(int(SR * .35), .01, .3) * .035, s['t0'] + tt + .4)
                tt += .8; k += 1
    # duck sfx/music under narration
    ve = np.abs(V); w = int(SR * .15); ve = np.convolve(ve, np.ones(w) / w, 'same'); duck = 1 - .45 * np.clip(ve / .05, 0, 1)
    mix = L * duck + V
    mix = mix / max(1e-6, np.abs(mix).max()) * .89
    st = np.stack([mix, mix], 1)
    wavfile.write(out, SR, (st * 32767).astype(np.int16))
    print('ok', out, round(DUR, 1))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
