"""Handwritten-note trial reels (v2: real-pen look).
Per-letter jitter (rotation, baseline, size), line tilt, ink texture,
wobbly hand-drawn underline, photographed-paper background.
Usage: python make.py [n1 n2 ...]  -> nX.png + nX.mp4 (7s slow zoom)."""
import math, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FONT = "C:/Windows/Fonts/DancingScript_Regular.ttf"
INK = (28, 32, 44)

NOTES = {
 "n1": ["dear santa,", "just tell me what", "everyone wants.", "love, the mom"],
 "n2": ["my love language", "is \"out for delivery.\""],
 "n3": ["me: i'm done shopping.", "also me:", "(it's for me)"],
 "n4": ["december budget:", "a rough draft"],
 "n5": ["wrapping gifts at 11pm", "is my cardio now."],
 "n6": ["if i hide the boxes", "fast enough,", "did i even spend money?"],
 "n7": ["the elf hasn't moved", "since tuesday.", "neither have i."],
 "n8": ["gift for my husband:", "the thing he bought", "himself in november."],
 "n9": ["dear santa,", "cash."],
 "n10": ["dear santa,", "define \"good.\""],
 "n11": ["dear santa,", "i can explain."],
 "n12": ["dear santa,", "before i explain,", "how much do you", "already know?"],
 "n13": ["dear santa,", "this year i'd like", "a fat bank account", "and a skinny body.", "please don't mix them", "up like last year."],
 "n14": ["the amazon driver", "knows more about", "my christmas plans", "than my husband."],
 "n15": ["if my husband asks,", "that box was", "already here."],
 "n16": ["went to target", "for tape.", "pray for me."],
 "n17": ["my kids'", "christmas list:", "updated hourly."],
 "n18": ["all i want", "for christmas", "is a nap and for", "everyone to find", "their own shoes."],
 "n19": ["expectation:", "cozy christmas.", "reality: tape,", "receipts and a", "mild breakdown."],
 "n20": ["i'm not saying", "i'm santa, but", "have you ever seen", "us in the same room?"],
 "n21": ["december:", "when every purchase", "is technically a gift."],
 "n22": ["santa gets the credit.", "mom gets the", "credit card bill."],
 "n23": ["my christmas spirit", "comes in waves.", "mostly 9 to 11pm,", "with wine."],
 "n24": ["it's not a package.", "it's a surprise", "for future me."],
 "n25": ["the most wonderful", "time of the year", "to check my bank", "account with", "one eye closed."],
 "n26": ["told myself i'd", "start shopping early.", "it's december 2nd."],
 "n27": ["weekend plans:", "relax.", "what i actually did:", "cyber monday prep."],
 "n28": ["dear santa,", "i've been good.", "most of the time.", "some of the time.", "i've been."],
 "n29": ["him: what do you", "want for christmas?", "me: i sent you", "the list.", "in october."],
 "n30": ["dear santa,", "please bring me", "the energy i had", "in november."],
 "n31": ["every year i buy", "new scissors.", "every year they", "disappear by", "december 14th."],
}


