"""Lip product 'Christmas tree' reel (Dec 2 2026, owner's idea from a viral flat-lay).
Product cutouts (rembg) as white-edged stickers, popping in one by one into a tree shape. Silent; IG adds the song."""
import pathlib, subprocess, math, sys
TARGET = "target" in sys.argv[1:]  # Club Target version: Target-only products (owner Dec 2)
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
CUT = ROOT / ("src/liptree/tgt/cut" if TARGET else "src/liptree/cut"); OUT = ROOT / "posts/lip-tree"; OUT.mkdir(parents=True, exist_ok=True)
W, H, FPS = 1080, 1920, 30

def sticker(name, h, rot):
    im = Image.open(CUT / f"{name}.png").convert("RGBA")
    a = np.array(im); a[..., 3] = np.where(a[..., 3] < 110, 0, a[..., 3]); im = Image.fromarray(a)
    im = im.crop(im.getbbox()); s = h / im.height; im = im.resize((max(1, int(im.width * s)), int(h)), Image.LANCZOS)
    pad = 26; big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad)); big.paste(im, (pad, pad), im)
    al = big.split()[3].filter(ImageFilter.MaxFilter(15))              # white sticker edge
    edge = Image.new("RGBA", big.size, (255, 255, 255, 255)); edge.putalpha(al)
    sh = Image.new("RGBA", big.size, (60, 30, 30, 0)); sh.putalpha(al.point(lambda v: v * 0.35)); sh = sh.filter(ImageFilter.GaussianBlur(10))
    out = Image.new("RGBA", (big.width + 20, big.height + 20)); out.alpha_composite(sh, (14, 18)); out.alpha_composite(edge, (4, 4)); out.alpha_composite(big, (4, 4))
    return out.rotate(rot, resample=Image.BICUBIC, expand=True)

# (cutout, height px, rotation deg, center x, center y)  - tree from top to bottom, then trunk
LAYOUT = [
 ("sf_cherry", 300, -25, 470, 735), ("sf_pink-sugar", 300, 25, 610, 735),
 ("kop_birthdaysuit", 270, -30, 365, 950), ("lgb_berry", 200, 0, 540, 935), ("kop_beachypeach", 270, 30, 715, 950),
 ("sf_brown-sugar", 320, -32, 280, 1170), ("lgb_gummybear", 210, 0, 540, 1160), ("sf_vanilla", 320, 32, 800, 1170),
 ("lsm_berry", 230, -6, 245, 1415), ("lsm_strawberryshortcake", 220, 0, 540, 1410), ("lsm_vanilla", 230, 6, 835, 1415),
]
if TARGET:
    LAYOUT = [
     ("covergirl", 280, -25, 465, 740), ("vitamasques", 300, 25, 615, 740),
     ("nyxbutter", 270, -28, 350, 960), ("vas_ginger", 170, 0, 540, 950), ("elfsqueeze", 280, 28, 730, 960),
     ("elfoil", 270, -12, 270, 1180), ("vas_other", 190, 0, 540, 1170), ("elfglimmer", 270, 12, 810, 1180),
     ("mco", 210, -6, 250, 1415), ("burts_squeeze", 280, 0, 540, 1420), ("elfmask", 200, 6, 830, 1415),
    ]
def star(size=150):
    im = Image.new("RGBA", (size + 40, size + 40)); d = ImageDraw.Draw(im); c = (size + 40) / 2
    pts = [(c + (size / 2 if k % 2 == 0 else size / 4.6) * math.sin(math.pi * k / 5), c - (size / 2 if k % 2 == 0 else size / 4.6) * math.cos(math.pi * k / 5)) for k in range(10)]
    al = Image.new("L", im.size); ImageDraw.Draw(al).polygon(pts, fill=255); al = al.filter(ImageFilter.MaxFilter(13))
    e = Image.new("RGBA", im.size, (255, 255, 255, 255)); e.putalpha(al); im.alpha_composite(e); d.polygon(pts, fill=(214, 170, 74, 255)); return im
STK = [(star(), 540, 545)] + [(sticker(n, h, r), x, y) for n, h, r, x, y in LAYOUT]
bg = Image.new("RGBA", (W, H), (246, 236, 230, 255))
g = Image.new("L", (W, H)); ImageDraw.Draw(g).ellipse((90, 450, 990, 1750), fill=90); g = g.filter(ImageFilter.GaussianBlur(160))
bg.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, H), 255), Image.new("L", (W, H), 255), Image.new("L", (W, H), 255), g)))
def textlayer():
    subprocess.run([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", "--window-size=1080,1920", "--virtual-time-budget=5000", f"--screenshot={OUT/'_t.png'}",
                    (OUT / "_t.html").as_uri()], check=True, capture_output=True)
TAGS = "#TargetPartner #ClubTarget #TargetFave" if TARGET else ""
(OUT / "_t.html").write_text('<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800&display=swap" rel="stylesheet">'
    '<style>html,body{margin:0;width:1080px;height:1920px;background:transparent}'
    '.t{position:absolute;top:1030px;left:20px;right:20px;text-align:center;font-family:Montserrat;font-weight:800;font-size:52px;color:#fff;'
    'text-shadow:0 3px 14px rgba(0,0,0,.55),0 0 3px rgba(0,0,0,.5)}'
    '.h{position:absolute;top:330px;left:0;right:0;text-align:center}.h span{font-family:Montserrat;font-weight:600;font-size:34px;color:#fff;'
    'background:rgba(40,20,20,.55);padding:10px 26px;border-radius:30px;letter-spacing:.5px}</style></head><body>'
    '<div class="t">just a girl and her christmas tree 🎄</div>' + (f'<div class="h"><span>{TAGS}</span></div>' if TAGS else '') + '</body></html>', encoding="utf-8")
textlayer(); TXT = Image.open(OUT / "_t.png").convert("RGBA")
DUR = 11.0 if TARGET else 8.0
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / ("lip-tree-target.mp4" if TARGET else "lip-tree.mp4"))], stdin=subprocess.PIPE)
for f in range(int(DUR * FPS)):  # whole tree on screen, each sticker gently wiggles (+-2.5 deg, tiny bob), text in front
    t = f / FPS; fr = bg.copy()
    for i, (st, x, y) in enumerate(STK):
        ph = i * 0.9
        ang = 2.5 * math.sin(2 * math.pi * 0.9 * t + ph); dy = 4 * math.sin(2 * math.pi * 0.9 * t + ph + 1.2)
        im = st.rotate(ang, resample=Image.BICUBIC, expand=True)
        fr.alpha_composite(im, (int(x - im.width / 2), int(y + dy - im.height / 2)))
    fr.alpha_composite(TXT)
    p.stdin.write(fr.convert("RGB").tobytes())
    if f == 0: fr.convert("RGB").save(OUT / ("lip-tree-target_cover.jpg" if TARGET else "lip-tree_cover.jpg"), quality=90)
p.stdin.close(); p.wait()
for q in OUT.glob("_*"): q.unlink()
print("done")
