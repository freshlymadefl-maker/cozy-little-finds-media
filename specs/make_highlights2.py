"""Dec 28 2026 round 2: highlight styles A/B/C + 'joke in a white box on sparkle' post. Pexels photos (free). Usage: <scratch>"""
from make_cover_kit import *
P = lambda i: (ROOT/f"src/sparkle/p{i}.jpg").as_uri()
CH, BU, PK, BL, ES, CRM = "#6E1423", "#F4EDB4", "#F3C3CB", "#B4C9D3", "#2A1F1B", "#FBF6EE"
F = '<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Archivo+Black&family=Caveat+Brush&family=Inter:wght@600&display=block" rel="stylesheet">'
SER, BLK, HAND = "italic 400 {}px/.95 'DM Serif Display'", "400 {}px/.95 'Archivo Black'", "400 {}px/.9 'Caveat Brush'"
N = ["Target", "Amazon", "Games", "Books", "Hacks"]
PH = {"Target": (3614942, "120%", "50% 40%"), "Amazon": (29554543, "125%", "60% 62%"), "Games": (6045245, "150%", "20% 80%"), "Books": (10477141, "150%", "62% 72%"), "Hacks": (16682226, "150%", "85% 88%")}
W = {"Target": ("oops", SER, 118), "Amazon": ("again?", BLK, 66), "Games": ("i win", HAND, 124), "Books": ("by me", SER, 100), "Hacks": ("genius", BLK, 64)}
FLAT = {"Target": (CH, PK), "Amazon": (PK, CH), "Games": (ES, BU), "Books": (BL, CH), "Hacks": (BU, ES)}
def circ(n, style):
    w, f, s = W[n]; i, z, pos = PH[n]
    bg = f'background:url({P(i)}) {pos}/{z}' if style in "AB" else f"background:{FLAT[n][0]}"
    col = CRM if style == "B" else FLAT[n][1]
    veil = '<div style="position:absolute;inset:0;background:rgba(25,12,12,.42)"></div>' if style == "B" else ""
    t = "" if style == "A" else f'<div style="position:relative;font:{f.format(s)};color:{col};letter-spacing:-2px;white-space:nowrap;transform:rotate(-5deg)">{w}</div>'
    return (f'<div style="text-align:center;font:600 30px Inter;color:#111"><div style="width:300px;height:300px;border-radius:50%;overflow:hidden;position:relative;{bg};display:flex;align-items:center;justify-content:center;'
            f'border:9px solid #fff;outline:4px solid #ddd;margin-bottom:22px">{veil}{t}</div>{n}</div>')
def sheet():
    rows = "".join(f'<div style="display:flex;align-items:center;gap:46px;padding:34px 40px"><div style="font:400 90px \'Archivo Black\';width:80px">{k}</div>{"".join(circ(n, k) for n in N)}</div>' for k in "ABC")
    shot(F+f'<div style="background:#fff;width:1960px;height:1350px">{rows}</div>', OUT/"hl2.png", 1960, 1350)
def joke(out, photo, text, pos="50% 50%"):
    shot(F+f'<div style="width:1080px;height:1350px;background:url({photo}) {pos}/cover;display:flex;align-items:center;justify-content:center"><div style="background:#fff;padding:50px 54px;white-space:nowrap;font:600 47px/1.24 Inter;letter-spacing:-1.6px;color:#111;text-align:center">{text}</div></div>', out, 1080, 1350)
if __name__ == "__main__":
    sheet(); joke(OUT/"nye_joke.png", P(6045245), "new year's eve plans:<br>face mask, good champagne,<br>asleep by 10:47. wild.")
    # owner picked B: story-size files (1080x1920), art centered so the circle crop matches the mockup
    from PIL import Image
    DST = ROOT.parent/"cozy-brand-kit/highlights-B"; DST.mkdir(exist_ok=True)
    for n in N:
        w, f, s = W[n]; i, z, pos = PH[n]; k = 1080/300
        shot(F+f'<div style="width:1080px;height:1080px;position:relative;overflow:hidden;background:url({P(i)}) {pos}/{z};display:flex;align-items:center;justify-content:center"><div style="position:absolute;inset:0;background:rgba(25,12,12,.42)"></div><div style="position:relative;font:{f.format(int(s*k))};color:{CRM};letter-spacing:-7px;white-space:nowrap;transform:rotate(-5deg)">{w}</div></div>', OUT/f"sq_{n}.png", 1080, 1080)
        sq = Image.open(OUT/f"sq_{n}.png").convert("RGB"); im = Image.new("RGB", (1080, 1920), sq.resize((1, 1)).getpixel((0, 0))); im.paste(sq, (0, 420)); im.save(DST/f"{n.lower()}.png")
