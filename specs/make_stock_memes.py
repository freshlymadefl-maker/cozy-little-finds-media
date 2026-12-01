"""Stock-video meme reels (Dec 1 2026). Owner asked for CapCut-style meme reels; CapCut web has no meme templates,
so: free Pexels clip (commercial use OK, no attribution needed) + meme text. Silent; IG adds the song.
Text: Playfair cream, >=130px from sides, top dark gradient for legibility."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(r"C:\Users\18134\AppData\Local\Temp\claude\0646c194dd2fda5a\78d6c385-dc0e-4620-b74d-8e3ffd40b3b3\scratchpad\stockvid")
OUT = ROOT / "posts" / "stock-memes"; OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
M = {  # key: (pexels id, start s, length s, text)
 "blanket": ("8724215", 0, 9, "me when he asks if we &ldquo;really need&rdquo; another throw blanket"),
 "bankapp": ("8626657", 0, 9.5, "me opening my bank app after &ldquo;just browsing&rdquo; Amazon at midnight"),
 "ups":     ("6907232", 0, 7, "me hiding from the UPS guy so my husband doesn&rsquo;t see package #6"),
 "onething":("6565434", 0, 10, "me after going into Target for &ldquo;one thing&rdquo;"),
 "delivery":("7525471", 0, 9, "me when the tracking finally says &ldquo;out for delivery&rdquo;"),
 "doorbell":("10149178", 2, 8, "him every time the doorbell rings in December"),
 "wrapped": ("8347428", 3, 10, "me after wrapping all 34 presents by myself"),
}
def text_png(key, txt):
    h = OUT / f"_{key}.html"
    h.write_text(f"""<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&display=swap" rel="stylesheet">
<style>html,body{{margin:0;width:1080px;height:1920px;background:transparent}}
.g{{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,.35) 55%,rgba(0,0,0,0))}}
.t{{position:absolute;top:150px;left:130px;right:130px;text-align:center;font-family:'Playfair Display';font-weight:500;font-size:70px;line-height:1.08;letter-spacing:-1.5px;color:#fff7e6;text-shadow:0 2px 14px rgba(0,0,0,.6)}}</style></head>
<body><div class="g"></div><div class="t">{txt}</div></body></html>""", encoding="utf-8")
    p = OUT / f"_{key}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--window-size=1080,1920",
                    "--virtual-time-budget=5000", f"--screenshot={p}", h.as_uri()], check=True, capture_output=True)
    h.unlink(); return p
for k, (vid, ss, ln, txt) in M.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    t = text_png(k, txt)
    vf = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30[b];[b][1:v]overlay=0:0,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(ln), "-i", str(SRC / f"{vid}.mp4"), "-i", str(t),
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-movflags", "+faststart", str(OUT / f"{k}.mp4")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.5", "-i", str(OUT / f"{k}.mp4"), "-frames:v", "1", "-q:v", "3", str(OUT / f"{k}_cover.jpg")], check=True)
    t.unlink()
print("done")
