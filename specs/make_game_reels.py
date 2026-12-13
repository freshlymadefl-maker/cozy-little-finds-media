"""Cinematic TikToks for the 3 party games: graded Pexels party clips cut between the real game cards.
1080x1920, 30fps, ~10s. Safe area: text >=130px from sides, top >=280, nothing below y=1560."""
import pathlib, subprocess, html, sys
HERE = pathlib.Path(__file__).resolve().parent
STOCK = pathlib.Path(sys.argv[1])  # folder with downloaded Pexels clips (<id>.mp4)
OUT = HERE / "out"; OUT.mkdir(exist_ok=True); TMP = HERE / "tmp"; TMP.mkdir(exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FPS = 30
FONT = '<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Caveat:wght@600&display=swap" rel="stylesheet">'
CSS = """*{box-sizing:border-box} body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Courier Prime',monospace;color:#1A1A1A}
.bg{background:#EDE7DF}
.card{position:absolute;background:#FFFEFA;box-shadow:8px 16px 34px rgba(60,45,30,.28);border-radius:8px;padding:60px 54px}
.lab{font-size:34px;color:#8A8178;margin-bottom:24px} .t{font-weight:700;line-height:1.14}
.ft{position:absolute;left:54px;bottom:42px;font-size:26px;color:#B5AEA6}
.hw{font-family:Caveat,cursive;font-weight:600;font-size:76px;line-height:1.04;color:#2B3A55;border-bottom:3px solid #D8D2CA;padding-bottom:10px;margin-bottom:40px}
.box{position:absolute;left:130px;top:300px;width:820px;background:#FFFEFA;border-radius:10px;padding:34px 40px;box-shadow:0 10px 30px rgba(0,0,0,.25)}"""
BR, GOLD = "#8A5A3C", "#9A7430"


def render(name, body, bg=True, scale=2):
    f = TMP / f"{name}.html"
    cls = ' class="bg"' if bg else ' style="background:transparent"'
    f.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONT}<style>{CSS}</style></head><body{cls}>{body}</body></html>", encoding="utf-8")
    png = TMP / f"{name}.png"
    args = [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=10000", "--window-size=1080,1920",
            f"--force-device-scale-factor={scale}", f"--screenshot={png}", f.resolve().as_uri()]
    if not bg: args.insert(3, "--default-background-color=00000000")
    subprocess.run(args, check=True, capture_output=True, timeout=120)
    return png


def deck(ft):  # two blank cards peeking behind the main card
    return (f'<div class="card" style="left:190px;top:420px;width:740px;height:1040px;transform:rotate(4deg)"><div class="ft">{ft}</div></div>'
            f'<div class="card" style="left:150px;top:400px;width:740px;height:1040px;transform:rotate(-5deg)"><div class="ft">{ft}</div></div>')


def mission(txt, ft, fs=86):
    return deck(ft) + (f'<div class="card" style="left:170px;top:390px;width:740px;height:1060px;transform:rotate(-1deg)">'
                       f'<div class="lab">your secret mission:</div><div class="t" style="font-size:{fs}px">{html.escape(txt)}</div><div class="ft">{ft}</div></div>')


def resolution(a, b):
    ft = "guess whose resolution"
    return deck(ft) + (f'<div class="card" style="left:170px;top:390px;width:740px;height:1060px;transform:rotate(-1deg)">'
                       f'<div class="lab" style="color:#1A1A1A;font-weight:700">my resolution:</div><div class="hw">{html.escape(a)}</div>'
                       f'<div class="lab" style="color:#1A1A1A;font-weight:700">my prediction:</div><div class="hw">{html.escape(b)}</div><div class="ft">{ft}</div></div>')


def overlay(kick, line, col):
    k = f'<div style="font-size:36px;font-weight:700;color:{col};margin-bottom:10px">{kick}</div>' if kick else ""
    return f'<div class="box">{k}<div style="font-size:66px;font-weight:700;line-height:1.08">{line}</div></div>'


