"""Dec 21 2026: promo reels for 'The Fun One' party book, in the same cinematic style as make_game_reels.py
(owner: "add similar stock videos ... like the game reels, those were great"): graded Pexels party clips cut between
real book pages on cream cards. 1080x1920, 30fps. Safe area: text >=130px from sides, top >=280, nothing below 1560."""
import pathlib, subprocess, html
import pymupdf

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
STOCK = ROOT.parent / "amzvid" / "stock" / "xmas"
KDP = ROOT.parent / "amazon-kdp-party-book"
OUT = ROOT / "posts" / "partybook"; OUT.mkdir(exist_ok=True); TMP = OUT / "tmp"; TMP.mkdir(exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FPS = 30
FONT = '<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">'
CSS = """*{box-sizing:border-box} body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Courier Prime',monospace;color:#1A1A1A}
.bg{background:#EDE7DF}
.pg{position:absolute;background:#fff;box-shadow:8px 16px 34px rgba(60,45,30,.28)}
.pg img{width:100%;display:block}
.box{position:absolute;left:130px;top:300px;width:820px;background:#FFFEFA;border-radius:10px;padding:34px 40px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.sub{position:absolute;left:130px;top:1420px;width:820px;text-align:center}
.sub span{background:#993C37;color:#fff;font-size:42px;font-weight:700;padding:12px 22px;line-height:1.7;-webkit-box-decoration-break:clone}"""
RED, GOLD = "#993C37", "#9A7430"
GRADE = ("eq=contrast=1.08:saturation=0.88:gamma=0.97,colorbalance=rs=.04:gs=.01:bs=-.04:rh=.03:bh=-.03,"
         "vignette=PI/4.5,noise=alls=7:allf=t")


def pg(n):
    p = TMP / f"hp{n:03d}.png"
    if not p.exists():
        pymupdf.open(KDP / "book_interior.pdf")[n - 1].get_pixmap(dpi=170).save(p)
    return p.resolve().as_uri()


def render(name, body, bg=True):
    f = TMP / f"{name}.html"
    cls = ' class="bg"' if bg else ' style="background:transparent"'
    f.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONT}<style>{CSS}</style></head><body{cls}>{body}</body></html>", encoding="utf-8")
    png = TMP / f"{name}.png"
    args = [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=10000", "--window-size=1080,1920",
            "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--screenshot={png}", f.resolve().as_uri()]
    if not bg: args.insert(3, "--default-background-color=00000000")
    subprocess.run(args, check=True, capture_output=True, timeout=120)
    return png


def overlay(kick, line, col=RED):
    k = f'<div style="font-size:36px;font-weight:700;color:{col};margin-bottom:10px">{kick}</div>' if kick else ""
    return f'<div class="box">{k}<div style="font-size:64px;font-weight:700;line-height:1.08">{line}</div></div>'


def page_card(n, line, sub=None, kick=""):
    s = f'<div class="sub"><span>{html.escape(sub)}</span></div>' if sub else ""
    return (overlay(kick, line) + f'<div class="pg" style="left:150px;top:560px;width:780px;transform:rotate(-1.2deg)"><img src="{pg(n)}"></div>' + s)


def checklist(checked, items=("the full party plan", "menu + 30 easy recipes", "day-of agenda", "printable games",
                                     "cut-out cards", "invite wording")):
    rows = "".join(
        f'<div style="display:flex;align-items:center;margin:14px 0;opacity:{1 if i < checked else .45}">'
        f'<div style="width:50px;height:50px;border:4px solid #1A1A1A;border-radius:6px;margin-right:26px;flex:none;display:flex;align-items:center;justify-content:center;'
        f'background:{"#993C37" if i < checked else "transparent"};border-color:{"#993C37" if i < checked else "#1A1A1A"};color:#fff;font-size:40px;font-weight:700">{"&#10003;" if i < checked else ""}</div>'
        f'<div style="font-size:50px;font-weight:700;{"text-decoration:line-through;text-decoration-thickness:3px" if i < checked else ""}">{t}</div></div>'
        for i, t in enumerate(items))
    return (f'<div class="box" style="top:300px"><div style="font-size:38px;font-weight:700;color:{RED};margin-bottom:10px">every party in the book comes with:</div>{rows}</div>')


