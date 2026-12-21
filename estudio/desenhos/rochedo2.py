"""Metáfora desenhada por código (v2): a casa sobre a rocha na tempestade.
Sem IA e sem imagens de terceiros: numpy (céu/mar) + skia (vetores).
python estudio/desenhos/rochedo2.py <cenas: 1,2,...|all|frame:N:t> <pasta>
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import skia
from PIL import Image, ImageFilter
from scipy.ndimage import distance_transform_edt
from scipy.spatial import Delaunay

W, H, FPS = 1080, 1920, 30
HZ = 1330
WL = 1765
HX, HB = 600, 1288       # centro e base da casa


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def sss(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def C(*c):
    return np.array(c, np.float32) / 255


def lerp(a, b, t):
    return a + (b - a) * t


def c4(rgb, a=1.0):
    r, g, b = [float(min(1, max(0, v))) for v in rgb]
    return skia.Color4f(r, g, b, float(a))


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
        acc += np.asarray(Image.fromarray(g, "F").resize((w, h), Image.BICUBIC), np.float32) * amp
        tot += amp
        amp *= decay
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min())


STORM = dict(top=C(10, 14, 24), mid=C(28, 36, 50), hz=C(62, 74, 88), cd=C(16, 20, 30), cl=C(88, 102, 124),
             far=C(46, 62, 72), near=C(6, 14, 22), foam=C(214, 226, 232), rock=C(40, 43, 54), amb=0.26,
             rim=C(150, 172, 205), haze=C(62, 74, 90), wall=C(70, 66, 70), roof=C(38, 34, 40))
DAWN = dict(top=C(30, 44, 98), mid=C(208, 118, 110), hz=C(255, 206, 150), cd=C(98, 62, 92), cl=C(255, 192, 152),
            far=C(224, 154, 120), near=C(28, 30, 62), foam=C(255, 240, 218), rock=C(70, 48, 58), amb=0.42,
            rim=C(255, 190, 120), haze=C(248, 184, 142), wall=C(128, 96, 92), roof=C(70, 46, 54))
WARM = C(255, 186, 96)


def pal(d):
    return {k: lerp(STORM[k], DAWN[k], d) for k in STORM}


# ------------------------------------------------------------------ mundo fixo
class Mundo:
    def __init__(self):
        self.Xs = np.arange(W, dtype=np.float32)[None, :]
        self.Ysky = (np.arange(HZ, dtype=np.float32) / HZ)[:, None]
        self.n_near = noise(W * 2, HZ, 11, octs=7, base=3, aspect=0.45)
        self.n_mid = noise(W * 2, HZ, 12, octs=6, base=3, aspect=0.3)
        self.n_far = noise(W * 2, HZ, 13, octs=5, base=4, aspect=0.15)
        ys = np.arange(HZ, H, dtype=np.float32)
        self.P = ((ys - HZ) / (H - HZ))[:, None]
        self.sc = 0.035 + self.P
        self.dd = 1.0 / self.sc
        self.marn = noise(W * 2, H - HZ, 21, octs=6, base=4, aspect=0.35)
        self.lace = noise(W * 2, H - HZ, 22, octs=5, base=6, aspect=0.6)
        self.geo()
        self.rtex = noise(W, H, 31, octs=6, base=8, aspect=1.0, decay=0.55)
        self.drain = noise(W, H, 33, octs=5, base=3, aspect=5.0)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.5) / (H * 0.62)) ** 2)
        self.vig = (1 - 0.48 * np.clip(r, 0, 1.4) ** 2.3)[..., None].astype(np.float32)
        self.paper = (np.random.default_rng(5).normal(0, 0.012, (H, W)).astype(np.float32))[..., None]
        self.casa_geo()

    def geo(self):
        pts = [(232, 1920), (252, 1820), (270, 1750), (262, 1700), (282, 1630), (274, 1580), (300, 1510), (292, 1462),
               (322, 1404), (340, 1362), (350, 1318), (362, 1240), (382, 1306), (404, 1298), (432, 1306), (458, 1294),
               (480, 1289), (720, 1289), (744, 1298), (772, 1318), (798, 1324), (824, 1350), (846, 1388), (860, 1430),
               (884, 1480), (900, 1540), (922, 1600), (948, 1670), (976, 1750), (1000, 1920)]
        rng = np.random.default_rng(3)
        det = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 22))
            plat = y0 == y1 == 1289
            for k in range(n):
                f = k / n
                j = 0 if (plat or k == 0) else 3.5
                det.append((x0 + (x1 - x0) * f + rng.normal(0, j), y0 + (y1 - y0) * f + rng.normal(0, j)))
        det.append(pts[-1])
        self.poly = det
        path = skia.Path()
        path.moveTo(*det[0])
        for p in det[1:]:
            path.lineTo(*p)
        path.close()
        self.rpath = path
        # máscara
        arr = np.zeros((H, W, 4), np.uint8)
        s = skia.Surface(arr)
        s.getCanvas().drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
        self.mask = arr[..., 0].astype(np.float32) / 255
        self.mblur = blur_fast(self.mask, 26, 2)
        m = self.mask > 0.5
        self.left = np.array([np.argmax(m[y]) if m[y].any() else -1 for y in range(H)])
        # facetas
        dt = distance_transform_edt(m)
        pts_in = []
        tries = rng.uniform([240, 1236], [1000, 1900], (20000, 2))
        for x, y in tries:
            if self.mask[int(y), int(x)] < 0.95:
                continue
            r = 26 if y < 1560 else 40
            if all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b in pts_in[-400:]):
                pts_in.append((x, y))
        V = np.array(det + pts_in, np.float64)
        z = np.array([0.0 if i < len(det) else 3.4 * dt[int(y), int(x)] ** 0.82 + rng.normal(0, 14)
                      for i, (x, y) in enumerate(V)])
        tri = Delaunay(V)
        T = []
        for a, b, c in tri.simplices:
            cx, cy = (V[a] + V[b] + V[c]) / 3
            if self.mask[min(H - 1, int(cy)), min(W - 1, int(cx))] > 0.5:
                T.append((a, b, c))
        T = np.array(T)
        P3 = np.c_[V, z]
        n = np.cross(P3[T[:, 1]] - P3[T[:, 0]], P3[T[:, 2]] - P3[T[:, 0]])
        n *= np.sign(n[:, 2:3] + 1e-9)
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        self.V, self.T, self.N = V, T, n
        self.cen = (V[T[:, 0]] + V[T[:, 1]] + V[T[:, 2]]) / 3
        self.var = rng.uniform(0.9, 1.1, len(T))
        self.tpaths = []
        for a, b, c in T:
            p = skia.Path()
            p.moveTo(*V[a]); p.lineTo(*V[b]); p.lineTo(*V[c]); p.close()
            self.tpaths.append(p)

    def casa_geo(self):
        rng = np.random.default_rng(9)
        st = []
        y = -14
        while y > -118:
            x = -95 + rng.uniform(0, 10)
            while x < 95:
                w = rng.uniform(16, 30)
                st.append((x, y - 12, min(w - 2, 95 - x), 11))
                x += w
            y -= 13
        self.stones = st


M = None


# ------------------------------------------------------------------ céu e mar (numpy)
def nuvem(n, off, th, soft):
    nn = n[:, off:off + W]
    dens = ss(th, th + soft, nn)
    up = np.roll(nn, 10, axis=0)
    light = np.clip((nn - up) * 8 + 0.45, 0, 1)
    return dens, light


def ceu(t, p, clear, flash, sol, bolt_x):
    y = M.Ysky
    sky = lerp(lerp(p["top"], p["mid"], ss(0.0, 0.6, y)[..., None]), p["hz"], ss(0.55, 1.0, y)[..., None])
    sky = np.broadcast_to(sky, (HZ, W, 3)).copy()
    yy = np.arange(HZ, dtype=np.float32)[:, None]
    if sol is not None:
        sx, sy, sw = sol
        r = np.sqrt((M.Xs - sx) ** 2 + (yy - sy) ** 2)
        sky += C(255, 214, 160) * ((np.exp(-r / 80) * 0.5 + np.exp(-r / 360) * 0.22) * sw)[..., None]
        sky = lerp(sky, C(255, 248, 228), (ss(50, 45, r) * sw)[..., None])
    th = lerp(0.26, 0.64, clear)
    lay = [(M.n_far, 0.55, 1.0, 10, 0.6, th + 0.05), (M.n_mid, 0.18, 0.85, 22, 0.8, th), (M.n_near, -0.1, 0.5, 42, 0.97, th - 0.04)]
    for n, y0, y1, sp, op, thh in lay:
        off = int(t * sp) % W
        dens, light = nuvem(n, off, thh, 0.22)
        band = ss(y0 - 0.1, y0 + 0.08, y) * ss(y1 + 0.1, y1 - 0.08, y)
        dens = dens * band
        under = (y - y0) / max(0.01, (y1 - y0))
        tone = np.clip(light * 0.8 + 0.15 + under * 0.25 * (0.2 + p["mid"][0]), 0, 1)
        cl = lerp(p["cd"], p["cl"], tone[..., None])
        if sol is not None:
            sx, sy, sw = sol
            r = np.sqrt((M.Xs - sx) ** 2 + (yy - sy) ** 2)
            cl += C(255, 170, 110) * (np.exp(-r / 420) * 0.45 * sw * (1 - light * 0.4))[..., None]
        if flash > 0:
            r = np.sqrt((M.Xs - bolt_x) ** 2 + (yy - 260) ** 2)
            cl += C(175, 195, 240) * (flash * (0.25 + 0.9 * np.exp(-r / 380)) * (0.4 + light * 0.6))[..., None]
        sky = lerp(sky, cl, (dens * op)[..., None])
    if flash > 0:
        sky += C(120, 135, 170) * flash * 0.18
    return sky


def mar(t, p, calm, sol, flash):
    A = lerp(1.0, 0.25, calm)
    X, P, dd = M.Xs, M.P, M.dd
    w1 = np.sin(dd * 5.0 - t * 2.2 + np.sin(X * 0.0035 / M.sc + t * 0.5) * 2.2)
    w2 = np.sin(X * 0.0047 / M.sc + dd * 2.9 - t * 1.5 + 1.3)
    off = int(t * 30) % W
    nn = M.marn[:, off:off + W]
    h = 0.55 * w1 + 0.3 * w2 + 0.35 * (nn - 0.5)
    base = lerp(p["far"], p["near"], (P ** 0.5)[..., None])
    base = lerp(base, p["haze"], (ss(0.06, 0.0, P) * 0.75)[..., None])
    out = base * (1 + (h * 0.1 * A)[..., None])
    spec = ss(0.5, 0.98, h) * (0.12 + 0.3 * (1 - P)) * (0.35 + 0.65 * A)
    out = out + p["foam"] * (spec * 0.3)[..., None]
    lo = int(t * 18) % W
    lc = M.lace[:, lo:lo + W]
    lace = ss(0.045, 0.0, np.abs(lc - 0.5)) * ss(0.08, 0.5, P) * (0.25 + 0.75 * A) * ss(0.3, 0.8, h * 0.5 + 0.5)
    wc = ss(0.8, 0.95, h * 0.6 + nn * 0.55) * A * ss(0.02, 0.2, P) * 0.6
    out = lerp(out, p["foam"], np.clip(wc + lace * 0.18, 0, 0.8)[..., None])
    if sol is not None:
        sx, sy, sw = sol
        wid = 26 + 420 * P
        refl = np.exp(-((X - sx) / wid) ** 2) * (0.25 + 0.75 * ss(0.15, 0.95, h)) * sw
        spark = ss(0.92, 1.0, h * 0.5 + nn * 0.6) * np.exp(-((X - sx) / (wid * 2.2)) ** 2) * sw
        out += C(255, 196, 120) * refl[..., None] * 0.8 + C(255, 240, 210) * spark[..., None] * 0.9
    if flash > 0:
        out += C(150, 165, 200) * (flash * 0.3 * (1 - P * 0.6))[..., None]
    # reflexo quente da casa
    return out


# ------------------------------------------------------------------ onda e spray
class Onda:
    def __init__(self, t_imp, f, seed, aprox=True):
        self.t_imp, self.f, self.aprox = t_imp, f, aprox
        rng = np.random.default_rng(seed)
        n = int(2600 * f)
        y0 = rng.uniform(WL - 320, WL - 20, n)
        x0 = np.array([M.left[int(y)] for y in y0], np.float32) + rng.normal(0, 8, n)
        self.o = np.stack([x0, y0], 1)
        up = rng.uniform(0.3, 1.0, n) ** 0.8
        self.v = np.stack([rng.normal(-110, 240, n) + 120 * (1 - up), -(520 + 1350 * up) * f * rng.uniform(0.7, 1.1, n)], 1)
        self.dt = rng.uniform(0, 0.3, n)
        self.r = rng.uniform(1.0, 4.2, n)
        self.life = rng.uniform(1.0, 2.2, n)
        k = int(55 * f)
        self.mo = np.stack([rng.uniform(170, 460, k), rng.uniform(WL - 330, WL - 20, k)], 1)
        self.mv = np.stack([rng.normal(-50, 90, k), -rng.uniform(160, 560, k) * f], 1)
        self.mr = rng.uniform(36, 110, k)
        self.mdt = rng.uniform(0, 0.45, k)

    def desenha_corpo(self, cv, t, p):
        if not self.aprox:
            return
        rel = t - self.t_imp
        if rel > 0.4 or rel < -3.0:
            return
        g = sss(-3.0, -0.5, rel) * (1 - sss(0.0, 0.4, rel))
        Hh = 330 * self.f * g
        if Hh < 4:
            return
        face = float(M.left[WL - 80]) - 6
        xf = face + min(0, rel) * 330
        base = WL + 40
        x0 = xf - 980
        wob = 8 * math.sin(t * 3)
        path = skia.Path()
        path.moveTo(x0, base)
        path.cubicTo(x0 + 380, base - 0.12 * Hh, xf - 300, base - 0.98 * Hh + wob, xf - 70, base - Hh)
        path.cubicTo(xf + 20, base - Hh * 1.02, xf + 72, base - 0.86 * Hh, xf + 46, base - 0.64 * Hh)
        path.cubicTo(xf + 14, base - 0.5 * Hh, xf - 22, base - 0.28 * Hh, xf + 4, base)
        path.close()
        body = skia.Paint(AntiAlias=True)
        top = lerp(p["far"], C(56, 104, 114), 0.55)
        body.setShader(skia.GradientShader.MakeLinear(
            [skia.Point(0, base - Hh), skia.Point(0, base)], [c4(top, 0.97), c4(p["near"], 1.0)]))
        cv.drawPath(path, body)
        # luz atravessando a crista
        glow = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
        glow.setShader(skia.GradientShader.MakeRadial(skia.Point(xf - 90, base - 0.8 * Hh), Hh * 0.6,
                                                      [c4(C(80, 150, 150), 0.28), c4(C(0, 0, 0), 0)]))
        cv.drawPath(path, glow)
        # estrias de espuma na face
        st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=c4(p["foam"], 0.14))
        st.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5))
        for k in range(7):
            q = skia.Path()
            ox = xf - 520 + k * 70
            q.moveTo(ox, base - 0.1 * Hh)
            q.quadTo(ox + 120, base - (0.3 + 0.08 * k) * Hh, ox + 230 + k * 18, base - (0.55 + 0.05 * k) * Hh)
            cv.drawPath(q, st)
        # lábio de espuma
        lip = skia.Path()
        lip.moveTo(xf - 300, base - 0.95 * Hh)
        lip.cubicTo(xf - 150, base - 1.02 * Hh, xf + 20, base - 1.04 * Hh, xf + 46, base - 0.66 * Hh)
        for w, a, b in [(26, 0.35, 10), (12, 0.9, 3)]:
            lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=c4(p["foam"], a),
                            StrokeCap=skia.Paint.kRound_Cap)
            lp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b))
            cv.drawPath(lip, lp)
        rng = np.random.default_rng(int(t * 30))
        dp = skia.Paint(AntiAlias=True, Color=c4(p["foam"], 0.7))
        for _ in range(int(60 * g)):
            u = rng.uniform(0, 1)
            x = xf - 300 + 346 * u
            y = base - Hh * (0.95 + 0.08 * math.sin(u * 3.1)) - rng.uniform(0, 26) * g
            cv.drawCircle(x, y, rng.uniform(1.5, 4), dp)

    def desenha_spray(self, cv, t, p, flash):
        rel = t - self.t_imp
        if rel < 0 or rel > 3.2:
            return
        cor = lerp(p["foam"], C(255, 255, 255), flash * 0.5)
        a = rel - self.mdt
        mp = skia.Paint(AntiAlias=True)
        for (ox, oy), (vx, vy), r, aa in zip(self.mo, self.mv, self.mr, a):
            if 0 < aa < 1.9:
                x, y = ox + vx * aa, oy + vy * aa + 110 * aa ** 2
                R = r * (1 + aa * 1.3)
                A = min(0.2, (1 - aa / 1.9) ** 1.8 * 0.2 * self.f)
                mp.setColor(c4(lerp(p["haze"], cor, 0.55), A))
                mp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, R * 0.5))
                cv.drawCircle(x, y, R, mp)
        a = rel - self.dt
        ok = (a > 0) & (a < self.life)
        if not ok.any():
            return
        aa = a[ok]
        pos = self.o[ok] + self.v[ok] * aa[:, None] + np.stack([np.zeros_like(aa), 750 * aa ** 2], 1)
        vel = self.v[ok] + np.stack([np.zeros_like(aa), 1500 * aa], 1)
        al = (1 - aa / self.life[ok]) ** 1.3
        rr = self.r[ok]
        buckets = {}
        for (x, y), (vx, vy), r, A in zip(pos, vel, rr, al):
            if -40 < x < W + 40 and 0 < y < H:
                key = (min(3, int(A * 4)), min(2, int(r / 1.6)))
                buckets.setdefault(key, []).append((x, y, x - vx * 0.02, y - vy * 0.02))
        for (ka, kr), segs in buckets.items():
            pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.2 + kr * 1.3,
                            StrokeCap=skia.Paint.kRound_Cap, Color=c4(cor, 0.25 + 0.22 * ka))
            path = skia.Path()
            for x0, y0, x1, y1 in segs:
                path.moveTo(x0, y0); path.lineTo(x1, y1)
            cv.drawPath(path, pt)


# ------------------------------------------------------------------ rocha e casa (skia)
def desenha_rocha(cv, p, d, flash, bolt_x, lw, ouro):
    Ls = np.array([-0.5, -0.62, 0.6]); Ls /= np.linalg.norm(Ls)
    Ld = np.array([0.72, -0.35, -0.1]); Ld /= np.linalg.norm(Ld)
    N, cen = M.N, M.cen
    ks = 1 - d
    dif = np.clip(N @ Ls, 0, 1) * ks * 0.7 + np.clip(N @ Ld, 0, 1) * d * 1.2
    spec = np.clip(N @ Ls, 0, 1) ** 16 * 0.35 * ks
    col = p["rock"][None] * (p["amb"] + dif[:, None] * 0.95) * M.var[:, None]
    col += p["rim"][None] * (spec[:, None] + (np.clip(N @ Ld, 0, 1) ** 3 * d * 0.5)[:, None])
    # luz da janela sobre a rocha
    lp = np.array([HX, HB - 40, 60.0])
    v = np.c_[cen, np.zeros(len(cen))]
    dv = lp - v
    dist = np.linalg.norm(dv, axis=1)
    lam = np.clip((N * (dv / dist[:, None])).sum(1), 0, 1)
    col += WARM[None] * (lam / (1 + (dist / 150) ** 2) * 0.9 * lw)[:, None]
    if flash > 0:
        Lf = np.array([(bolt_x - 540) / 900, -0.85, 0.5]); Lf /= np.linalg.norm(Lf)
        col += C(170, 190, 235)[None] * (np.clip(N @ Lf, 0, 1) * flash * 0.9)[:, None]
    if ouro > 0:   # a rocha "acende": é ela que segura a casa
        col += C(255, 196, 110)[None] * (ouro * (0.06 + 0.3 * np.clip(N @ np.array([0, -0.8, 0.6]), 0, 1) ** 2))[:, None]
    cv.save()
    cv.clipPath(M.rpath, skia.ClipOp.kIntersect, True)
    pt = skia.Paint(AntiAlias=True)
    ed = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.0)
    for path, c, df in zip(M.tpaths, col, dif):
        pt.setColor(c4(c))
        cv.drawPath(path, pt)
        ed.setColor(c4(c * 1.2 + 0.015, 0.18))
        cv.drawPath(path, ed)
    cv.restore()
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3)
    rc = lerp(p["rim"], C(255, 200, 120), ouro)
    rim.setColor(c4(rc, 0.3 + 0.4 * flash + 0.65 * ouro))
    rim.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2 + 6 * ouro))
    cv.drawPath(M.rpath, rim)


def desenha_casa(cv, p, d, lw, flash, t):
    cv.save()
    cv.translate(HX, HB)
    wall = p["wall"] * (1 + flash * 0.6)
    roof = p["roof"] * (1 + flash * 0.6)
    lit = -1 if d < 0.5 else 1
    # sombra/base
    sh = skia.Paint(AntiAlias=True, Color=c4(C(0, 0, 0), 0.45))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    cv.drawRect(skia.Rect(-112, -6, 112, 6), sh)
    # parede
    wp = skia.Paint(AntiAlias=True)
    wp.setShader(skia.GradientShader.MakeLinear([skia.Point(-95, 0), skia.Point(95, 0)],
                                                [c4(wall * (1.15 if lit < 0 else 0.75)), c4(wall * (0.75 if lit < 0 else 1.2))]))
    cv.drawRect(skia.Rect(-95, -120, 95, 0), wp)
    stp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.2, Color=c4(wall * 0.55, 0.7))
    for x, y, w, h in M.stones:
        cv.drawRoundRect(skia.Rect(x, y, x + w, y + h), 3, 3, stp)
    # telhado
    rp = skia.Path()
    rp.moveTo(-116, -114); rp.lineTo(0, -206); rp.lineTo(116, -114); rp.close()
    roofp = skia.Paint(AntiAlias=True)
    roofp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -206), skia.Point(0, -114)], [c4(roof * 1.2), c4(roof * 0.8)]))
    cv.drawPath(rp, roofp)
    tl = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.3, Color=c4(roof * 0.55, 0.8))
    for k in range(1, 9):
        y = -206 + k * 10.5
        hw = 116 * (y + 206) / 92
        cv.drawLine(-hw, y, hw, y, tl)
    # chaminé
    cp = skia.Paint(AntiAlias=True, Color=c4(wall * 0.8))
    cv.drawRect(skia.Rect(44, -196, 66, -150), cp)
    cv.drawRect(skia.Rect(40, -202, 70, -194), skia.Paint(AntiAlias=True, Color=c4(roof)))
    # luz de borda (raio / sol)
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, StrokeCap=skia.Paint.kRound_Cap,
                     Color=c4(p["rim"], 0.75 + 0.25 * flash))
    if lit < 0:
        cv.drawLine(-116, -114, 0, -206, rim); cv.drawLine(-95, -112, -95, 0, rim)
    else:
        cv.drawLine(0, -206, 116, -114, rim); cv.drawLine(95, -112, 95, 0, rim)
    # porta
    door = skia.Path()
    door.moveTo(-16, 0); door.lineTo(-16, -50); door.arcTo(skia.Rect(-16, -66, 16, -34), 180, 180, False); door.lineTo(16, 0); door.close()
    cv.drawPath(door, skia.Paint(AntiAlias=True, Color=c4(C(40, 26, 22) * (1 + flash))))
    cv.drawRect(skia.Rect(13, -48, 16, 0), skia.Paint(AntiAlias=True, Color=c4(WARM, 0.85 * lw)))
    # janelas
    for x0 in (-74, 42):
        r = skia.Rect(x0, -88, x0 + 32, -48)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(x0 + 16, -68), 30,
                                                   [c4(C(255, 236, 170) * min(1.3, lw)), c4(C(255, 150, 60) * min(1.2, lw))]))
        cv.drawRect(r, g)
        mu = skia.Paint(AntiAlias=True, Color=c4(C(30, 22, 20)))
        cv.drawRect(skia.Rect(x0 + 14.5, -88, x0 + 17.5, -48), mu)
        cv.drawRect(skia.Rect(x0, -70, x0 + 32, -67), mu)
        fr = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=c4(C(30, 22, 20)))
        cv.drawRect(r, fr)
        cv.drawRect(skia.Rect(x0 - 4, -48, x0 + 36, -43), skia.Paint(AntiAlias=True, Color=c4(wall * 1.3)))
    # lampião
    cv.drawLine(30, 0, 30, -40, skia.Paint(AntiAlias=True, StrokeWidth=2, Color=c4(C(20, 16, 16))))
    cv.drawCircle(30, -44, 5, skia.Paint(AntiAlias=True, Color=c4(C(255, 220, 150), min(1, lw))))
    # brilhos (aditivos)
    for (gx, gy), R, A in [((-58, -68), 70, 0.55), ((58, -68), 70, 0.55), ((30, -44), 40, 0.5), ((0, -60), 360, 0.22)]:
        gp = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
        gp.setShader(skia.GradientShader.MakeRadial(skia.Point(gx, gy), R, [c4(WARM, A * lw), c4(C(0, 0, 0), 0)]))
        cv.drawCircle(gx, gy, R, gp)
    cv.restore()


def chuva(cv, t, inten, ang, seed=7):
    if inten <= 0:
        return
    rng = np.random.default_rng(seed)
    n = int(1100 * inten)
    x0 = rng.uniform(-500, W + 500, n)
    y0 = rng.uniform(0, H, n)
    sp = rng.uniform(1800, 2700, n)
    ln = rng.uniform(34, 80, n)
    y = (y0 + sp * t) % (H + 100) - 50
    x = (x0 + (y - y0) * ang + 500) % (W + 1000) - 500
    nrm = math.hypot(ang, 1)
    for k, (lo, hi) in enumerate([(0, 0.6), (0.6, 0.95), (0.95, 1.0)]):
        i0, i1 = int(n * lo), int(n * hi)
        path = skia.Path()
        for xi, yi, li in zip(x[i0:i1], y[i0:i1], ln[i0:i1] * (1 + k)):
            path.moveTo(xi, yi); path.lineTo(xi + ang / nrm * li, yi + li / nrm)
        pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=[1.2, 1.8, 3.5][k],
                        Color=c4(C(185, 200, 220), [0.22, 0.3, 0.18][k] * min(1, inten * 1.2)))
        if k == 2:
            pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.5))
        cv.drawPath(path, pt)


def raio(cv, seed, e):
    rng = np.random.default_rng(seed)
    x, y = rng.uniform(640, 940), 140.0
    path = skia.Path(); path.moveTo(x, y)
    br = []
    while y < HZ - 40:
        y += rng.uniform(25, 60); x += rng.normal(0, 26)
        path.lineTo(x, y)
        if rng.random() < 0.2:
            b = skia.Path(); bx, by = x, y; b.moveTo(bx, by)
            s = np.sign(rng.normal())
            for _ in range(rng.integers(3, 7)):
                by += rng.uniform(20, 45); bx += rng.normal(18 * s, 18); b.lineTo(bx, by)
            br.append(b)
    for w, a, bl in [(28, 0.25, 22), (9, 0.6, 5), (3, 1.0, 0)]:
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, BlendMode=skia.BlendMode.kPlus,
                       Color=c4(C(200, 215, 255), a * e), StrokeJoin=skia.Paint.kRound_Join)
        if bl:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl))
        cv.drawPath(path, p)
        p.setStrokeWidth(max(1.5, w * 0.5))
        for b in br:
            cv.drawPath(b, p)


def flash_env(t, ts):
    r = t - ts
    if r < 0 or r > 1.2:
        return 0.0
    e = math.exp(-r * 6)
    if 0.08 < r < 0.14:
        e *= 0.25
    if 0.2 < r < 0.34:
        e = max(e, 0.7 * math.exp(-(r - 0.2) * 5))
    return e


def bolt_x(seed):
    return np.random.default_rng(seed).uniform(640, 940)


# ------------------------------------------------------------------ quadro
def quadro(t, c):
    dval = c["d"](t)
    p = pal(dval)
    clear, calm = c["clear"](t), c["calm"](t)
    raios = c.get("raios", [])
    fl, bx = 0.0, 700
    for ts, sd in raios:
        e = flash_env(t, ts)
        if e > fl:
            fl, bx = e, bolt_x(sd)
    sol = None
    sw = sss(0.45, 0.9, dval)
    if sw > 0 and "sol" in c:
        sol = (*c["sol"](t), sw)
    lw = c.get("janela", lambda t: 1.0)(t) * (0.94 + 0.06 * math.sin(t * 9) * math.sin(t * 3.3))
    ouro = c.get("ouro", lambda t: 0.0)(t)
    img = np.empty((H, W, 3), np.float32)
    img[:HZ] = ceu(t, p, clear, fl, sol, bx)
    sea = mar(t, p, calm, sol, fl)
    # reflexo quente da casa no mar
    rx = np.exp(-((M.Xs - HX) / 60) ** 2) * ss(0.0, 0.05, M.P) * ss(0.45, 0.0, M.P) * 0.22 * lw * (1 - dval * 0.6)
    sea += WARM * rx[..., None]
    img[HZ:] = sea
    # feixes de luz
    if c.get("feixe"):
        k = c["feixe"](t)
        if k > 0:
            yy = np.arange(H, dtype=np.float32)[:, None]
            cx = 800
            ang = np.arctan2(M.Xs - cx, yy + 260)
            beams = (0.5 + 0.5 * np.sin(ang * 21 + 1.0)) ** 3 * np.exp(-((M.Xs - cx - (yy + 260) * 0.18) / 520) ** 2)
            beams *= ss(1500, 200, yy)
            img += lerp(C(205, 212, 225), p["hz"], 0.5) * (beams * 0.15 * k)[..., None]
    # --- passada skia 1: raio, rocha, casa
    rgba = np.empty((H, W, 4), np.uint8)
    rgba[..., :3] = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    rgba[..., 3] = 255
    s = skia.Surface(rgba)
    cv = s.getCanvas()
    for ts, sd in raios:
        e = flash_env(t, ts)
        if e > 0.03:
            cv.save(); cv.clipRect(skia.Rect(0, 0, W, HZ)); raio(cv, sd, e); cv.restore()
    desenha_rocha(cv, p, dval, fl, bx, lw, ouro)
    desenha_casa(cv, p, dval, lw, fl, t)
    del cv, s
    img = rgba[..., :3].astype(np.float32) / 255
    # textura na rocha
    img = img * (1 + ((M.rtex - 0.5) * 0.28 * M.mask)[..., None])
    # espuma escorrendo
    if c.get("escorre"):
        k = c["escorre"](t)
        if k > 0:
            dn = np.roll(M.drain, int(t * 230) % H, axis=0)
            face = ss(520, 300, M.Xs) * ss(1380, 1460, np.arange(H, dtype=np.float32)[:, None])
            f = M.mask * ss(0.55, 0.78, dn) * face * k
            img = lerp(img, p["foam"], (f * 0.75)[..., None])
    # água na frente da base da rocha
    y0w = WL - 70
    yb = np.arange(y0w, H, dtype=np.float32)[:, None]
    nivel = c.get("nivel", lambda t: 0.0)(t)
    yw = WL - nivel + 10 * np.sin(M.Xs * 0.013 + t * 2.1) + 6 * np.sin(M.Xs * 0.031 - t * 3.3) * lerp(1, 0.4, calm)
    wm = ss(yw - 2, yw + 2, yb) * M.mask[y0w:]
    reg = img[y0w:]
    reg[:] = lerp(reg, sea[y0w - HZ:], wm[..., None])
    nb = np.roll(M.marn[0:H - y0w, :W], int(t * 40), axis=1)
    esp = np.exp(-((yb - yw - 6) / 9) ** 2) * np.clip(M.mblur[y0w:] * 2.4, 0, 1) * ss(0.3, 0.7, nb)
    esp += np.exp(-((yb - yw - 24) / 15) ** 2) * np.clip(M.mblur[y0w:] * 1.6, 0, 1) * ss(0.5, 0.85, nb) * 0.6
    reg[:] = lerp(reg, p["foam"], np.clip(esp * lerp(0.85, 0.4, calm), 0, 0.85)[..., None])
    # --- passada skia 2: onda, spray, fumaça, pássaros, chuva
    rgba[..., :3] = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    s = skia.Surface(rgba)
    cv = s.getCanvas()
    for o in c.get("ondas", []):
        o.desenha_corpo(cv, t, p)
    for o in c.get("ondas", []):
        o.desenha_spray(cv, t, p, fl)
    vento = c.get("vento", 0.3)
    fp = skia.Paint(AntiAlias=True)
    for i in range(16):
        a = (t * 0.5 + i / 16) % 1.0
        x = HX + 55 + vento * a * 300 + 8 * math.sin(i * 2 + t)
        y = HB - 200 - a * (260 - 200 * vento)
        r = 9 + a * 44
        fp.setColor(c4(lerp(p["haze"], C(200, 200, 205), 0.3), 0.32 * (1 - a) ** 1.3))
        fp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6 + r * 0.4))
        cv.drawCircle(x, y, r, fp)
    if c.get("passaros"):
        bp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=c4(C(52, 30, 46)),
                        StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        for i, (x0, y0, sp, sc) in enumerate([(-80, 600, 95, 1.0), (-210, 650, 88, 0.8), (-150, 540, 102, 0.65)]):
            x, y = x0 + sp * t + 120, y0 + 12 * math.sin(t * 0.8 + i)
            fl_ = math.sin(t * 7 + i * 1.7)
            a = 26 * sc
            q = skia.Path()
            q.moveTo(x - a, y - fl_ * 10 * sc)
            q.quadTo(x - a * 0.45, y - 8 * sc, x, y + 2 * sc)
            q.quadTo(x + a * 0.45, y - 8 * sc, x + a, y - fl_ * 10 * sc)
            bp.setStrokeWidth(max(2.5, 4.5 * sc))
            cv.drawPath(q, bp)
    chuva(cv, t, c.get("chuva", lambda t: 0)(t), c.get("ang", 0.25))
    # chuva acesa perto das janelas
    gp = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
    gp.setShader(skia.GradientShader.MakeRadial(skia.Point(HX, HB - 70), 330, [c4(WARM, 0.16 * lw), c4(C(0, 0, 0), 0)]))
    cv.drawCircle(HX, HB - 70, 330, gp)
    del cv, s
    img = rgba[..., :3].astype(np.float32) / 255
    # pós
    small = Image.fromarray(rgba[..., :3]).resize((W // 4, H // 4), Image.BILINEAR)
    sm = np.asarray(small, np.float32) / 255
    br = np.clip((sm - 0.6) / 0.4, 0, 1)
    bl = Image.fromarray((br * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    img += np.asarray(bl, np.float32) / 255 * 0.35
    lum = img.mean(2, keepdims=True)
    img = img + (C(0, 10, 14) * (1 - lum) * (1 - dval)) + (C(10, 4, -6) * lum)   # sombras frias, luzes quentes
    img *= M.vig
    img += M.paper
    img = img / (1 + 0.1 * img)
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)


def const(v):
    return lambda t: v


def rampa(a, b, t0, t1):
    return lambda t: a + (b - a) * sss(t0, t1, t)


def cenas():
    S = dict(d=const(0.0), clear=const(0.06), calm=const(0.05), chuva=const(1.0), ang=0.32, vento=1.0)
    return {
        # 1. capa: a onda explode, raio, a casa acesa continua de pé
        1: dict(S, dur=6.0, raios=[(0.28, 101)], ondas=[Onda(0.0, 1.3, 1), Onda(4.2, 1.0, 2)], escorre=rampa(0.0, 0.8, 0.6, 1.6)),
        # 2. a casa é você; a tempestade, os problemas (onda se forma)
        2: dict(S, dur=6.0, raios=[(4.6, 104)], ondas=[Onda(4.0, 1.1, 3)], escorre=rampa(0.6, 0.1, 0, 2.0)),
        # 3. as ondas batem com força
        3: dict(S, dur=6.0, raios=[(1.9, 102)], ondas=[Onda(1.2, 1.45, 5), Onda(4.4, 1.2, 6)], escorre=rampa(0.0, 0.9, 1.6, 2.6)),
        # 4. mas ela não cai: por estar na rocha (a rocha acende)
        4: dict(S, dur=6.5, chuva=const(0.85), ondas=[Onda(-0.7, 1.0, 7, aprox=False), Onda(3.6, 0.9, 8)],
                escorre=rampa(0.8, 0.3, 0, 4), ouro=lambda t: 0.9 * sss(0.8, 2.2, t) * (1 - 0.5 * sss(5.0, 6.5, t)),
                janela=rampa(1.0, 1.25, 0.8, 2.2)),
        # 5. Mateus 7:25: combateram aquela casa, e não caiu
        5: dict(S, dur=7.5, raios=[(3.4, 103)], ondas=[Onda(1.0, 1.15, 9), Onda(3.6, 1.3, 10)], escorre=rampa(0.3, 0.9, 1.5, 2.5),
                janela=rampa(1.0, 1.3, 4.5, 5.5), ouro=lambda t: 0.5 * sss(4.8, 5.8, t)),
        # 6. Marco Aurélio: as ondas quebram, cada vez menores, o céu abre
        6: dict(d=rampa(0.0, 0.25, 0, 6.5), clear=rampa(0.15, 0.6, 0.3, 6.5), calm=rampa(0.4, 0.85, 0, 6),
                chuva=rampa(0.5, 0.0, 0, 3.5), ang=0.18, vento=0.6, dur=6.5,
                ondas=[Onda(0.8, 0.8, 11), Onda(3.4, 0.5, 12)], escorre=rampa(0.5, 0.0, 1.5, 5.5), feixe=rampa(0.0, 1.0, 2, 6.5)),
        # 7. a tempestade passa, a rocha fica: amanhece
        7: dict(d=rampa(0.3, 0.95, 0, 4.5), clear=rampa(0.6, 0.88, 0, 4.5), calm=rampa(0.8, 0.98, 0, 4), vento=0.15,
                dur=5.5, sol=lambda t: (800, HZ + 50 - 170 * sss(0.3, 5.5, t)), feixe=rampa(1.0, 0.5, 0, 5.5),
                janela=rampa(1.0, 0.6, 1, 5.5), ouro=lambda t: 0.35 * sss(1.5, 3.5, t)),
        # 8. chamada: calma dourada, pássaros
        8: dict(d=const(1.0), clear=const(0.9), calm=const(1.0), vento=0.05, dur=7.0, passaros=True,
                sol=lambda t: (800, HZ - 120 - 6 * t), janela=const(0.55), ouro=const(0.3)),
    }


def render(n, pasta):
    global M
    if M is None:
        M = Mundo()
    c = cenas()[n]
    out = Path(pasta) / f"cena{n}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "21",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for i in range(int(c["dur"] * FPS)):
        ff.stdin.write(quadro(i / FPS, c).tobytes())
    ff.stdin.close()
    ff.wait()
    print("ok", out, flush=True)


if __name__ == "__main__":
    pasta = sys.argv[2]
    Path(pasta).mkdir(parents=True, exist_ok=True)
    alvo = sys.argv[1]
    if alvo.startswith("frame"):
        _, n, t = alvo.split(":")
        M = Mundo()
        Image.fromarray(quadro(float(t), cenas()[int(n)])).save(Path(pasta) / f"q{n}_{t}.jpg", quality=92)
    else:
        for n in (range(1, 9) if alvo == "all" else [int(x) for x in alvo.split(",")]):
            render(n, pasta)
