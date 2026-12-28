"""Dec 23 2026: "calm" reel, owner's magazine/cookbook pitch. Based on the pink reel.
Dec 21 2026: second promo reel for The Fun One, matched to the pink cover (white IG-caption boxes, pink tinsel cards),
using the book's own one-liners per party. No clip shared with reel2-book. Safe area: sides 130, top 280, bottom 1560."""
import html, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import make_partybook_reels as R
R.STOCK = R.ROOT.parent / "amzvid" / "stock" / "calm"
R.TMP = R.OUT / "tmp_calm2"; R.TMP.mkdir(exist_ok=True)
R.GRADE = "eq=brightness=0.03:contrast=1.04:saturation=1.05:gamma=1.10"
K = R.KDP; FD = (K / "fonts").as_uri()
R.FONT = "<style>" + "".join(f"@font-face{{font-family:'DM Sans';font-weight:{w};src:url('{FD}/dmsans-{w}.woff2')}}" for w in (500, 600)) + \
    f"@font-face{{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;src:url('{FD}/cormorant-500i.woff2')}}</style>"
R.CSS = f"""*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'DM Sans';color:#1d1a19}}
.bg{{background:url('{(K / "cover_v3_back_bg.jpg").as_uri()}') center/cover}}
.t{{position:absolute;left:130px;width:820px}} .t div{{margin-bottom:16px}}
.t span{{background:#fff;padding:8px 26px;border-radius:20px;-webkit-box-decoration-break:clone}}
.k span{{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;font-size:68px;line-height:1.5}}
.l span{{font-weight:600;font-size:102px;letter-spacing:-2px;line-height:1.4}}
.s span{{font-weight:500;font-size:60px;line-height:1.5}}
.pg{{position:absolute;background:#fff;box-shadow:8px 18px 44px rgba(70,10,40,.42)}} .pg img{{width:100%;display:block}}"""
def words(k, l, top=300, s=""):
    f = lambda c, x: f'<div class="{c}"><span>{html.escape(x)}</span></div>' if x else ""
    return f'<div class="t" style="top:{top}px">{f("k", k)}{f("l", l)}{f("s", s)}</div>'
pic = lambda u, x, y, w, r: f'<div class="pg" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="{u}"></div>'
pages = pic(R.pg(9), 105, 880, 540, -5) + pic(R.pg(12), 430, 810, 540, 4) + pic(R.pg(15), 250, 960, 560, -1)
cover = pic((K / "cover_front_v3.png").as_uri(), 235, 630, 610, 2).replace("<img ", "<img style=\"border:16px solid #fff\" ")
big = pic((K / "cover_front_v3.png").as_uri(), 215, 650, 650, -2).replace("<img ", "<img style=\"border:16px solid #fff\" ")
PLAN = [  # owner Dec 23: cover first, get to the point fast
    ("stock", 8604914, 0.5, 2.8, words("", "a cookbook, but for parties.") + big),
    ("stock", 10374888, 0.5, 1.9, words("", "no 14 open tabs.")),
    ("stock", 34124550, 0.5, 2.7, words("", "no giving out your email for a “free” printable.")),
    ("stock", 6821999, 0.6, 2.3, words("", "just sit down and flip a page.")),
    ("card", words("", "menu. games. the whole plan.") + pages, 2.4),
    ("card", words("", "you just bring the ice.") + cover + words("", "", 1465, "paperback on amazon"), 2.6),
]
import time
PNG = []  # Edge can't render in parallel and sometimes returns before the file lands, so render one by one with a retry
for i, s in enumerate(PLAN):
    for _ in range(4):
        f = R.render(f"s{i}", s[4] if s[0] == "stock" else s[1], bg=s[0] != "stock")
        if not f.exists(): time.sleep(1.5)
        if f.exists(): break
    PNG.append(f)
def one(a):
    i, s = a
    if s[0] == "stock":
        return R.seg_stock("calm", i, s[1], s[2], s[3], PNG[i])
    png = PNG[i]; out = R.TMP / f"calm_{i:02d}.mp4"; n = int(s[2] * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-vf",
        f"scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1",
        "-frames:v", str(n), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(out)], check=True)
    return out
with ThreadPoolExecutor(3) as ex: segs = list(ex.map(one, enumerate(PLAN)))
lst = R.TMP / "l.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
out = R.OUT / "reel4b-calm.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-movflags", "+faststart", str(out)], check=True)
from PIL import Image
t, ims = 0, []
for i, s in enumerate(PLAN):
    d = s[3] if s[0] == "stock" else s[2]; f = R.TMP / f"chk{i}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t + d * .7), "-i", str(out), "-frames:v", "1", "-vf", "scale=360:640", str(f)], check=True)
    ims.append(Image.open(f)); t += d
sh = Image.new("RGB", (360 * 4, 1280), "white")
for i, im in enumerate(ims): sh.paste(im, (360 * (i % 4), 640 * (i // 4)))
sh.save(R.OUT / "reel4b-calm-frames.jpg", quality=88); print(out, t)
