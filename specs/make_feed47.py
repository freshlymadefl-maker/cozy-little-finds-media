"""'Amazon Finds You Haven't Seen on Your Feed 47 Times Yet' trial reel (Nov 29 2026).
Hook wording owner liked (Bloom and Babe ad). Lesser-known, well-reviewed items, checked live on Amazon Nov 29:
 hand warmers B0CG65PYBV 4.6/9.7K, Glocusent neck book light B07WNRN9WQ 4.7/160K, candle warmer lamp B0CFLS7VHR 4.7/3K,
 cordless heated eye mask B0CVX1TSJR 4.4/1.8K, Body Restore shower steamers B08BC88KG1 4.4/23K,
 Sharper Image heated neck wrap B07CBD2WJF 4.4/12K. No prices shown.
Run: python specs/make_feed47.py -> posts/feed47/*.png, feed47.mp4 (music baked), feed47_tt.mp4"""
import pathlib, subprocess, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "src" / "feed47"
OUT = ROOT / "posts" / "feed47"; OUT.mkdir(parents=True, exist_ok=True)
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&'
         'family=Playfair+Display:ital,wght@0,500;1,500&display=swap" rel="stylesheet">')
BG = (ROOT / "src" / "trend" / "redknit.jpg").as_uri()
BASE = f"""*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#3a0b0e}}
.bg{{position:absolute;inset:0;background:url('{BG}') center/cover}}"""

# crop the neck wrap photo so the boxed packaging (with faces) is out of frame
nw = Image.open(SRC / "neckwrap.jpg"); nw.crop((int(nw.width * 0.1), 0, int(nw.width * 0.63), nw.height)).save(SRC / "neckwrap_c.jpg")


def cover():
    lines = ["Amazon", "Finds You", "Haven't Seen", "On Your Feed", "47 Times", "Yet"]
    h = "".join(f"<div>{l}</div>" for l in lines)
    return f"""<html><head>{FONTS}<style>{BASE}
.bg{{filter:brightness(.8) saturate(.95) sepia(.1)}}
.t{{position:absolute;left:0;right:0;top:420px;text-align:center;font-family:Oswald;font-weight:700;color:#fff;
font-size:150px;line-height:.92;letter-spacing:-2px;text-transform:uppercase;text-shadow:0 4px 26px rgba(0,0,0,.5)}}
.tag{{position:absolute;top:1440px;left:0;right:0;text-align:center;font-family:'Playfair Display';font-style:italic;
color:#fff;font-size:50px;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
</style></head><body><div class="bg"></div><div class="t">{h}</div>
<div class="tag">(all 4.3 stars and up)</div></body></html>"""


ITEMS = [  # v2 (owner Nov 29: v1 items were ones she HAD seen 47 times) - checked live Nov 29
    ("pageturner.jpg", "A remote that turns your Kindle pages. <i>Hands stay under the blanket.</i>"),        # B0CN6SSC17 4.4/7.4K
    ("pageholder.jpg", "A walnut thumb page holder. One hand reads, <i>the other has coffee.</i>"),            # B07PGW7C8R 4.5/6.4K
    ("elf.jpg", "Little ELF paper cutter. Straight wrapping lines, <i>zero scissors.</i>"),                    # B07V738J4Y 4.3/22.7K
    ("toiletlight.jpg", "A motion-sensor toilet light. <i>Because nobody wants the big light at 2am.</i>"),  # B07L2Y84K3 4.6/14K
    ("readerest.jpg", "A magnetic glasses holder. Readers stay on your shirt, <i>not lost on your head.</i>"),  # B00AWU1MUU 4.6/5.4K
    ("sipcaddy.jpg", "A shower wine holder. <i>Self-care, technically.</i>"),                                   # B00MIINUXG 4.4/5.7K
]


def item(img, line):
    return f"""<html><head>{FONTS}<style>{BASE}
.bg{{filter:blur(18px) brightness(.55) saturate(1.05);transform:scale(1.12)}}
.card{{position:absolute;left:110px;top:330px;width:860px;height:860px;background:#fbf8f3;border-radius:28px;
display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.4)}}
.card img{{max-width:88%;max-height:88%;object-fit:contain}}
.band{{position:absolute;left:70px;right:70px;top:1250px;background:rgba(30,12,14,.82);padding:34px 44px;border-radius:6px;
font-family:'Playfair Display';font-weight:500;color:#fff;font-size:56px;line-height:1.2;text-align:center}}
.band i{{color:#f3dfa2}}
.ad{{position:absolute;right:150px;bottom:300px;font-family:Oswald;color:rgba(255,255,255,.8);font-size:28px;letter-spacing:1px}}
</style></head><body><div class="bg"></div><div class="card"><img src="{(SRC/img).as_uri()}"></div>
<div class="band">{line}</div><div class="ad">#AD</div></body></html>"""


def last():
    return f"""<html><head>{FONTS}<style>{BASE}
.bg{{filter:brightness(.6) sepia(.1)}}
.t{{position:absolute;left:90px;right:90px;top:560px;text-align:center;color:#fff}}
.t .a{{font-family:Oswald;font-weight:700;font-size:130px;line-height:.95;text-transform:uppercase}}
.t .b{{font-family:'Playfair Display';font-style:italic;font-size:58px;margin-top:44px;line-height:1.25}}
.pill{{display:inline-block;margin-top:60px;background:#fff;color:#3a0b0e;font-family:Oswald;font-weight:600;
font-size:56px;padding:22px 50px;border-radius:999px}}
</style></head><body><div class="bg"></div><div class="t">
<div class="a">Want the links?</div>
<div class="b">Before they show up on your feed 47 times.</div>
<div class="pill">Comment TRENDLIST</div></div></body></html>"""


def render(name, html):
    p = OUT / f"_{name}.html"
    p.write_text(html, encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=6000", f"--screenshot={png}", p.as_uri()],
                   check=True, capture_output=True)
    p.unlink()
    return png


def build(frames, dur, out):
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, d in zip(frames, dur):
        args += ["-loop", "1", "-t", str(d), "-i", str(p)]
    fc, lastv, off = [], "[0:v]", 0
    for k in range(1, len(frames)):
        off += dur[k - 1] - 0.4
        fc.append(f"{lastv}[{k}:v]xfade=transition=fade:duration=0.4:offset={off:.2f}[v{k}]")
        lastv = f"[v{k}]"
    fc.append(f"{lastv}format=yuv420p[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-r", "30", "-c:v", "libx264", "-crf", "20",
             "-movflags", "+faststart", str(out)]
    subprocess.run(args, check=True)


if __name__ == "__main__":
    frames = [render("01-cover", cover())]
    frames += [render(f"{i:02d}-item", item(*it)) for i, it in enumerate(ITEMS, 2)]
    frames.append(render("08-last", last()))
    if "--novid" in sys.argv:
        sys.exit()
    silent = OUT / "_silent.mp4"
    build(frames, [3.2] + [2.6] * 6 + [3.2], silent)
    total = 3.2 + 2.6 * 6 + 3.2 - 0.4 * 7
    # bake in a public-domain carol (musicbox.py v2) so the reel isn't silent
    notes = ROOT / "posts" / "notes"
    sys.path.insert(0, str(notes))
    import os; cwd = os.getcwd(); os.chdir(OUT)
    import musicbox
    wav = OUT / musicbox.render("deck", length=total)
    os.chdir(cwd)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(OUT / "feed47.mp4")], check=True)
    silent.unlink()
    print("done", round(total, 1), "s")
