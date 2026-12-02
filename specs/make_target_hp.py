"""Target 'Christmas at Hogwarts' reel (Dec 2 2026). Owner: "beautiful and magical, not cheesy".
Her hands-only book clips (amzvid/raw/hp IMG_0674-0678, the book = Target TCIN 91375963) + Harry Potter x Target collection photos
(src/target/hp). Warm golden grade, soft vignette, gentle slow-mo, crossfades, Garamond text with soft glow, subtle Montserrat tag pill."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from target_tags import draw_tags
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\hp")
IMG = ROOT / "src" / "target" / "hp"
OUT = ROOT / "posts" / "target" / "hp"; OUT.mkdir(parents=True, exist_ok=True)
TMP = OUT / "_t"
SERIF = r"C:\Windows\Fonts\GARA.TTF"; SERIF_I = r"C:\Windows\Fonts\GARAIT.TTF"
TAGS = "#TargetPartner #ClubTarget #TargetFave"
GRADE = "eq=brightness=0.02:contrast=1.06:saturation=1.08:gamma=1.03,colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,vignette=PI/5"
XF = 0.45  # crossfade seconds

# (kind, source, start, dur, speed, lines, italic)
SEQ = [
    ("clip", "IMG_0674", 0.0, 3.6, 0.8, ["the most magical book", "on my shelf this December"], True),
    ("clip", "IMG_0676", 2.2, 5.0, 1.0, ["Christmas at Hogwarts", "$10.80 at Target"], False),
    ("clip", "IMG_0677", 0.0, 3.2, 0.85, ["so I gave my whole home", "the same feeling"], True),
    ("img", "snowglobe_3", 0, 2.2, 1, ["The Burrow snow globe", "$20"], False),
    ("img", "phoenix_2", 0, 2.2, 1, ["phoenix candle holder", "$20"], False),
    ("img", "candle_2", 0, 2.0, 1, ["Gryffindor candle", "$15"], False),
    ("img", "journal_2", 0, 2.0, 1, ["color-changing Hogwarts journal", "$10"], False),
    ("img", "snitch_1", 0, 2.0, 1, ["Snitch taper holder", "$10"], False),
    ("img", "hedwig_2", 0, 2.0, 1, ["Hedwig bag charm", "$8"], False),
    ("clip", "IMG_0678", 0.0, 3.1, 0.75, ["all from Target's", "Harry Potter collection"], True),
]
END = ["Comment BULLSEYE", "for every link"]
# book-only version (owner Dec 2: "a similar version of just the book to post mid December")
SEQ_BOOK = [
    ("clip", "IMG_0675", 0.0, 3.5, 0.8, ["the coziest book", "to read in December"], True),
    ("clip", "IMG_0676", 0.3, 3.6, 0.9, ["Christmas at Hogwarts", "the illustrated edition"], False),
    ("clip", "IMG_0676", 4.4, 6.4, 1.0, ["every page feels like", "the Great Hall at Christmas"], True),
    ("clip", "IMG_0677", 0.0, 3.2, 0.8, ["the Weasley sweaters", "get me every time"], True),
    ("clip", "IMG_0678", 0.0, 3.1, 0.75, ["find it at Target", "it makes the prettiest gift"], True),
]
END_BOOK = ["Comment BULLSEYE", "for the link"]


def text_png(path, lines, italic=False, y=None, size=78, tags=True, sub=None):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(SERIF_I if italic else SERIF, size)
    y0 = y if y is not None else 1180
    for i, l in enumerate(lines):
        fs = f if i == 0 else ImageFont.truetype(SERIF_I if italic else SERIF, int(size * (1 if italic else 0.72)))
        w = d.textlength(l, font=fs); x = (1080 - w) / 2; yy = y0 + i * int(size * 1.15)
        g.text((x, yy), l, font=fs, fill=(0, 0, 0, 200)); d.text((x, yy), l, font=fs, fill=(255, 246, 228, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    band = Image.new("RGBA", im.size, (0, 0, 0, 0)); b = ImageDraw.Draw(band)
    h = int(size * 1.15) * len(lines)
    b.ellipse([60, y0 - 110, 1020, y0 + h + 110], fill=(10, 6, 2, 165))
    band = band.filter(ImageFilter.GaussianBlur(70))
    out = Image.alpha_composite(Image.alpha_composite(band, glow), im)
    if tags: draw_tags(out, TAGS, y=1560)
    out.save(path); return path


def clip_seg(src, st, du, sp, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", str(du), "-i", str(RAW / f"{src}.MOV"), "-vf",
                    f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30,format=yuv420p",
                    "-an", "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    return du / sp


def img_seg(name, du, out):
    src = Image.open(IMG / f"{name}.jpg").convert("RGB")
    bg = ImageOps.fit(src, (1080, 1920)).filter(ImageFilter.GaussianBlur(40)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
    fg = ImageOps.contain(src, (1000, 1000)); bg.paste(fg, ((1080 - fg.width) // 2, 300))
    p = TMP / f"{name}.png"; bg.save(p)
    n = int(du * 30)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(du), "-i", str(p), "-vf",
                    f"scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,{GRADE},format=yuv420p",
                    "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    return du


def main(seq=None, end=None, name="hp-reel"):
    seq = seq or SEQ; end = end or END
    TMP.mkdir(exist_ok=True); segs = []
    for i, (kind, src, st, du, sp, lines, it) in enumerate(seq):
        raw = TMP / f"r{i}.mp4"
        d = clip_seg(src, st, du, sp, raw) if kind == "clip" else img_seg(src, du, raw)
        ov = text_png(TMP / f"t{i}.png", lines, it, y=(1180 if kind == "clip" else 1340), size=(80 if kind == "clip" else 64))
        seg = TMP / f"s{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-loop", "1", "-i", str(ov), "-filter_complex",
                        f"[1]format=rgba,fade=t=in:st=0.15:d=0.5:alpha=1[o];[0][o]overlay=0:0:shortest=1,format=yuv420p",
                        "-c:v", "libx264", "-crf", "18", str(seg)], check=True)
        segs.append((seg, d))
    # end card: last frame held with CTA
    last = TMP / "last.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.1", "-i", str(segs[-1][0]), "-frames:v", "1", str(last)], check=True)
    bgi = ImageEnhance.Brightness(Image.open(last).convert("RGB").filter(ImageFilter.GaussianBlur(18))).enhance(0.6)
    endov = text_png(TMP / "end_t.png", end, True, y=760, size=86, tags=True)
    sub = Image.open(endov); bgi = bgi.convert("RGBA"); bgi.alpha_composite(sub)
    d = ImageDraw.Draw(bgi); f = ImageFont.truetype(SERIF, 46); s = "or tap 'Shop Target Deals' in my bio"
    d.text(((1080 - d.textlength(s, font=f)) / 2, 1010), s, font=f, fill=(255, 246, 228))
    endp = TMP / "end.png"; bgi.convert("RGB").save(endp); endv = TMP / "end.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "2.8", "-i", str(endp), "-vf", "format=yuv420p",
                    "-c:v", "libx264", "-crf", "18", str(endv)], check=True)
    segs.append((endv, 2.8))
    # crossfade chain
    ins = []; [ins.extend(["-i", str(s)]) for s, _ in segs]
    chain = ""; prev = "[0]"; t = segs[0][1]
    for i in range(1, len(segs)):
        off = t - XF; lab = f"[x{i}]"
        chain += f"{prev}[{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab};"; prev = lab; t = off + segs[i][1]
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain.rstrip(";"), "-map", prev, "-c:v", "libx264", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for p in TMP.iterdir(): p.unlink()
    TMP.rmdir(); print(out, round(t, 2))


if __name__ == "__main__":
    if sys.argv[1:] == ["book"]: main(SEQ_BOOK, END_BOOK, "hp-book-reel")
    else: main()
