"""Dec 28 2026: 3 pins for the owner's 'Sleep, But Make It a Hobby' Amazon list (color kit, real Pexels photos, no people)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image, ImageOps
ROOT = G.C.ROOT; OUT = ROOT/"posts"/"pins-sleep"; OUT.mkdir(parents=True, exist_ok=True)
SRC = ROOT.parent/"amzvid/stock/pins"
F = '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@600&family=Playfair+Display:ital,wght@1,600&family=Montserrat:wght@800&display=swap" rel="stylesheet">'
def label(txt, top, bg, fg, size=72):
    return (f'<div style="position:absolute;top:{top}px;left:0;width:1000px;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};'
            f'font:500 {size}px Lora;line-height:1.15;letter-spacing:-1px;padding:20px 38px 28px">{txt}</div></div>')
def tag(txt, top, bg="#FBF6EE", fg="#2A1F1B"):
    return (f'<div style="position:absolute;top:{top}px;left:0;width:1000px;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};'
            f'font:600 42px \'DM Sans\';padding:16px 32px 20px;border-radius:40px">{txt}</div></div>')
TIPS = ["phone sleeps across the room", "one lamp. the big light is not invited", "real pajamas. not the 2014 5K shirt",
        "a glass of water nobody else drank from", "asleep by 9. bring it up at breakfast"]
rows = "".join(f'<div style="margin:0 0 22px;padding-left:52px;text-indent:-52px"><span style="display:inline-block;width:52px;text-indent:0;color:#6E1423">{i+1}.</span>{t}</div>' for i, t in enumerate(TIPS))
PINS = {
 "hotel": ("6903157", (.5,.6), label("how to make your<br>bedroom feel like a hotel", 120, "#F4EDB4", "#2A1F1B", 68) + tag("tap for the cozy list &rarr;", 1290)),
 "routine": ("9616714", (.5,.5), label("a bedtime routine<br>for tired moms", 130, "#6E1423", "#FBF6EE") +
   f'<div style="position:absolute;top:540px;left:95px;width:810px;box-sizing:border-box;background:#FBF6EE;border-radius:34px;padding:46px 44px 26px;color:#2A1F1B;font:600 43px \'DM Sans\';line-height:1.22">{rows}</div>' + tag("tap for my bedtime finds &rarr;", 1310, "#6E1423", "#FBF6EE")),
 "hobby": ("11137699", (.5,.7), label("sleep, but<br>make it a hobby", 120, "#F3C3CB", "#6E1423", 80) + tag("tap for my Amazon list &rarr;", 1290)),
}
for k, (photo, c, body) in PINS.items():
    bg = ImageOps.fit(Image.open(SRC/f"{photo}.jpg").convert("RGB"), (1000,1500), Image.LANCZOS, centering=c)
    t = G.png("pin_"+k, F+body); ov = Image.open(t).convert("RGBA").crop((0,0,1000,1500)); ov.load(); bg.paste(ov, (0,0), ov); bg.save(OUT/f"{k}.jpg", quality=93); t.unlink()
s = Image.new("RGB",(1530,750),"white")
for i,k in enumerate(PINS): s.paste(Image.open(OUT/f"{k}.jpg").resize((500,750)),(i*515,0))
s.save(sys.argv[1]+"/pins.jpg", quality=90)
