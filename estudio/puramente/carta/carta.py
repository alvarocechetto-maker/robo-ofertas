"""Shorts do PuraMente no formato CARTA (teste de compartilhamento, aprovado pelo dono em 02/01/2027).
Papel claro, texto completo desde o 1o quadro, marca-texto na frase central, versiculo, "Mande para..." e o
botao de inscricao padrao. Uso: python3 estudio/puramente/carta/carta.py [parte do slug]  (grava em ../saida)
"""
import subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import botao_inscricao as B
SAIDA = Path(__file__).resolve().parents[1] / "saida"

W, H, FPS, DUR = 1080, 1920, 30, 17
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
LORAI = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
INK, SEPIA = (38, 32, 30), (122, 88, 52)
X0, MAXW = 96, 860          # margem direita livre para os botoes

VIDEOS = [
    dict(slug="2027-01-25-carta-segunda", head="Segunda, 25 de janeiro", seed=3,
         paras=["Você não precisa resolver o ano inteiro nesta semana.",
                "*Cuide do dia que está na sua mão.*",
                "Faça uma coisa bem feita. Ligue para quem você anda adiando. Descanse sem pedir desculpa.",
                "O que depende de você, faça. O que não depende, entregue a Deus."],
         verse="“Basta a cada dia o seu mal.”", ref="Mateus 6:34",
         cta="Mande para quem vive com pressa."),
    dict(slug="2027-01-23-carta-cansado", head="Para quem anda cansado,", seed=11,
         paras=["Você não está atrasado. Está carregando peso demais.",
                "Nem toda culpa é sua. Nem toda briga precisa da sua resposta.",
                "*Hoje, solte uma coisa só.*",
                "A que mais pesa. O resto pode esperar até amanhã."],
         verse="“Vinde a mim, todos os que estais cansados e oprimidos, e eu vos aliviarei.”", ref="Mateus 11:28",
         cta="Mande para quem precisa descansar."),
    dict(slug="2027-01-24-carta-amigo", head="Para um amigo de verdade,", seed=23,
         paras=["Obrigado por ter ficado quando não tinha festa.",
                "Você ouviu sem julgar. Falou a verdade quando doía. E nunca cobrou por isso.",
                "*Quase nunca digo, mas eu vejo.*",
                "Conte comigo também."],
         verse="“Em todo o tempo ama o amigo e para a hora da angústia nasce o irmão.”", ref="Provérbios 17:17",
         cta="Mande para esse amigo."),
]


def font(path, size, wght):
    f = ImageFont.truetype(path, size)
    f.set_variation_by_axes([wght])
    return f


def wrap(t, f, w):
    out, cur = [], ""
    for p in t.split():
        n = (cur + " " + p).strip()
        if f.getlength(n) <= w:
            cur = n
        else:
            out.append(cur); cur = p
    return out + [cur]