def paper(rng):
    base = np.full((H, W, 3), (238, 236, 232), np.float32)
    # fine fibre grain
    g = rng.normal(0, 4.5, (H, W, 1)).astype(np.float32)
    # soft blotchy unevenness
    small = rng.normal(0, 1, (24, 14)).astype(np.float32)
    blot = np.array(Image.fromarray(((small + 3) * 40).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)
    blot = (blot - blot.mean()) / 40 * 1.6
    # phone-photo lighting: brighter top-left, falloff + vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    light = 1.0 - 0.07 * ((xx / W) * 0.6 + (yy / H) * 0.9)
    d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    vig = 1 - 0.16 * d ** 2
    img = (base + g + blot[..., None]) * (light * vig)[..., None]
    return Image.fromarray(img.clip(0, 255).astype(np.uint8))


def char_img(ch, font, rng, rot=4):
    l, t, r, b = font.getbbox(ch)
    pad = 20
    im = Image.new("L", (max(r - l, 1) + pad * 2, (b - t) + pad * 2), 0)
    ImageDraw.Draw(im).text((pad - l, pad - t), ch, font=font, fill=255)
    im = im.rotate(rng.uniform(-rot, rot), resample=Image.BICUBIC, expand=True)
    return im, t - pad


def write_line(mask, text, x, y, size, tilt, rng):
    """Draw one line word by word (keeps script letters joined); returns x end."""
    cx = x
    words = text.split(" ")
    for i, wd in enumerate(words):
        f = ImageFont.truetype(FONT, int(size * rng.uniform(0.96, 1.04)))
        im, top = char_img(wd, f, rng, rot=2.2)
        yo = y + top + rng.uniform(-4, 4) + (cx - x) * math.tan(math.radians(tilt))
        mask.paste(255, (int(cx - 20), int(yo)), im)
        cx += f.getlength(wd) + f.getlength(" ") * rng.uniform(1.5, 1.8)
    return cx - f.getlength(" ")


def underline(mask, x0, x1, y, rng):
    d = ImageDraw.Draw(mask)
    for stroke in range(1):
        pts = []
        n = 40
        yo = y + stroke * rng.uniform(5, 9)
        a, b = x0 + rng.uniform(-6, 10), x1 + rng.uniform(-14, 18)
        for i in range(n + 1):
            t = i / n
            px = a + (b - a) * t
            py = yo + math.sin(t * math.pi * rng.uniform(0.8, 1.4)) * 3 - t * rng.uniform(4, 9) + rng.uniform(-0.8, 0.8)
            pts.append((px, py))
        for i in range(n):
            w = 3.0 + 1.4 * math.sin(i / n * math.pi)
            d.line([pts[i], pts[i + 1]], fill=255, width=int(round(w)), joint="curve")


def render(key):
    rng = np.random.default_rng(sum(map(ord, key)) * 7919)
    lines = NOTES[key]
    size = 120
    # fit width
    while max(ImageFont.truetype(FONT, size).getlength(s) for s in lines) > 760:
        size -= 2
    lh = size * 1.25
    total = lh * len(lines)
    y = H * 0.40 - total / 2
    x_base = (W - max(ImageFont.truetype(FONT, size).getlength(s) for s in lines)) / 2
    mask = Image.new("L", (W, H), 0)
    last = None
    for s in lines:
        tilt = rng.uniform(-1.6, 0.8)
        x = x_base + rng.uniform(-10, 12)
        end = write_line(mask, s, x, y, size, tilt, rng)
        last = (x, end, y + size * 1.18 + (end - x) * math.tan(math.radians(tilt)))
        y += lh * rng.uniform(0.97, 1.04)
    x, end, uy = last
    underline(mask, x - 6, x + (end - x) * 0.62, uy, rng)
    # ink: slight bleed + uneven pressure
    mask = mask.filter(ImageFilter.GaussianBlur(0.7))
    m = np.array(mask, np.float32) / 255
    press = rng.normal(0.9, 0.08, (H // 6, W // 6)).astype(np.float32)
    press = np.array(Image.fromarray((press * 200).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 200
    m = (m * press.clip(0.7, 1.0) * 0.95).clip(0, 1)[..., None]
    bg = np.array(paper(rng), np.float32)
    out = bg * (1 - m) + np.array(INK, np.float32) * m
    img = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    img = img.rotate(rng.uniform(-0.8, 0.8), resample=Image.BICUBIC, expand=False).crop((30, 50, W - 30, H - 50)).resize((W, H), Image.LANCZOS)
    img.save(f"{key}.png")
    return f"{key}.png"


def video(key):
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", f"{key}.png",
        "-vf", "scale=2160:-1,zoompan=z='min(zoom+0.0006,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=210:s=1080x1920:fps=30,format=yuv420p",
        "-t", "7", "-c:v", "libx264", "-crf", "20", "-movflags", "+faststart", f"{key}.mp4"], check=True)


if __name__ == "__main__":
    keys = [a for a in sys.argv[1:] if not a.startswith("--")] or list(NOTES)
    for k in keys:
        render(k)
        if "--novid" not in sys.argv:
            video(k)
