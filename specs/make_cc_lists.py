"""Creator Connections campaign content (Dec 10 2026): two Bloom-and-Babe list carousels + one pin per product.
Products come from the owner's active Amazon Creator Connections campaigns; photos are the Amazon product
images shown on each campaign page. Links use tag laurenfreshly-20. Run: python specs/make_cc_lists.py"""
import subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "posts" / "cc-lists"
OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&'
         'family=Playfair+Display:ital,wght@0,500;1,500&display=swap" rel="stylesheet">')

LISTS = {
    "her": {
        "bg": "dec/mom.jpg",
        "cover": ["Little", "Luxuries", "She Won't", "Buy", "Herself", "(So You", "Have To)"],
        "keyword": None,
        "items": [
            ("cc/pillow.jpg", "A satin pillowcase. Tiny gift, <i>big</i> hair difference.", "$13"),
            ("cc/kair.jpg", "Kair fabric spray. Her sweaters will smell like a <i>fancy hotel</i>.", "$17"),
            ("cc/legushe.jpg", "An under-eye balm stick for the <i>4 hours of sleep</i> look.", "$10"),
            ("cc/sf.jpg", "Summer Fridays bronzer balm. Instant <i>I slept 8 hours</i>.", "$32"),
            ("cc/murad.jpg", "Murad dark spot serum. The <i>splurge</i> she'd never put in her own cart.", "$88"),
            ("cc/fube.jpg", "And a fidget cube for the husband who <i>can't sit still</i> during the movie.", "$13"),
        ],
        "last": ("Send this to whoever's shopping for you.", "DM me LINKS and<br>I'll send all 6"),
    },
    "cozy": {
        "bg": "dec/cozy.jpg",
        "cover": ["Make", "Your", "House", "Feel", "Like a", "Candle", "Commercial"],
        "items": [
            ("cc/warmer.jpg", "A candle warmer lamp. Same candle smell, <i>no open flame</i>.", "$37"),
            ("cc/cozier.jpg", "Flameless candles with a <i>moving</i> flame and a timer. Kid-proof cozy.", "$28"),
            ("cc/reindeer.jpg", "A gold reindeer sleigh candle holder. Looks <i>Pottery Barn</i>, isn't.", "$63"),
            ("cc/sadlamp.jpg", "A light therapy lamp for the <i>4:45pm sunset</i> blues.", "$100"),
            ("cc/funny.jpg", "And a funny candle for the <i>white elephant</i>. Someone will steal it.", "$10"),
        ],
        "last": ("Cozy season, officially handled.", "DM me LINKS and<br>I'll send all 5"),
    },
}

def base(bg):
    return """*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1350px;overflow:hidden;position:relative}
.bg{position:absolute;inset:0;background:url('%s') center 35%%/cover}
""" % (SRC / bg).as_uri()

def cover(L):
    h = "".join(f"<div>{l}</div>" for l in L["cover"])
    return f"""<html><head>{FONTS}<style>{base(L['bg'])}
.bg{{filter:brightness(.66) saturate(1.05) sepia(.12)}}
.t{{position:absolute;left:110px;right:110px;top:150px;text-align:center;font-family:Oswald;font-weight:700;color:#fff;
font-size:122px;line-height:.92;letter-spacing:-2px;text-shadow:0 4px 22px rgba(0,0,0,.5)}}
.tag{{position:absolute;bottom:120px;left:0;right:0;text-align:center;font-family:'Playfair Display';font-style:italic;
color:#fff;font-size:42px;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
</style></head><body><div class="bg"></div><div class="t">{h}</div>
<div class="tag">swipe for the list →</div></body></html>"""

def item(L, img, line, price):
    return f"""<html><head>{FONTS}<style>{base(L['bg'])}
.bg{{filter:blur(26px) brightness(.62) saturate(1.1);transform:scale(1.15)}}
.card{{position:absolute;left:130px;top:120px;width:820px;height:820px;background:#fbf8f3;border-radius:28px;
display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.35)}}
.card img{{max-width:78%;max-height:78%;object-fit:contain}}
.price{{position:absolute;right:150px;top:140px;background:#1c2c22;color:#fff;font-family:Oswald;font-weight:600;
font-size:40px;padding:8px 26px;border-radius:999px}}
.band{{position:absolute;left:110px;right:110px;top:990px;background:rgba(28,44,34,.84);padding:28px 38px;
font-family:'Playfair Display';font-weight:500;color:#fff;font-size:48px;line-height:1.18;text-align:center}}
.band i{{color:#f3dfa2}}
.ad{{position:absolute;right:120px;bottom:120px;font-family:Oswald;color:rgba(255,255,255,.9);font-size:26px;letter-spacing:1px}}
</style></head><body><div class="bg"></div><div class="card"><img src="{(SRC/img).as_uri()}"></div>
<div class="price">{price}</div><div class="band">{line}</div><div class="ad">#AD</div></body></html>"""

