"""Club Target challenge STORIES, Dec 9 2026. Owner: always build stories for open challenges; vary formats + categories;
research: hook in second 1, fast 1.5-2.5s beats, price callouts next to product, native (not over-branded).
toys      -> 15sb Toys They'll Love (#TargetTopToys)        format: top-3 countdown
gamenight -> 15s5 Family Game Night (#TargetGameNight)       format: this-or-that split
hosting   -> 15s8 Holiday Hosting (#TargetHolidayHosting)    format: POV hook
wellness  -> 15s2 Gifts That Keep Them Moving (#TargetWellnessGifts) format: build-the-bundle
find      -> 0p0g IG Story Share a Target Find (#TargetFave) format: guess-the-price
Tags via target_tags.draw_tags (Montserrat pill, y 1560). Prices = target.com Dec 9 2026."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from target_tags import draw_tags, FONT
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "target" / "dec9"
OUT = ROOT / "posts" / "target" / "dec9"; OUT.mkdir(parents=True, exist_ok=True)
TMP = OUT / "_t"


def mont(size, w=800):
    f = ImageFont.truetype(str(FONT), size); f.set_variation_by_axes([w]); return f


def text(d, s, y, size=68, fill="white", w=800, shadow=True, x=None):
    f = mont(size, w); tw = d.textlength(s, font=f); xx = (1080 - tw) / 2 if x is None else x
    if shadow:
        for dx, dy in ((3, 3), (2, 2)): d.text((xx + dx, y + dy), s, font=f, fill=(0, 0, 0, 120))
    d.text((xx, y), s, font=f, fill=fill); return tw


def pill(d, s, cx, cy, size=54, bg=(204, 0, 0), fg="white"):
    f = mont(size, 800); tw = d.textlength(s, font=f); h = size + 30
    d.rounded_rectangle([cx - tw / 2 - 28, cy - h / 2, cx + tw / 2 + 28, cy + h / 2], radius=h / 2, fill=bg)
    d.text((cx - tw / 2, cy - h / 2 + 10), s, font=f, fill=fg)


def card(img, box, bg=(255, 255, 255), radius=36):
    w, h = box; c = Image.new("RGB", (w, h), bg); p = ImageOps.contain(Image.open(SRC / f"{img}.jpg").convert("RGB"), (w - 40, h - 40))
    c.paste(p, ((w - p.width) // 2, (h - p.height) // 2))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], radius=radius, fill=255); return c, m


class Scene:
    def __init__(self, bg, dur): self.base = Image.new("RGB", (1080, 1920), bg); self.ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ov); self.dur = dur
    def put(self, img, xy, box):
        c, m = card(img, box); self.base.paste(c, xy, m)


def render(name, scenes, tags):
    TMP.mkdir(exist_ok=True); parts = []
    for i, s in enumerate(scenes):
        draw_tags(s.ov, tags, y=1560)
        draw_tags(s.ov, "tap 'Shop Target Deals' in my bio", y=1640, size=30)
        b = TMP / f"{name}_b{i}.png"; o = TMP / f"{name}_o{i}.png"; s.base.save(b); s.ov.save(o)
        n = int(s.dur * 30); v = TMP / f"{name}_{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(s.dur), "-i", str(b), "-i", str(o), "-filter_complex",
                        f"[0]scale=2160:3840,zoompan=z='1+0.035*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[z];[z][1]overlay=0:0,format=yuv420p",
                        "-c:v", "libx264", "-crf", "19", str(v)], check=True)
        parts.append(v)
    (TMP / "l.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    out = OUT / f"{name}-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(TMP / "l.txt"), "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    for p in TMP.iterdir(): p.unlink()
    TMP.rmdir(); return out


RED, CREAM, GREEN, NAVY, BLUSH = (204, 0, 0), (241, 226, 208), (17, 32, 23), (24, 34, 62), (236, 205, 200)


def toys():
    T = "#TargetPartner #ClubTarget #TargetTopToys"; sc = []
    s = Scene(RED, 1.8); s.put("bluey", (140, 620), (800, 800)); text(s.d, "the 3 toys kids", 300, 84); text(s.d, "will fight over", 400, 84); sc.append(s)
    for num, img, name, price in (("#3", "magna", "Magna-Tiles Coral Reef", "$27.99"), ("#2", "squish", "Jumbo 18\" Squishmallow", "$24.99"),
                                  ("#1", "bluey", "Bluey Cruise Ship Playset", "$64.99")):
        s = Scene(CREAM, 2.4 if num != "#1" else 2.8); s.put(img, (120, 520), (840, 840))
        text(s.d, num, 290, 150, fill=(204, 0, 0), shadow=False); text(s.d, name, 1395, 50, fill=(30, 30, 30), shadow=False, w=700)
        pill(s.d, price, 860, 560, 54); sc.append(s)
    s = Scene(RED, 2.0); text(s.d, "which one is going", 700, 70); text(s.d, "under your tree?", 800, 70); sc.append(s)
    return render("toys", sc, T)


def gamenight():
    T = "#TargetPartner #ClubTarget #TargetGameNight"; sc = []
    s = Scene(NAVY, 1.6); text(s.d, "game night:", 640, 96); text(s.d, "this or that?", 760, 96); sc.append(s)
    s = Scene(NAVY, 3.4); s.put("dyrk", (40, 560), (490, 640)); s.put("feud", (550, 560), (490, 640))
    text(s.d, "THIS", 330, 88, x=150); text(s.d, "THAT", 330, 88, x=680)
    text(s.d, "Do You Really Know", 1230, 34, w=700, x=70); text(s.d, "Your Family?", 1272, 34, w=700, x=150)
    text(s.d, "Family Feud", 1230, 34, w=700, x=690); text(s.d, "Big Buzzer", 1272, 34, w=700, x=700)
    pill(s.d, "$19.99", 285, 1400, 44); pill(s.d, "$19.99", 795, 1400, 44); sc.append(s)
    s = Scene(NAVY, 2.6); s.put("popcorn", (190, 560), (700, 780)); text(s.d, "+ the snack that", 300, 70); text(s.d, "makes it a night", 390, 70)
    pill(s.d, "$7", 860, 600, 60); sc.append(s)
    s = Scene(NAVY, 2.9); text(s.d, "reply THIS or THAT", 720, 70); text(s.d, "loser does the dishes", 830, 52, w=600); sc.append(s)
    return render("gamenight", sc, T)


def hosting():
    T = "#TargetPartner #ClubTarget #TargetHolidayHosting"; sc = []
    s = Scene(GREEN, 2.0); text(s.d, "POV: guests arrive", 640, 80); text(s.d, "in 20 minutes", 750, 80); sc.append(s)
    s = Scene(GREEN, 3.0); s.put("dispenser", (140, 520), (800, 820)); text(s.d, "fill it. done.", 300, 80); text(s.d, "that's the drink station", 395, 52, w=600)
    pill(s.d, "$30", 880, 560, 58); text(s.d, "Threshold glass dispenser", 1395, 44, w=600); sc.append(s)
    s = Scene(GREEN, 3.0); s.put("tumbler", (140, 520), (800, 820)); text(s.d, "tree tumblers make it", 300, 66); text(s.d, "look planned", 390, 66)
    pill(s.d, "$5 each", 840, 560, 54); text(s.d, "Threshold Tree Icon Tumbler", 1395, 44, w=600); sc.append(s)
    s = Scene(GREEN, 2.2); text(s.d, "they'll think you", 700, 74); text(s.d, "planned it for weeks", 810, 74); sc.append(s)
    return render("hosting", sc, T)


def wellness():
    T = "#TargetPartner #ClubTarget #TargetWellnessGifts"; sc = []
    s = Scene(BLUSH, 1.8); text(s.d, "build her gym-bag", 640, 84, fill=(40, 20, 30), shadow=False); text(s.d, "gift with me", 750, 84, fill=(40, 20, 30), shadow=False); sc.append(s)
    for step, img, name, price in (("step 1: the bag", "gymbag", "Blogilates gym bag", "$45.99"), ("step 2: the leggings", "leggings", "JoyLab 7/8 leggings", "$30"),
                                   ("step 3: the bottle", "stanley", "Stanley IceFlow 36oz", "$45")):
        s = Scene(BLUSH, 2.2); s.put(img, (140, 520), (800, 820)); text(s.d, step, 330, 70, fill=(40, 20, 30), shadow=False)
        text(s.d, name, 1395, 46, fill=(40, 20, 30), shadow=False, w=700); pill(s.d, price, 860, 560, 52); sc.append(s)
    s = Scene(BLUSH, 2.4)
    for img, xy in (("gymbag", (60, 560)), ("leggings", (560, 560)), ("stanley", (310, 1010))):
        s.put(img, xy, (460, 440))
    text(s.d, "the whole bundle", 330, 76, fill=(40, 20, 30), shadow=False); pill(s.d, "$120.99", 540, 1520 - 60, 54); sc.append(s)
    return render("wellness", sc, T)


def find():
    T = "#TargetPartner #ClubTarget #TargetFave"; sc = []
    s = Scene(CREAM, 1.6); s.put("mug", (140, 560), (800, 800)); text(s.d, "guess the price", 300, 88, fill=(150, 0, 0), shadow=False); text(s.d, "before I flip the tag", 410, 56, fill=(60, 30, 20), shadow=False, w=700); sc.append(s)
    for n in ("3", "2", "1"):
        s = Scene(CREAM, 0.9); s.put("mug", (140, 560), (800, 800)); text(s.d, n, 250, 200, fill=(204, 0, 0), shadow=False); sc.append(s)
    s = Scene(CREAM, 3.0); s.put("mug", (140, 560), (800, 800)); pill(s.d, "$5", 540, 380, 130)
    text(s.d, "Wondershop glass figural mug", 1395, 46, fill=(60, 30, 20), shadow=False, w=700); sc.append(s)
    s = Scene(RED, 3.0); text(s.d, "why it's my fave:", 620, 70); text(s.d, "hot cocoa just tastes", 730, 60, w=700); text(s.d, "better in a cute mug", 815, 60, w=700); sc.append(s)
    return render("find", sc, T)


if __name__ == "__main__":
    for k in sys.argv[1:] or ["toys", "gamenight", "hosting", "wellness", "find"]:
        print(globals()[k]())