def paper(seed):
    r = np.random.default_rng(seed)
    base = np.ones((H, W, 3), np.float32) * np.array([238, 231, 218], np.float32)
    for s, a in ((1, 3.0), (3, 3.5), (40, 7.0)):
        n = r.normal(size=(H // s + 2, W // s + 2)).astype(np.float32)
        n = np.asarray(Image.fromarray(n).resize((W, H), Image.BICUBIC))
        base += (n * a)[..., None] * (0.5 if s == 40 else 1)
    yy, xx = np.mgrid[0:H, 0:W]
    v = ((xx / W - .5) ** 2 + (yy / H - .5) ** 2)
    return base * (1 - .16 * v)[..., None]


def leaves(seed):
    """sombra de galho desfocada, maior que o quadro, para derivar devagar"""
    r = np.random.default_rng(seed)
    im = Image.new("L", (W + 400, H + 400), 0); d = ImageDraw.Draw(im)
    for bx, by, ang0 in ((W + 330, 60, 2.55), (W + 380, 620, 2.75), (60, H + 330, -1.1)):
        px, py, a = bx, by, ang0
        for k in range(15):
            a += r.normal() * .05
            nx, ny = px + 52 * np.cos(a), py + 52 * np.sin(a)
            d.line((px, py, nx, ny), fill=255, width=9)
            for side in (-1, 1):
                la, L = a + side * (.75 + r.random() * .25), 150 * (1 - k / 22)
                t = np.linspace(0, 1, 18); wd = np.sin(np.pi * t) * L * .17
                cx, cy = nx + np.cos(la) * L * t, ny + np.sin(la) * L * t
                ox, oy = -np.sin(la) * wd, np.cos(la) * wd
                d.polygon(list(zip(cx + ox, cy + oy)) + list(zip(cx[::-1] - ox[::-1], cy[::-1] - oy[::-1])), fill=255)
            px, py = nx, ny
    return np.asarray(im.filter(ImageFilter.GaussianBlur(17)), np.float32) / 255


def layout(v):
    """devolve camada de texto RGBA e retangulos do marca-texto"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fh, fb, fm = font(LORAI, 62, 600), font(LORA, 52, 530), font(LORA, 52, 700)
    fv, fr = font(LORAI, 44, 500), font(MONT, 30, 600)
    y, marks = 300, []
    d.text((X0, y), v["head"], font=fh, fill=SEPIA); y += 116
    for p in v["paras"]:
        hot = p.startswith("*"); f = fm if hot else fb
        for ln in wrap(p.strip("*"), f, MAXW):
            if hot:
                marks.append((X0 - 12, y + 6, X0 + f.getlength(ln) + 12, y + 66))
            d.text((X0, y), ln, font=f, fill=INK); y += 69
        y += 26
    y += 8
    d.line((X0, y, X0 + 90, y), fill=SEPIA, width=4); y += 26
    for ln in wrap(v["verse"], fv, MAXW):
        d.text((X0, y), ln, font=fv, fill=INK); y += 60
    d.text((X0, y + 8), v["ref"], font=fr, fill=SEPIA); y += 56
    d.text((X0, 215), "P U R A M E N T E", font=font(MONT, 25, 700), fill=SEPIA)
    print(v["slug"], "fim do texto y =", y)
    return im, marks, y


def cta(v, y):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = max(y + 30, 1345)
    d.text((X0, y), v["cta"], font=font(MONT, 35, 700), fill=INK)
    return im, y + 110


def over(a, im, op=1.0):
    b = np.asarray(im, np.float32); al = b[..., 3:] / 255 * op
    return a * (1 - al) + b[..., :3] * al


def music(path, seed):
    """piano suave sintetizado (composicao original, sem direitos de terceiros)"""
    sr = 44100; n = sr * DUR; out = np.zeros(n + sr * 4)
    prog = [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 7]]
    root = 261.63 * 2 ** ({3: 0, 11: -3, 23: 2}[seed] / 12); r = np.random.default_rng(seed)

    def note(t, semi, vel, L=3.6):
        f = root * 2 ** (semi / 12); tt = np.arange(int(L * sr)) / sr; s = 0
        for k, a in enumerate((1, .42, .17, .08, .03), 1):
            s = s + a * np.sin(2 * np.pi * f * k * (1 + .0003 * k * k) * tt) * np.exp(-tt * (1.1 + .7 * k))
        s *= np.minimum(tt / .008, 1) * np.minimum((L - tt) / .3, 1) * vel
        i = int(t * sr); m = min(len(s), len(out) - i); out[i:i + m] += s[:m]
    bar = DUR / 4
    for b in range(4):
        ch = prog[b]; note(b * bar + .02, ch[0] - 12, .55, 5)
        for k in range(8):
            note(b * bar + k * bar / 8 + .02 + r.random() * .012, ch[[0, 2, 1, 3, 2, 1, 3, 2][k]], .30 + .08 * r.random())
        note(b * bar + bar / 2, ch[r.integers(1, 4)] + 12, .22)
    ir = r.normal(size=int(2.2 * sr)) * np.exp(-np.arange(int(2.2 * sr)) / sr * 3)
    ir = np.convolve(ir, np.ones(12) / 12, "same")
    N = len(out) + len(ir)
    wet = np.fft.irfft(np.fft.rfft(out, N) * np.fft.rfft(ir, N), N)[:len(out)]
    x = out / abs(out).max() + .35 * wet / abs(wet).max(); x = x[:n]
    x[-int(.35 * sr):] *= np.linspace(1, 0, int(.35 * sr)); x *= .7 / abs(x).max()
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())


def render(v):
    bg, sh = paper(v["seed"]), leaves(v["seed"]); txt, marks, y = layout(v); ct, by = cta(v, y)
    assert by + 42 < 1540, by
    wav, mp4 = "/tmp/" + v["slug"] + ".wav", str(SAIDA / (v["slug"] + ".mp4")); music(wav, v["seed"])
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", wav, "-af", "loudnorm=I=-15:TP=-1.5", "-ar", "48000", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    tot = sum(m[2] - m[0] for m in marks)
    for i in range(FPS * DUR):
        t = i / FPS
        a = 2 * np.pi * t / DUR                       # volta ao inicio: loop sem emenda
        sx, sy = int(200 + 85 * np.sin(a)), int(200 + 45 * np.cos(a))
        fr = bg * (1 - .17 * sh[sy:sy + H, sx:sx + W])[..., None]
        done = tot * (1 - (1 - min(max((t - .5) / 1.6, 0), 1)) ** 3)
        for m in marks:
            w = min(done, m[2] - m[0]); done -= w
            if w > 2:
                s = np.s_[int(m[1]):int(m[3]), int(m[0]):int(m[0] + w)]
                fr[s] *= np.array([1.03, .90, .50], np.float32)
        fr = over(fr, txt)
        op = min(max((t - 9) / .5, 0), 1) * min(max((DUR - t) / .3, 0), 1)
        if op: fr = over(fr, ct, op)
        q = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))
        if i == 3 * FPS: q.save(SAIDA / (v["slug"] + "_capa.jpg"), quality=92)
        if t >= 12: B.colar(q, X0 + 200, by, t - 12, larg=400)
        p.stdin.write(q.tobytes())
    p.stdin.close(); assert p.wait() == 0
    return mp4


if __name__ == "__main__":
    for v in VIDEOS:
        if len(sys.argv) < 2 or sys.argv[1] in v["slug"]:
            render(v)
