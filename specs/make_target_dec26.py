"""Club Target Dec 26 2026 evening run: auto IG stories in the new color kit (soft blue / lemon / citrus red, Lora box).
bin        -> 0p0g IG Story Share a Target Find (#TargetFave): Brightroom 5.8qt Clear Storage Bin TCIN 93286395, $4, 52k+ bought last month (target.com Dec 26)
storefront -> tjv SHARE: Your Storefront link: scroll of the live storefront. argv[2] = 1080-wide screenshot"""
import pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src/target/dec26"; OUT = ROOT / "posts/target/dec26"; OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600&family=DM+Sans:wght@600&display=swap" rel="stylesheet">'
TMP = pathlib.Path(tempfile.mkdtemp())
RED, LEMON, BLUE, CREAM, INK = "#D13F2F", "#F3F56B", "#A9BFC6", "#FBF6EE", "#2B2622"


def shot(html, out, clear=False):
    h = TMP / (out.stem + ".html")
    h.write_text(f'<meta charset="utf-8">{FONT}<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden}}'
                 f'.c{{position:absolute;left:0;right:0;text-align:center}}.b{{display:inline-block;font:500 66px/1.22 Lora;letter-spacing:-1px;padding:20px 36px 26px;max-width:860px}}'
                 f'.t{{display:inline-block;font:600 32px/1 "DM Sans";padding:15px 26px;border-radius:40px;background:rgba(30,26,24,.72);color:#fff}}</style>{html}', encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={TMP / ('u' + out.stem)}", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", *(["--default-background-color=00000000"] if clear else []), f"--screenshot={out}", h.as_uri()], check=True, capture_output=True, timeout=50)


def ov(box, tags, y=330, bg=LEMON, fg=INK, extra=""):
    return (f'<div class="c" style="top:{y}px"><span class="b" style="background:{bg};color:{fg}">{box}</span></div>{extra}'
            f'<div class="c" style="top:1530px"><span class="t">{tags}</span></div><div class="c" style="top:1606px"><span class="t">tap "Shop Target Deals" in my bio</span></div>')


def full(img, bg="#e9e9e9"):
    return f'<body style="background:{bg}"><img src="{(SRC / img).as_uri()}" style="position:absolute;height:1920px;left:50%;transform:translateX(-50%)">'


def card(img, bg):
    return f'<body style="background:{bg}"><img src="{(SRC / img).as_uri()}" style="position:absolute;left:120px;top:590px;width:840px;height:840px;border-radius:30px">'


def binstory():
    T = "#TargetPartner #ClubTarget #TargetFave"
    S = [(full("bin1.jpg"), ov("52,000 people bought this<br>at Target last month", T), 2.8),
         (card("bin.jpg", BLUE), ov("it's a $4 bin.<br>I respect it.", T), 2.6),
         (card("bin2.jpg", LEMON), ov("why it's a fave: it stacks,<br>and the lid really latches", T, bg=RED, fg=CREAM), 3.2),
         (f'<body style="background:{RED}">', ov("your January junk drawer<br>has been warned", T, y=700, bg=CREAM,
          extra=f'<div class="c" style="top:950px;font:500 44px/1.4 Lora;color:{CREAM}">Brightroom 5.8qt Clear Storage Bin<br>$4 at Target today</div>'), 3.2)]
    jobs = [(b, TMP / f"b{i}.png", False) for i, (b, o, d) in enumerate(S)] + [(o, TMP / f"o{i}.png", True) for i, (b, o, d) in enumerate(S)]
    with ThreadPoolExecutor(4) as e: list(e.map(lambda j: shot(*j), jobs))

    def clip(i):
        n = int(S[i][2] * 30); v = TMP / f"{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(TMP / f"b{i}.png"), "-i", str(TMP / f"o{i}.png"), "-filter_complex",
                        f"[0]scale=2160:3840,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30[z];[z][1]overlay=0:0,format=yuv420p",
                        "-frames:v", str(n), "-c:v", "libx264", "-crf", "19", str(v)], check=True); return v
    with ThreadPoolExecutor(2) as e: V = list(e.map(clip, range(4)))
    (TMP / "l.txt").write_text("".join(f"file '{v.as_posix()}'\n" for v in V)); out = OUT / "bin-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(TMP / "l.txt"), "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    return out


def storefront(png):
    im = Image.open(png).convert("RGB").crop((0, 0, 1080, 3720)); im.save(TMP / "tall.png"); tr = 3720 - 1920
    o = TMP / "ov.png"
    shot(f'<div class="c" style="top:300px"><span class="b" style="background:{LEMON};color:{INK}">all my Target finds,<br>one page</span></div>'
         '<div class="c" style="top:1454px"><span class="t">#TargetPartner #ClubTarget #TargetFave</span></div>'
         '<div class="c" style="top:1530px"><span class="t">club.target.com/a/cozy.little.finds</span></div>'
         '<div class="c" style="top:1606px"><span class="t">or tap "Shop Target Deals" in my bio</span></div>', o, True)
    out = OUT / "storefront-story-dec26.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "11", "-i", str(TMP / "tall.png"), "-i", str(o), "-filter_complex",
                    f"[0]crop=1080:1920:0:'if(lt(t,2),0,min({tr},{tr}*(t-2)/7.5))'[c];[c][1]overlay=0:0,format=yuv420p", "-c:v", "libx264", "-crf", "19", "-movflags", "+faststart", str(out)], check=True)
    return out


if __name__ == "__main__":
    print(binstory() if sys.argv[1] == "bin" else storefront(sys.argv[2]))
