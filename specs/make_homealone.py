"""Owner's CapCut Home Alone template export (Dec 1 2026). Owner said skip, then changed mind ("the kevin clip is hilarious"): trial reel test.
Crop off CapCut watermark, replace the orange 'Friend pic' card (4.64-7.61s) with a box-pile photo, add top meme text. Keeps template audio."""
import pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = r"C:\Users\18134\.claude\uploads\78d6c385-dc0e-4620-b74d-8e3ffd40b3b3\12bb93d5-watermark.mov"
OUT = ROOT / "posts" / "capcut-memes"; EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
from PIL import Image
im = Image.open(ROOT / "src/capcut/boxes.jpg").convert("RGB"); w, h = im.size; t = 1080 / 1920
if w / h > t: nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
else: nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
im.resize((1080, 1920)).save(OUT / "_card.jpg", quality=92)
html = OUT / "_t.html"
html.write_text("""<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800&display=swap" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent}
.t{position:absolute;top:170px;left:120px;right:120px;text-align:center;font-family:Montserrat;font-weight:800;font-size:64px;line-height:1.12;color:#fff;
-webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 3px 12px rgba(0,0,0,.6)}</style></head>
<body><div class="t">me checking the porch after &ldquo;just a few&rdquo; Amazon orders</div></body></html>""", encoding="utf-8")
subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--window-size=1080,1920",
                "--virtual-time-budget=5000", f"--screenshot={OUT / '_t.png'}", html.as_uri()], check=True, capture_output=True)
fc = ("[0:v]crop=608:1080:56:100,scale=1080:1920,setsar=1,fps=30[v];[1:v]scale=1080:1920,setsar=1[c];"
      "[v][c]overlay=0:0:enable='between(t,4.64,7.61)'[v2];[v2][2:v]overlay=0:0,format=yuv420p[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-loop", "1", "-i", str(OUT / "_card.jpg"), "-loop", "1", "-i", str(OUT / "_t.png"),
                "-filter_complex", fc, "-map", "[o]", "-map", "0:a", "-t", "11.28", "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", str(OUT / "homealone-porch.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8.6", "-i", str(OUT / "homealone-porch.mp4"), "-frames:v", "1", "-q:v", "3", str(OUT / "homealone-porch_cover.jpg")], check=True)
for f in ["_card.jpg", "_t.png", "_t.html"]: (OUT / f).unlink()
print("done")
