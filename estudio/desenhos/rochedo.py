"""Ilustração animada por código (sem IA, sem imagens de terceiros): o rochedo na tempestade.
python estudio/desenhos/rochedo.py <cena 1-7|all> <pasta_saida>
Cada cena vira um mp4 1080x1920 30 fps, sem áudio, para usar em "clipes" de um roteiro com "sincronizar": true.
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1080, 1920, 30
HZ = 1260          # horizonte
WL = 1700          # linha d'água no pé da rocha


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def sss(a, b, x):  # escalar
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def C(*c):
    return np.array(c, np.float32) / 255


def lerp(a, b, t):
    return a + (b - a) * t


def blur(a, r):
    """blur de array float 0..1 (2D) via PIL em 8 bits ampliados."""
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def blur_fast(a, r, k=4):
    h, w = a.shape[:2]
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))
    im = im.resize((w // k, h // k), Image.BILINEAR).filter(ImageFilter.GaussianBlur(r / k)).resize((w, h), Image.BILINEAR)
    return np.asarray(im, np.float32) / 255


def noise(w, h, seed, octs=6, base=3, aspect=1.0, decay=0.5):
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octs):
        gh = max(2, int(base * 2 ** o))
        gw = max(2, int(base * 2 ** o * aspect * w / h))
        g = rng.random((gh, gw)).astype(np.float32)
        im = Image.fromarray(g, "F").resize((w, h), Image.BICUBIC)
        acc += np.asarray(im, np.float32) * amp
        tot += amp
        amp *= decay
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min())


# ------------------------------------------------------------------ paletas (0 = tempestade, 1 = amanhecer)
STORM = dict(top=C(12, 16, 26), mid=C(34, 40, 54), hz=C(64, 72, 86), cd=C(20, 24, 33), cl=C(98, 108, 126),
             far=C(44, 56, 66), near=C(7, 14, 21), foam=C(208, 218, 226), rock=C(30, 31, 37), rim=C(140, 160, 190),
             haze=C(66, 74, 88), wall=C(36, 35, 41))
DAWN = dict(top=C(34, 46, 98), mid=C(214, 120, 104), hz=C(255, 208, 146), cd=C(104, 66, 92), cl=C(255, 194, 152),
            far=C(226, 156, 116), near=C(26, 30, 58), foam=C(255, 238, 214), rock=C(36, 25, 31), rim=C(255, 186, 112),
            haze=C(250, 186, 140), wall=C(66, 48, 54))


def pal(d):
    return {k: lerp(STORM[k], DAWN[k], d) for k in STORM}


# ------------------------------------------------------------------ geometria fixa
class Mundo:
    def __init__(self):
        self.Xs = np.arange(W, dtype=np.float32)[None, :]
        # céu e nuvens
        self.Ysky = (np.arange(HZ, dtype=np.float32) / HZ)[:, None]
        self.nuv = noise(W * 2, HZ, 11, octs=7, base=3, aspect=0.42)
        self.nuv2 = noise(W * 2, HZ, 12, octs=5, base=2, aspect=0.3)
        # mar
        ys = np.arange(HZ, H, dtype=np.float32)
        self.P = ((ys - HZ) / (H - HZ))[:, None]
        self.sc = 0.035 + self.P
        self.dd = 1.0 / self.sc
        self.marn = noise(W, H - HZ, 21, octs=6, base=4, aspect=0.35)
        # rocha
        self.rocha_mask()
        self.rtex = noise(W, H, 31, octs=5, base=5, aspect=1.0, decay=0.5)
        self.rstr = noise(W, H, 32, octs=4, base=8, aspect=0.18)
        self.drain = noise(W, H, 33, octs=5, base=3, aspect=5.0)
        # rosto esquerdo da rocha
        m = self.mask > 0.5
        self.left = np.array([np.argmax(m[y]) if m[y].any() else -1 for y in range(H)])
        # pós
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.52) / (H * 0.6)) ** 2)
        self.vig = (1 - 0.5 * np.clip(r, 0, 1.4) ** 2.4)[..., None].astype(np.float32)
        rng = np.random.default_rng(5)
        self.grain = [(rng.normal(0, 0.022, (H // 2, W // 2)).astype(np.float32)) for _ in range(6)]
        self.house_cache = {}

    def rocha_mask(self):
        pts = [(150, 1920), (188, 1760), (206, 1680), (224, 1600), (212, 1550), (238, 1480), (262, 1420), (250, 1372),
               (282, 1312), (312, 1262), (336, 1196), (352, 1168), (372, 1206), (404, 1226), (446, 1214), (480, 1226),
               (522, 1216), (700, 1216), (728, 1228), (770, 1250), (812, 1258), (852, 1296), (884, 1344), (906, 1392),
               (934, 1462), (962, 1540), (1002, 1630), (1042, 1760), (1064, 1920)]
        rng = np.random.default_rng(3)
        det = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            plat = y0 == y1 == 1216
            for k in range(6):
                f = k / 6
                jx = 0 if plat else rng.normal(0, 4)
                jy = 0 if plat else rng.normal(0, 4)
                det.append((x0 + (x1 - x0) * f + jx, y0 + (y1 - y0) * f + jy))
        det.append(pts[-1])
        S = 2
        im = Image.new("L", (W * S, H * S), 0)
        ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in det], fill=255)
        im = im.resize((W, H), Image.LANCZOS)
        self.mask = np.asarray(im, np.float32) / 255
        self.mblur = blur(self.mask, 28)
        gy, gx = np.gradient(self.mblur)
        self.gx, self.gy = gx * 40, gy * 40
        tgy, tgx = np.gradient(blur(self.mask, 6))
        self.egx, self.egy = tgx * 12, tgy * 12

    def rocha_rgb(self, p, luz=(-0.62, -0.78), rim_k=1.0):
        lx, ly = luz
        lam = np.clip(-(self.gx * lx + self.gy * ly), 0, 1)
        edge = np.clip(-(self.egx * lx + self.egy * ly), 0, 1)
        bt = np.gradient(self.rtex, axis=1) * 90 * lx + np.gradient(self.rtex, axis=0) * 90 * ly
        tex = 0.62 + 0.45 * self.rtex + 0.35 * (self.rstr - 0.5) + np.clip(-bt * 0.6, -0.25, 0.25)
        yfade = np.clip((np.arange(H, dtype=np.float32)[:, None] - 1200) / 480, 0, 1)
        base = p["rock"] * (tex * (1.0 - 0.35 * yfade))[..., None]
        rim = p["rim"] * (lam * 0.32 + edge ** 1.5 * 0.55)[..., None] * rim_k * (0.75 + 0.5 * self.rtex)[..., None]
        return base + rim

    # casa no platô
    def casa(self, d):
        key = round(d, 2)
        if key in self.house_cache:
            return self.house_cache[key]
        p = pal(d)
        S = 3
        w, h = 260, 250
        cv = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        dr = ImageDraw.Draw(cv)
        wall = tuple(int(v * 255) for v in p["wall"])
        dark = tuple(int(v * 255 * 0.7) for v in p["wall"])
        rimc = tuple(int(min(255, v * 255)) for v in p["rim"])

        def P(*xy):
            return [(x * S, y * S) for x, y in xy]
        # base em y=250 (local); parede 70..200 x, 150..250 y
        dr.rectangle(P((150, 64), (170, 120))[0] + P((150, 64), (170, 120))[1], fill=dark)       # chaminé
        dr.polygon(P((40, 250), (40, 160), (210, 160), (210, 250)), fill=wall + (255,))          # parede
        dr.polygon(P((24, 166), (125, 92), (226, 166)), fill=dark + (255,))                       # telhado
        dr.line(P((24, 166), (125, 92)), fill=rimc + (255,), width=4 * S)                          # luz no telhado
        dr.line(P((40, 168), (40, 250)), fill=rimc + (160,), width=2 * S)
        cv = cv.resize((w, h), Image.LANCZOS)
        arr = np.asarray(cv, np.float32) / 255
        jan = Image.new("L", (w * S, h * S), 0)
        dj = ImageDraw.Draw(jan)
        dj.rectangle(P((70, 188), (102, 222))[0] + P((70, 188), (102, 222))[1], fill=255)
        dj.rectangle(P((148, 188), (180, 222))[0] + P((148, 188), (180, 222))[1], fill=255)
        jan = np.asarray(jan.resize((w, h), Image.LANCZOS), np.float32) / 255
        cruz = np.zeros_like(jan)
        cruz[203:206, 70:102] = 1
        cruz[188:222, 85:88] = 1
        cruz[203:206, 148:180] = 1
        cruz[188:222, 163:166] = 1
        jan = jan * (1 - cruz * 0.85)
        self.house_cache[key] = (arr, jan)
        return arr, jan


M = None


# ------------------------------------------------------------------ partes
def ceu(t, p, clear, flash, sol):
    y = M.Ysky
    g1 = lerp(p["top"], p["mid"], ss(0, 0.62, y)[..., None] if False else ss(0.0, 0.62, y)[..., None])
    sky = lerp(g1, p["hz"], ss(0.55, 1.0, y)[..., None])
    sky = np.broadcast_to(sky, (HZ, W, 3)).copy()
    if sol is not None:
        sx, sy, sw = sol
        yy = np.arange(HZ, dtype=np.float32)[:, None]
        r = np.sqrt((M.Xs - sx) ** 2 + (yy - sy) ** 2)
        glow = (np.exp(-r / 90) * 0.55 + np.exp(-r / 380) * 0.2) * sw
        disc = ss(52, 47, r) * sw
        sky += (C(255, 210, 150) * glow[..., None])
        sky = lerp(sky, C(255, 246, 220), disc[..., None])
    off = int(t * 26) % W
    n = M.nuv[:, off:off + W]
    n2 = M.nuv2[:, (off // 2):(off // 2) + W]
    th = lerp(0.28, 0.66, clear)
    dens = ss(th, th + 0.24, n * 0.75 + n2 * 0.25)
    dens *= (0.55 + 0.45 * ss(0.0, 0.3, M.Ysky)) * 1.0
    up = np.roll(n, 9, axis=0)
    light = np.clip((n - up) * 7 + 0.45, 0, 1)
    lower = M.Ysky
    cl = lerp(p["cd"], p["cl"], (light * 0.75 + lower * 0.35 * (0.3 + p["mid"][0]))[..., None].clip(0, 1))
    if sol is not None:
        sx, sy, sw = sol
        yy = np.arange(HZ, dtype=np.float32)[:, None]
        r = np.sqrt((M.Xs - sx) ** 2 + (yy - sy) ** 2)
        cl += C(255, 170, 110) * (np.exp(-r / 380) * 0.35 * sw * (1 - light * 0.5))[..., None]
    sky = lerp(sky, cl, (dens * 0.96)[..., None])
    if flash > 0:
        sky += C(170, 185, 230) * (flash * (0.25 + 0.75 * dens))[..., None]
    return sky, dens


def mar(t, p, calm, sol, flash):
    A = lerp(1.0, 0.28, calm)
    X, P, dd = M.Xs, M.P, M.dd
    w1 = np.sin(dd * 5.2 - t * 2.3 + np.sin(X * 0.0035 / M.sc + t * 0.5) * 2.2)
    w2 = np.sin(X * 0.0047 / M.sc + dd * 2.9 - t * 1.6 + 1.3)
    nn = M.marn
    h = 0.55 * w1 + 0.3 * w2 + 0.3 * (nn - 0.5)
    base = lerp(p["far"], p["near"], (P ** 0.55)[..., None])
    base = lerp(base, p["haze"], (ss(0.07, 0.0, P) * 0.7)[..., None])
    out = base * (1 + (h * 0.09 * A)[..., None])
    spec = ss(0.5, 0.98, h) * (0.12 + 0.3 * (1 - P)) * (0.35 + 0.65 * A)
    out = out + p["foam"] * (spec * 0.35)[..., None]
    wc = ss(0.78, 0.95, h * 0.6 + nn * 0.55) * A * ss(0.02, 0.2, P) * 0.55
    out = lerp(out, p["foam"], wc[..., None])
    if sol is not None:
        sx, sy, sw = sol
        wid = 26 + 420 * P
        refl = np.exp(-((X - sx) / wid) ** 2) * (0.25 + 0.75 * ss(0.15, 0.95, h)) * sw
        spark = ss(0.92, 1.0, h * 0.5 + nn * 0.6) * np.exp(-((X - sx) / (wid * 2.2)) ** 2) * sw
        out += C(255, 196, 120) * refl[..., None] * 0.85 + C(255, 240, 210) * spark[..., None] * 0.9
    if flash > 0:
        out += C(150, 165, 200) * (flash * 0.35 * (1 - P * 0.6))[..., None]
    return out


class Onda:
    """onda que cresce, vem da esquerda e explode no rosto esquerdo da rocha em t_imp"""

    def __init__(self, t_imp, forca, seed, aprox=True):
        self.t_imp, self.f, self.aprox = t_imp, forca, aprox
        rng = np.random.default_rng(seed)
        n = int(2600 * forca)
        y0 = rng.uniform(1330, WL - 20, n)
        x0 = np.array([M.left[int(y)] for y in y0], np.float32) + rng.normal(0, 10, n)
        self.o = np.stack([x0, y0], 1)
        up = rng.uniform(0.35, 1.0, n) ** 0.8
        self.v = np.stack([rng.normal(-120, 260, n) + 90 * (1 - up), -(500 + 1250 * up) * forca * rng.uniform(0.7, 1.1, n)], 1)
        self.dt = rng.uniform(0, 0.28, n)
        self.r = rng.uniform(1.2, 4.5, n)
        self.life = rng.uniform(1.0, 2.1, n)
        k = int(90 * forca)
        self.mo = np.stack([rng.uniform(170, 470, k), rng.uniform(1300, WL - 30, k)], 1)
        self.mv = np.stack([rng.normal(-60, 90, k), -rng.uniform(150, 520, k) * forca], 1)
        self.mr = rng.uniform(40, 120, k)
        self.mdt = rng.uniform(0, 0.4, k)

    def corpo(self, t):
        """polígono da onda antes do impacto"""
        if not self.aprox:
            return None
        rel = t - self.t_imp
        if rel > 0.35 or rel < -3.2:
            return None
        face = float(M.left[WL - 60]) - 10
        xf = face + min(0, rel) * 330
        grow = sss(-3.2, -0.6, rel) * (1 - sss(0.0, 0.35, rel))
        Hw = 300 * self.f * grow
        L = 820
        xs = np.linspace(xf - L, xf + 25, 90)
        u = np.clip((xs - (xf - L)) / L, 0, 1)
        prof = (u ** 2.2) * (1 - u) ** 0.35 * 2.6
        prof = prof / prof.max() if prof.max() > 0 else prof
        ys = WL + 15 - Hw * prof + 6 * np.sin(xs * 0.03 + t * 3)
        return xs, ys, Hw

    def spray(self, t, dl, dm):
        rel = t - self.t_imp
        if rel < 0 or rel > 3.0:
            return 0
        a = rel - self.dt
        ok = (a > 0) & (a < self.life)
        if ok.any():
            aa = a[ok]
            pos = self.o[ok] + self.v[ok] * aa[:, None] + np.stack([np.zeros_like(aa), 0.5 * 1500 * aa ** 2], 1)
            al = (1 - aa / self.life[ok]) ** 1.4
            vel = self.v[ok] + np.stack([np.zeros_like(aa), 1500 * aa], 1)
            rr = self.r[ok] * (1 + aa * 0.6)
            for (x, y), (vx, vy), r, A in zip(pos, vel, rr, al):
                if -40 < x < W + 40 and 0 < y < H:
                    dl.line((x, y, x - vx * 0.022, y - vy * 0.022), fill=int(235 * A), width=max(1, int(r)))
        a = rel - self.mdt
        for (ox, oy), (vx, vy), r, aa in zip(self.mo, self.mv, self.mr, a):
            if 0 < aa < 2.6:
                x, y = ox + vx * aa, oy + vy * aa + 120 * aa ** 2
                R = r * (1 + aa * 1.3)
                A = (1 - aa / 2.6) ** 1.6 * 190 * self.f
                dm.ellipse((x - R, y - R, x + R, y + R), fill=int(min(255, A)))
        return 1


def chuva_layer(t, inten, ang, seed=7):
    if inten <= 0:
        return None
    rng = np.random.default_rng(seed)
    n = int(1500 * inten)
    x0 = rng.uniform(-400, W + 400, n)
    y0 = rng.uniform(0, H, n)
    sp = rng.uniform(1700, 2600, n)
    ln = rng.uniform(28, 70, n)
    al = rng.uniform(50, 130, n)
    im = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(im)
    y = (y0 + sp * t) % (H + 100) - 50
    x = x0 + (y - y0) * ang
    x = (x + 400) % (W + 800) - 400
    dx, dy = ang, 1.0
    nrm = math.hypot(dx, dy)
    for xi, yi, li, ai in zip(x, y, ln, al):
        dr.line((xi, yi, xi + dx / nrm * li, yi + dy / nrm * li), fill=int(ai), width=2)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255


def raio_layer(seed):
    rng = np.random.default_rng(seed)
    x, y = rng.uniform(560, 900), 120.0
    pts = [(x, y)]
    br = []
    while y < HZ - 30:
        y += rng.uniform(25, 60)
        x += rng.normal(0, 26)
        pts.append((x, y))
        if rng.random() < 0.18:
            bx, by = x, y
            b = [(bx, by)]
            for _ in range(rng.integers(3, 7)):
                by += rng.uniform(20, 45)
                bx += rng.normal(18 * np.sign(rng.normal()), 20)
                b.append((bx, by))
            br.append(b)
    im = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(im)
    dr.line(pts, fill=255, width=4)
    for b in br:
        dr.line(b, fill=170, width=2)
    core = np.asarray(im, np.float32) / 255
    glow = blur_fast(core, 18, 2) * 3.0 + blur_fast(core, 70, 4) * 2.0
    return np.clip(core + glow, 0, 1.5)


def flash_env(t, ts):
    r = t - ts
    if r < 0 or r > 1.2:
        return 0.0
    e = math.exp(-r * 7)
    if 0.08 < r < 0.14:
        e *= 0.25
    if 0.2 < r < 0.32:
        e = max(e, 0.6 * math.exp(-(r - 0.2) * 6))
    return e


def passaros(dr, t):
    for i, (x0, y0, sp, s) in enumerate([(-80, 560, 95, 1.0), (-200, 610, 88, 0.8), (-150, 500, 102, 0.65)]):
        x, y = x0 + sp * t + 120, y0 + 12 * math.sin(t * 0.8 + i)
        fl = math.sin(t * 7 + i * 1.7)
        a = 26 * s
        dr.line([(x - a, y - fl * 10 * s), (x - a * 0.4, y - 3 * s), (x, y + 2 * s), (x + a * 0.4, y - 3 * s),
                 (x + a, y - fl * 10 * s)], fill=255, width=max(2, int(5 * s)), joint="curve")


# ------------------------------------------------------------------ quadro
def quadro(t, c):
    p = pal(c["d"](t))
    clear = c["clear"](t)
    calm = c["calm"](t)
    fl = sum(flash_env(t, ts) for ts, _ in c.get("raios", []))
    sol = None
    sw = sss(0.45, 0.9, c["d"](t))
    if sw > 0 and "sol" in c:
        sx, sy = c["sol"](t)
        sol = (sx, sy, sw)
    img = np.empty((H, W, 3), np.float32)
    sky, dens = ceu(t, p, clear, fl, sol)
    img[:HZ] = sky
    for ts, seed in c.get("raios", []):
        e = flash_env(t, ts)
        if e > 0.02:
            if seed not in RAIOS:
                RAIOS[seed] = raio_layer(seed)
            rl = RAIOS[seed][:HZ]
            img[:HZ] += C(200, 215, 255) * (rl * e)[..., None]
    sea = mar(t, p, calm, sol, fl)
    img[HZ:] = sea
    # raios de luz (abertura nas nuvens)
    if c.get("feixe"):
        k = c["feixe"](t)
        if k > 0:
            yy = np.arange(H, dtype=np.float32)[:, None]
            ang = np.arctan2(M.Xs - 760, yy + 200)
            beams = (0.5 + 0.5 * np.sin(ang * 23 + 1.0)) ** 3 * np.exp(-((M.Xs - 760 - (yy + 200) * 0.25) / 520) ** 2)
            beams *= ss(1600, 300, yy)
            img += lerp(C(200, 210, 225), p["hz"], 0.5) * (beams * 0.16 * k)[..., None]
    # rocha
    rk = c.get("rim_k", 1.0) * (1 + fl * 1.5)
    if "rocha" not in CACHE or CACHE["rocha"][0] != round(c["d"](t), 2) or fl > 0.02:
        luz = (-0.62, -0.78) if c["d"](t) < 0.5 else (0.6, -0.8)
        CACHE["rocha"] = (round(c["d"](t), 2) if fl <= 0.02 else -1, M.rocha_rgb(p, luz, rk))
    rr = CACHE["rocha"][1]
    m = M.mask[..., None]
    img = img * (1 - m) + rr * m
    # escorrer de espuma na rocha
    if c.get("escorre"):
        k = c["escorre"](t)
        if k > 0:
            off = int(t * 230) % H
            dn = np.roll(M.drain, off, axis=0)
            face = ss(560, 300, M.Xs) * ss(1230, 1300, np.arange(H, dtype=np.float32)[:, None])
            f = M.mask * ss(0.55, 0.78, dn) * face * k
            img = lerp(img, p["foam"], (f * 0.8)[..., None])
    # casa
    if c.get("casa"):
        arr, jan = M.casa(c["d"](t))
        hx, hy = 612 - 130, 1218 - 250
        h_, w_ = arr.shape[:2]
        reg = img[hy:hy + h_, hx:hx + w_]
        a = arr[..., 3:4]
        reg[:] = reg * (1 - a) + arr[..., :3] * a
        lw = c.get("janela", lambda t: 1.0)(t) * (0.93 + 0.07 * math.sin(t * 9) * math.sin(t * 3.3))
        reg[:] = lerp(reg, C(255, 196, 112) * 1.15, (jan * lw)[..., None])
        CACHE["janela"] = (hx, hy, jan, lw)
    # ondas
    dl_im = Image.new("L", (W, H), 0)
    dm_im = Image.new("L", (W, H), 0)
    dl, dm = ImageDraw.Draw(dl_im), ImageDraw.Draw(dm_im)
    tem_spray = False
    for o in c.get("ondas", []):
        cp = o.corpo(t)
        if cp is not None and cp[2] > 3:
            xs, ys, Hw = cp
            im = Image.new("L", (W, H), 0)
            ImageDraw.Draw(im).polygon(list(zip(xs, ys)) + [(xs[-1], WL + 80), (xs[0], WL + 80)], fill=255)
            body = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
            yy = np.arange(H, dtype=np.float32)[:, None]
            top = WL - Hw
            tt = np.clip((yy - top) / max(Hw, 1), 0, 1)
            wc = lerp(lerp(lerp(p["far"], C(70, 120, 128), 0.5), p["foam"], 0.35), p["near"], tt[..., None] ** 0.8)
            img = lerp(img, wc, body[..., None])
            lip = Image.new("L", (W, H), 0)
            n = len(xs)
            ImageDraw.Draw(lip).line(list(zip(xs[int(n * 0.55):], ys[int(n * 0.55):])), fill=255, width=20)
            lp = np.asarray(lip.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255
            img = lerp(img, p["foam"], (lp * 0.95)[..., None])
        tem_spray |= bool(o.spray(t, dl, dm))
    # água na base da rocha (frente)
    y0w = WL - 70
    yb = np.arange(y0w, H, dtype=np.float32)[:, None]
    nivel = c.get("nivel", lambda t: 0.0)(t)
    yw = WL - nivel + 10 * np.sin(M.Xs * 0.013 + t * 2.1) + 6 * np.sin(M.Xs * 0.031 - t * 3.3) * lerp(1, 0.4, calm)
    wm = ss(yw - 2, yw + 2, yb) * M.mask[y0w:]
    reg = img[y0w:]
    reg[:] = lerp(reg, sea[y0w - HZ:], wm[..., None])
    nb = np.roll(M.marn[0:H - y0w], int(t * 40), axis=1)
    espuma = np.exp(-((yb - yw - 6) / 10) ** 2) * np.clip(M.mblur[y0w:] * 2.2, 0, 1) * ss(0.35, 0.75, nb)
    espuma += np.exp(-((yb - yw - 22) / 16) ** 2) * np.clip(M.mblur[y0w:] * 1.5, 0, 1) * ss(0.55, 0.85, nb) * 0.6
    reg[:] = lerp(reg, p["foam"], np.clip(espuma * lerp(0.85, 0.4, calm), 0, 0.85)[..., None])
    # spray e névoa
    if tem_spray:
        sl = np.asarray(dl_im.filter(ImageFilter.GaussianBlur(1.1)), np.float32) / 255
        sl = np.clip(sl + blur_fast(sl, 10, 2) * 0.8, 0, 1)
        ml = blur_fast(np.asarray(dm_im, np.float32) / 255, 36, 4)
        img = lerp(img, lerp(p["haze"], p["foam"], 0.4), np.clip(ml * 0.75, 0, 0.75)[..., None])
        img = lerp(img, p["foam"] * (1 + fl * 0.4), np.clip(sl * 0.95, 0, 0.95)[..., None])
    # fumaça
    if c.get("fumaca"):
        vento = c["fumaca"]
        fm = Image.new("L", (W, H), 0)
        df = ImageDraw.Draw(fm)
        for i in range(14):
            a = (t * 0.55 + i / 14) % 1.0
            x = 612 + 30 + vento * a * 260 + 10 * math.sin(i * 2 + t)
            y = 1218 - 250 + 64 - a * (90 if vento > 0.5 else 260)
            r = 10 + a * 46
            df.ellipse((x - r, y - r, x + r, y + r), fill=int(90 * (1 - a) ** 1.3))
        fml = blur_fast(np.asarray(fm, np.float32) / 255, 14, 2)
        img = lerp(img, p["haze"] * 1.1, np.clip(fml, 0, 0.6)[..., None])
    # pássaros
    if c.get("passaros"):
        bi = Image.new("L", (W, H), 0)
        passaros(ImageDraw.Draw(bi), t)
        bl = np.asarray(bi.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
        img = lerp(img, C(40, 26, 40), bl[..., None])
    # chuva
    ch = chuva_layer(t, c.get("chuva", lambda t: 0)(t), c.get("ang", 0.25))
    if ch is not None:
        img = img + lerp(C(170, 185, 205), p["haze"], 0.3) * (ch * 0.42)[..., None]
    # brilho da janela (bloom quente)
    if c.get("casa"):
        hx, hy, jan, lw = CACHE["janela"]
        g = np.zeros((H, W), np.float32)
        g[hy:hy + jan.shape[0], hx:hx + jan.shape[1]] = jan
        gl = blur_fast(g, 40, 4) * 2.2 + blur_fast(g, 120, 8) * 1.8
        img += C(255, 170, 90) * (gl * lw * c.get("glow_k", 1.0))[..., None]
    # pós: bloom, vinheta, grão
    small = Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)
    sm = np.asarray(small, np.float32) / 255
    br = np.clip((sm - 0.62) / 0.38, 0, 1)
    bl = Image.fromarray((br * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)
    img += np.asarray(bl, np.float32) / 255 * 0.32
    img *= M.vig
    gr = M.grain[int(t * FPS) % len(M.grain)]
    img += np.repeat(np.repeat(gr, 2, 0), 2, 1)[..., None]
    img = img / (1 + 0.12 * img)  # leve compressão de altas luzes
    return (np.clip(img, 0, 1) ** 0.98 * 255).astype(np.uint8)


RAIOS, CACHE = {}, {}


def const(v):
    return lambda t: v


def rampa(a, b, t0, t1):
    return lambda t: a + (b - a) * sss(t0, t1, t)


def cenas():
    return {
        # 1. capa: a onda explode na rocha, raio no céu
        1: dict(dur=5.0, d=const(0.0), clear=const(0.05), calm=const(0.0), chuva=const(1.0), ang=0.28,
                raios=[(0.36, 101)], ondas=[Onda(0.0, 1.25, 1), Onda(3.3, 1.0, 2)], escorre=rampa(0.6, 0.2, 1.5, 4.5)),
        # 2. a onda vem gritando e bate com força
        2: dict(dur=5.0, d=const(0.0), clear=const(0.08), calm=const(0.05), chuva=const(0.85), ang=0.3,
                raios=[(3.0, 102)], ondas=[Onda(2.1, 1.35, 3)], escorre=rampa(0.0, 0.8, 2.6, 3.6)),
        # 3. e vai embora: espuma escorre, a água baixa
        3: dict(dur=4.6, d=const(0.04), clear=rampa(0.1, 0.22, 0, 4.6), calm=rampa(0.3, 0.55, 0, 4.6),
                chuva=rampa(0.55, 0.25, 0, 4.6), ang=0.22, ondas=[Onda(-0.9, 1.0, 4, aprox=False)],
                escorre=rampa(1.0, 0.25, 0.3, 4.6), nivel=rampa(0, -26, 0, 4.0)),
        # 4. Marco Aurélio: as ondas quebram cada vez menores, o céu abre
        4: dict(dur=8.0, d=rampa(0.04, 0.3, 0, 8), clear=rampa(0.2, 0.62, 0.5, 8), calm=rampa(0.45, 0.88, 0, 7.5),
                chuva=rampa(0.3, 0.0, 0, 4.5), ang=0.15, ondas=[Onda(0.9, 0.85, 5), Onda(3.7, 0.55, 6), Onda(6.3, 0.32, 7)],
                escorre=rampa(0.5, 0.0, 1.0, 7.0), feixe=rampa(0.0, 1.0, 2.0, 7.5)),
        # 5. a casa sobre a rocha: chuva, vento, raio — e não cai
        5: dict(dur=8.0, d=const(0.0), clear=const(0.06), calm=const(0.12), chuva=const(1.0), ang=0.48,
                raios=[(4.3, 103)], ondas=[Onda(1.4, 1.1, 8), Onda(5.6, 1.05, 9)], casa=True, fumaca=1.0,
                escorre=rampa(0.3, 0.6, 1.8, 3.0), glow_k=1.0),
        # 6. a tempestade passa: amanhece
        6: dict(dur=5.0, d=rampa(0.28, 0.92, 0, 4.4), clear=rampa(0.35, 0.86, 0, 4.4), calm=rampa(0.7, 0.96, 0, 4),
                casa=True, fumaca=0.1, sol=lambda t: (800, HZ + 50 - 170 * sss(0.4, 5.0, t)), feixe=rampa(1.0, 0.4, 0, 5),
                glow_k=0.6),
        # 7. chamada final: calma dourada, pássaros
        7: dict(dur=7.0, d=const(1.0), clear=const(0.9), calm=const(1.0), casa=True, fumaca=0.05, passaros=True,
                sol=lambda t: (800, HZ - 120 - 6 * t), glow_k=0.45, janela=const(0.6)),
    }


def render(n, pasta):
    global M
    if M is None:
        M = Mundo()
    c = cenas()[n]
    out = Path(pasta) / f"cena{n}.mp4"
    nf = int(c["dur"] * FPS)
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    CACHE.clear()
    for i in range(nf):
        ff.stdin.write(quadro(i / FPS, c).tobytes())
    ff.stdin.close()
    ff.wait()
    print("ok", out)


if __name__ == "__main__":
    pasta = sys.argv[2]
    Path(pasta).mkdir(parents=True, exist_ok=True)
    alvo = sys.argv[1]
    if alvo.startswith("frame"):  # frame:<cena>:<t>
        _, n, t = alvo.split(":")
        M = Mundo()
        Image.fromarray(quadro(float(t), cenas()[int(n)])).save(Path(pasta) / f"q{n}_{t}.jpg", quality=90)
    else:
        for n in ([1, 2, 3, 4, 5, 6, 7] if alvo == "all" else [int(x) for x in alvo.split(",")]):
            render(n, pasta)
