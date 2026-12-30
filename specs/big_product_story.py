"""Target/Amazon product Story, brand look (owner, Dec 30 2026: obvious product, brand-guide background, no weird empty space).
Real sparkly photo full screen; joke box on top, "what it is + price" label, link sticker band y 880-1040, then the product BIG across the bottom half. big(...)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import product_story as P, brand_marks as B
from PIL import Image, ImageFilter
def sticker(photo, crop, out):
    from rembg import remove
    if not pathlib.Path(out).exists():
        c = remove(Image.open(photo).convert("RGB").crop(crop)); a = c.getchannel("A").point(lambda v: 0 if v < 110 else min(255, (v-110)*3)); c.putalpha(a); c.save(out)
    return Image.open(out).convert("RGBA")
def big(name, bg, cut, joke, what, width=1080, x=0, y=1100, disc="target"):
    im = Image.open(bg).convert("RGB"); k = max(1080/im.width, 1920/im.height); im = im.resize((round(im.width*k)+1, round(im.height*k)+1), Image.LANCZOS); im = im.crop(((im.width-1080)//2, 0, (im.width-1080)//2+1080, 1920))
    c = cut.resize((width, round(cut.height*width/cut.width)), Image.LANCZOS); m = Image.new("L", (width+40, c.height+40)); m.paste(c.getchannel("A"), (20, 20)); m = m.filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(1.2))
    im.paste((255, 253, 250), (x-20, y-20), m); im.paste(c, (x, y), c)
    P.over(im, f'''<div style="position:absolute;left:90px;right:90px;top:325px;text-align:center"><div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:22px 46px 36px;border-radius:18px;font:600 132px/1 'Playfair Display',serif;letter-spacing:-3px">{joke}</div><br><div style="display:inline-block;transform:rotate(-2deg);margin-top:26px;background:#F3C3CB;color:#6E1423;padding:16px 34px 18px;border-radius:12px;font:700 52px/1.1 Montserrat,Arial;white-space:nowrap">{what}</div></div>''')
    for q, sz, px, py in ((7, 170, 850, 245), (5, 105, 75, 640)):
        t = P.OUT/f"_d{q}.png"; B.doodle(t, "lemon", size=400, seed=q); d = Image.open(t).convert("RGBA").resize((sz, sz), Image.LANCZOS); im.paste(d, (px, py), d); d.close(); t.unlink()
    return P.finish(im, name, [], disc)
if __name__ == "__main__":
    R = P.G.C.ROOT; F = R/"src"/"target"/"fondue"
    c = sticker(F/"f0.jpg", (0, 0, 2000, 1470), F/"pot.png")
    im = big("target-fondue", sys.argv[1]+"/bokeh.png", c, "dinner is<br>chocolate.", "fondue pot, $39.99")
    P.preview(im, "dip everything").resize((540, 960)).save(R/"posts"/"stories"/"preview-target-fondue.jpg", quality=93)
