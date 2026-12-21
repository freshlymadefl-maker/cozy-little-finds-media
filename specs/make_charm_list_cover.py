"""Dec 21 2026: cover images for the owner's Amazon Idea List 'DIY Letter Bead Bag Charm: Everything I Used'
(amzn.to/4a9KJWR). Her own footage (dec13craft) with the v9 warm GRADE + a small Playfair title. Owner uploads (Amazon blocks AI)."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_craft_charms import GRADE, RAW, FONT, FONTI
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "craft"
TMP = RAW / "tmp2"

def frame(clip, t, rot=""):
    p = TMP / f"cover_{clip}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(RAW / f"IMG_{clip}.MOV"), "-frames:v", "1",
                    "-vf", f"{rot}{GRADE.replace(',vignette=PI/9', ',vignette=PI/7')}", str(p)], check=True)
    return Image.open(p).convert("RGB")

def title(im, lines, y, size, margin):
    W = im.width; ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov); sd = ImageDraw.Draw(sh); yy = y
    for k, ln in enumerate(lines):
        sz = size if k == 0 else int(size * 0.62)
        while True:
            f = ImageFont.truetype(str(FONT if k == 0 else FONTI), sz); f.set_variation_by_axes([600])
            if f.getlength(ln) <= W - 2 * margin: break
            sz -= 2
        x = (W - f.getlength(ln)) / 2
        sd.text((x, yy + 4), ln, font=f, fill=(0, 0, 0, 255), stroke_width=14, stroke_fill=(0, 0, 0, 255))
        d.text((x, yy), ln, font=f, fill=(255, 255, 255, 255))
        yy += int(sz * 1.3)
    sh = sh.filter(ImageFilter.GaussianBlur(20)); sh.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.7)))
    return Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), sh), ov).convert("RGB")

lines = ["DIY Letter Bead Bag Charm", "everything I used"]
# 16:9 from the landscape name close-up (0272 is -180 rotated)
wide = frame("0272", 2.0, "transpose=2,transpose=2,").resize((1920, 1080))
title(wide, lines, 90, 92, 180).save(OUT / "charm_list_cover_16x9.jpg", quality=92)
# 1:1 from the finished pair (portrait)
sq = frame("0274", 3.0)
w, h = sq.size; s = min(w, h); sq = sq.crop(((w - s) // 2, (h - s) // 2 + int(h * 0.05), (w + s) // 2, (h + s) // 2 + int(h * 0.05))).resize((1500, 1500))
title(sq, lines, 110, 96, 140).save(OUT / "charm_list_cover_1x1.jpg", quality=92)
print("ok")

# 2:3 Pinterest pin (owner OK Dec 21): finished pair, light crop
pin = frame("0274", 3.0)
w, h = pin.size; ph = int(w * 1.5); top = (h - ph) // 2
pin = pin.crop((0, top, w, top + ph)).resize((1000, 1500))
pin = title(pin, ["DIY Letter Bead Bag Charm", "the full supply list"], 150, 70, 100)
pin.save(OUT / "charm_list_pin.jpg", quality=92)

# Pin 3 (Dec 23): scarf-bow close-up -> owner's Amazon collage post (amzn.to/3XPOPAF)
p3 = frame("0262", 1.2, "transpose=1,")
w, h = p3.size; ph = int(w * 1.5); top = max(0, (h - ph) // 2)
p3 = p3.crop((0, top, w, top + ph)).resize((1000, 1500))
title(p3, ["Trending Keychain DIY", "shop the whole kit"], 150, 76, 100).save(OUT / "charm_collage_pin.jpg", quality=92)
