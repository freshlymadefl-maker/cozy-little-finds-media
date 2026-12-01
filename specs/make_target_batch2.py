"""Club Target batch 2 (Dec 1 2026). All Target-only, prices = live target.com Dec 1, no faces.
budget  -> IG REEL 'IG Post / Reel: Budget-friendly finds' (#TargetBudgetFinds) slideshow, silent (IG audio)
fave    -> IG grid 'IG Reel/Post: Share a Target Find' (#TargetFave) Threshold faux fur pillow
giftguide -> IG Story (phone push, link sticker) 'Your Club Target Gift Guide' (#ClubTargetGiftGuide) on Target's template
winter  -> IG Story 'Winter Style Collage' (#TargetWinterMood) online-only assortment, faces cropped
deck    -> IG Story video 'IG Story | Deck the Halls' (#TargetHolidayDecor) from unused ornament clips"""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_target_lists as L
h = L.h
ROOT = L.ROOT
SRC = ROOT / "src" / "target" / "dec1"
OUT = ROOT / "posts" / "target" / "b2"; OUT.mkdir(parents=True, exist_ok=True)
RAW = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\orn")
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
GRADE = "eq=brightness=0.06:contrast=1.06:gamma=1.05,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"


def boxes(d, lines, y, size=52, cx=540):
    f = ImageFont.truetype(COUR, size)
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f) + 40; x = cx - w / 2; yy = y + i * (size + 22)
        d.rectangle([x, yy, x + w, yy + size + 16], fill="white"); d.text((x + 20, yy + 6), l, font=f, fill="black")


def tag(d, text, xy=(40, 60), size=40):
    d.text(xy, text, font=ImageFont.truetype(SEG, size), fill="white", stroke_width=3, stroke_fill=(0, 0, 0))


def fit(path, w, h, bg=(251, 248, 243), crop_top=0.0):
    im = Image.open(path).convert("RGB")
    if crop_top: im = im.crop((0, int(im.height * crop_top), im.width, im.height))
    im = ImageOps.contain(im, (w, h)); c = Image.new("RGB", (w, h), bg); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c


# ---------- budget reel ----------
def budget():
    L.SETS["budget"] = dict(cover="dec2/cocoa.jpg", pos="center 55%",
                            lines=["Target", "Finds That", "Look", "Expensive", "(They're", "Not)"],
                            items=[("b_filter", "e.l.f. Halo Glow Liquid Filter, <i>$15</i>. The glow everyone asks about."),
                                   ("b_wand", "e.l.f. Halo Glow beauty wand, <i>$9</i>. One swipe, done."),
                                   ("b_claw", "Kitsch claw clip in butter yellow, <i>$4.99</i>. The color of the season."),
                                   ("b_candle", "Threshold Fresh Fraser candle, <i>$10</i>. Smells like a tree farm.")])
    pngs = L.build("budget")
    frames = []
    for p in pngs:
        im = Image.open(p).convert("RGB"); bg = im.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(30))
        bg = Image.eval(bg, lambda v: int(v * .55)); bg.paste(im, (0, 285)); q = OUT / f"_bf_{p.stem}.png"; bg.save(q); frames.append(q)
    durs = [2.4] + [2.2] * (len(frames) - 2) + [2.6]
    lst = OUT / "_bf.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\nduration {d}\n" for f, d in zip(frames, durs)) + f"file '{frames[-1].as_posix()}'\n")
    out = OUT / "budget-reel.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf",
                    "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20",
                    "-movflags", "+faststart", str(out)], check=True)
    for f in frames: f.unlink()
    lst.unlink(); return out


# ---------- share a target find (pillow) ----------
def fave():
    outs = []
    a = fit(SRC / "p4.jpg", 1080, 1350); a = ImageOps.fit(Image.open(SRC / "p4.jpg").convert("RGB"), (1080, 1350))
    d = ImageDraw.Draw(a); tag(d, "#TargetPartner"); boxes(d, ["my most complimented", "$30 Target find"], 980, 56); outs.append(a)
    b = fit(SRC / "p1.jpg", 1080, 1350); d = ImageDraw.Draw(b); tag(b and d, "#TargetPartner"); boxes(d, ["Threshold faux fur pillow"], 1150, 50); outs.append(b)
    c = ImageOps.fit(Image.open(SRC / "p5.jpg").convert("RGB"), (1080, 1350)); d = ImageDraw.Draw(c); tag(d, "#TargetPartner")
    boxes(d, ["it's even softer", "than it looks"], 1050, 56); outs.append(c)
    e = Image.new("RGB", (1080, 1350), (28, 44, 34)); d = ImageDraw.Draw(e); tag(d, "#TargetPartner")
    boxes(d, ["Comment BULLSEYE", "for the link"], 520, 64); boxes(d, ["or tap 'Shop Target Deals'", "in my bio"], 760, 44); outs.append(e)
    paths = []
    for i, im in enumerate(outs, 1):
        p = OUT / f"fave-{i}.jpg"; im.save(p, quality=92); paths.append(p)
    return paths


