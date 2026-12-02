"""Cozy Little Finds 2026 'Wrapped' spoof carousel (Dec 2 2026). Owner loved the Pottery Patch Wrapped style:
condensed Anton headlines, red/green/teal/cream/pink/lime, handwritten accent, blobs, search bars, music player.
Kitschy-classy Christmas, mom-shopping jokes (moms 25-50). 1080x1350, all text >=110px from edges."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = ROOT / "posts" / "wrapped"; OUT.mkdir(parents=True, exist_ok=True)
I = lambda p: (ROOT / "src" / p).as_uri()
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@600&family=Montserrat:wght@600;700;800&display=swap">'
# Dec 2 owner: same design, Cozy brand colors (pine/cream/butter/cranberry/honey)
RED, GRN, TEAL, CREAM, PINK, LIME = "#9E2B32", "#2F4A3A", "#C5D1BC", "#F4EBDD", "#C8963E", "#F8E2A8"
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Montserrat}}
.a{{font-family:Anton;text-transform:uppercase;line-height:1.05;letter-spacing:.5px}}.c{{font-family:Caveat;font-weight:600}}
.ab{{position:absolute}}.spark{{position:absolute;width:60px;height:60px}}
.blob{{position:absolute;border-radius:50%;filter:blur(2px)}}"""
SP = lambda x, y, s, c: f'<svg class="spark" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 100 100"><path d="M50 0C54 38 62 46 100 50C62 54 54 62 50 100C46 62 38 54 0 50C38 46 46 38 50 0Z" fill="{c}"/></svg>'

S = {}
S["01"] = f"""<body style="background:{TEAL}">
<svg class="ab" style="left:-120px;top:-120px" width="420" height="420"><g fill="none" stroke="{GRN}" stroke-width="3" opacity=".35">
<circle cx="120" cy="120" r="200"/><circle cx="120" cy="120" r="240"/><circle cx="120" cy="120" r="280"/></g></svg>
{SP(780,170,110,PINK)}{SP(150,1000,80,PINK)}{SP(880,930,60,RED)}<div class="blob" style="left:880px;top:380px;width:44px;height:44px;background:{PINK}"></div>
<div class="ab a" style="left:150px;top:360px;background:{PINK};color:{CREAM};font-size:120px;padding:6px 30px;transform:rotate(-3deg)">Your 2026</div>
<div class="ab a" style="left:110px;right:110px;top:530px;background:{GRN};color:{CREAM};font-size:112px;padding:10px 26px;text-align:center;transform:rotate(-2deg)">Cozy Little Finds</div>
<div class="ab a" style="left:330px;top:720px;background:{RED};color:{CREAM};font-size:150px;padding:6px 34px;transform:rotate(-3deg)">Wrapped</div>
<div class="ab c" style="left:200px;top:1090px;color:{GRN};font-size:64px">Swipe to unwrap &nbsp;&rarr;</div></body>"""

S["02"] = f"""<body style="background:{CREAM}">
<div class="ab a" style="left:110px;right:110px;top:60px;text-align:center;font-size:160px;line-height:.92;color:transparent;-webkit-text-stroke:3px {RED}">
Add to cart<br>Add to cart<br><span style="color:{GRN};-webkit-text-stroke:0">Add to cart</span><br>Add to cart<br>Add to cart</div>
<div class="ab a" style="left:110px;right:110px;top:960px;text-align:center;font-size:70px;color:{RED}">Your top genre:</div>
<div class="ab a" style="left:110px;right:110px;top:1040px;text-align:center;font-size:110px;color:{GRN}">Free shipping</div>
<div class="ab c" style="left:110px;right:110px;top:1165px;text-align:center;font-size:66px;color:{GRN}">All year long.</div></body>"""

