"""ShopMy carousel + slideshow-reel sets, round 2 (weekly task, Dec 2 2026).
Dec 6 'him' (collection 9694033) and Dec 7 'lux' (9613594) are new; Dec 28 - Jan 3 are post-holiday remixes of the
owner's ShopMy collections with new hooks. Photos from static.shopmy.us (src/smy). No prices.
Margins per owner rule (Dec 2): carousel text >= 110px from edges; reels scaled 0.85 so text sits >= 130px from the
sides, top >= 280, nothing below 1560.
Outputs posts/smy2/<set>-NN.png (1080x1350), <set>-reel.mp4 (silent, IG adds library audio), <set>-reel_ttm.mp4 (Kevin MacLeod)."""
import pathlib, subprocess, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "src" / "smy"
OUT = ROOT / "posts" / "smy2"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = ('<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&'
         'family=DM+Serif+Display:ital@0;1&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">')

SETS = {
 "him": dict(bg="#34404c", kicker="he says he doesn't need anything",
   title="Gifts for the man who just <i>buys it himself.</i>", end="He'll say \"you didn't have to.\" <i>You did.</i>",
   items=[("him2", "Ember smart mug", "For the man who reheats one coffee <i>four times.</i>"),
          ("him3", "Theragun mini", "Cheaper than the chiropractor <i>he won't book.</i>"),
          ("him4", "Bellroy wallet", "Retire the wallet <i>from college.</i>"),
          ("him5", "Le Labo cologne", "He'll get compliments and act like <i>it's nothing.</i>"),
          ("him6", "YETI Rambler", "Ice still there <i>after the game.</i>"),
          ("him7", "Barbour tartan scarf", "Instant <i>old-money uncle.</i>"),
          ("him1", "UGG Tasman slippers", "Christmas morning uniform. <i>Non-negotiable.</i>")]),
 "lux": dict(bg="#7a4a52", kicker="she'd never buy these herself",
   title="Little luxuries she'd <i>never</i> buy herself.", end="So you do. <i>That's the whole trick.</i>",
   items=[("lux1", "Barefoot Dreams throw", "The blanket everyone <i>steals.</i>"),
          ("lux2", "Laneige lip mask", "Wakes up with better lips <i>than you.</i>"),
          ("lux3", "Sol de Janeiro 62 mist", "Smells like a vacation <i>she didn't take.</i>"),
          ("lux4", "Kendra Scott Elisa necklace", "She'll wear it <i>every single day.</i>"),
          ("lux5", "Summer Fridays lip balm", "Lives in every <i>coat pocket.</i>"),
          ("lux6", "Slip silk pillowcase", "Silk pillowcase. <i>Hair says thank you.</i>"),
          ("lux7", "Voluspa Baltic Amber candle", "Smells expensive. <i>Is a little expensive.</i>"),
          ("lux8", "UGG Tasman slippers", "The slippers she <i>won't take off.</i>")]),
 "giftcard": dict(bg="#5a4636", kicker="gift card math",
   title="What I'm buying with my <i>Christmas money.</i>", end="Financially? Unclear. <i>Emotionally? Thriving.</i>",
   items=[("bea4", "Tatcha Dewy Skin Cream", "The jar I've been staring at <i>since October.</i>"),
          ("bea1", "Rare Beauty blush", "One dot. Still <i>somehow too much.</i>"),
          ("lux3", "Sol de Janeiro 62 mist", "Summer, but it's <i>December 28th.</i>"),
          ("nit1", "Eberjey pajamas", "I'm not getting dressed <i>until the 2nd.</i>"),
          ("mom5", "Travel jewelry case", "For all the earrings <i>I definitely needed.</i>"),
          ("bea6", "Dyson Airwrap", "The gift card was not enough. <i>Details.</i>")]),
 "nightstand": dict(bg="#2b2f45", kicker="new year, same bed",
   title="The nightstand reset I'm calling <i>self-care.</i>", end="Asleep by 10. <i>Allegedly.</i>",
   items=[("nit5", "Kindle Paperwhite", "Reading in bed instead of <i>scrolling in bed.</i>"),
          ("nit6", "Rifle Paper Kindle case", "If it's cute, <i>I'll actually use it.</i>"),
          ("nit4", "Blissy silk sleep mask", "Do not disturb, <i>but make it silk.</i>"),
          ("lux6", "Slip silk pillowcase", "Waking up with <i>the same hair. Mostly.</i>"),
          ("lux2", "Laneige lip mask", "The last thing I do <i>before ignoring my alarm.</i>")]),
 "nye": dict(bg="#1f3b33", kicker="nye plans: staying in",
   title="New Year's Eve at home, <i>but make it expensive.</i>", end="Midnight is a suggestion. <i>Pajamas by 9.</i>",
   items=[("hos5", "Estelle colored wine glasses", "Champagne tastes better <i>in a pretty glass.</i> Science."),
          ("hos3", "Marble cheese board", "Dinner is cheese. <i>It's a holiday.</i>"),
          ("hos4", "Brightland olive oil duo", "For the bread. <i>Obviously for the bread.</i>"),
          ("hos6", "Rifle Paper napkins", "Paper napkins, <i>but I tried.</i>"),
          ("lux1", "Barefoot Dreams throw", "The countdown is watched <i>from the couch.</i>")]),
 "robe": dict(bg="#6b5a4a", kicker="my 2027 uniform",
   title="The robe-and-slippers era starts <i>tomorrow.</i>", end="Resolution: <i>never get dressed.</i>",
   items=[("hom4", "Parachute waffle robe", "Hotel robe, <i>home address.</i>"),
          ("mom3", "Barefoot Dreams robe", "The other robe. Yes, <i>I need two.</i>"),
          ("lux8", "UGG Tasman slippers", "Outside shoes? <i>Never heard of them.</i>"),
          ("nit2", "Barefoot Dreams socks", "Cold floors <i>were a 2026 problem.</i>"),
          ("mom6", "Ember mug", "Coffee that waits for me <i>for once.</i>")]),
 "candles": dict(bg="#3a2a20", kicker="2027 resolution",
   title="This year I'm lighting the <i>good</i> candles.", end="Saving them for a special occasion? <i>This is it.</i>",
   items=[("hom2", "Diptyque Baies candle", "No more <i>\"too nice to burn.\"</i>"),
          ("hos2", "Diptyque Feu de Bois candle", "A fireplace in a jar. <i>No chimney needed.</i>"),
          ("nit3", "Boy Smells Woodphoria", "A cabin I don't <i>have to drive to.</i>"),
          ("mom4", "Nest Bamboo candle", "The house smells like <i>I have it together.</i>"),
          ("lux7", "Voluspa Baltic Amber", "Lit on a Tuesday. <i>For no reason.</i>")]),
 "kitchen": dict(bg="#8a5f3f", kicker="cooking at home era (day 2)",
   title="Cooking at home this year. <i>Starting with the shopping.</i>", end="Dinner is pasta. <i>The pan is the point.</i>",
   items=[("hom1", "Le Creuset dutch oven", "One pot of soup and <i>I'm a chef now.</i>"),
          ("hom3", "Our Place Always Pan Pro", "One pan that <i>replaces the drawer.</i>"),
          ("hom5", "Smeg kettle", "Counter jewelry. <i>Also boils water.</i>"),
          ("hos1", "Le Labo hand soap", "The kitchen sink <i>deserves nice things.</i>")]),
 "beauty": dict(bg="#6e3b4e", kicker="january beauty reset",
   title="The beauty drawer <i>clean-out</i> (and refill).", end="Out with the old. <i>In with the cute.</i>",
   items=[("bea2", "Glow Recipe Dew Drops", "Glowy in January <i>is a choice.</i>"),
          ("bea5", "Charlotte Tilbury Pillow Talk", "The lip that goes <i>with everything.</i>"),
          ("bea3", "Olaplex No. 3", "For hair that survived <i>party season.</i>"),
          ("lux5", "Summer Fridays lip balm", "One in every bag. <i>Minimum.</i>")]),
}

