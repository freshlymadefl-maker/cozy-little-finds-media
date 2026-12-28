"""Dec 28 2026: branded reel covers (real photo + ONE Lora color box + ONE doodle) and a profile mockup.
Covers are 1080x1920; the Instagram grid shows only the middle 3:4 (y 240-1680), so everything important sits inside it.
Usage: python make_cover_kit.py <folder with <postid>.mp4 files>"""
import sys, pathlib, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
SRC = pathlib.Path(sys.argv[1]).resolve(); ROOT = pathlib.Path(__file__).resolve().parent.parent
BK = ROOT.parent/"amazon-kdp-party-book"; KIT = ROOT.parent/"cozy-brand-kit"; OUT = SRC/"covers"; OUT.mkdir(exist_ok=True)
INK, CREAM = "#2B2622", "#FBF6EE"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Lora:wght@500;600&family=DM+Sans:wght@400;500;700&family=Montserrat:wght@800&display=swap" rel="stylesheet">'
def shot(html, png, w, h):
    f = png.with_suffix(".html"); png.unlink(missing_ok=True)
    f.write_text(f'<html><head><meta charset="utf-8">{FONT}<style>*{{box-sizing:border-box}}html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>{html}</body></html>', encoding="utf-8")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        subprocess.run([G.B.EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={prof}", f"--window-size={w},{h}",
                        "--virtual-time-budget=6000", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
        for _ in range(40):
            if png.exists() and png.stat().st_size: break
            time.sleep(.5)
    f.unlink()
def frame(pid, t, crop=None, grade=""):
    """crop = (x, y, w, h) in fractions of the frame: used to leave out the words already in the video"""
    o = OUT/f"_{pid}.jpg"; vf = []
    if crop: vf.append("crop=iw*{2}:ih*{3}:iw*{0}:ih*{1}".format(*crop))
    vf.append("scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"); 
    if grade: vf.append(grade)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",str(SRC/f"{pid}.mp4"),"-frames:v","1","-vf",",".join(vf),"-q:v","2",str(o)], check=True); return o.as_uri()
DIM = "eq=gamma=0.80:contrast=1.06:saturation=1.10"   # tame the washed-out clips
def cover(pid, bg, title, box, mark="lemon", extra="", top=330, mx=905, my=0, size=96, pad="30px 44px 36px"):
    fg = CREAM if box in ("#D13F2F", "#8E2A3A") else INK
    d = M.doodle(OUT/f"_d{pid}.png", mark, 4, thick=.13, seed=7)
    html = (f'<div style="position:absolute;inset:0;background:url({bg}) center/cover"></div>{extra}'
            f'<div style="position:absolute;top:{top}px;left:110px;right:110px;text-align:center"><div style="display:inline-block;background:{box};color:{fg};padding:{pad};white-space:nowrap;font:500 {size}px/1.12 Lora;letter-spacing:-1.5px">{title}</div></div>'
            f'<img src="{d.as_uri()}" style="position:absolute;width:250px;left:{mx-125}px;top:{(my or top+260)-125}px;transform:rotate(-8deg)">')
    shot(html, OUT/f"{pid}.png", 1080, 1920); d.unlink()
R, L, B, O, P = "#D13F2F", "#F3F56B", "#A9BFC6", "#E99043", "#F2B5B5"   # owner: never R + L together (McDonald's)
def big(pid, bg, rows, mark=None, top=330, mx=880, my=1450):
    """No box: small Playfair line(s) + one huge Montserrat line, white on the photo. rows = [(text, 's'|'b', px)]"""
    d = M.doodle(OUT/f"_d{pid}.png", mark or "lemon", 4, thick=.13, seed=7)
    t = "".join(f'<div style="font:{"600" if k=="s" else "800"} {px}px/1.05 {"Playfair Display" if k=="s" else "Montserrat"};letter-spacing:{-2 if k=="s" else -4}px;margin-bottom:14px;white-space:nowrap">{x}</div>' for x, k, px in rows)
    html = (f'<div style="position:absolute;inset:0;background:url({bg}) center/cover"></div><div style="position:absolute;inset:0;background:linear-gradient(rgba(20,14,10,.62) 12%,rgba(20,14,10,.42) 42%,rgba(20,14,10,.05) 62%)"></div>'
            f'<div style="position:absolute;top:{top}px;left:100px;right:100px;text-align:center;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.45)">{t}</div>'
            + (f'<img src="{d.as_uri()}" style="position:absolute;width:230px;left:{mx-115}px;top:{my-115}px;transform:rotate(-8deg)">' if mark else ""))
    shot(html, OUT/f"{pid}.png", 1080, 1920); d.unlink()
def dl(url, name):
    import urllib.request
    (OUT/name).write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
def vid(f, name, t=1.2): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",str(f),"-frames:v","1",str(OUT/name)], check=True)
import json
POSTS = {str(p["id"]): p for p in json.load(open(SRC/"posts.json", encoding="utf-8"))}
T27 = ROOT/"posts/target/dec27"
book = f'<img src="{(BK/"cover_front_v3.png").as_uri()}" style="position:absolute;width:600px;left:240px;top:760px;transform:rotate(-3deg);box-shadow:0 24px 60px rgba(0,0,0,.4)">'
JOBS = [
 lambda: big("478623621", frame("478623621", 1.5, (.16,.33,.40,.37)), [("NYE plans:","s",92),("$16.25","b",210),("and the couch","s",92)], "pink"),
 lambda: cover("483242281", (BK/"photo_10477130.jpg").as_uri(), "I host everything.<br>so I wrote it down", CREAM, extra=book, my=1500, mx=905, size=88),
 lambda: vid(T27/"play.mp4", "488508151.png"),
 lambda: big("490138151", frame("490138151", 2.75, (.10,.29,.70,.70), DIM), [("the tingling","s",100),("IS NORMAL","b",136)]),
 lambda: vid(T27/"reset.mp4", "488508251.png"),
 lambda: vid(T27/"bored.mp4", "488508088.png"),
 lambda: cover("478728105", frame("478728105", 1.3, None, DIM), "no-spend January.<br>except this", L, top=292, pad="78px 44px 92px", my=1440, mx=900),
 lambda: dl(POSTS["487399652"]["videoThumbnailUrl"], "487399652.png"),
 lambda: big("490138198", frame("490138198", 11.2, (.12,.29,.70,.70), DIM), [("packing for 2 nights:","s",92),("ONE SMALL","b",124),("PHARMACY","b",130)]),
 lambda: dl(POSTS["484285216"]["media"][0], "484285216.png"),
 lambda: dl(POSTS["484268373"]["media"][0], "484268373.png")]
def profile():
    doo = {c: M.doodle(OUT/f"_m{c}.png", c, 4, thick=.13, seed=7) for c in ("lemon", "red", "blue", "cream", "ink", "pink")}
    def pic(s): return (f'<div style="width:{s}px;height:{s}px;border-radius:50%;background:{INK};position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden">'
        f'<div style="font:800 {s*.17}px/1.02 Montserrat;color:{L};text-align:center;letter-spacing:-.5px">COZY<br>LITTLE<br>FINDS</div><img src="{doo["blue"].as_uri()}" style="position:absolute;width:{s*.20}px;right:{s*.40}px;bottom:{s*.035}px"></div>')
    hl = "".join(f'<div style="text-align:center;font:400 25px \'DM Sans\';color:#111"><div style="width:150px;height:150px;border-radius:50%;background:{bg};border:5px solid #fff;outline:3px solid #ddd;display:flex;align-items:center;justify-content:center;margin-bottom:14px"><img src="{doo[m].as_uri()}" style="width:104px"></div>{n}</div>'
        for n, bg, m in [("Target", R, "cream"), ("Amazon", O, "ink"), ("Games", L, "ink"), ("Books", P, "red"), ("Hacks", B, "lemon")])
    order = ["490138198","487399652","478728105","488508251","490170183","484285216","490138151","488508151","483242281","478623621","484268373","488508088"]   # real posting order, newest first
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(ROOT/"posts/partybook/hostinghacks_cover.jpg"),str(OUT/"490170183.png")], check=True)
    grid = "".join(f'<div style="width:358px;height:477px;background:url({(OUT/(o+".png")).as_uri()}) center/cover"></div>' for o in order)
    html = (f'<div style="background:#fff;width:1080px;height:2620px;font-family:\'DM Sans\'"><div style="padding:46px 40px 0;display:flex;gap:44px;align-items:center">{pic(230)}<div>'
        f'<div style="font:700 40px \'DM Sans\'">cozylittlefindsdaily</div><div style="font:400 30px \'DM Sans\';margin-top:8px">Cozy Little Finds | Amazon + Target Finds</div></div></div>'
        f'<div style="padding:26px 40px 0;font:400 31px/1.42 \'DM Sans\'">Went in for paper towels. Left with all this.<br>Amazon + Target finds • mom hacks • party games<br>As an Amazon Associate I earn from qualifying purchases.</div>'
        f'<div style="display:flex;justify-content:space-between;padding:38px 40px 34px">{hl}</div><div style="display:flex;flex-wrap:wrap;gap:3px">{grid}</div></div>')
    shot(html, OUT/"profile.png", 1080, 2620)
if __name__ == "__main__":
    list(ThreadPoolExecutor(4).map(lambda f: f(), JOBS)); profile(); print("ok")
