"""Dec 6 2026 daily pins: Target host gifts + Walmart kids list.
1000x1500, cream bg, 2x2 untouched product photos on white cards (tease 4, more behind the click),
Courier New Bold text on solid boxes (IG Typewriter look). Run from repo root."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

FONT = "C:/Windows/Fonts/courbd.ttf"
CREAM, WHITE = (243, 238, 230), (255, 255, 255)
CRAN, DARK = (150, 28, 44), (38, 34, 32)
W, H = 1000, 1500

PINS = {
    "posts/pins-dec6/target-host.jpg": dict(
        imgs=["src/target/dec1/fishwife.jpg", "src/target/dec1/truff.jpg",
              "src/target/dec1/graza.jpg", "src/target/dec1/board.jpg"],
        hook=["host gifts that don't", "look grabbed at", "the checkout lane"], box=CRAN,
        foot=["the rest are on my Target page"]),
    "posts/pins-dec6/walmart-kids.jpg": dict(
        imgs=["src/wmp/squish.jpg", "src/wmp/magtiles.jpg",
              "src/wmp/lego-unicorn.jpg", "src/wmp/karaoke.jpg"],
        hook=["what every kid on", "my list asked", "Santa for"], box=DARK,
        foot=["the rest are on my Walmart list"]),
}


def trim(im):
    bg = Image.new("RGB", im.size, im.getpixel((0, 0)))
    diff = ImageChops.add(ImageChops.difference(im, bg), ImageChops.difference(im, bg), 2.0, -40)
    box = diff.getbbox()
    return im.crop(box) if box else im


def make(out, imgs, hook, box, foot):
    pin = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(pin)

    def boxes(lines, y, size, fill, pad=14, gap=6):
        f = ImageFont.truetype(FONT, size)
        for ln in lines:
            l, t, r, b = d.textbbox((0, 0), ln, font=f)
            w, h = r - l, b - t
            x = (W - w) // 2
            d.rectangle([x - pad, y, x + w + pad, y + h + 2 * pad], fill=fill)
            d.text((x - l, y + pad - t), ln, font=f, fill=WHITE)
            y += h + 2 * pad + gap
        return y

    boxes(hook, 95, 54, box)
    cw, ch, gx, gy, top = 425, 440, 30, 30, 405
    for k, p in enumerate(imgs):
        col, row = k % 2, k // 2
        x0 = (W - 2 * cw - gx) // 2 + col * (cw + gx)
        y0 = top + row * (ch + gy)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], 24, fill=WHITE)
        im = trim(Image.open(p).convert("RGB"))
        sc = min((cw - 50) / im.width, (ch - 50) / im.height)
        im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        pin.paste(im, (x0 + (cw - im.width) // 2, y0 + (ch - im.height) // 2))
    boxes(foot, 1350, 34, box, pad=12)
    pin.save(out, quality=90)
    print("saved", out)


if __name__ == "__main__":
    import pathlib
    pathlib.Path("posts/pins-dec6").mkdir(parents=True, exist_ok=True)
    for out, kw in PINS.items():
        make(out, **kw)
