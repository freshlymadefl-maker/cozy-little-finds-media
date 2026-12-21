"""Dec 21 2026: 'what you need' supplies collage pin for the bag charm list (amazon list 1U5QLCKDB65MA).
Owner's own supply close-ups from dec13craft (no Amazon product photos), v9 warm GRADE, labels like the v2 reel."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_craft_charms import GRADE, RAW, FONT, FONTI
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "craft"; TMP = RAW / "tmp2"
SUP = [("0246", 1.0, "paracord", 0.45), ("0248", 0.5, "skinny scarves", 0.5), ("0250", 2.6, "gold clasps", 0.42),
       ("0252", 2.4, "flower beads", 0.45), ("0253", 2.0, "gold spacer beads", 0.5), ("0254", 2.8, "letter beads", 0.5)]
W, H, M, G = 1000, 1500, 90, 16
CREAM = (243, 236, 227); INK = (58, 42, 34)

def font(path, sz):
    f = ImageFont.truetype(str(path), sz); f.set_variation_by_axes([600]); return f

im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
f1, f2 = font(FONTI, 44), font(FONT, 74)
for txt, f, y in [("what you need for the", f1, 110), ("Letter Bead Bag Charm", f2, 170)]:
    d.text(((W - f.getlength(txt)) / 2, y), txt, font=f, fill=INK)
tw = (W - 2 * M - G) // 2; top = 300; th = (H - M - top - 2 * G) // 3
for k, (c, t, lab, cy) in enumerate(SUP):
    p = TMP / f"sup_{c}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(RAW / f"IMG_{c}.MOV"), "-frames:v", "1", "-vf", GRADE, str(p)], check=True)
    fr = Image.open(p).convert("RGB"); fw, fh = fr.size
    cw = fw; ch = int(cw * th / tw); y0 = max(0, min(fh - ch, int(fh * cy - ch / 2)))
    tile = fr.crop((0, y0, cw, y0 + ch)).resize((tw, th))
    # label
    ov = Image.new("RGBA", tile.size, (0, 0, 0, 0)); sh = Image.new("RGBA", tile.size, (0, 0, 0, 0))
    f = font(FONT, 40); x = (tw - f.getlength(lab)) / 2; yy = th - 70
    ImageDraw.Draw(sh).text((x, yy + 3), lab, font=f, fill=(0, 0, 0, 255), stroke_width=9, stroke_fill=(0, 0, 0, 255))
    ImageDraw.Draw(ov).text((x, yy), lab, font=f, fill=(255, 255, 255, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.8)))
    tile = Image.alpha_composite(Image.alpha_composite(tile.convert("RGBA"), sh), ov).convert("RGB")
    im.paste(tile, (M + (k % 2) * (tw + G), top + (k // 2) * (th + G)))
im.save(OUT / "charm_supplies_pin.jpg", quality=92); print("ok")
