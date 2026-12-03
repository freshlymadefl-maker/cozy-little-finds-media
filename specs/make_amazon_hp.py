"""Amazon 'Christmas at Hogwarts' book reel (Dec 3 2026). Copy of make_target_hp.py book cut, Amazon version.
Book = Amazon ASIN 1546129952 (J.K. Rowling, illus. Ziyi Gao). Her hands-only clips amzvid/raw/hp IMG_0675-0678.
No Target wording/tags. Hook text on frame 1 (no fade), hand motion in 1st second, ~10s, muted.
  python make_amazon_hp.py          -> posts/amazon/hp/hp-amz-trial-reel.mp4 (IG/FB trial reel, 'Comment GIFTS' end card)
  python make_amazon_hp.py onsite   -> posts/amazon/hp/hp-amz-onsite-720.mp4 (Amazon product-page video, factual captions, 720x1280)
"""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\hp")
OUT = ROOT / "posts" / "amazon" / "hp"; OUT.mkdir(parents=True, exist_ok=True)
TMP = OUT / "_t"
SERIF = r"C:\Windows\Fonts\GARA.TTF"; SERIF_I = r"C:\Windows\Fonts\GARAIT.TTF"
GRADE = "eq=brightness=0.02:contrast=1.06:saturation=1.08:gamma=1.03,colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,vignette=PI/5"
XF = 0.3  # crossfade seconds
MAXW = 1080 - 2 * 135  # safe side margins

# (source, start, dur, speed, lines, italic)
SEQ = [
    ("IMG_0675", 0.0, 2.1, 1.0, ["the coziest book", "to read in December"], True),
    ("IMG_0676", 2.4, 2.0, 1.0, ["Christmas at Hogwarts", "the illustrated edition"], False),
    ("IMG_0676", 6.8, 2.6, 1.2, ["every page feels like", "the Great Hall at Christmas"], True),
    ("IMG_0677", 0.2, 2.0, 1.0, ["the Weasley sweaters", "get me every time"], True),
    ("IMG_0678", 0.0, 2.0, 0.9, ["it makes the", "prettiest gift"], True),
]
END = ["Comment GIFTS", "for the link"]
END_SUB = "or tap 'Shop my Amazon storefront' in my bio"
# Amazon onsite (product page): plain factual captions, no CTA, no prices
SEQ_ONSITE = [
    ("IMG_0675", 0.0, 2.3, 1.0, ["Christmas at Hogwarts", "by J.K. Rowling"], False),
    ("IMG_0676", 2.4, 2.2, 1.0, ["illustrated edition", "illustrated by Ziyi Gao"], False),
    ("IMG_0676", 6.8, 2.8, 1.2, ["festive illustrations", "throughout the book"], False),
    ("IMG_0677", 0.2, 2.2, 1.0, ["the Weasley sweater scene", ""], False),
    ("IMG_0678", 0.0, 2.6, 0.9, ["beautiful gift for", "Harry Potter fans"], False),
]


def fit_font(path, size, text, d):
    while size > 40 and d.textlength(text, font=ImageFont.truetype(path, size)) > MAXW: size -= 2
    return ImageFont.truetype(path, size)


def text_png(path, lines, italic=False, y=300, size=92):
    lines = [l for l in lines if l]
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow); d = ImageDraw.Draw(im)
    fp = SERIF_I if italic else SERIF
    lh = int(size * 1.12)
    for i, l in enumerate(lines):
        s = size if (i == 0 or italic) else int(size * 0.78)
        fs = fit_font(fp, s, l, d)
        w = d.textlength(l, font=fs); x = (1080 - w) / 2; yy = y + i * lh
        for dx, dy in ((0, 3), (2, 2), (-2, 2)):
            g.text((x + dx, yy + dy), l, font=fs, fill=(0, 0, 0, 230))
        d.text((x, yy), l, font=fs, fill=(255, 246, 228, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    band = Image.new("RGBA", im.size, (0, 0, 0, 0)); b = ImageDraw.Draw(band)
    h = lh * len(lines)
    b.ellipse([40, y - 120, 1040, y + h + 120], fill=(10, 6, 2, 185))
    band = band.filter(ImageFilter.GaussianBlur(65))
    Image.alpha_composite(Image.alpha_composite(band, glow), im).save(path); return path


def clip_seg(src, st, du, sp, out):
    # read du*sp seconds of source so the slowed/sped segment lasts du seconds
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", str(du * sp), "-i", str(RAW / f"{src}.MOV"), "-vf",
                    f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30,format=yuv420p",
                    "-an", "-t", str(du), "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                             capture_output=True, text=True).stdout.strip())
    return d


def main(seq, end, name, w=1080, h=1920, crf=19):
    TMP.mkdir(exist_ok=True); segs = []
    for i, (src, st, du, sp, lines, it) in enumerate(seq):
        raw = TMP / f"r{i}.mp4"
        d = clip_seg(src, st, du, sp, raw)
        ov = text_png(TMP / f"t{i}.png", lines, it, y=300, size=(100 if i == 0 else 86))
        seg = TMP / f"s{i}.mp4"
        # segment 0: text on from frame 1 (no fade). Later segments ride the crossfade.
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-loop", "1", "-i", str(ov), "-filter_complex",
                        "[0][1]overlay=0:0:shortest=1,format=yuv420p", "-c:v", "libx264", "-crf", "18", str(seg)], check=True)
        segs.append((seg, d))
    if end:
        last = TMP / "last.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.1", "-i", str(TMP / f"r{len(seq)-1}.mp4"), "-frames:v", "1", str(last)], check=True)
        bgi = ImageEnhance.Brightness(Image.open(last).convert("RGB").filter(ImageFilter.GaussianBlur(18))).enhance(0.6).convert("RGBA")
        bgi.alpha_composite(Image.open(text_png(TMP / "end_t.png", end, True, y=760, size=96)))
        d = ImageDraw.Draw(bgi); f = fit_font(SERIF, 46, END_SUB, d)
        d.text(((1080 - d.textlength(END_SUB, font=f)) / 2, 1030), END_SUB, font=f, fill=(255, 246, 228))
        endp = TMP / "end.png"; bgi.convert("RGB").save(endp); endv = TMP / "end.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "1.8", "-i", str(endp), "-vf", "format=yuv420p",
                        "-c:v", "libx264", "-crf", "18", str(endv)], check=True)
        segs.append((endv, 1.8))
    ins = []; [ins.extend(["-i", str(s)]) for s, _ in segs]
    chain = ""; prev = "[0]"; t = segs[0][1]
    for i in range(1, len(segs)):
        off = t - XF; lab = f"[x{i}]"
        chain += f"{prev}[{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab};"; prev = lab; t = off + segs[i][1]
    chain += f"{prev}scale={w}:{h}:flags=lanczos,format=yuv420p[v]"
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", str(crf),
                    "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", str(out)], check=True)
    for p in TMP.iterdir(): p.unlink()
    TMP.rmdir()
    jpg = OUT / f"{name}-frame1.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(jpg)], check=True)
    print(out, round(t, 2))


if __name__ == "__main__":
    if sys.argv[1:] == ["onsite"]: main(SEQ_ONSITE, None, "hp-amz-onsite-720", 720, 1280, 27)
    else: main(SEQ, END, "hp-amz-trial-reel")
