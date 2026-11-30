"""Cyber Monday push, Nov 30 2026 (owner: 'people are looking for deals now').
Prices read live on Amazon product pages ~9:40am ET Nov 30 (price / list price / % shown on page).
Outputs posts/cm-now: fb-<key>.png (1080x1350 deal posts), story-<n>.png (1080x1920, 2 deals each),
shopmy-grid.png (1080x1350, ShopMy 'she said nothing' products, no prices)."""
import pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "src" / "cmnow"
OUT = ROOT / "posts" / "cm-now"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&'
         'family=DM+Serif+Display:ital@0;1&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">')

DEALS = {  # key: (name, line, price, reg, off, ASIN)
    "beats": ("Beats Studio Pro", "Half off. The good headphones.", "$149", "$299.99", "50% off", "B0C8PSMPTH"),
    "shark": ("Shark FlexStyle", "The Airwrap dupe, on sale.", "$249.99", "$385", "35% off", "B0FDT1WVVK"),
    "kindle": ("Kindle Paperwhite", "For the one who reads in the bath.", "$129.99", "$199.99", "35% off", "B0CFPJYX7P"),
    "bedsure": ("Satin pillowcases (set of 2)", "Under six dollars. Stocking stuffer, done.", "$5.69", "$14.99", "62% off", "B0725WFLMB"),
    "revlon": ("Revlon One-Step", "The blowout brush everyone's mom owns.", "$37.71", "$65.99", "43% off", "B096SVJZSW"),
    "yeti": ("YETI Rambler 35 oz", "Not a Stanley. Still very much a tumbler.", "$27.30", "$42", "35% off", "B0GKC2LCKC"),
    "laneige": ("Laneige Lip Mask", "Every stocking. Every year.", "$18", "$24", "25% off", "B072BHZ41J"),
    "sdj": ("Sol de Janeiro Cheirosa 62", "Smells like a vacation you can't afford.", "$19.50", "$26", "25% off", "B09W18N3GT"),
}
STORIES = [("beats", "shark"), ("bedsure", "laneige"), ("kindle", "yeti"), ("revlon", "sdj")]

CSS = """*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;overflow:hidden;font-family:Inter,sans-serif;background:#7a1f24}
.tw{font-family:'Courier Prime',monospace;font-weight:700;background:#fff;color:#1d1d1d;display:inline-block;padding:8px 20px}
.pill{display:inline-flex;align-items:center;gap:12px;background:#fff;border-radius:999px;padding:12px 26px;color:#c8102e;
 box-shadow:0 3px 10px rgba(0,0,0,.2);white-space:nowrap;font-size:40px}
.pill b{font-weight:800;font-size:1.3em} .pill .reg{color:#555;font-weight:500;font-size:.8em;text-decoration:line-through}
.pill .off{background:#fde3e6;border-radius:999px;padding:4px 14px;font-weight:700;font-size:.8em}
.card{background:#fbf8f3;border-radius:30px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card img{max-width:86%;max-height:86%;object-fit:contain}
.fine{color:#f3dfd9;font-size:26px;text-align:center}
.serif{font-family:'DM Serif Display',serif;color:#fff}"""


def pill(d):
    return f"<span class='pill'><b>{d[2]}</b><span class='reg'>{d[3]}</span><span class='off'>{d[4]}</span></span>"


def fb(key):
    d = DEALS[key]
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1350px}}</style></head><body>
<div style="text-align:center;padding-top:56px"><span class="tw" style="font-size:44px">cyber monday, still going</span></div>
<div class="card" style="margin:40px auto 0;width:860px;height:720px"><img src="{(SRC/f'{key}.jpg').as_uri()}"></div>
<div style="text-align:center;margin-top:-44px">{pill(d)}</div>
<div class="serif" style="text-align:center;font-size:62px;margin-top:30px">{d[0]}</div>
<div class="serif" style="text-align:center;font-size:40px;font-style:italic;color:#fbecc9;margin-top:8px">{d[1]}</div>
<div class="fine" style="position:absolute;bottom:34px;width:1080px">#ad · price as of Nov 30, 9:40am ET · prices change fast</div>
</body></html>"""


def story(a, b):
    def half(k):
        d = DEALS[k]
        return f"""<div style="display:flex;flex-direction:column;align-items:center;margin-top:34px">
<div class="card" style="width:640px;height:560px"><img src="{(SRC/f'{k}.jpg').as_uri()}"></div>
<div style="margin-top:-40px">{pill(d)}</div>
<div class="serif" style="font-size:52px;margin-top:16px">{d[0]}</div></div>"""
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1920px}}</style></head><body>
<div style="text-align:center;padding-top:120px"><span class="tw" style="font-size:52px">cyber monday. still on.</span></div>
{half(a)}{half(b)}
<div style="text-align:center;margin-top:44px"><span class="tw" style="font-size:42px">link in bio → Amazon</span></div>
<div class="fine" style="position:absolute;bottom:60px;width:1080px">#ad · prices as of Nov 30, 9:40am ET · prices change fast</div>
</body></html>"""