CSS = """*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.tw{font-family:'Courier Prime',monospace;font-weight:700;background:#fff;color:#1d1d1d;display:inline-block;padding:8px 20px}
.card{background:#fbf8f3;border-radius:28px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card img{max-width:86%;max-height:86%;object-fit:contain}
.serif{font-family:'DM Serif Display',serif;color:#fff;text-align:center} .serif i{color:#fbecc9}
.fine{position:absolute;bottom:115px;width:1080px;text-align:center;color:rgba(255,255,255,.85);font-size:26px}"""
AD = '<div class="fine">#ad I may earn a commission from purchases.</div>'


def page(bg, body):
    return f"<html><head>{FONTS}<style>{CSS} body{{background:{bg}}}</style></head><body>{body}</body></html>"


def img(k):
    return (SRC / (k + ".jpg")).as_uri()


def cover(s):
    its = s["items"][:6]; w = 260
    tiles = "".join(f'<div class="card" style="width:{w}px;height:{w}px;border-radius:22px"><img src="{img(k)}"></div>' for k, *_ in its)
    return page(s["bg"], f"""<div style="text-align:center;padding-top:190px"><span class="tw" style="font-size:40px">{s['kicker']}</span></div>
<div class="serif" style="font-size:86px;line-height:1.04;margin:26px 120px 0">{s['title']}</div>
<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;margin:40px 130px 0">{tiles}</div>{AD}""")


