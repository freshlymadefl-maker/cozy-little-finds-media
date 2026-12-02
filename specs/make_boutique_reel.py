"""'Boutique' text style reel (Dec 2 2026, owner loved an ad: big serif store name + serif lines in taupe/brown boxes
over a real hands-on product video). Uses the owner's own recorded clips (amzvid/raw). Text stays inside safe margins.
usage: python make_boutique_reel.py key clip start dur "HEADER" "line one" "line two" """
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "amzvid" / "raw"; OUT = ROOT / "posts" / "boutique"; OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
key, clip, ss, dur, head, l1, l2 = sys.argv[1:8]
SPEED = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0   # <1 slows short clips so Target reels reach 10s
TARGET = head.strip().upper() == "TARGET"   # Club Target rule: #ClubTarget #TargetPartner #TargetFave on screen from second 0, readable, inside safe margins
TAGS = '<div class="t"><span>#TargetPartner #ClubTarget #TargetFave</span></div>' if TARGET else ""
html = OUT / f"_{key}.html"
html.write_text(f"""<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville&family=Cormorant+Garamond:wght@500&display=swap" rel="stylesheet">
<style>html,body{{margin:0;width:1080px;height:1920px;background:transparent}}
.h{{position:absolute;top:250px;left:130px;right:130px;text-align:center;font-family:'Cormorant Garamond';font-weight:500;font-size:120px;letter-spacing:6px;color:#fffaf2;
text-shadow:0 2px 18px rgba(60,40,25,.35)}}
.b{{position:absolute;font-family:'Libre Baskerville';font-size:38px;line-height:1.25;color:#fffaf2;text-align:center;padding:16px 26px}}
.b1{{top:430px;left:110px;width:600px;background:rgba(176,154,132,.88)}}
.b2{{top:560px;right:110px;width:600px;background:rgba(128,98,68,.90)}}
.t{{position:absolute;top:1470px;left:0;right:0;text-align:center}}.t span{{font-family:'Libre Baskerville';font-size:32px;color:#fffaf2;background:rgba(70,50,35,.62);padding:12px 28px;border-radius:30px}}</style></head>
<body><div class="h">{head}</div><div class="b b1">{l1}</div><div class="b b2">{l2}</div>{TAGS}</body></html>""", encoding="utf-8")
png = OUT / f"_{key}.png"
subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--window-size=1080,1920",
                "--virtual-time-budget=6000", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
vf = (f"[0:v]setpts=PTS/{SPEED},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=0.04:contrast=1.05:saturation=1.08,split[a][b];"
      "[a]boxblur=30:3,eq=brightness=-0.06[bg];[bg][b]overlay=0:420[v];[v][1:v]overlay=0:0,format=yuv420p[o]")  # owner Dec 2: boxes must not cover the product   # brighten per owner rule
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ss, "-t", dur, "-i", str(RAW / clip), "-loop", "1", "-i", str(png), "-filter_complex", vf,
                "-map", "[o]", "-an", "-t", str(float(dur) / SPEED), "-c:v", "libx264", "-crf", "20", "-movflags", "+faststart", str(OUT / f"{key}.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.5", "-i", str(OUT / f"{key}.mp4"), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
html.unlink(); png.unlink(); print("done", key)
