"""ShopMy carousel + music-reel sets, Dec 1-5 2026 (owner Nov 30: ShopMy pays better than Amazon, push it for the $100 goal).
Product photos from the owner's ShopMy collections (static.shopmy.us), no prices. Aura frame dropped (faces on screen).
Outputs posts/smy/<set>-NN.png (1080x1350) and <set>-reel.mp4 (music baked in)."""
import os, pathlib, subprocess, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "src" / "smy"
OUT = ROOT / "posts" / "smy"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&'
         'family=DM+Serif+Display:ital@0;1&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">')

SETS = {
 "mom": dict(bg="#a9776f", carol="deck", kicker="her list says \"nothing\"",
   title="Gifts for the mom who says she wants <i>nothing.</i>", end="She'll pretend to be mad. <i>For a minute.</i>",
   items=[("mom2", "Theragun mini", "For the mom who says her back is fine. <i>It isn't.</i>"),
          ("mom3", "Barefoot Dreams robe", "She'll live in it until <i>New Year's.</i>"),
          ("mom4", "Nest Bamboo candle", "Makes the house smell like <i>she has it together.</i>"),
          ("mom5", "Wolf jewelry case", "Finally, the necklaces <i>stop tangling.</i>"),
          ("mom6", "Ember mug", "Her coffee, still hot <i>at 10am.</i>")]),
 "hostess": dict(bg="#2f4a3a", carol="jingle", kicker="never show up empty-handed",
   title="Hostess gifts that make you look <i>thoughtful.</i>", end="Even if you grabbed it <i>on the way.</i>",
   items=[("hos1", "Le Labo Santal 33 hand soap", "The guest bathroom upgrade <i>she'll notice.</i>"),
          ("hos2", "Diptyque Feu de Bois candle", "A fireplace in a jar. <i>No chimney needed.</i>"),
          ("hos3", "Marble cheese board", "For the cheese you'll <i>both</i> eat."),
          ("hos4", "Brightland olive oil duo", "Olive oil, but make it <i>a gift.</i>"),
          ("hos5", "Estelle red wine glasses", "Red wine, red glass. <i>Very festive.</i>"),
          ("hos6", "Rifle Paper napkins", "Small. Cute. <i>Shows effort.</i>")]),
 "home": dict(bg="#8a5f3f", carol="wish", kicker="cozy home splurges",
   title="Home gifts she'll keep for <i>30 years.</i>", end="Buy once. <i>Brag forever.</i>",
   items=[("hom1", "Le Creuset dutch oven", "Her kids will fight over it <i>someday.</i>"),
          ("hom2", "Diptyque Baies candle", "The candle that makes a room <i>look expensive.</i>"),
          ("hom3", "Our Place Always Pan Pro", "One pan that <i>replaces the drawer.</i>"),
          ("hom4", "Parachute waffle robe", "Hotel robe, <i>home address.</i>"),
          ("hom5", "Smeg kettle", "Counter jewelry. <i>Also boils water.</i>")]),
 "nightin": dict(bg="#2b2f45", carol="silent", kicker="her perfect night in",
   title="Her perfect night in, <i>gift-wrapped.</i>", end="Phone down. <i>Socks on.</i>",
   items=[("nit1", "Eberjey Gisele pajamas", "The pajamas she <i>actually</i> gets dressed up for."),
          ("nit2", "Barefoot Dreams socks", "Cold feet, <i>solved.</i>"),
          ("nit3", "Boy Smells Woodphoria candle", "A cabin you don't have <i>to drive to.</i>"),
          ("nit4", "Blissy silk sleep mask", "Sleeping in, <i>professionally.</i>"),
          ("nit5", "Kindle Paperwhite", "Reading in bed <i>with the lights off.</i>"),
          ("nit6", "Rifle Paper Kindle case", "The Kindle deserves <i>a cute outfit too.</i>")]),
 "beauty": dict(bg="#6e3b4e", carol="jingle", kicker="beauty drawer upgrades",
   title="Beauty gifts that are <i>actually</i> worth it.", end="Her vanity is about to <i>level up.</i>",
   items=[("bea1", "Rare Beauty Soft Pinch blush", "One dot. <i>Seriously, one.</i>"),
          ("bea2", "Glow Recipe Dew Drops", "Glass skin <i>in a pink bottle.</i>"),
          ("bea3", "Olaplex No. 3", "For hair that's been <i>through some things.</i>"),
          ("bea4", "Tatcha Dewy Skin Cream", "The jar that makes the shelf <i>look rich.</i>"),
          ("bea5", "Charlotte Tilbury Pillow Talk set", "The lip everyone <i>asks about.</i>"),
          ("bea6", "Dyson Airwrap", "The hair tool on <i>every</i> wishlist.")]),
}