ACT = ["Hiding boxes from<br>the kids", "&ldquo;Just running into<br>Target&rdquo; (2 hrs)", "Gifts for teachers,<br>coach &amp; bus driver",
       "Moving the elf<br>at 11:58pm", "Adding one for<br>yourself"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:26px;margin-bottom:40px"><div style="flex:none;width:72px;height:72px;border-radius:50%;background:{CREAM};color:{RED};font:800 40px Montserrat;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="color:{CREAM};font:700 42px/1.15 Montserrat">{t}</div></div>' for i, t in enumerate(ACT))
S["03"] = f"""<body style="background:{GRN}">
<div class="ab" style="right:-140px;top:150px;width:520px;height:520px;border-radius:50%;border:14px solid {CREAM};background:url({I('capcut/presents.jpg')}) center/cover"></div>
<div class="ab a" style="left:110px;top:130px;font-size:118px;color:{CREAM}">Your top<br><span style="color:{LIME}">activities</span></div>
<div class="ab" style="left:110px;top:470px;width:560px">{rows}</div>{SP(860,830,90,LIME)}{SP(900,1150,50,PINK)}</body>"""

S["04"] = f"""<body style="background:{RED}">
<div class="ab a" style="left:110px;right:110px;top:110px;text-align:center;font-size:104px;color:{CREAM}">Most played track</div>
<div class="ab" style="left:170px;right:170px;top:270px;height:580px;border-radius:22px;background:url({I('capcut/porch.jpg')}) center 70%/cover;box-shadow:0 18px 40px rgba(0,0,0,.25)"></div>
<div class="ab a" style="left:110px;right:110px;top:890px;text-align:center;font-size:118px;color:{CREAM}">Out for delivery</div>
<div class="ab" style="left:110px;right:110px;top:1030px;text-align:center;font:700 36px Montserrat;color:{CREAM}">On repeat since Black Friday</div>
<div class="ab" style="left:200px;right:200px;top:1110px;height:8px;border-radius:4px;background:rgba(251,243,230,.45)"><div style="width:78%;height:100%;background:{CREAM};border-radius:4px"></div>
<div class="ab" style="left:76%;top:-11px;width:30px;height:30px;border-radius:50%;background:{CREAM}"></div></div>
<svg class="ab" style="left:390px;top:1160px" width="300" height="80" viewBox="0 0 300 80" fill="{CREAM}"><rect x="20" y="20" width="8" height="40"/><path d="M80 20L36 40L80 60Z"/>
<path d="M130 10L190 40L130 70Z"/><path d="M220 20L264 40L220 60Z"/><rect x="272" y="20" width="8" height="40"/></svg></body>"""

Q = ["is it too early to wrap presents", "gift for husband who says he wants nothing", "how to hide 34 boxes from kids",
     "lazy elf on the shelf ideas", "did the dollar spot restock yet", "is a 4th blanket too many"]
bars = "".join(f'<div style="display:flex;align-items:center;gap:22px;background:#fff;border-radius:50px;padding:24px 34px;margin-bottom:24px;box-shadow:0 6px 0 rgba(0,0,0,.08)"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{GRN}" stroke-width="3"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg><span style="font:700 37px Montserrat;color:#1d2b26">{q}</span></div>' for q in Q)
S["05"] = f"""<body style="background:{TEAL}">
<div class="ab a" style="left:110px;right:110px;top:110px;text-align:center;font-size:104px;color:{GRN}">Your top <span style="color:{RED}">searches</span></div>
<div class="ab" style="left:110px;right:110px;top:290px">{bars}</div>
<div class="ab c" style="left:110px;right:110px;top:1110px;text-align:center;font-size:62px;color:{GRN}">Looks like you need a cozy little find.</div></body>"""

S["06"] = f"""<body style="background:{TEAL}">
<div class="blob" style="left:-140px;top:120px;width:860px;height:860px;background:radial-gradient(circle,#7E1F26 0%,{RED} 55%,rgba(158,43,50,0) 72%)"></div>
<div class="blob" style="left:330px;top:560px;width:820px;height:820px;background:radial-gradient(circle,#1F3528 0%,{GRN} 50%,rgba(47,74,58,0) 72%)"></div>
<div class="ab a" style="left:110px;right:110px;top:420px;text-align:center;font-size:190px;line-height:.95;color:{CREAM}">Your<br>shopping<br>aura</div>
<div class="ab c" style="left:520px;top:1160px;font-size:60px;color:{CREAM}">Swipe to reveal &rarr;</div></body>"""

S["07"] = f"""<body style="background:{CREAM}">
<div class="blob" style="left:-120px;top:-160px;width:560px;height:560px;background:radial-gradient(circle,#B07D2B 0%,{PINK} 50%,rgba(200,150,62,0) 72%)"></div>
<div class="blob" style="left:700px;top:1000px;width:520px;height:520px;background:radial-gradient(circle,#1F3528 0%,{GRN} 50%,rgba(47,74,58,0) 72%)"></div>
<div class="ab a" style="left:110px;right:110px;top:440px;text-align:center;font-size:170px;line-height:1;color:{RED}">Carted &amp;<br><span style="color:{GRN}">unbothered</span></div>
<div class="ab c" style="left:110px;right:110px;top:830px;text-align:center;font-size:58px;color:#2a2a2a">(No notes. Just free returns and good taste.)</div></body>"""

S["08"] = f"""<body style="background:linear-gradient(180deg,{GRN},#43644F)">
<div class="ab a" style="left:110px;right:110px;top:110px;text-align:center;font-size:80px;color:{CREAM}">Your favorites on repeat</div>
<div class="ab" style="left:110px;top:270px;width:440px;height:440px;border-radius:50%;border:12px solid {CREAM};background:url({I('dec2/cocoa.jpg')}) center 60%/cover"></div>
<div class="ab a" style="left:590px;top:380px;font-size:92px;color:{CREAM}">Your top<br><span style="color:{LIME}">drink</span></div>
<div class="ab c" style="left:590px;top:590px;font-size:52px;color:{CREAM}">Cocoa. Extra marshmallows.</div>
<div class="ab a" style="left:110px;top:800px;font-size:92px;color:{CREAM}">Your top<br><span style="color:{LIME}">outfit</span></div>
<div class="ab c" style="left:110px;top:1010px;font-size:52px;color:{CREAM}">Fuzzy socks, duh.</div>
<div class="ab" style="left:530px;top:740px;width:440px;height:440px;border-radius:50%;border:12px solid {CREAM};background:url({I('dec2/pjs.jpg')}) center/cover"></div></body>"""

S["09"] = f"""<body style="background:{RED}">
<svg class="ab" style="left:-460px;top:-200px" width="2000" height="1750"><g fill="none" stroke="#fff" stroke-width="2" opacity=".18">
{''.join(f'<circle cx="1000" cy="875" r="{r}"/>' for r in range(90, 900, 85))}</g></svg>
<div class="ab a" style="left:110px;right:110px;top:120px;text-align:center;font-size:130px;color:{CREAM}">You&rsquo;re top</div>
<div class="ab a" style="left:110px;right:110px;top:270px;text-align:center;font-size:500px;line-height:1;color:{CREAM}">1%</div>
<div class="ab a" style="left:110px;right:110px;top:900px;text-align:center;font-size:76px;color:{CREAM}">of moms who said</div>
<div class="ab a" style="left:110px;right:110px;top:990px;text-align:center;font-size:76px;color:{LIME}">&ldquo;I&rsquo;m only getting<br>one thing&rdquo;</div></body>"""

S["10"] = f"""<body style="background:{TEAL}">
<div class="ab a" style="left:110px;right:110px;top:110px;text-align:center;font-size:72px;color:{GRN}">Your shopping personality</div>
<div class="ab" style="left:200px;top:250px;width:680px;height:780px;background:#fff;padding:34px 34px 0;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(0,0,0,.2)">
<div style="width:100%;height:500px;background:url({I('capcut/wrap.jpg')}) center 55%/cover"></div>
<div class="a" style="text-align:center;font-size:84px;line-height:1.02;color:{RED};margin-top:26px">The midnight<br>add-to-cart</div></div>
<div class="ab" style="left:130px;right:130px;top:1075px;text-align:center;font:700 36px/1.3 Montserrat;color:{GRN}">A gift for everyone on the list<br>(and three for yourself, obviously).</div>
<div class="ab c" style="left:110px;right:110px;top:1185px;text-align:center;font-size:48px;color:{RED}">Your 2027 finds start at @cozylittlefindsdaily</div></body>"""

for k, body in S.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    f = OUT / f"_{k}.html"; (OUT / f"wrapped-{k}.png").unlink(missing_ok=True)
    f.write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head>{body}</html>', encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={__import__('tempfile').mkdtemp()}", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1350",
                    "--virtual-time-budget=6000", f"--screenshot={OUT / ('wrapped-' + k + '.png')}", f.as_uri()], check=True, capture_output=True, timeout=90)
    png = OUT / f'wrapped-{k}.png'
    for _ in range(60):
        if png.exists() and png.stat().st_size > 0: break
        __import__('time').sleep(0.5)
    __import__('time').sleep(1); f.unlink()
print("done")
