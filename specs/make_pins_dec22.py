"""Dec 22 2026 daily pins: elf humor crop + Christmas morning lifestyle pin. Run from repo root."""
import glob, pathlib
from PIL import Image, ImageDraw, ImageFont
out = pathlib.Path("posts/pins-dec22"); out.mkdir(parents=True, exist_ok=True)
im = Image.open("posts/elf-ideas/bows_cover.jpg").convert("RGB")
s = 1080 / im.width
im = im.resize((1080, round(im.height * s)), Image.LANCZOS)
im.crop((0, 130, 1080, 1750)).resize((1000, 1500), Image.LANCZOS).save(out / "elf-bows-pin.jpg", quality=92)
im = Image.open(glob.glob("src/tr1129/1703069919974*")[0]).convert("RGB")
k = max(1000 / im.width, 1500 / im.height)
im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
x, y = (im.width - 1000) // 2, (im.height - 1500) // 2
im = im.crop((x, y, x + 1000, y + 1500))
d = ImageDraw.Draw(im)
def boxes(lines, y, size, fill, ink, pad=16):
    f = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", size)
    for ln in lines:
        l, t, r, b = d.textbbox((0, 0), ln, font=f)
        x = (1000 - (r - l)) // 2
        d.rectangle([x - pad, y, x + r - l + pad, y + size + pad], fill=fill)
        d.text((x, y + pad // 2 - size * .08), ln, font=f, fill=ink)
        y += size + pad + 6
boxes(["christmas morning.", "nobody gets dressed", "before noon."], 130, 60, (150, 28, 44), "white")
boxes(["the cozy list is linked"], 1330, 40, "white", (38, 34, 32))
im.save(out / "christmas-morning-pin.jpg", quality=92)
