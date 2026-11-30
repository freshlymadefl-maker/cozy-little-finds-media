"""Cyber Monday deals brand list (Nov 30 2026), same look as the BF list.
All % read live ~6:15am ET Nov 30 on Amazon lists 130E7ZOARI2MV + 10QSDVIGJ8PAN
(% = price vs list price) and the Walmart Creator homepage deal rows."""
import subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "cm-list"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
AMZ = [("Apple AirTag 4-Pack", "20% off"), ("Beats Studio Pro", "$150 off"), ("Bedsure Satin Pillowcases", "62% off"),
       ("Bose QuietComfort", "$192 off"), ("Bose SoundLink Flex", "$50 off"), ("Columbia Fleece", "43% off"),
       ("Cuisinart Ice Cream Maker", "40% off"), ("Echo Show 15", "$120 off"), ("Ember Mug 2", "38% off"),
       ("Keurig K-Elite", "$91 off"), ("Laneige Lip Mask", "25% off"), ("Marshall Speaker", "50% off"),
       ("Oakley Holbrook", "49% off"), ("Revlon One-Step", "43% off"), ("Shark FlexStyle", "$135 off"),
       ("Shark Robot Vacuum", "$260 off"), ("Sol de Janeiro Mist", "25% off"), ("Theragun Mini", "$65 off"),
       ("Trendy Queen Sweater", "40% off"), ("YETI Rambler 35 oz", "35% off")]
WMT = [("Apple Watch SE 3", "26% off"), ("Big Chill Puffer", "67% off"), ("CAROTE Cookware Set", "52% off"),
       ("Costway Flocked Tree", "53% off"), ("De’Longhi Espresso", "61% off"), ("Dyson V12", "45% off"),
       ("GE Opal Ice Maker", "36% off"), ("Hisense 65\" 4K TV", "43% off"), ("Instax Mini SE", "25% off"),
       ("Joyspun Faux Fur Slippers", "60% off"), ("Madden NYC Boots", "72% off"), ("MUK LUKS Boots", "77% off"),
       ("Nestl Sheet Set", "62% off"), ("Ninja SLUSHi", "44% off"), ("onn 43\" Smart TV", "50% off"),
       ("Razor E90 Scooter", "31% off"), ("Shark Lift-Away", "36% off"), ("Sofia Vergara Jeans", "46% off"),
       ("SUNBS Oversized Hoodie", "59% off"), ("UGG Tazzelle", "18% off")]

def col(title, rows):
    r = "".join(f"<div class='r'><b>{b}</b> - {d}</div>" for b, d in rows)
    return f"<div class='c'><div class='h'>{title}</div>{r}</div>"

HTML = f"""<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&family=Allura&family=Montserrat:wght@400;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#fbf7f1;position:relative;font-family:Montserrat;color:#1b1b1b}}
.frame{{position:absolute;left:54px;right:54px;top:378px;bottom:170px;border:3px solid #e3a6c4}}
.t{{position:absolute;top:322px;left:0;right:0;text-align:center;font-family:'Playfair Display';font-weight:500;font-size:104px;letter-spacing:2px}}
.t span{{background:#fbf7f1;padding:0 18px}}
.d{{position:absolute;top:404px;left:0;right:0;text-align:center;font-family:Allura;font-size:118px;color:#d98ab3;transform:rotate(-4deg)}}
.cols{{position:absolute;top:562px;left:70px;right:70px;display:flex;gap:30px}}
.c{{flex:1;text-align:center}}
.h{{font-family:'Playfair Display';font-style:italic;font-size:34px;color:#b5578a;margin-bottom:12px}}
.r{{font-size:25px;line-height:1.74;white-space:nowrap}}
.r b{{font-weight:600}}
.f{{position:absolute;bottom:192px;left:0;right:0;text-align:center;font-size:21px;color:#6b6b6b}}
.s{{position:absolute;bottom:110px;left:0;right:0;text-align:center;font-size:22px;letter-spacing:3px;color:#9a9a9a}}
.hook{{position:absolute;top:120px;left:0;right:0;text-align:center}} .hook span{{background:#1b1b1b;color:#fff;font-family:Montserrat;font-weight:600;font-size:46px;padding:16px 28px;border-radius:12px}}</style></head><body><div class="hook"><span>save this before you shop 🛍️</span></div><div class="frame"></div>
<div class="t"><span>CYBER MONDAY</span></div><div class="d">deals</div>
<div class="cols">{col("on Amazon", AMZ)}{col("at Walmart", WMT)}</div>
<div class="f">Prices as of Nov 30 and can change fast. Links in bio. #ad #WalmartPartner</div>
<div class="s">@COZYLITTLEFINDSDAILY</div></body></html>"""

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "cm-reel.html"; p.write_text(HTML, encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={(OUT/'cm-reel.png').as_posix()}", p.as_uri()], check=True, capture_output=True)
    print("done")
