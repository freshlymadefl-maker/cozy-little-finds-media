"""Dec 28 2026 round 3: same photos + fonts as style B, words that say what's inside. Usage: <scratch>"""
from make_highlights2 import *
from PIL import Image, ImageDraw
W3 = {"Target": ("target<br>run", SER, 92), "Amazon": ("add to<br>cart", BLK, 62), "Games": ("game<br>night", HAND, 104), "Books": ("my<br>books", SER, 98), "Hacks": ("mom<br>hacks", BLK, 66)}
DST = ROOT.parent/"cozy-brand-kit/highlights-C"; DST.mkdir(exist_ok=True)
k = 1080/300; tiles = []
for n in N:
    w, f, s = W3[n]; i, z, pos = PH[n]
    shot(F+f'<div style="width:1080px;height:1080px;position:relative;overflow:hidden;background:url({P(i)}) {pos}/{z};display:flex;align-items:center;justify-content:center"><div style="position:absolute;inset:0;background:rgba(25,12,12,.42)"></div><div style="position:relative;font:{f.format(int(s*k))};color:{CRM};letter-spacing:-7px;white-space:nowrap;text-align:center;transform:rotate(-5deg)">{w}</div></div>', OUT/f"c_{n}.png", 1080, 1080)
    sq = Image.open(OUT/f"c_{n}.png").convert("RGB"); im = Image.new("RGB", (1080, 1920), sq.resize((1, 1)).getpixel((0, 0))); im.paste(sq, (0, 420)); im.save(DST/f"{n.lower()}.png")
    tiles.append(sq)
def row(d, gap):
    s = Image.new("RGB", (5*(d+gap)+gap, d+2*gap), "white"); m = Image.new("L", (d*4, d*4)); ImageDraw.Draw(m).ellipse((0, 0, d*4-1, d*4-1), fill=255); m = m.resize((d, d))
    for j, t in enumerate(tiles): s.paste(t.resize((d, d), Image.LANCZOS), (gap+j*(d+gap), gap), m)
    return s
a, b = row(320, 40), row(77, 20)
s = Image.new("RGB", (a.width, a.height+b.height), "white"); s.paste(a, (0, 0)); s.paste(b, (40, a.height)); s.save(DST/"preview.png")
