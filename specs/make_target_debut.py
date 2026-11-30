"""Club Target debut reel (Nov 30 2026) for the 'IG REEL/POST: Your First Club Target Post' challenge.
Rules: Target items only, no other retailers, 10s+ video, #TargetPartner on screen early and on every product frame,
caption starts with #TargetPartner #ClubTarget #ClubTargetDebut + Club Target link. Photos from the Club Target storefront."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "src" / "target"
OUT = ROOT / "posts" / "target"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&'
         'family=DM+Serif+Display:ital@0;1&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">')
BG = "#b3262d"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:{BG}}}
.tw{{font-family:'Courier Prime',monospace;font-weight:700;background:#fff;color:#1d1d1d;display:inline-block;padding:8px 20px}}
.card{{background:#fff;border-radius:28px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.card img{{max-width:88%;max-height:88%;object-fit:contain}}
.serif{{font-family:'DM Serif Display',serif;color:#fff;text-align:center}} .serif i{{color:#ffe3c9}}
.tp{{position:absolute;z-index:9;top:34px;left:40px;font-weight:800;color:#fff;font-size:34px;letter-spacing:.5px}}"""
TP = '<div class="tp">#TargetPartner</div>'
ITEMS = [("throw", "Threshold faux fur throw", "The couch blanket <i>everyone</i> fights over."),
         ("candle", "Hearth & Hand candle", "Cozy lighting, <i>zero effort.</i>"),
         ("mug", "Hearth & Hand holiday mug", "Cocoa tastes better <i>in this one.</i>"),
         ("instax", "Instax Mini 12 in pink", "For the holiday photos <i>you'll actually keep.</i>"),
         ("laneige", "Laneige lip mask", "The stocking stuffer <i>she'll finish.</i>"),
         ("sdj", "Sol de Janeiro Cheirosa 62", "Smells like vacation. <i>In December.</i>")]


def page(body):
    return f"<html><head>{FONTS}<style>{CSS}</style></head><body>{TP}{body}</body></html>"


def cover():
    tiles = "".join(f'<div class="card" style="width:300px;height:300px;border-radius:24px"><img src="{(SRC/(k+".jpg")).as_uri()}"></div>' for k, *_ in ITEMS)
    return page(f"""<div class="serif" style="font-size:104px;line-height:1;padding-top:120px">Went to Target<br>for <i>paper towels.</i></div>
<div style="text-align:center;margin-top:30px"><span class="tw" style="font-size:44px">came home with:</span></div>
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;margin:40px 60px 0">{tiles}</div>""")


def item(k, name, line):
    return page(f"""<div style="height:110px"></div><div class="card" style="margin:0 auto;width:860px;height:820px"><img src="{(SRC/(k+".jpg")).as_uri()}"></div>
<div class="serif" style="font-size:62px;margin-top:34px">{name}</div>
<div class="serif" style="font-size:44px;margin:10px 90px 0;line-height:1.2">{line}</div>""")


def end():
    return page("""<div class="serif" style="font-size:96px;line-height:1.02;padding-top:380px">Still no <i>paper towels.</i></div>
<div style="text-align:center;margin-top:60px"><span class="tw" style="font-size:44px">my Target picks: link in caption</span></div>""")


def render(name, html):
    p = OUT / f"_{name}.html"; p.write_text(html, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1350", "--virtual-time-budget=6000", f"--screenshot={png}", p.as_uri()], check=True, capture_output=True)
    p.unlink(); return png


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "specs")); sys.path.insert(0, str(ROOT / "posts" / "notes"))
    import make_cm_now_reels as R
    R.OUT = OUT
    files = [render("debut-00", cover())] + [render(f"debut-{i:02d}", item(*it)) for i, it in enumerate(ITEMS, 1)] + [render("debut-99", end())]
    R.reel("debut-reel", [f.name for f in files], (0xb3, 0x26, 0x2d), "jingle")
