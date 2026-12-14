"""Dec 14 2026: product-in-motion winners remixed with Pexels stock clips (owner idea, like the NYE game reels).
Owner wants to SEE previews before anything is scheduled. Style = the breakout look (Times bold white hook w/ black stroke, Courier white boxes)."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
AMZ = ROOT.parent / "amzvid"; ST = AMZ / "stock"; OUT = ROOT / "posts" / "mix"; OUT.mkdir(exist_ok=True); TMP = OUT / "tmp"; TMP.mkdir(exist_ok=True)
SERIF, MONO = r"C:\Windows\Fonts\timesbd.ttf", r"C:\Windows\Fonts\courbd.ttf"
G_OWN = "eq=brightness=0.08:contrast=1.06:gamma=1.10:saturation=1.08,colorbalance=rs=-0.04:bs=0.05:rm=-0.04:bm=0.05"
G_STOCK = "eq=contrast=1.03:saturation=1.0"
FLIP, GYRO = AMZ / "raw" / "IMG_0420.MOV", AMZ / "raw" / "IMG_0424.MOV"


def ov(name, hook=(), boxes=(), ad=False):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 330
    for ln in hook:
        sz = 100
        while ImageFont.truetype(SERIF, sz).getlength(ln) > 800: sz -= 4
        f = ImageFont.truetype(SERIF, sz)
        d.text(((1080 - f.getlength(ln)) / 2, y), ln, font=f, fill="white", stroke_width=5, stroke_fill="black"); y += int(sz * 1.15)
    for txt, by in boxes:
        f = ImageFont.truetype(MONO, 50); w = f.getlength(txt)
        while w > 760: f = ImageFont.truetype(MONO, f.size - 2); w = f.getlength(txt)
        x = (1080 - w) / 2; d.rectangle((x - 20, by - 16, x + w + 20, by + f.size + 18), fill=(255, 255, 255, 242))
        d.text((x, by), txt, font=f, fill="black")
    if ad:
        f = ImageFont.truetype(MONO, 30); d.text((1080 - 150 - f.getlength("#ad"), 1500), "#ad", font=f, fill=(255, 255, 255, 215))
    p = TMP / f"{name}.png"; im.save(p); return p


def seg(name, src, ss, dur, grade, rot="", speed=1.0, punch=False, **kw):
    png = ov(name, **kw)
    zp = ("scale=2160:3840,zoompan=z='if(lt(on,9),1+0.15*on/9,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,") if punch else ""
    fc = (f"[0:v]setpts=PTS/{speed},{rot}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,{zp}{grade}[b];"
          f"[b][1:v]overlay=0:0,format=yuv420p[v]")
    o = TMP / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur * speed), "-i", str(src), "-i", str(png), "-filter_complex", fc,
                    "-map", "[v]", "-t", str(dur), "-an", "-c:v", "libx264", "-crf", "19", "-r", "30", str(o)], check=True)
    return o


R = {
    "flipmix": [
        dict(src=ST / "32793914.mp4", ss=2.0, dur=1.6, grade=G_STOCK, punch=True, hook=["6 HOURS", "IN THE CAR."]),
        dict(src=ST / "39106815.mp4", ss=4.0, dur=1.4, grade=G_STOCK, hook=["6 HOURS", "IN THE CAR."], boxes=[("zero screens allowed", 1300)]),
        dict(src=FLIP, rot="transpose=1,", ss=1.5, dur=2.2, grade=G_OWN, hook=["NOBODY", "ASKED ONCE"], ad=True),
        dict(src=FLIP, rot="transpose=1,", ss=7.5, dur=1.8, grade=G_OWN, hook=["NOBODY", "ASKED ONCE"], ad=True),
        dict(src=FLIP, rot="transpose=1,", ss=9.6, dur=1.6, grade=G_OWN, boxes=[("match the colors to the lights", 1340)], ad=True),
        dict(src=FLIP, rot="transpose=1,", ss=12.0, dur=2.2, grade=G_OWN, boxes=[("link in bio > Amazon", 1250), ("save for the next road trip", 1350)], ad=True),
    ],
    "gyromix": [
        dict(src=ST / "6306025.mp4", ss=6.0, dur=1.7, grade=G_STOCK, punch=True, hook=["BOUGHT IT", "FOR THE KIDS."]),
        dict(src=GYRO, ss=11.0, dur=1.8, grade=G_OWN, hook=["BOUGHT IT", "FOR THE KIDS."], ad=True),
        dict(src=ST / "6324532.mp4", ss=2.0, dur=1.6, grade=G_STOCK, hook=["NOW IT LIVES", "ON HIS DESK."]),
        dict(src=GYRO, ss=13.0, dur=2.0, grade=G_OWN, hook=["NOW IT LIVES", "ON HIS DESK."], ad=True),
        dict(src=ST / "6324532.mp4", ss=6.0, dur=1.4, grade=G_STOCK, boxes=[("every meeting. every call.", 1340)]),
        dict(src=GYRO, ss=0.3, dur=2.2, grade=G_OWN, boxes=[("link in bio > Amazon", 1250), ("follow for the finds", 1350)], ad=True),
    ],
}

for name in (sys.argv[1:] or R):
    parts = [seg(f"{name}_{i}", **s) for i, s in enumerate(R[name])]
    lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:v", "libx264", "-crf", "27", "-vf", "scale=720:1280", "-an", str(OUT / f"{name}_preview.mp4")], check=True)
    T = sum(s["dur"] for s in R[name]); ts = [0.3] + [sum(s["dur"] for s in R[name][:k]) + 0.4 for k in range(1, len(R[name]))]
    sheet = Image.new("RGB", (240 * len(ts), 427))
    for k, t in enumerate(ts):
        j = TMP / f"{name}_c{k}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(out), "-frames:v", "1", "-vf", "scale=240:427", str(j)], check=True)
        sheet.paste(Image.open(j), (240 * k, 0))
    sheet.save(TMP / f"{name}_sheet.jpg"); print(name, round(T, 1))
