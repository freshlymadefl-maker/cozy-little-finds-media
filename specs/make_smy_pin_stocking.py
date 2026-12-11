"""ShopMy shelf pin: Stocking Stuffers She'll Actually Use (Dec 11 2026).
Usage: python make_smy_pin_him.py <dir with p1..p6.img> <out.jpg>
Cream 1000x1500, 2x3 white rounded cards, Courier New Bold dark boxes."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageChops

SRC, OUT = sys.argv[1], sys.argv[2]
ORDER = [5, 3, 4, 2, 6, 1]  # Diptyque, Sol de Janeiro, Slip, Summer Fridays, Touchland, Mario Badescu
HOOK = ["stocking stuffers", "she'll actually use.", "not save for \"someday\""]
CREAM, DARK, WHITE = (243, 238, 230), (38, 34, 32), (255, 255, 255)
FONT = "C:/Windows/Fonts/courbd.ttf"

def trim(im):
    bg = Image.new("RGB", im.size, im.getpixel((0, 0)))
    diff = ImageChops.add(ImageChops.difference(im, bg), ImageChops.difference(im, bg), 2.0, -40)
    box = diff.getbbox()
    return im.crop(box) if box else im

W, H = 1000, 1500
pin = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(pin)

def boxes(lines, y, size, pad=14, gap=6):
    f = ImageFont.truetype(FONT, size)
    for ln in lines:
        l, t, r, b = d.textbbox((0, 0), ln, font=f)
        w, h = r - l, b - t
        x = (W - w) // 2
        d.rectangle([x - pad, y, x + w + pad, y + h + 2 * pad], fill=DARK)
        d.text((x - l, y + pad - t), ln, font=f, fill=WHITE)
        y += h + 2 * pad + gap
    return y

print("hook ends", boxes(HOOK, 40, 46, pad=12, gap=6))
cw, ch, gx, top = 440, 330, 30, 320
for k, n in enumerate(ORDER):
    col, row = k % 2, k // 2
    x0 = 45 + col * (cw + gx)
    y0 = top + row * (ch + 22)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], 24, fill=WHITE)
    im = trim(Image.open(f"{SRC}/p{n}.img").convert("RGB"))
    sc = min((cw - 70) / im.width, (ch - 60) / im.height)
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    pin.paste(im, (x0 + (cw - im.width) // 2, y0 + (ch - im.height) // 2))
boxes(["tap to shop the list"], 1385, 34, pad=12)
pin.save(OUT, quality=90)
print("saved", OUT)
