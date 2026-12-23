"""Dec 23 2026: The Fun One reel in the owner-picked 'junk drawer' look: small Playfair lines + huge Montserrat caps, white,
no boxes, words pop in line by line. No stock video: the cover-shoot photos + the real cover. Cover on frame 1.
Safe area: sides 130, top 280, bottom 1560."""
import pathlib, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageChops, ImageEnhance, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent; K = ROOT.parent / "amazon-kdp-party-book"
OUT = ROOT / "posts" / "partybook"; TMP = OUT / "tmp_bold"; TMP.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
COVER, SHADE = K / "cover_front_v3.png", (172, 200)
TINT, SAT, GLOW = (28, -14, 4), 1.18, 0  # GLOW: soft dark patch behind the words only (0-1), keeps photo colors real
P1, P2 = K / "photo_10477141.jpg", K / "photo_10477130.jpg"
def font(kind, size):
    f = ImageFont.truetype(str(ROOT / "fonts" / ("PlayfairDisplay-VF.ttf" if kind == "s" else "Montserrat-VF.ttf")), size)
    f.set_variation_by_axes([600 if kind == "s" else 800]); return f
# (kind, text, size) ; scene = photo, focus (cx,cy,zoom), seconds, top, lines, cover (y,width) or None
S = [
    (P1, (.5, .55, 1.0), 2.8, 290, [("s", "for the friend who", 92), ("b", "ALWAYS", 176), ("b", "HOSTS", 176)], (790, 590)),
    (P2, (.5, .5, 1.15), 2.0, 640, [("b", "10 PARTIES", 134), ("s", "already", 112), ("b", "PLANNED", 164)], None),
    (P1, (.5, .6, 1.5), 2.5, 520, [("b", "GALENTINE’S", 130), ("s", "a support group", 100), ("s", "with cocktails.", 100)], None),
    (P2, (.45, .4, 1.6), 2.5, 520, [("b", "BIRTHDAYS", 140), ("s", "aging gracefully", 100), ("s", "is optional.", 100)], None),
    (P1, (.5, .3, 1.7), 2.5, 560, [("s", "30 recipes. 40+ games.", 78), ("b", "ZERO", 230), ("s", "open tabs.", 112)], None),
    (P2, (.5, .5, 1.0), 2.9, 290, [("b", "THE FUN ONE", 122), ("s", "paperback on amazon", 80)], (640, 690)),
]
def layer(txt, kind, size):
    f = font(kind, size); d = ImageDraw.Draw(Image.new("L", (1, 1))); b = d.textbbox((0, 0), txt, font=f)
    w, h = b[2] - b[0], b[3] - b[1]; 
    if w > 820: return layer(txt, kind, int(size * 815 / w))
    m = Image.new("L", (w + 120, h + 120)); ImageDraw.Draw(m).text((60 - b[0], 60 - b[1]), txt, font=f, fill=255)
    im = Image.new("RGBA", m.size, (60, 5, 30, 0)); sh = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(min(255, v * 1.1)))
    im.putalpha(sh); im.alpha_composite(Image.merge("RGBA", (*[Image.new("L", m.size, 255)] * 3, m))); return im, h