def endcard(kick, col, title, sub, cards):
    mini = "".join(f'<div class="card" style="left:{x}px;top:1010px;width:300px;height:420px;padding:30px 26px;transform:rotate({r}deg)">'
                   f'<div class="lab" style="font-size:18px;margin-bottom:10px">{lab}</div><div class="t" style="font-size:{fs}px">{html.escape(t)}</div></div>'
                   for x, r, lab, t, fs in cards)
    return (f'<div style="position:absolute;left:130px;top:300px;width:820px"><div style="font-size:42px;font-weight:700;color:{col};margin-bottom:18px">{kick}</div>'
            f'<div style="font-weight:700;font-size:118px;line-height:1.0;letter-spacing:-2px">{title}</div>'
            f'<div style="font-size:40px;margin-top:30px;line-height:1.3">{sub}</div></div>{mini}'
            f'<div style="position:absolute;left:130px;top:1470px;font-size:38px;font-weight:700">FreshlyMadeFL on Etsy</div>')


GRADE = ("eq=contrast=1.08:saturation=0.88:gamma=0.97,colorbalance=rs=.04:gs=.01:bs=-.04:rh=.03:bh=-.03,"
         "vignette=PI/4.5,noise=alls=7:allf=t")


def seg_stock(i, clip, ss, dur, ov_png, name):
    out = TMP / f"{name}_{i:02d}.mp4"
    vf = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS},"
          f"scale=w='trunc(1080*(1+0.07*t/{dur})/2)*2':h='trunc(1920*(1+0.07*t/{dur})/2)*2':eval=frame,crop=1080:1920,{GRADE},setsar=1[v]")
    inputs = ["-ss", str(ss), "-t", str(dur), "-i", str(STOCK / f"{clip}.mp4")]
    if ov_png:
        inputs += ["-loop", "1", "-t", str(dur), "-i", str(ov_png)]
        vf += ";[1:v]scale=1080:1920,format=rgba[o];[v][o]overlay=0:0[v2]"; last = "[v2]"
    else:
        last = "[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", vf, "-map", last, "-t", str(dur), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "18", str(out)], check=True)
    return out


def seg_still(i, png, dur, name, zoom=0.06):
    out = TMP / f"{name}_{i:02d}.mp4"
    n = int(dur * FPS)
    vf = (f"zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},"
          f"noise=alls=5:allf=t,vignette=PI/6,setsar=1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-vf", vf, "-frames:v", str(n), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "18", str(out)], check=True)
    return out


def build(name, plan):
    segs = []
    for i, s in enumerate(plan):
        if s[0] == "stock":
            _, clip, ss, dur, ov = s
            png = render(f"{name}_ov{i}", ov, bg=False, scale=1) if ov else None
            segs.append(seg_stock(i, clip, ss, dur, png, name))
        else:
            _, body, dur = s
            segs.append(seg_still(i, render(f"{name}_c{i}", body), dur, name))
    lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "19", "-movflags", "+faststart", str(out)], check=True)
    print(out)


