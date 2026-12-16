"""Dec 16 2026: owner-picked viral reels rebuilt with our own AI photorealistic photo (no reuse of their media).
Text-on-photo + slow continuous zoom; IG song set via audioConfiguration (same sound as the original)."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_capcut_batch as B
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "copy-trends"; OUT.mkdir(parents=True, exist_ok=True)
SRC = ROOT / "src" / "capcut"
STOCK = ROOT.parent / "amzvid" / "stock" / "xmas"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&display=swap" rel="stylesheet">'

R = {  # key: (image, text, top_px, font_px, duration)
 "butter": ("butter_ai.png", "The most 2026 thing I&rsquo;ve ever seen is my 7 year old walking into my sister&rsquo;s house and immediately squeezing the butter she had sitting out to make cookies.", 300, 70, 9.0),
 "school_dressup": ("ornaments_ai.png", "BOX", 330, 46, 9.0),
 "elves": ("elves_car_ai.png", "Please stop asking Santa for a Stanley. The elves have tried to kidnap me 3x this week.", 560, 74, 8.0),
 "natalie": ("porch_ai.png", "How I imagine my Amazon packages sound when they see me pull into the driveway", 330, 70, 9.0),
 "toxic": ("stock:41159929.mp4@1", "My toxic trait is thinking every night in December is a Saturday", 800, 66, 9.0),
 "spiral_tree": ("wrapchaos_ai.png", "SANS:I was about to take the tree down then I found a cookie so I made coffee &amp; now I&rsquo;m reorganizing the entire pantry", 760, 50, 9.0),
 "spiral_vday": ("vday_ai.png", "SANS:I was about to start my January reset then I remembered I had a Target return so I went to Target &amp; now I&rsquo;m decorating for Valentine&rsquo;s Day", 760, 50, 9.0),
 "astigmatism": ("astig_ai.png", "When the holidays are more beautiful because of your astigmatism", 840, 66, 9.0),
}

BOXES = {"school_dressup": ["ME: *at my limit*", "SCHOOL: DON&rsquo;T FORGET! Tomorrow is dress like a candle from Bath &amp; Body Works&rsquo; holiday collection day."]}

def text_png(key, txt, top, fs):
    if txt == "BOX":
        b = ";".join(["background:#fff", "color:#111", "font:700 %dpx Arial" % fs, "padding:16px 30px", "border-radius:26px", "display:inline-block", "line-height:1.2", "max-width:760px"])
        body = (f'<div style="position:absolute;top:{top}px;left:130px;right:130px;text-align:center">'
                + "".join(f'<div style="{b};margin-bottom:18px">{t}</div><br>' for t in BOXES[key]) + '</div>')
        return B.png("ct_" + key, body)
    if txt.startswith("SANS:"):
        body = (f'<div style="position:absolute;top:{top}px;left:150px;right:150px;text-align:center;'
                f'font:700 {fs}px Montserrat;line-height:1.18;color:#fff;'
                f'text-shadow:0 0 3px #000,0 0 3px #000,0 2px 6px rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.5)">{txt[5:]}</div>')
        return B.png("ct_" + key, body)
    body = (f'{FONT}<div style="position:absolute;top:{top}px;left:140px;right:140px;text-align:center;'
            f'font:600 {fs}px \'Playfair Display\';line-height:1.05;letter-spacing:-2.5px;color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6),0 0 28px rgba(0,0,0,.35)">{txt}</div>')
    return B.png("ct_" + key, body)

def run(key):
    img, txt, top, fs, d = R[key]
    t = text_png(key, txt, top, fs); out = OUT / f"{key}.mp4"
    n = int(d * 30)
    if img.startswith("stock:"):  # real stock video background, darkened to a moody look
        f, ss = img[6:].split("@")
        fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
              f"eq=brightness=-0.03:saturation=0.95[v];[v][1:v]overlay=0:0,format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ss, "-t", str(d), "-i", str(STOCK / f), "-i", str(t),
                        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc, "-map", "2:a", "-t", str(d),
                        "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", str(OUT / f"{key}_preview.mp4")], check=True)
        print("ok", key); return
    fc = (f"[0:v]scale=2160:3840,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1[v];"
          f"[v][1:v]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(SRC / img), "-i", str(t),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc, "-t", str(d),
                    "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", str(OUT / f"{key}_preview.mp4")], check=True)
    print("ok", key)

LIST = ("last-minute Christmas hacks<br>moms swear by",
        ["wrap in brown kraft paper + twine. looks expensive, costs $4",
         "hide gifts in the car trunk. kids never check",
         "Christmas Eve lunch = a snack board. nobody asks what&rsquo;s for lunch",
         "buy the batteries. buy ALL the batteries",
         "one gift per kid gets wrapped by &lsquo;Santa&rsquo; paper only you own"])

def margaret():
    key = "margaret"; out = OUT / f"{key}.mp4"
    items = "".join(f'<div style="margin:0 0 26px">{i+1}. {t}</div>' for i, t in enumerate(LIST[1]))
    body = (f'{FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px;border-radius:30px;background:rgba(20,14,10,.52);color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6),0 0 28px rgba(0,0,0,.35)">'
            f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:60px">{LIST[0]}</div>'
            f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    t = B.png("ct_" + key, body)
    clips = [("6269871.mp4", 1.0), ("6173546.mp4", 1.0), ("6173548.mp4", 1.0)]
    seg = 4.0; ins = []; parts = []
    for i, (f, ss) in enumerate(clips):
        ins += ["-ss", str(ss), "-t", str(seg), "-i", str(STOCK / f)]
        parts.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.10:saturation=0.9[c{i}]")
    fc = ";".join(parts) + f";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-i", str(t), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-filter_complex", fc, "-map", "4:a", "-t", str(seg * 3), "-c:v", "libx264", "-crf", "19", "-c:a", "aac",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", str(OUT / f"{key}_preview.mp4")], check=True)
    print("ok", key)

if __name__ == "__main__":
    if sys.argv[1:] == ["margaret"]: margaret(); sys.exit()
    for k in sys.argv[1:] or R: run(k)
