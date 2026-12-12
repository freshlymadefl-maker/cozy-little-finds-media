"""Dec 12 2026: owner's Nespresso Vertuo Pop+ + candle warmer clips (amzvid/raw/dec12).
Builds: nespresso (social + Amazon), nespresso-target (guess the price, Club Target tags),
warmer (social + Amazon), and 2 Walmart stories. Silent renders; music added at post time."""
import subprocess, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from target_tags import draw_tags

RAW = pathlib.Path(r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/amzvid/raw/dec12")
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "dec12"
TMP = RAW / "tmp"; OUT.mkdir(parents=True, exist_ok=True); TMP.mkdir(exist_ok=True)
GRADE = "eq=brightness=0.08:contrast=1.06:gamma=1.06,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
TW = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 56)


def box_text(lines, y, font=TW, fill=(255, 255, 255, 245), color=(20, 20, 20), tags=None):
    """IG Typewriter-style: dark text on white boxes, one box per line, centered, inside safe margins."""
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for ln in lines:
        w = font.getlength(ln); h = font.size + 26
        x0 = (1080 - w) / 2 - 22
        d.rounded_rectangle([x0, y, x0 + w + 44, y + h], radius=12, fill=fill)
        d.text(((1080 - w) / 2, y + 10), ln, font=font, fill=color); y += h + 6
    if tags: draw_tags(im, tags, y=1560)
    return im


def seg(src, ss, dur, name, speed=1.0):
    out = TMP / f"{name}.mp4"
    if src.endswith(".jpg"):  # still image end card: cream background + slow zoom
        n = int(dur * 30)
        vf = (f"scale=1080:1920,zoompan=z='1+0.0004*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,setsar=1")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(RAW / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
        return out
    vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},setpts=PTS/{speed},fps=30"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur * speed), "-i", str(RAW / src),
                    "-vf", vf, "-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def build(name, segs, overlays):
    """segs: (src, ss, dur[, speed]); overlays: (png_image, t0, t1)."""
    parts = [seg(s[0], s[1], s[2], f"{name}_{i}", *(s[3:] or [])) for i, s in enumerate(segs)]
    lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    base = TMP / f"{name}_base.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(base)], check=True)
    args = ["ffmpeg", "-v", "error", "-y", "-i", str(base)]; fc = []; last = "0:v"
    for i, (im, t0, t1) in enumerate(overlays):
        p = TMP / f"{name}_ov{i}.png"; im.save(p); args += ["-i", str(p)]
        fc.append(f"[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i}]"); last = f"v{i}"
    out = OUT / f"{name}.mp4"
    args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)]
    subprocess.run(args, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.3", "-i", str(out), "-frames:v", "1", str(OUT / f"{name}_cover.jpg")], check=True)
    print(name, out.stat().st_size)


T = "#TargetPartner #ClubTarget"
JOBS = {
 "nespresso": ([("IMG_0061.MOV", 0.2, 1.3), ("IMG_0063.MOV", 1.3, 1.4), ("IMG_0064.MOV", 0.3, 1.3), ("IMG_0064.MOV", 4.3, 1.1),
                ("IMG_0065.MOV", 0.1, 1.2), ("IMG_0072.MOV", 42.0, 2.4), ("IMG_0073.MOV", 0.6, 1.8)],
               [(box_text(["Me, skipping the", "drive-thru line at 7am"], 300), 0, 5.0),
                (box_text(["No line. No $7 latte.", "No pants required."], 300), 7.2, 10.6)]),
 "nespresso-target": ([("IMG_0065.MOV", 0.1, 1.3), ("IMG_0072.MOV", 33.5, 2.0), ("IMG_0072.MOV", 42.0, 2.4),
                       ("IMG_0073.MOV", 0.6, 1.8), ("IMG_0062.MOV", 0.2, 1.8), ("IMG_0057.MOV", 0.3, 2.3)],
                      [(box_text(["Guess the price before", "the pour finishes"], 300, tags=T), 0, 7.4),
                       (box_text(["Nespresso Vertuo Pop+", "$89.99 at Target", "(reg $99.99)"], 300, tags=T), 7.5, 11.7)]),
 "warmer": ([("IMG_0075.MOV", 1.5, 1.6), ("IMG_0074.MOV", 0.0, 1.4), ("IMG_0075.MOV", 16.5, 1.6), ("IMG_0074.MOV", 2.2, 1.6),
             ("IMG_0075.MOV", 22.0, 1.4), ("IMG_0075.MOV", 39.0, 2.2)],
            [(box_text(["Banned from lighting", "candles. Found a loophole."], 300), 0, 4.6),
             (box_text(["It has a timer.", "Because I will forget."], 300), 5.6, 9.8)]),
 # owner's old H&H 11.83oz Salt diffuser (discontinued) -> end card = current 8.45oz ribbed Salt (TCIN 93551161, $19.99)
 "diffuser-target": ([("IMG_0076.MOV", 0.3, 1.6), ("IMG_0076.MOV", 3.0, 1.5), ("IMG_0076.MOV", 6.2, 1.5),
                      ("IMG_0076.MOV", 12.0, 1.4), ("IMG_0076.MOV", 18.6, 1.8), ("hh/endcard.jpg", 0, 3.6)],
                     [(box_text(["POV: they ask what candle", "you're burning.", "It's not a candle."], 300, tags=T), 0, 7.7)]),
}

def endcard():
    """Cream card: product photo + text baked in (overlay after a still segment didn't render)."""
    c = Image.new("RGB", (1080, 1920), (241, 235, 225))
    ph = Image.open(RAW / "hh/fb6bc444-a907-41a4-95a7-952dc0d9c2ac.jpg").convert("RGB").resize((1080, 1080))
    c.paste(ph, (0, 520))
    c = c.convert("RGBA"); c.alpha_composite(box_text(["Same Salt scent, new bottle", "Hearth & Hand diffuser", "$19.99 at Target"], 300, tags=T))
    c.convert("RGB").save(RAW / "hh/endcard.jpg", quality=95)


if __name__ == "__main__":
    endcard()
    for n in (sys.argv[1:] or JOBS):
        build(n, *JOBS[n])
