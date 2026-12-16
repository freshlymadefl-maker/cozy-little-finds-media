"""Dec 15 2026: 'little find #N' daily series (owner OK'd). Stock setup clip + her product clip, breakout look,
series pill on top so it reads as a series worth following. Previews first; owner approves before scheduling."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
AMZ = ROOT.parent / "amzvid"; ST = AMZ / "stock"; RAW = AMZ / "raw"
OUT = ROOT / "posts" / "series"; OUT.mkdir(exist_ok=True); TMP = OUT / "tmp"; TMP.mkdir(exist_ok=True)
SERIF, MONO = r"C:\Windows\Fonts\timesbd.ttf", r"C:\Windows\Fonts\courbd.ttf"
TM = "zscale=t=linear:npl=400,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
G_OWN = TM + ",eq=contrast=1.10:saturation=1.18,unsharp=5:5:0.35"
G_STOCK = "eq=contrast=1.03"

def ov(name, n, hook=(), boxes=(), ad=False):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(MONO, 38); t = f"LITTLE FIND #{n}"; w = f.getlength(t); x = (1080 - w) / 2
    d.rounded_rectangle((x - 26, 282, x + w + 26, 282 + 64), 30, fill=(160, 22, 40, 245)); d.text((x, 293), t, font=f, fill="white")
    y = 390
    for ln in hook:
        sz = 96
        while ImageFont.truetype(SERIF, sz).getlength(ln) > 800: sz -= 4
        F = ImageFont.truetype(SERIF, sz)
        d.text(((1080 - F.getlength(ln)) / 2, y), ln, font=F, fill="white", stroke_width=5, stroke_fill="black"); y += int(sz * 1.15)
    for txt, by in boxes:
        F = ImageFont.truetype(MONO, 48); w = F.getlength(txt)
        while w > 760: F = ImageFont.truetype(MONO, F.size - 2); w = F.getlength(txt)
        x = (1080 - w) / 2; d.rectangle((x - 20, by - 16, x + w + 20, by + F.size + 18), fill=(255, 255, 255, 242)); d.text((x, by), txt, font=F, fill="black")
    if ad:
        F = ImageFont.truetype(MONO, 30); d.text((1080 - 150 - F.getlength("#ad"), 1500), "#ad", font=F, fill=(255, 255, 255, 215))
    p = TMP / f"{name}.png"; im.save(p); return p

def seg(name, n, src, ss, dur, grade, z=0.0, cx=0.5, **kw):
    png = ov(name, n, **kw)
    zz = f",zoompan=z='1+{z}*on/{int(dur*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" if z else ""
    fc = (f"[0:v]{grade},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:0,setsar=1,fps=30{zz}[b];[b][1:v]overlay=0:0,format=yuv420p[v]")
    o = TMP / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", str(src), "-i", str(png), "-filter_complex", fc,
                    "-map", "[v]", "-t", str(dur), "-an", "-c:v", "libx264", "-crf", "19", "-r", "30", str(o)], check=True)
    return o

SPRAY, WALKIE = RAW / "dec12" / "IMG_0078.MOV", RAW / "dec13" / "IMG_0134.MOV"
R = {
  "find1-spray": (1, [
    dict(src=ST / "xmas" / "6518075.mp4", ss=3.4, dur=2.0, grade=G_STOCK, hook=["GUESTS IN", "10 MINUTES."]),
    dict(src=ST / "xmas" / "6518075.mp4", ss=5.4, dur=1.6, grade=G_STOCK, hook=["GUESTS IN", "10 MINUTES."], boxes=[("house smells like laundry", 1300)]),
    dict(src=SPRAY, ss=0.1, dur=2.4, grade=G_OWN, hook=["TWO SPRITZES."], ad=True),
    dict(src=SPRAY, ss=7.0, dur=1.7, grade=G_OWN, z=0.03, hook=["TWO SPRITZES."], boxes=[("now it smells like a $90 candle", 1300)], ad=True),
    dict(src=ST / "xmas" / "5814216.mp4", ss=1.0, dur=2.2, grade=G_STOCK, boxes=[("\"what candle is that??\"", 1200), ("it's a Target room spray, Susan", 1320)]),
    dict(src=SPRAY, ss=8.0, dur=0.7, grade=G_OWN, z=0.02, boxes=[("comment BULLSEYE for the link", 1250), ("follow for find #2", 1350)], ad=True),
  ]),
  "find2-walkie": (2, [
    dict(src=ST / "xmas" / "6518049.mp4", ss=1.0, dur=2.0, grade=G_STOCK, hook=["DECEMBER.", "KIDS: FERAL."]),
    dict(src=WALKIE, ss=0.2, dur=1.8, grade=G_OWN, hook=["SO I BOUGHT", "WALKIE TALKIES."], ad=True),
    dict(src=ST / "xmas" / "6518082.mp4", ss=1.0, dur=2.2, grade=G_STOCK, boxes=[("now they're on a 'mission'", 1250), ("in the backyard. for 2 hours.", 1350)]),
    dict(src=ST / "xmas" / "5814216.mp4", ss=3.5, dur=2.0, grade=G_STOCK, boxes=[("me, inside, with coffee:", 1250), ("\"copy that. over.\"", 1350)]),
    dict(src=WALKIE, ss=1.9, dur=0.4, grade=G_OWN, z=0.02, boxes=[("comment BULLSEYE for the link", 1250), ("follow for find #3", 1350)], ad=True),
  ]),
}

X = ST / "xmas"; DUKE, CASH, SKILLS = RAW / "IMG_0416.MOV", RAW / "IMG_0412.MOV", RAW / "IMG_0423.MOV"
CTA_A = [("link in bio > Amazon", 1250)]
R.update({
  "find2-duke": (2, [
    dict(src=X / "6265884.mp4", ss=1.0, dur=2.2, grade=G_STOCK, hook=["HE SAID HE", "WANTS NOTHING."]),
    dict(src=DUKE, ss=0.1, dur=1.4, grade=G_OWN, cx=0.3, hook=["SO I GOT HIM", "A BRICK."], ad=True),
    dict(src=DUKE, ss=5.2, dur=2.0, grade=G_OWN, cx=0.3, z=0.03, hook=["SO I GOT HIM", "A BRICK."], boxes=[("a brick. of soap.", 1300)], ad=True),
    dict(src=X / "6518091.mp4", ss=1.0, dur=2.2, grade=G_STOCK, boxes=[("he's weirdly proud of it", 1250), ("showed his brother twice", 1350)]),
    dict(src=DUKE, ss=7.2, dur=0.6, grade=G_OWN, cx=0.3, z=0.02, boxes=CTA_A + [("follow for find #3", 1350)], ad=True),
  ]),
  "find2-cash": (2, [
    dict(src=X / "6518049.mp4", ss=4.0, dur=2.0, grade=G_STOCK, hook=["THE KID WHO'S", "\"BORED\" AT DINNER."]),
    dict(src=CASH, ss=0.2, dur=2.2, grade=G_OWN, hook=["GOT HIM A", "MAGIC TRICK."], ad=True),
    dict(src=CASH, ss=3.6, dur=2.2, grade=G_OWN, z=0.03, boxes=[("empty envelope. then cash.", 1300)], ad=True),
    dict(src=X / "6518087.mp4", ss=1.0, dur=2.2, grade=G_STOCK, boxes=[("now he's the entertainment", 1250), ("grandpa wants to learn it", 1350)]),
    dict(src=CASH, ss=14.8, dur=1.0, grade=G_OWN, z=0.02, boxes=CTA_A + [("follow for find #3", 1350)], ad=True),
  ]),
  "find3-skills": (3, [
    dict(src=X / "6136808.mp4", ss=1.0, dur=2.2, grade=G_STOCK, hook=["ALL THE GIFTS", "ARE OPEN."], boxes=[("...now everyone's on their phones", 1300)]),
    dict(src=SKILLS, ss=0.2, dur=2.2, grade=G_OWN, hook=["SO I PULLED", "OUT THIS GAME."], ad=True),
    dict(src=X / "6519523.mp4", ss=1.0, dur=2.0, grade=G_STOCK, boxes=[("cups, ping pong balls,", 1250), ("30-second challenges", 1350)]),
    dict(src=SKILLS, ss=11.0, dur=2.0, grade=G_OWN, z=0.03, boxes=[("ages 8 to grandma", 1300)], ad=True),
    dict(src=X / "6519535.mp4", ss=1.0, dur=2.0, grade=G_STOCK, boxes=[("aunt linda is undefeated", 1250), ("nobody saw it coming", 1350)]),
    dict(src=SKILLS, ss=24.0, dur=1.0, grade=G_OWN, z=0.02, boxes=CTA_A + [("follow for find #4", 1350)], ad=True),
  ]),
})

for name in (sys.argv[1:] or R):
    n, segs = R[name]
    parts = [seg(f"{name}_{i}", n, **s) for i, s in enumerate(segs)]
    lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:v", "libx264", "-crf", "27", "-vf", "scale=720:1280", "-an", str(OUT / f"{name}_preview.mp4")], check=True)
    ts = [sum(s["dur"] for s in segs[:k]) + min(0.5, s0["dur"] / 2) for k, s0 in enumerate(segs)]
    sheet = Image.new("RGB", (240 * len(ts), 427))
    for k, t in enumerate(ts):
        j = TMP / f"{name}_c{k}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(out), "-frames:v", "1", "-vf", "scale=240:427", str(j)], check=True)
        sheet.paste(Image.open(j), (240 * k, 0))
    sheet.save(TMP / f"{name}_sheet.jpg"); print(name, round(sum(s["dur"] for s in segs), 1))