def last(L):
    a, b = L["last"]
    return f"""<html><head>{FONTS}<style>{base(L['bg'])}
.bg{{filter:brightness(.5) sepia(.15)}}
.t{{position:absolute;left:120px;right:120px;top:360px;text-align:center;color:#fff}}
.t .a{{font-family:Oswald;font-weight:700;font-size:104px;line-height:.98}}
.t .b{{display:inline-block;margin-top:60px;background:#fff;color:#1c2c22;font-family:Oswald;font-weight:600;
font-size:44px;line-height:1.25;padding:22px 44px;border-radius:36px}}
.p{{position:absolute;bottom:130px;left:0;right:0;text-align:center;color:rgba(255,255,255,.85);font-family:'Playfair Display';
font-style:italic;font-size:30px}}
</style></head><body><div class="bg"></div><div class="t">
<div class="a">{a}</div><div class="b">{b}</div></div>
<div class="p">Prices checked Dec 10. They change fast.</div></body></html>"""

PINS = [  # name, img, kicker, title line
    ("pillow", "cc/pillow.jpg", "UNDER $15 GIFT", "The $13 gift that<br>fixes her hair<br>while she sleeps"),
    ("kair", "cc/kair.jpg", "STOCKING STUFFER", "Why her sweaters<br>smell like a<br>fancy hotel"),
    ("legushe", "cc/legushe.jpg", "TIRED MOM FIX", "The $10 stick for<br>the 4-hours-of-<br>sleep look"),
    ("fube", "cc/fube.jpg", "GIFT FOR HIM", "For the husband<br>who can't sit still<br>during the movie"),
    ("murad", "cc/murad.jpg", "SPLURGE GIFT", "The serum she'd<br>never buy herself<br>(so you do)"),
    ("sf", "cc/sf.jpg", "BEAUTY GIFT", "Instant<br>'I slept 8 hours'<br>in a balm"),
    ("warmer", "cc/warmer.jpg", "COZY HOME", "Candle smell,<br>no open flame,<br>no babysitting"),
    ("cozier", "cc/cozier.jpg", "COZY HOME", "Flameless candles<br>that actually<br>look real"),
    ("reindeer", "cc/reindeer.jpg", "CHRISTMAS DECOR", "Looks Pottery Barn.<br>Isn't."),
    ("sadlamp", "cc/sadlamp.jpg", "WINTER BLUES", "For the 4:45pm<br>sunset feeling"),
    ("funny", "cc/funny.jpg", "WHITE ELEPHANT", "The $10 gift<br>everyone tries<br>to steal"),
]

def pin(img, kick, title):
    return f"""<html><head>{FONTS}<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1000px;height:1500px;overflow:hidden;background:#f4efe6;position:relative}}
.k{{position:absolute;top:110px;left:0;right:0;text-align:center;font-family:Oswald;font-weight:600;font-size:38px;
letter-spacing:6px;color:#b0563c}}
.t{{position:absolute;top:180px;left:100px;right:100px;text-align:center;font-family:Oswald;font-weight:700;font-size:92px;
line-height:1.0;color:#1c2c22}}
.card{{position:absolute;left:120px;right:120px;top:600px;height:760px;background:#fff;border-radius:30px;
display:flex;align-items:center;justify-content:center;box-shadow:0 12px 40px rgba(0,0,0,.12)}}
.card img{{max-width:80%;max-height:82%;object-fit:contain}}
.ad{{position:absolute;right:110px;bottom:100px;font-family:Oswald;font-size:24px;color:#8a7f72}}
</style></head><body><div class="k">{kick}</div><div class="t">{title}</div>
<div class="card"><img src="{(SRC/img).as_uri()}"></div><div class="ad">#ad</div></body></html>"""

def render(name, html, w=1080, h=1350):
    p = OUT / f"{name}.html"
    p.write_text(html, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                    "--virtual-time-budget=6000", f"--screenshot={png.as_posix()}", p.as_uri()], check=True,
                   capture_output=True)

if __name__ == "__main__":
    for key, L in LISTS.items():
        render(f"{key}-01-cover", cover(L))
        for i, (img, line, price) in enumerate(L["items"], start=2):
            render(f"{key}-{i:02d}-item", item(L, img, line, price))
        render(f"{key}-{len(L['items'])+2:02d}-last", last(L))
    for name, img, kick, title in PINS:
        render(f"pin-{name}", pin(img, kick, title), 1000, 1500)
    print("done")
