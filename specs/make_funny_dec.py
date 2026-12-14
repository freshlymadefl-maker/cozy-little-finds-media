"""Dec 14 2026: funny shareable reels that replace the list-keyword reels (owner OK'd swap; stats: list reels 10-76 views).
Real owner footage (hands/scene only) + one relatable line in IG 'Classic' white text from frame 1."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "amzvid" / "raw" / "dec13craft"
OUT = ROOT / "posts" / "funny-dec"
FONT = r"C:\Windows\Fonts\arialbd.ttf"
GRADE = "eq=contrast=0.98:gamma=1.09:saturation=1.0,colorbalance=rs=0.035:gs=-0.025:bs=-0.03:rm=0.04:gm=-0.03:bm=-0.02,curves=all='0/0.05 0.5/0.5 1/0.95',vignette=PI/9"
R = {
    # name: (clip, transpose, start, out_len, speed, [lines], y)
    "candle": ("0273", "", 0.0, 7.0, 0.5, ["Me lighting a candle at 2pm", "like it's going to fix", "my entire December"], 330),
    "relax": ("0261", "transpose=1,", 20.0, 8.0, 6.0, ["\"I'm just going to relax tonight\"", "", "*starts a craft project at 9pm*"], 330),
}


def overlay(lines, y):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im); s = ImageDraw.Draw(sh)
    for ln in lines:
        sz = 62
        while True:
            f = ImageFont.truetype(FONT, sz)
            if f.getlength(ln) <= 1080 - 2 * 150: break
            sz -= 2
        w = f.getlength(ln); x = (1080 - w) / 2
        if ln:
            s.text((x + 2, y + 3), ln, font=f, fill=(0, 0, 0, 200)); d.text((x, y), ln, font=f, fill="white")
        y += int(sz * 1.3) if ln else 40
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    return Image.alpha_composite(sh, im)


def build(name):
    c, rot, ss, T, sp, lines, y = R[name]
    png = OUT / f"{name}_txt.png"; overlay(lines, y).save(png)
    vf = (f"[0:v]setpts=PTS/{sp},{rot}scale=1350:2400:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},"
          f"noise=alls=5:allf=t,fps=30,setsar=1[b];[b][1:v]overlay=0:0,format=yuv420p[v]")
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(T * sp), "-i", str(RAW / f"IMG_{c}.MOV"), "-i", str(png),
                    "-filter_complex", vf, "-map", "[v]", "-t", str(T), "-an", "-c:v", "libx264", "-crf", "20",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(OUT / f"{name}_cover.jpg")], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout)
    mus = ROOT.parent / "music-incompetech" / ("easy_lemon.mp3" if name == "candle" else "lobby_time.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-i", str(mus), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"atrim=0:{d},afade=t=out:st={d-1}:d=1,loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-shortest",
                    "-movflags", "+faststart", str(OUT / f"{name}_ttm.mp4")], check=True)
    print(name, round(d, 1))


for n in (sys.argv[1:] or R): build(n)
