"""Dec 23 2026: promo reel for Family Game Night (KDP book #2). Same look as reel3-pink. No faces, no game pieces.
Safe area: sides 130, top 280, bottom 1560."""
import html, subprocess, time, sys
import pymupdf
from PIL import Image
import make_partybook_reels as R
K = R.ROOT.parent / "amazon-kdp-family-games"; FD = (R.KDP / "fonts").as_uri()
R.STOCK = R.ROOT.parent / "amzvid" / "stock" / "fgn" / "use"
R.OUT = R.ROOT / "posts" / "familygames"; R.OUT.mkdir(exist_ok=True); R.TMP = R.OUT / "tmp"; R.TMP.mkdir(exist_ok=True); R.KDP = K
R.GRADE = "eq=brightness=0.02:contrast=1.04:saturation=1.06:gamma=1.05"
cov = R.TMP / "cover_front.png"
pm = pymupdf.open(K / "cover_full.pdf")[0].get_pixmap(dpi=150); im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
x1 = im.width - int(.125 * 150); im.crop((x1 - int(8.5 * 150), int(.125 * 150), x1, im.height - int(.125 * 150))).save(cov)
R.FONT = "<style>" + "".join(f"@font-face{{font-family:'DM Sans';font-weight:{w};src:url('{FD}/dmsans-{w}.woff2')}}" for w in (500, 600)) + \
    f"@font-face{{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;src:url('{FD}/cormorant-500i.woff2')}}</style>"
R.CSS = f"""*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'DM Sans';color:#1d1a19}}
.bg{{background:url('{(K / "cover_back_photo.jpg").as_uri()}') center/cover}}
.t{{position:absolute;left:130px;width:820px}} .t div{{margin-bottom:16px}}
.t span{{background:#fff;padding:8px 26px;border-radius:20px;-webkit-box-decoration-break:clone}}
.k span{{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;font-size:68px;line-height:1.5}}
.l span{{font-weight:600;font-size:74px;letter-spacing:-1px;line-height:1.46}}
.s span{{font-weight:500;font-size:44px;line-height:1.6}}
.pg{{position:absolute;background:#fff;box-shadow:8px 18px 44px rgba(90,10,40,.42)}} .pg img{{width:100%;display:block}}"""
def words(k, l, top=300, s=""):
    f = lambda c, x: f'<div class="{c}"><span>{html.escape(x)}</span></div>' if x else ""
    return f'<div class="t" style="top:{top}px">{f("k", k)}{f("l", l)}{f("s", s)}</div>'
pic = lambda u, x, y, w, r: f'<div class="pg" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="{u}"></div>'
pages = pic(R.pg(17), 105, 770, 540, -5) + pic(R.pg(39), 440, 720, 540, 4) + pic(R.pg(79), 235, 880, 590, -1)
cover = pic(cov.as_uri(), 215, 545, 650, 2).replace("<img ", "<img style=\"border:16px solid #fff\" ")
PLAN = [
    ("stock", 7677686, 0.3, 2.4, words("", "for the next time they say “i’m bored”:")),
    ("stock", 32853897, 0.5, 2.7, words("in the car", "the quiet contest. (that one’s for us.)")),
    ("stock", 36686758, 0.5, 3.2, words("in the kitchen", "guess the bite. it’s always applesauce. unless it isn’t.")),
    ("stock", 8844337, 0.5, 3.3, words("the whole crowd", "hide and seek, backwards, in a closet, with your aunt.")),
    ("stock", 7607234, 0.8, 2.8, words("before bed", "slowest one to the bathroom wins.")),
    ("card", words("", "50 games. no screens. no game pieces.", s="+ cut-out cards and score sheets") + pages, 2.8),
    ("card", words("", "just open to a page.") + cover + words("", "", 1440, "paperback on amazon · link in bio"), 3.0),
]
segs = []
for i, s in enumerate(PLAN):
    for _ in range(4):
        f = R.render(f"s{i}", s[4] if s[0] == "stock" else s[1], bg=s[0] != "stock")
        if not f.exists(): time.sleep(1.5)
        if f.exists(): break
    if s[0] == "stock": segs.append(R.seg_stock("fg", i, s[1], s[2], s[3], f)); continue
    out = R.TMP / f"fg_{i:02d}.mp4"; n = int(s[2] * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf",
        f"scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1",
        "-frames:v", str(n), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(out)], check=True)
    segs.append(out)
lst = R.TMP / "l.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs)); out = R.OUT / "reel-familygames.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-movflags", "+faststart", str(out)], check=True)
t, ims = 0, []
for i, s in enumerate(PLAN):
    d = s[3] if s[0] == "stock" else s[2]; f = R.TMP / f"chk{i}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t + d * .7), "-i", str(out), "-frames:v", "1", "-vf", "scale=360:640", str(f)], check=True)
    ims.append(Image.open(f)); t += d
sh = Image.new("RGB", (360 * 4, 1280), "white")
for i, im in enumerate(ims): sh.paste(im, (360 * (i % 4), 640 * (i // 4)))
sh.save(R.OUT / "frames.jpg", quality=88); print(out, t)