def book_card(line, sub):
    cov = (KDP / "cover_front_v3.png").resolve().as_uri()
    return (overlay("", line) + f'<div class="pg" style="left:190px;top:560px;width:700px;transform:rotate(2deg)"><img src="{cov}"></div>'
            f'<div class="sub"><span>{html.escape(sub)}</span></div>')


def seg_stock(name, i, clip, ss, dur, ov_png):
    out = TMP / f"{name}_{i:02d}.mp4"
    vf = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS},"
          f"scale=w='trunc(1080*(1+0.07*t/{dur})/2)*2':h='trunc(1920*(1+0.07*t/{dur})/2)*2':eval=frame,crop=1080:1920,{GRADE},setsar=1[v]")
    inputs = ["-ss", str(ss), "-t", str(dur), "-i", str(STOCK / f"{clip}.mp4")]
    inputs += ["-loop", "1", "-t", str(dur), "-i", str(ov_png)]
    vf += ";[1:v]scale=1080:1920,format=rgba[o];[v][o]overlay=0:0[v2]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", vf, "-map", "[v2]", "-t", str(dur), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "18", str(out)], check=True)
    return out


def seg_still(name, i, png, dur, zoom=0.06):
    out = TMP / f"{name}_{i:02d}.mp4"
    n = int(dur * FPS)
    vf = (f"scale=2160:3840,zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},"
          f"noise=alls=5:allf=t,vignette=PI/6,setsar=1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-vf", vf, "-frames:v", str(n), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-crf", "18", str(out)], check=True)
    return out


PLANS = {
    # Amazon paperback promo
    "book": [
        ("stock", 32333366, 1.0, 2.2, overlay("", "POV: you're the friend who always hosts.")),
        ("stock", 6396130, 1.0, 1.9, overlay("", "every birthday. every shower. you.")),
        ("card", book_card("so i planned 10 parties. for you.", "the fun one: a party planning book"), 2.4),
        ("stock", 6395999, 0.3, 2.0, checklist(2)),
        ("stock", 34687879, 0.3, 2.0, checklist(4)),
        ("stock", 5805062, 1.2, 2.2, checklist(6)),
        ("card", page_card(9, "the menu + shopping list.", "galentine's night, page 9"), 2.0),
        ("card", page_card(15, "games + cut-out cards.", "40+ games, 150+ cards"), 2.0),
        ("card", book_card("\"the fun one.\"", "paperback on amazon · link in bio"), 2.6),
    ],
    # Galentine's chapter (Etsy $4.99)
    "galentines": [
        ("stock", 3188892, 0.5, 1.8, overlay("galentine's is feb 13.", "i'm hosting. obviously.")),
        ("card", page_card(7, "so i planned it in one evening."), 1.6),
        ("stock", 34687879, 0.5, 1.3, overlay("", "pink spritz pitcher. baked brie.")),
        ("card", page_card(10, "the recipes.", "every drink has an NA option"), 1.5),
        ("stock", 6395999, 2.0, 1.3, overlay("", "everyone gets a secret mission.")),
        ("card", page_card(15, "\"start a toast about yourself.\"", "9 cut-out mission cards"), 1.6),
        ("stock", 6396120, 1.0, 1.3, overlay("", "nobody suspects a thing.")),
        ("card", page_card(13, "galentine's bingo.", "the whole plan: $4.99 · link in bio"), 2.0),
    ],
}


def build(name):
    segs = []
    for i, s in enumerate(PLANS[name]):
        if s[0] == "stock":
            _, clip, ss, dur, ov = s
            segs.append(seg_stock(name, i, clip, ss, dur, render(f"{name}_ov{i}", ov, bg=False)))
        else:
            _, body, dur = s
            segs.append(seg_still(name, i, render(f"{name}_c{i}", body), dur))
    lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    out = OUT / f"reel2-{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "19", "-movflags", "+faststart", str(out)], check=True)
    t = 0
    for i, s in enumerate(PLANS[name]):
        d = s[3] if s[0] == "stock" else s[2]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t + d / 2), "-i", str(out), "-frames:v", "1", "-vf", "scale=216:384",
                        str(TMP / f"{name}_chk{i}.jpg")], check=True)
        t += d
    print(out, round(t, 1), "s")


if __name__ == "__main__":
    import sys
    for n in sys.argv[1:] or PLANS:
        build(n)