def shopmy():
    ds = ROOT / "posts" / "daily-story" / "src"
    tiles = [("113145729", "Barefoot Dreams"), ("113158832", "Ember mug"), ("113147948", "Slip silk"),
             ("113156733", "Diptyque"), ("113166235", "Dyson Airwrap"), ("113148224", "UGG Tasman"),
             ("113164019", "cozy socks"), ("113158093", "Theragun mini"), ("113157181", "Smeg kettle")]
    t = "".join(f"""<div style="display:flex;flex-direction:column;align-items:center;gap:6px">
<div class="card" style="width:300px;height:300px;border-radius:24px"><img src="{(ds/f'{i}.jpg').as_uri()}"></div>
<div style="color:#fff;font-weight:700;font-size:28px">{n}</div></div>""" for i, n in tiles)
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1350px;background:#8fa79b}}</style></head><body>
<div class="serif" style="text-align:center;font-size:84px;line-height:1;padding-top:40px">She said she wants <i style="color:#fbecc9">nothing.</i></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px 0;margin:26px 60px 0">{t.replace('300px','270px')}</div>
<div style="text-align:center;margin-top:20px"><span class="tw" style="font-size:34px">swipe → the nice stuff</span></div>
</body></html>"""


def render(name, html, h):
    p = OUT / f"_{name}.html"; p.write_text(html, encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size=1080,{h}", "--virtual-time-budget=6000", f"--screenshot={OUT / (name + '.png')}", p.as_uri()],
                   check=True, capture_output=True)
    p.unlink()


# ---- carousels (owner: 'multiple carousels with music') ----
SM = [("113145729", "Barefoot Dreams throw", "The blanket she'd never buy herself. <i>So you do.</i>"),
      ("113158832", "Ember mug", "Coffee stays hot through <i>three interruptions.</i>"),
      ("113147948", "Slip silk pillowcase", "Beauty sleep, <i>but make it silk.</i>"),
      ("113156733", "Diptyque candle", "The candle that makes the whole house <i>look expensive.</i>"),
      ("113166235", "Dyson Airwrap", "She will say it's too much. <i>She will use it daily.</i>"),
      ("113148224", "UGG Tasman", "The slipper that leaves the house. <i>Constantly.</i>"),
      ("113164019", "Barefoot Dreams socks", "Stocking stuffer that feels <i>like a real gift.</i>"),
      ("113158093", "Theragun mini", "For whoever <i>carried every bag in one trip.</i>"),
      ("113157181", "Smeg kettle", "Tea tastes better <i>out of this. Science.</i>")]


def sm_slide(i, name, line):
    ds = ROOT / "posts" / "daily-story" / "src"
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1350px;background:#8fa79b}}</style></head><body>
<div class="card" style="margin:90px auto 0;width:860px;height:820px"><img src="{(ds/f'{i}.jpg').as_uri()}"></div>
<div class="serif" style="text-align:center;font-size:60px;margin-top:34px">{name}</div>
<div class="serif" style="text-align:center;font-size:42px;margin:10px 90px 0;line-height:1.2">{line.replace('<i>','<i style="color:#fbecc9">')}</div>
<div class="fine" style="position:absolute;bottom:30px;width:1080px;color:#eef3ef">#ad I may earn a commission from purchases.</div>
</body></html>"""


def end_slide(bg, big, small, cta):
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1350px;background:{bg}}}</style></head><body>
<div class="serif" style="text-align:center;font-size:110px;line-height:1;padding-top:400px">{big}</div>
<div class="serif" style="text-align:center;font-size:46px;font-style:italic;color:#fbecc9;margin-top:30px">{small}</div>
<div style="text-align:center;margin-top:60px"><span class="tw" style="font-size:46px">{cta}</span></div>
</body></html>"""


def amz_cover():
    imgs = "".join(f'<div class="card" style="width:300px;height:300px;border-radius:24px"><img src="{(SRC/f"{k}.jpg").as_uri()}"></div>'
                   for k in ["beats", "shark", "kindle", "bedsure", "yeti", "laneige"])
    return f"""<html><head>{FONTS}<style>{CSS} body{{height:1350px}}</style></head><body>
<div style="text-align:center;padding-top:70px"><span class="tw" style="font-size:44px">it's not over yet</span></div>
<div class="serif" style="text-align:center;font-size:108px;line-height:1;margin-top:30px">Cyber Monday deals <i style="color:#fbecc9">I'd actually buy</i></div>
<div style="display:grid;grid-template-columns:repeat(3,300px);gap:20px;justify-content:center;margin-top:50px">{imgs}</div>
<div class="fine" style="position:absolute;bottom:34px;width:1080px">#ad · prices as of Nov 30, 9:40am ET · prices change fast</div>
</body></html>"""


def carousels():
    render("amz-00-cover", amz_cover(), 1350)
    render("amz-99-end", end_slide("#7a1f24", "Want the links?", "Before midnight turns them back into pumpkins.", "link in bio → Amazon"), 1350)
    for n, (i, name, line) in enumerate(SM, 1):
        render(f"sm-{n:02d}", sm_slide(i, name, line), 1350)
    render("sm-99-end", end_slide("#8fa79b", "Shop the list", "For the woman who says she wants nothing.", 'link in bio → "Shop my favorites"'), 1350)


if __name__ == "__main__":
    for k in DEALS:
        render(f"fb-{k}", fb(k), 1350)
    for i, (a, b) in enumerate(STORIES, 1):
        render(f"story-{i}", story(a, b), 1920)
    render("shopmy-grid", shopmy(), 1350)
    carousels()
    print("ok")
