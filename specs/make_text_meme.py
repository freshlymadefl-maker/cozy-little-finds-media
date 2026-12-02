"""Plain text-on-color meme reels (Dec 2 2026, owner: copy the 12th Tribe 'B in my name' reel). Serif cream text on espresso,
small 'cozy little finds' wordmark where their logo was. Static frame. usage: make_text_meme.py key "text (use <br>)" [seconds]"""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT / "posts" / "text-memes"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
key, text = sys.argv[1], sys.argv[2]; dur = sys.argv[3] if len(sys.argv) > 3 else "8"
h = OUT / f"_{key}.html"
h.write_text(f"""<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet">
<style>html,body{{margin:0;width:1080px;height:1920px;background:#3f2f27}}
.t{{position:absolute;top:0;bottom:0;left:170px;right:170px;display:flex;align-items:center;justify-content:center;text-align:center;
font-family:'Cormorant Garamond';font-weight:500;font-size:76px;line-height:1.18;color:#f3e9dc}}
.w{{position:absolute;top:1430px;left:0;right:0;text-align:center;font-family:'Cormorant Garamond';font-weight:600;font-size:44px;letter-spacing:10px;color:#f3e9dc;opacity:.9}}</style></head>
<body><div class="t"><div>{text}</div></div><div class="w">COZY LITTLE FINDS</div></body></html>""", encoding="utf-8")
p = OUT / f"{key}.png"
subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920", "--virtual-time-budget=5000", f"--screenshot={p}", h.as_uri()], check=True, capture_output=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", dur, "-i", str(p), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18",
                "-tune", "stillimage", "-movflags", "+faststart", str(OUT / f"{key}.mp4")], check=True)
from PIL import Image; Image.open(p).convert("RGB").save(OUT / f"{key}_cover.jpg", quality=92); h.unlink(); print("done", key)