NYE_FT, BD_FT = "nye secret missions", "birthday secret missions"
PLANS = {
  "tt-nye": [
    ("stock", 6396130, 2.0, 1.6, overlay("new year's eve party game:", "everyone gets a secret mission.", GOLD)),
    ("card", mission("start the countdown 10 seconds early. commit.", NYE_FT), 1.5),
    ("stock", 3188894, 1.0, 1.2, overlay("", "nobody knows who has what.", GOLD)),
    ("card", mission("get someone to say their resolution out loud.", NYE_FT), 1.5),
    ("stock", 6396120, 3.0, 1.2, overlay("", "most missions by midnight wins.", GOLD)),
    ("card", mission("get someone to say the year wrong. then correct them, kindly.", NYE_FT, 78), 1.5),
    ("card", endcard("new year's eve party game", GOLD, "secret<br>missions.", "60 printable cards. print at home.",
                     [(120, -5, "your secret mission:", "high five someone for surviving the year.", 30),
                      (400, 2, "your secret mission:", "refer to midnight as \"the big moment\" all night.", 30),
                      (680, 6, "your secret mission:", "get someone to make a toast.", 34)]), 2.0),
  ],
  "tt-bday": [
    ("stock", 5805062, 1.0, 1.6, overlay("birthday party game for adults:", "everyone gets a secret mission.", BR)),
    ("card", mission("get someone to say \"i'm not old.\"", BD_FT, 96), 1.5),
    ("stock", 32333366, 2.0, 1.2, overlay("", "funny, not mean.", BR)),
    ("card", mission("say \"i don't even like cake.\" then eat cake.", BD_FT), 1.5),
    ("stock", 7826159, 2.0, 1.2, overlay("", "30th. 40th. 50th. any of them.", BR)),
    ("card", mission("convince someone it's your half-birthday.", BD_FT), 1.5),
    ("card", endcard("party game for adults", BR, "birthday<br>secret<br>missions.", "60 printable cards. print at home.",
                     [(120, -5, "your secret mission:", "get someone to tell their best birthday story.", 30),
                      (400, 2, "your secret mission:", "toast the birthday person. twice.", 32),
                      (680, 6, "your secret mission:", "get someone to say \"i'm not old.\"", 32)]).replace("top:1010px", "top:1080px"), 2.0),
  ],
  "tt-res": [
    ("stock", 6396008, 3.0, 1.6, overlay("nye game idea:", "guess whose resolution.", GOLD)),
    ("card", resolution("stop buying candles. i have 41.", "i finally learn to cook."), 1.6),
    ("stock", 6396121, 4.0, 1.2, overlay("", "everyone writes one. you guess who.", GOLD)),
    ("card", resolution("drink more water. for real this time.", "someone here gets engaged."), 1.6),
    ("stock", 5751106, 6.0, 1.2, overlay("", "then seal them. open next year.", GOLD)),
    ("card", resolution("go to bed before 11. sometimes.", "we're all back here next year."), 1.5),
    ("card", endcard("new year's eve game + time capsule", GOLD, "guess whose<br>resolution.", "printable. write it, guess it, open it next year.",
                     [(120, -5, "my resolution:", "read 12 books. ok, 6.", 32),
                      (400, 2, "my prediction:", "someone here gets a dog.", 32),
                      (680, 6, "my resolution:", "reply to texts. eventually.", 32)]).replace("top:1010px", "top:1080px"), 2.0),
  ],
}

# Slower versions (owner Dec 13: "i dont have time to read whats on the screen"): each card >= 3s, 2 cards + end card, ~12s.
PLANS["tt-bday-slow"] = [
    ("stock", 5805062, 1.0, 2.6, overlay("birthday party game for adults:", "everyone gets a secret mission.", BR)),
    ("card", mission("get someone to say \"i'm not old.\"", BD_FT, 96), 3.0),
    ("stock", 32333366, 2.0, 1.4, None),
    ("card", mission("convince someone it's your half-birthday.", BD_FT), 3.2),
    ("card", endcard("party game for adults", BR, "birthday<br>secret<br>missions.", "60 printable cards. print at home.",
                     [(120, -5, "your secret mission:", "get someone to tell their best birthday story.", 30),
                      (400, 2, "your secret mission:", "toast the birthday person. twice.", 32),
                      (680, 6, "your secret mission:", "say \"i don't even like cake.\" then eat cake.", 30)]).replace("top:1010px", "top:1080px"), 3.0),
]
PLANS["tt-res-slow"] = [
    ("stock", 6396008, 3.0, 2.6, overlay("nye game idea:", "guess whose resolution.", GOLD)),
    ("card", resolution("stop buying candles. i have 41.", "i finally learn to cook."), 3.4),
    ("stock", 5751106, 6.0, 1.4, None),
    ("card", resolution("drink more water. for real this time.", "someone here gets engaged."), 3.4),
    ("card", PLANS["tt-res"][-1][1], 3.0),
]

if __name__ == "__main__":
    for k in (sys.argv[2:] or PLANS):
        build(k, PLANS[k])