def item(s, k, name, line):
    return page(s["bg"], f"""<div class="card" style="margin:120px auto 0;width:840px;height:800px"><img src="{img(k)}"></div>
<div class="serif" style="font-size:60px;margin:30px 120px 0;line-height:1.05">{name}</div>
<div class="serif" style="font-size:44px;margin:12px 120px 0;line-height:1.2">{line}</div>{AD}""")


def end(s):
    return page(s["bg"], f"""<div class="serif" style="font-size:110px;line-height:1;padding-top:380px">Shop the list</div>
<div class="serif" style="font-size:50px;font-style:italic;margin:30px 120px 0;line-height:1.2">{s['end']}</div>
<div style="text-align:center;margin-top:60px"><span class="tw" style="font-size:42px">link in bio → "Shop my favorites"</span></div>
<div style="text-align:center;margin-top:26px"><span class="tw" style="font-size:36px">or comment SPLURGE</span></div>{AD}""")


def render(name, html):
    p = OUT / f"_{name}.html"; p.write_text(html, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1350", "--virtual-time-budget=6000", f"--screenshot={png}", p.as_uri()], check=True, capture_output=True)
    p.unlink(missing_ok=True); return png


def frame916(png, bg):
    im = Image.open(png).convert("RGB").resize((918, 1148), Image.LANCZOS)
    c = Image.new("RGB", (1080, 1920), bg); c.paste(im, (81, 300))
    p = OUT / f"_v_{png.stem}.png"; c.save(p); return p


def reel(key, files, bg, idx):
    from make_feed47 import build
    from make_tt_music import mux
    fr = [frame916(f, bg) for f in files]
    dur = [1.9] + [1.3] * (len(fr) - 2) + [1.9]
    out = OUT / f"{key}-reel.mp4"; build(fr, dur, out)
    for p in fr: p.unlink()
    ttm = mux(out, idx)
    print(key, round(sum(dur) - 0.4 * (len(fr) - 1), 1), ttm.name)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "specs")); sys.path.insert(0, str(ROOT / "posts" / "notes"))
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for i, (key, s) in enumerate(SETS.items()):
        if only and key not in only: continue
        files = [render(f"{key}-00", cover(s))]
        files += [render(f"{key}-{n:02d}", item(s, *it)) for n, it in enumerate(s["items"], 1)]
        files.append(render(f"{key}-99", end(s)))
        if "--novid" not in sys.argv:
            reel(key, files, tuple(int(s["bg"][j:j + 2], 16) for j in (1, 3, 5)), i)
    print("ok")