# ---------- gift guide story on Target's template ----------
def giftguide():
    t = Image.open(SRC / "gg_template.png").convert("RGB").resize((1080, 1920))
    s = 1080 / 500
    panels = [(44, 207, 246, 470), (258, 207, 456, 470), (44, 482, 246, 745), (258, 482, 456, 745)]
    picks = [("gg_earrings", "best friend", "$12.99"), ("gg_owala", "the gym friend", "$29.99"),
             ("hh_orn", "family favorite", "$8.99"), ("gg_thera", "impossible to shop for", "$149.99")]
    d = ImageDraw.Draw(t); f = ImageFont.truetype(COUR, 30)
    for (x0, y0, x1, y1), (img, who, price) in zip(panels, picks):
        X0, Y0, X1, Y1 = [int(v * s) for v in (x0, y0, x1, y1)]
        t.paste(fit(SRC / f"{img}.jpg", X1 - X0, Y1 - Y0, bg=(255, 255, 255)), (X0, Y0))
        for j, l in enumerate([who, price]):
            w = d.textlength(l, font=f) + 20; x = X0 + 10; y = Y1 - 92 + j * 44
            d.rectangle([x, y, x + w, y + 40], fill="white"); d.text((x + 10, y + 4), l, font=f, fill="black")
    tag(d, "#TargetPartner #ClubTarget #ClubTargetGiftGuide", (40, 1630), 34)
    p = OUT / "giftguide-story.jpg"; t.save(p, quality=93); return p


# ---------- winter collage story ----------
def winter():
    W = SRC / "winter"
    c = Image.new("RGB", (1080, 1920), (243, 236, 226)); d = ImageDraw.Draw(c)
    tag(d, "#TargetPartner #ClubTarget #TargetWinterMood", (40, 60), 34)
    boxes(d, ["my winter mood"], 150, 60)
    tiles = [("jacket", 0.28, 60, 300, 470, 640, "$60"), ("sweater", 0.28, 550, 300, 470, 640, "$32"),
             ("skirt", 0.0, 60, 960, 470, 600, "$45"), ("cardi", 0.28, 550, 960, 470, 600, "$32")]
    for name, ct, x, y, w, h_, price in tiles:
        im = Image.open(W / f"{name}.jpg").convert("RGB"); im = im.crop((0, int(im.height * ct), im.width, im.height))
        im = ImageOps.fit(im, (w, h_)); c.paste(im, (x, y)); boxes(d, [price], y + h_ - 70, 40, cx=x + w // 2)
    sc = Image.open(W / "scarf.jpg").convert("RGB"); sc = ImageOps.fit(sc, (300, 300)); c.paste(sc, (390, 1480))
    boxes(d, ["$23"], 1700, 40, cx=540)
    boxes(d, ["online only at Target", "tap 'Shop Target Deals' in my bio"], 1790, 34)
    p = OUT / "winter-story.jpg"; c.save(p, quality=93); return p


# ---------- deck the halls story video ----------
def deck():
    tmp = OUT / "_dk"; tmp.mkdir(exist_ok=True)
    cuts = [("0553", 0.0, 4.0), ("0553", 6.0, 3.0), ("0557", 0.0, 4.2)]
    segs = []
    for i, (f, s, du) in enumerate(cuts):
        o = tmp / f"s{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-t", str(du), "-i", str(RAW / f"IMG_{f}.MOV"), "-vf",
                        f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30", "-an",
                        "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", str(o)], check=True)
        segs.append(o)
    (tmp / "l.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    base = tmp / "base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-c", "copy", str(base)], check=True)
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    tag(d, "#TargetPartner #ClubTarget #TargetHolidayDecor", (40, 70), 34)
    boxes(d, ["the prettiest ornament", "on my tree is from Target"], 320, 52)
    boxes(d, ["Hearth & Hand, $8.99", "tap 'Shop Target Deals' in my bio"], 1640, 38)
    ovp = tmp / "ov.png"; ov.save(ovp)
    out = OUT / "deck-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(base), "-i", str(ovp), "-filter_complex", "[0][1]overlay=0:0",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); return out


if __name__ == "__main__":
    for fn in sys.argv[1:] or ["budget", "fave", "giftguide", "winter", "deck"]:
        print(fn, globals()[fn]())
