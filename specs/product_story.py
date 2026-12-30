"""Product Stories (owner, Dec 28 2026: likes @brittanyyoungofficial's big product photos + tilted color labels, but with REAL link stickers, never "reply for the link").
single(out, photo, labels, disc)  = one photo full screen.   collage(out, [(photo, x, y, height)], labels, disc) = products on white.
labels = [(text, top_px, tilt_deg, color)]; Meta's sticker lands at y 880-1040, so keep labels out of that band (Target: keep 880-1120 clear, its #TargetPartner tag sits right under the link, a Club Target rule). preview() draws a stand-in sticker, never upload that one."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image, ImageChops
OUT = G.C.ROOT/"posts"/"stories"
F = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Montserrat:wght@700&display=block" rel="stylesheet"><link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600&family=Inter:wght@600;700&display=block" rel="stylesheet">'
COL = {"cherry": ("#6E1423", "#FBF6EE"), "pink": ("#F3C3CB", "#6E1423"), "butter": ("#F4EDB4", "#2A1F1B"), "blue": ("#B4C9D3", "#2A1F1B")}
DISC = {"amazon": "#ad", "target": "#TargetPartner", "own": ""}
def lab(t, y, tilt, c):
    b, f = COL[c]
    return f'<div style="position:absolute;left:0;right:0;top:{y}px;text-align:center"><span style="display:inline-block;background:{b};color:{f};font:500 58px/1.18 Lora;padding:14px 30px 18px;transform:rotate({tilt}deg);white-space:nowrap">{t}</span></div>'
def over(im, html):
    t = G.png("pst", F+html); ov = Image.open(t).convert("RGBA"); im.paste(ov, (0, 0), ov); ov.close(); pathlib.Path(t).unlink(); return im
def finish(im, name, labels, disc):
    d = f'<div style="position:absolute;left:0;right:0;top:{1062 if disc=="target" else 1500}px;text-align:center"><span style="background:rgba(20,14,12,{.66 if disc=="target" else .38});color:#fff;font:600 28px Inter;padding:7px 16px 8px;border-radius:30px;display:inline-block">{DISC[disc]}</span></div>'
    if not DISC[disc]: d = ""
    over(im, "".join(lab(*l) for l in labels)+d); p = OUT/f"{name}.jpg"; im.save(p, quality=93); return im
def single(name, photo, labels, disc, dx=.5):
    im = Image.open(photo).convert("RGB"); k = max(1080/im.width, 1920/im.height); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS)
    x = round((im.width-1080)*dx); y = (im.height-1920)//2
    return finish(im.crop((x, y, x+1080, y+1920)), name, labels, disc)
def cut(photo):
    """divide by the studio background so gray turns white, then trim"""
    im = Image.open(photo).convert("RGB"); bg = im.getpixel((8, 8))
    im = Image.merge("RGB", [c.point(lambda v, b=b: min(255, round(v*255/max(b-3, 1)))) for c, b in zip(im.split(), bg)])
    return im.crop(ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255*(v > 14)).getbbox())
def collage(name, items, labels, disc):
    im = Image.new("RGB", (1080, 1920), "white")
    for p, x, y, h in items:
        c = cut(p); c = c.resize((round(c.width*h/c.height), h), Image.LANCZOS); box = (x, y, x+c.width, y+h); im.paste(ImageChops.multiply(im.crop(box), c), box)
    return finish(im, name, labels, disc)
def preview(im, text):
    return over(im.copy(), f'<div style="position:absolute;left:0;right:0;top:900px;text-align:center"><span style="background:#fff;color:#0a66d6;font:700 52px Inter;padding:22px 34px;border-radius:22px;display:inline-block;box-shadow:0 2px 14px rgba(0,0,0,.18)">🔗 {text}</span></div>')