def scene(i):
    ph, (cx, cy, z0), dur, top, lines, cov = S[i]; n = int(dur * FPS)
    im = Image.open(ph).convert("RGB"); s = max(W / im.width, H / im.height) * z0 * 1.12
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    q = SHADE[0] if not cov else SHADE[1]; im = ImageChops.multiply(ImageEnhance.Color(im).enhance(SAT), Image.new("RGB", im.size, (q + TINT[0], q + TINT[1], q + TINT[2])))
    if cov: im = im.filter(ImageFilter.GaussianBlur(7))
    L, y = [], top
    for k, t, sz in lines:
        a, h = layer(t, k, sz)
        if len(lines) > 5 and k == "s":  # long lists: even baselines
            f = font("s", sz); off = f.getbbox(t)[1] - f.getbbox("b")[1]; L.append((a, y + 14 + off)); y += int(sz * 1.36)
        else: L.append((a, y)); y += h + (34 if k == "b" else 38)
    if cov:
        c = Image.open(cov[2] if len(cov) > 2 else COVER).convert("RGB"); cw = cov[1]; c = c.resize((cw, int(cw * c.height / c.width)), Image.LANCZOS)
        fr = Image.new("RGBA", (cw + 28, c.height + 28), "white"); fr.paste(c, (14, 14)); fr = fr.rotate((-1.2 if i % 2 else 1.2) if len(cov) > 2 else -2.5 if i else 2.5, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", (fr.width + 120, fr.height + 120)); a = Image.new("L", sh.size); a.paste(fr.getchannel("A"), (60, 80))
        sh = Image.merge("RGBA", (*[Image.new("L", sh.size, 20)] * 3, a.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .6)))); sh.alpha_composite(fr, (60, 60))
    gl = None
    if GLOW:
        m = Image.new("L", (W // 4, H // 4)); ImageDraw.Draw(m).rounded_rectangle((25, (top - 60) // 4, W // 4 - 25, (y + 40) // 4), 40, fill=int(255 * GLOW))
        m = m.filter(ImageFilter.GaussianBlur(32)).resize((W, H), Image.BICUBIC); gl = Image.new("RGBA", (W, H), (58, 18, 26, 0)); gl.putalpha(m)
    out = TMP / f"{i}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-pix_fmt", "yuv420p", "-crf", "18", "-threads", "2", str(out)], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / n; z = 1.12 - .10 * t if i % 2 else 1.02 + .10 * t; w, h = W * 1.12 / z / 1.0, H * 1.12 / z
        w = min(w, im.width); h = w * H / W; x0 = min(max(cx * im.width - w / 2, 0), im.width - w); y0 = min(max(cy * im.height - h / 2, 0), im.height - h)
        f = im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA")
        if gl: f.alpha_composite(gl)
        if cov:
            q = min(1, (k + 1) / 7) if i else 1; g = (.86 + .14 * (1 - (1 - q) ** 3)) * (1 + .04 * t)
            v = sh.resize((int(sh.width * g), int(sh.height * g)), Image.BILINEAR); f.alpha_composite(v, ((W - v.width) // 2, max(0, int(cov[0] - 60 + sh.height / 2 - v.height / 2))))
        for j, (a, y) in enumerate(L):
            st = 0 if (i == 0 or j == 0) else j * (5 if len(L) > 5 else 9)
            if k < st: continue
            q = min(1, (k - st + 3) / 8); g = 1 if i == 0 else 1.22 - .22 * (1 - (1 - q) ** 3)
            v = a if g == 1 else a.resize((int(a.width * g), int(a.height * g)), Image.BILINEAR)
            f.alpha_composite(v, (max(0, (W - v.width) // 2), int(y - 60 + a.height / 2 - v.height / 2)))
        p.stdin.write(f.convert("RGB").tobytes())
    p.stdin.close(); p.wait(); f.convert("RGB").resize((360, 640)).save(TMP / f"{i}.jpg", quality=88); return str(out)
def build(out, frames):
    with ProcessPoolExecutor(3) as ex: segs = list(ex.map(scene, range(len(S))))
    l = TMP / "l.txt"; l.write_text("".join(f"file '{pathlib.Path(s).as_posix()}'\n" for s in segs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(l), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-maxrate", "9M", "-bufsize", "18M", "-movflags", "+faststart", str(out)], check=True)
    sh = Image.new("RGB", (1080, 640 * -(-len(S) // 3))); [sh.paste(Image.open(TMP / f"{i}.jpg"), (i % 3 * 360, i // 3 * 640)) for i in range(len(S))]
    sh.save(frames, quality=88); print(out, sum(s[2] for s in S))
if __name__ == "__main__": build(OUT / "reel5-bold.mp4", OUT / "reel5-bold-frames.jpg")
