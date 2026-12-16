"""Dec 16 2026: owner-picked viral reels rebuilt with our own AI photorealistic photo (no reuse of their media).
Text-on-photo + slow continuous zoom; IG song set via audioConfiguration (same sound as the original)."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_capcut_batch as B
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "copy-trends"; OUT.mkdir(parents=True, exist_ok=True)
SRC = ROOT / "src" / "capcut"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&display=swap" rel="stylesheet">'

R = {  # key: (image, text, top_px, font_px, duration)
 "butter": ("butter_ai.png", "The most 2026 thing I&rsquo;ve ever seen is my 7 year old walking into my sister&rsquo;s house and immediately squeezing the butter she had sitting out to make cookies.", 300, 70, 9.0),
 "school_dressup": ("ornaments_ai.png", "BOX", 330, 46, 9.0),
 "astigmatism": ("astig_ai.png", "When the holidays are more beautiful because of your astigmatism", 840, 66, 9.0),
}

BOXES = {"school_dressup": ["ME: *at my limit*", "SCHOOL: DON&rsquo;T FORGET! Tomorrow is dress like a candle from Bath &amp; Body Works&rsquo; holiday collection day."]}

def text_png(key, txt, top, fs):
    if txt == "BOX":
        b = ";".join(["background:#fff", "color:#111", "font:700 %dpx Arial" % fs, "padding:16px 30px", "border-radius:26px", "display:inline-block", "line-height:1.2", "max-width:760px"])
        body = (f'<div style="position:absolute;top:{top}px;left:130px;right:130px;text-align:center">'
                + "".join(f'<div style="{b};margin-bottom:18px">{t}</div><br>' for t in BOXES[key]) + '</div>')
        return B.png("ct_" + key, body)
    body = (f'{FONT}<div style="position:absolute;top:{top}px;left:140px;right:140px;text-align:center;'
            f'font:600 {fs}px \'Playfair Display\';line-height:1.05;letter-spacing:-2.5px;color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6),0 0 28px rgba(0,0,0,.35)">{txt}</div>')
    return B.png("ct_" + key, body)

def run(key):
    img, txt, top, fs, d = R[key]
    t = text_png(key, txt, top, fs); out = OUT / f"{key}.mp4"
    n = int(d * 30)
    fc = (f"[0:v]scale=2160:3840,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1[v];"
          f"[v][1:v]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(SRC / img), "-i", str(t),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc, "-t", str(d),
                    "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", str(OUT / f"{key}_preview.mp4")], check=True)
    print("ok", key)

if __name__ == "__main__":
    for k in sys.argv[1:] or R: run(k)
