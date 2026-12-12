"""Flipslide handheld game trial reel (owner clip IMG_0420) - fidget-breakout look on a kids/screen-free angle. Dec 13 2026 trial reel. Muted (IG library song)."""
import os, shutil, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "amzvid" / "raw" / "IMG_0420.MOV"
OUT = ROOT / "posts" / "flipslide"; OUT.mkdir(parents=True, exist_ok=True); os.chdir(OUT)
shutil.copy(r"C:\Windows\Fonts\timesbd.ttf", "f.ttf"); shutil.copy(r"C:\Windows\Fonts\courbd.ttf", "c.ttf")
for n, t in {"a": "20 MINUTES", "b": "OF SILENCE.", "c": "NO SCREEN.", "d": "#ad", "e": "match the colors to the lights",
             "g": "link in bio > Amazon", "h": "follow for the finds"}.items():
    open(n + ".txt", "w").write(t)
G = "eq=brightness=0.11:contrast=1.07:gamma=1.15:saturation=1.1,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
H = "fontfile=f.ttf:fontsize=104:fontcolor=white:borderw=5:bordercolor=black:x=(w-tw)/2"
HOOK = f"drawtext={H}:textfile=a.txt:y=330,drawtext={H}:textfile=b.txt:y=450,drawtext={H}:textfile=c.txt:y=570"
AD = "drawtext=fontfile=c.ttf:textfile=d.txt:fontsize=30:fontcolor=white@0.85:x=w-tw-150:y=1500"
BOX = lambda f, y: f"drawtext=fontfile=c.ttf:textfile={f}.txt:fontsize=52:fontcolor=black:box=1:boxcolor=white@0.95:boxborderw=18:x=(w-tw)/2:y={y}"
# (start, dur, overlay)
segs = [(1.5, 2.0, HOOK), (7.5, 1.5, HOOK), (9.6, 1.6, BOX("e", 1340)), (12.0, 2.4, BOX("g", 1250) + "," + BOX("h", 1350))]
parts = []
for i, (s, d, ov) in enumerate(segs):
    zp = ""
    if i == 0:  # zoom-punch 1.0 -> 1.15 in 0.3s, then hold
        zp = "scale=2160:3840,zoompan=z='if(lt(on,9),1+0.15*on/9,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
    vf = f"transpose=1,scale=1080:1920,setsar=1,fps=30,{zp}{G},{ov},{AD},format=yuv420p"
    p = f"seg{i}.mp4"; parts.append(p)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-t", str(d), "-i", str(RAW), "-vf", vf, "-an",
                    "-c:v", "libx264", "-crf", "19", p], check=True)
open("list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-crf", "19",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", "flipslide-reel.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", "flipslide-reel.mp4", "-frames:v", "1", "-q:v", "2", "flipslide-cover.jpg"], check=True)
for f in parts + ["list.txt", "f.ttf", "c.ttf"] + [n + ".txt" for n in "abcdegh"]: os.remove(f)
print("ok")
