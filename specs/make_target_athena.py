"""Target (Club Target) Athena Club lotion reel from owner's clip IMG_0492 (Nov 30). Front-of-bottle part only,
brightened, hook text, #TargetPartner on screen the whole time. No baked music (IG library song / TikTok auto music)."""
import os, shutil, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "target-athena"; OUT.mkdir(parents=True, exist_ok=True)
os.chdir(OUT)
shutil.copy(r"C:\Windows\Fonts\courbd.ttf", "f.ttf")
open("t1.txt", "w").write("most underrated thing"); open("t2.txt", "w").write("i've gotten at target"); open("t3.txt", "w").write("#TargetPartner")
G = "eq=brightness=0.08:contrast=1.06:gamma=1.06,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
box = "fontfile=f.ttf:fontsize=58:fontcolor=black:box=1:boxcolor=white:boxborderw=18:x=(w-tw)/2"
T = (f"drawtext={box}:textfile=t1.txt:y=330,drawtext={box}:textfile=t2.txt:y=430,"
     "drawtext=fontfile=f.ttf:textfile=t3.txt:fontsize=40:fontcolor=white:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-tw)/2:y=200")
src = str(ROOT / "src" / "target" / "athena.mov")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.2", "-t", "5.0", "-i", src, "-vf",
    f"scale=1080:1920,setsar=1,{G},zoompan=z='min(1.0+0.0012*on,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setpts=1.3*PTS,{T},format=yuv420p",
    "-an", "-r", "30", "-c:v", "libx264", "-crf", "19", "-movflags", "+faststart", "athena-reel.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.5", "-i", src, "-frames:v", "1", "-vf", f"scale=1080:1920,{G},{T}", "athena-photo.png"], check=True)
for f in ["f.ttf", "t1.txt", "t2.txt", "t3.txt"]: os.remove(f)
print("ok")
