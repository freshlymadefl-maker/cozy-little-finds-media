"""Dec 16 2026: 'Posting today's mom stats like it's Strava' trend (sound: Swag Surfin' - Whethan, IG audio 808110911836432).
Generic fitness-app activity card (no app logo/name) over a cozy stock clip."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_capcut_batch as B
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "copy-trends"
STOCK = ROOT.parent / "amzvid" / "stock" / "xmas"
OR = "#FC5200"
STATS = [("Distance", "4.2 mi", "every aisle at Target"), ("Elapsed time", "11h 48m", "no breaks"),
         ("Gifts wrapped", "14", "tape lost 3x"), ("Cookies &ldquo;tested&rdquo;", "9", "quality control"),
         ("&ldquo;What&rsquo;s for dinner?&rdquo;", "6", "asked by 4 people"), ("Elf moved", "1", "at 11:58pm")]

def card():
    rows = "".join(
        f'<div style="padding:16px 0;border-top:2px solid #eee">'
        f'<div style="font:600 30px Montserrat;color:#777">{a}</div>'
        f'<div style="display:flex;align-items:baseline;gap:16px"><span style="font:800 58px Montserrat;color:#111">{b}</span>'
        f'<span style="font:500 28px Montserrat;color:#999">{c}</span></div></div>' for a, b, c in STATS)
    body = (f'<div style="position:absolute;top:290px;left:130px;right:130px;text-align:center;font:700 52px Montserrat;color:#fff;'
            f'line-height:1.15;text-shadow:0 0 3px #000,0 0 3px #000,0 2px 8px rgba(0,0,0,.9)">Posting today&rsquo;s mom stats like it&rsquo;s a running app</div>'
            f'<div style="position:absolute;top:500px;left:140px;right:140px;background:#fff;border-radius:34px;padding:34px 44px 18px;'
            f'box-shadow:0 12px 40px rgba(0,0,0,.45)">'
            f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:10px"><div style="width:22px;height:22px;border-radius:50%;background:{OR}"></div>'
            f'<span style="font:800 40px Montserrat;color:#111">December Mom Run</span></div>'
            f'<div style="font:600 26px Montserrat;color:{OR};margin-bottom:12px">&#127942; Personal record: hid gifts nobody found</div>'
            f'{rows}</div>')
    return B.png("ct_strava", body)

def run():
    key = "strava"; out = OUT / f"{key}.mp4"; t = card(); d = 9.0
    fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.06[v];"
          "[1:v]format=rgba,fade=t=in:st=0.6:d=0.35:alpha=1[t];[v][t]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-t", str(d), "-i", str(STOCK / "6269871.mp4"), "-loop", "1", "-t", str(d), "-i", str(t),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc, "-map", "2:a", "-t", str(d),
                    "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", str(OUT / f"{key}_preview.mp4")], check=True)
    print("ok")

if __name__ == "__main__":
    run()
