"""Dec 13 2026: owner's DIY bag-charm craft reel (her Amazon supplies), modeled on @aurelie.erikson's paracord keychain
craft reel (DcE7ohkSi7k): hands-only overhead craft montage, small white serif text, soft music, comment-keyword CTA.
Raw: amzvid/raw/dec13craft (0258/0260/0262/0263 are 4K landscape overhead -> rotated to portrait)."""
import pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
RAW = pathlib.Path(r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/amzvid/raw/dec13craft")
TMP = RAW / "tmp"; OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "craft"; OUT.mkdir(exist_ok=True)
FONT = pathlib.Path(__file__).resolve().parent.parent / "fonts" / "PlayfairDisplay-VF.ttf"
FONTI = pathlib.Path(__file__).resolve().parent.parent / "fonts" / "PlayfairDisplay-Italic-VF.ttf"
GRADE = "eq=brightness=-0.03:contrast=1.08:gamma=0.92:saturation=0.97,colorbalance=rs=0.06:gs=0.02:bs=-0.06:rm=0.05:gm=0.01:bm=-0.05:rh=0.03:bh=-0.04,curves=all='0/0.03 0.5/0.44 1/0.92',vignette=PI/5"  # owner Dec 13: moody, NOT bright
ROT = {"0260": 1, "0262": 1, "0258": 2, "0263": 2}  # 0258/0263 carry -180 metadata -> other direction

# (clip, start, length)
CLIPS = [("0256", 0.0, 2.2), ("0252", 0.2, 2.0), ("0254", 0.4, 1.6), ("0246", 0.2, 1.4), ("0248", 0.0, 1.4),
         ("0257", 0.3, 1.6), ("0260", 0.8, 2.6), ("0262", 0.0, 1.8), ("0263", 0.3, 2.6), ("0262", 6.4, 2.0), ("0263", 7.2, 2.7)]  # last 2 = clean finished-product shots, no text


def seg(i, c, ss, d):
    out = TMP / f"cc_{i}.mp4"
    rot = f"transpose={ROT[c]}," if c in ROT else ""
    vf = f"{rot}scale=1350:2400:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},noise=alls=5:allf=t,fps=30,setsar=1"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", str(RAW / f"IMG_{c}.MOV"), "-vf", vf,
                    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def text(lines, y=820, size=64, italic_last=False):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    fonts = []
    for k, ln in enumerate(lines):
        sz = size
        while True:
            f = ImageFont.truetype(str(FONTI if (italic_last and k == len(lines) - 1) else FONT), sz)
            f.set_variation_by_axes([600])
            if f.getlength(ln) <= 1080 - 2 * 140: break
            sz -= 2
        fonts.append(f)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); d = ImageDraw.Draw(im)
    yy = y
    for ln, f in zip(lines, fonts):
        x = (1080 - f.getlength(ln)) / 2
        sd.text((x, yy + 3), ln, font=f, fill=(0, 0, 0, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255))
        d.text((x, yy), ln, font=f, fill=(255, 255, 255, 255), stroke_width=1, stroke_fill=(60, 40, 30, 160))
        yy += int(f.size * 1.3)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.75)))
    return Image.alpha_composite(Image.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, 0)), sh), im)


def build():
    parts = [seg(i, *c) for i, c in enumerate(CLIPS)]
    lst = TMP / "cc.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    base = TMP / "cc_base.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(base)], check=True)
    T = sum(c[2] for c in CLIPS)
    ovs = [(text(["The trending letter bead", "bag charm. Make your own:"], y=300, italic_last=True), 0, 3.6),
           (text(["Perfect for craft night", "with the girls"], italic_last=True), 5.6, 8.8),
           (text(["Paracord, letter beads", "+ a tiny scarf bow"], italic_last=True), 10.2, 13.4),
           (text(["Comment CHARMKIT", "for everything I used"], italic_last=True), T - 7.3, T - 4.7)]
    args = ["ffmpeg", "-v", "error", "-y", "-i", str(base)]; fc = []; last = "0:v"
    for i, (im, t0, t1) in enumerate(ovs):
        p = TMP / f"cc_ov{i}.png"; im.save(p); args += ["-i", str(p)]
        fc.append(f"[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i}]"); last = f"v{i}"
    out = OUT / "charms.mp4"
    subprocess.run(args + ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for k, t in enumerate([0.5, 2.5, 4.5, 7, 9.5, 12, 14.5, 16.5, T - 1.0]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(out), "-frames:v", "1", "-vf", "scale=240:427",
                        str(TMP / f"cc_chk{k}.jpg")], check=True)
    print("charms", round(T, 2), "s")


if __name__ == "__main__":
    build()