CSS = """*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.tw{font-family:'Courier Prime',monospace;font-weight:700;background:#fff;color:#1d1d1d;display:inline-block;padding:8px 20px}
.card{background:#fbf8f3;border-radius:28px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card img{max-width:86%;max-height:86%;object-fit:contain}
.serif{font-family:'DM Serif Display',serif;color:#fff;text-align:center} .serif i{color:#fbecc9}
.fine{position:absolute;bottom:30px;width:1080px;text-align:center;color:rgba(255,255,255,.85);font-size:26px}"""
AD = '<div class="fine">#ad I may earn a commission from purchases.</div>'


def page(bg, body):
    return f"<html><head>{FONTS}<style>{CSS} body{{background:{bg}}}</style></head><body>{body}</body></html>"


def cover(s):
    n = len(s["items"]); w = 300
    tiles = "".join(f'<div class="card" style="width:{w}px;height:{w}px;border-radius:24px"><img src="{(SRC/(k+".jpg")).as_uri()}"></div>' for k, *_ in s["items"])
    return page(s["bg"], f"""<div style="text-align:center;padding-top:60px"><span class="tw" style="font-size:42px">{s['kicker']}</span></div>
<div class="serif" style="font-size:94px;line-height:1.02;margin:28px 60px 0">{s['title']}</div>
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;margin:44px 60px 0">{tiles}</div>{AD}""")


def item(s, k, name, line):
    return page(s["bg"], f"""<div class="card" style="margin:90px auto 0;width:860px;height:820px"><img src="{(SRC/(k+".jpg")).as_uri()}"></div>
<div class="serif" style="font-size:60px;margin-top:34px">{name}</div>
<div class="serif" style="font-size:42px;margin:10px 90px 0;line-height:1.2">{line}</div>{AD}""")


def end(s):
    return page(s["bg"], f"""<div class="serif" style="font-size:110px;line-height:1;padding-top:400px">Shop the list</div>
<div class="serif" style="font-size:48px;font-style:italic;margin-top:30px">{s['end']}</div>
<div style="text-align:center;margin-top:60px"><span class="tw" style="font-size:44px">link in bio → "Shop my favorites"</span></div>{AD}""")


def render(name, html):
    p = OUT / f"_{name}.html"; p.write_text(html, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1350", "--virtual-time-budget=6000", f"--screenshot={png}", p.as_uri()], check=True, capture_output=True)
    p.unlink(missing_ok=True); return png


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "specs")); sys.path.insert(0, str(ROOT / "posts" / "notes"))
    from make_cm_now_reels import reel  # noqa (pads 1350 -> 1920, crossfades, carol)
    import make_cm_now_reels as R
    R.OUT = OUT
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for key, s in SETS.items():
        if only and key not in only: continue
        files = [render(f"{key}-00", cover(s))]
        files += [render(f"{key}-{i:02d}", item(s, *it)) for i, it in enumerate(s["items"], 1)]
        files.append(render(f"{key}-99", end(s)))
        if "--novid" not in sys.argv:
            bg = tuple(int(s["bg"][i:i + 2], 16) for i in (1, 3, 5))
            reel(f"{key}-reel", [f.name for f in files], bg, s["carol"])
    print("ok")
