"""Magnetic fidget stones (Chilvil B0F3895L7V, owner bought Nov 25) reel from owner clip IMG_0500 (Nov 30).
Copies the owner-picked Havrillahome hook look: big white serif caps 'THE ULTIMATE FIDGET TOY' with black outline.
Brightened (clip was dim), muted (IG library song / TikTok auto music)."""
import os, shutil, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "amzvid" / "raw" / "IMG_0500.MOV"
OUT = ROOT / "posts" / "fidget"; OUT.mkdir(parents=True, exist_ok=True); os.chdir(OUT)
shutil.copy(r"C:\Windows\Fonts\timesbd.ttf", "f.ttf"); shutil.copy(r"C:\Windows\Fonts\courbd.ttf", "c.ttf")
open("a.txt", "w").write("THE ULTIMATE"); open("b.txt", "w").write("FIDGET TOY"); open("d.txt", "w").write("#ad")
G = "eq=brightness=0.11:contrast=1.07:gamma=1.15:saturation=1.08,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
H = "fontfile=f.ttf:fontsize=118:fontcolor=white:borderw=5:bordercolor=black:x=(w-tw)/2"
T = f"drawtext={H}:textfile=a.txt:y=420,drawtext={H}:textfile=b.txt:y=550,drawtext=fontfile=c.ttf:textfile=d.txt:fontsize=30:fontcolor=white@0.85:x=w-tw-60:y=h-170"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8", "-t", "9.5", "-i", str(RAW), "-vf",
    f"scale=1080:1920,setsar=1,{G},{T},format=yuv420p", "-an", "-r", "30", "-c:v", "libx264", "-crf", "19", "-movflags", "+faststart", "fidget-reel.mp4"], check=True)
for i, t in enumerate([3.3, 10, 17, 23.5]):  # stills for the TikTok photo post
    vf = f"scale=1080:1920,{G}" + ("," + T if i == 1 else ",drawtext=fontfile=c.ttf:textfile=d.txt:fontsize=30:fontcolor=white@0.85:x=w-tw-60:y=h-170")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(RAW), "-frames:v", "1", "-vf", vf, f"fidget-{i}.png"], check=True)
for f in ["f.ttf", "c.ttf", "a.txt", "b.txt", "d.txt"]: os.remove(f)
print("ok")
