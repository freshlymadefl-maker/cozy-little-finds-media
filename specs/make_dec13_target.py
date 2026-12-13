"""Dec 13 2026: owner's Target store run (amzvid/raw/dec13: iPhone Live Photo clips, 0.5-1s each + IMG_0179.HEIC).
New Club Target challenges (Dec 13): Christmas Morning Magic (#TargetChristmasMorning), Holiday Beauty (#TargetHolidayBeauty),
Thoughtful Gifts Right on Time (#TargetLastMinuteGifts), Holiday Crunch Time (#TargetHolidayHelpers); each = IG reel + IG story.
Owner Dec 13 reading-speed rule: every text card / product label stays up >= 3s. Live clips are slowed + held with a push-in.
Products verified live on target.com Dec 13 (prices = target.com that day)."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from target_tags import draw_tags

RAW = pathlib.Path(r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/amzvid/raw/dec13")
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "dec13"; OUT.mkdir(parents=True, exist_ok=True)
TMP = RAW / "tmp"; TMP.mkdir(exist_ok=True)
GRADE = "eq=brightness=0.05:contrast=1.05:gamma=1.04:saturation=1.04,colorbalance=rs=-0.03:bs=0.04:rm=-0.03:bm=0.04"
TW = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 46)
TWS = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 40)


def boxes(lines, y, font=TW, fill=(255, 255, 255, 245), color=(20, 20, 20), im=None):
    im = im or Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for ln in lines:
        w = font.getlength(ln); h = font.size + 26
        assert w + 44 <= 1080 - 2 * 130, (ln, w)
        x0 = (1080 - w) / 2 - 22
        d.rounded_rectangle([x0, y, x0 + w + 44, y + h], radius=12, fill=fill)
        d.text(((1080 - w) / 2, y + 10), ln, font=font, fill=color); y += h + 6
    return im


def card(hook, label=None, tags=None, label_y=1290):
    im = boxes(hook, 300) if hook else Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    if label: boxes(label, label_y, font=TWS, fill=(20, 20, 20, 225), color=(255, 255, 255), im=im)
    if tags: draw_tags(im, tags, y=1560)
    return im


def seg(src, dur, name, speed=0.5, z=0.07, crop=None, upto=None, ss=0):
    """Live clip slowed (speed<1), last frame held, gentle push-in over the whole segment. crop=(x,y,w,h) on the 1080x1920 frame."""
    out = TMP / f"{name}.mp4"; n = int(dur * 30)
    pre = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    if crop: pre += f",crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},scale=1080:1920"
    zp = f"zoompan=z='1+{z}*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30"
    if src.lower().endswith(".heic"):
        jpg = TMP / (pathlib.Path(src).stem + ".jpg")
        if not jpg.exists():
            from pillow_heif import register_heif_opener; register_heif_opener()
            Image.open(RAW / src).convert("RGB").save(jpg, quality=95)
        vf = f"{pre},{GRADE},scale=2160:3840,zoompan=z='1+{z}*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,setsar=1"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(jpg), "-vf", vf, "-frames:v", str(n)]
    else:
        vf = f"{pre},{GRADE},setpts=PTS/{speed},fps=30,tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},{zp},setsar=1"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ss)] + (["-t", str(upto)] if upto else []) + ["-i", str(RAW / src), "-vf", vf, "-frames:v", str(n)]
    subprocess.run(cmd + ["-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def build(name, segs, overlays):
    parts = [seg(s[0], s[1], f"{name}_{i}", **(s[2] if len(s) > 2 else {})) for i, s in enumerate(segs)]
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
    for k, t in enumerate([0.3] + [o[1] + 1.5 for o in overlays[1:]]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(out), "-frames:v", "1", "-vf", "scale=360:640",
                        str(TMP / f"{name}_chk{k}.jpg")], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                             capture_output=True, text=True).stdout)
    print(name, round(d, 2), "s")


def timeline(hook, items, tags, seg_dur=3.2, end=None):
    """items: (clip, label_lines|None, seg_opts). Hook stays up the whole time; one label per clip."""
    segs, ovs, t = [], [], 0.0
    for clip, label, *opt in items:
        segs.append((clip, seg_dur, opt[0] if opt else {}))
        ovs.append((card(hook, label, tags), t, t + seg_dur)); t += seg_dur
    if end:
        clip, lines, *opt = end
        segs.append((clip, 3.4, opt[0] if opt else {"z": 0.1}))
        ovs.append((card(lines, None, tags), t, t + 3.4)); t += 3.4
    ovs[0] = (ovs[0][0], 0, ovs[0][2])
    return segs, ovs


B = "#TargetPartner #ClubTarget"
JOBS = {
 # --- Holiday Beauty reel (198j) ---
 "beauty-reel": timeline(["Holiday party in 3 hours.", "Skin prep, Target edition:"], [
    ("IMG_0215.MOV", ["LOOPS Holiday Glazed Glow", "face mask  $5"]),
    ("IMG_0226.MOV", ["BYOMA Gel Cream  $9.99"]),
    ("IMG_0225.MOV", ["Good Molecules Niacinamide", "Toner  $6.29"]),
    ("IMG_0224.MOV", ["Remedy Rich Cream", "moisturizer  $19.99"], {"upto": 0.35}),
    ("IMG_0207.MOV", ["TELETIES tortoise", "claw clip  $12.99"])],
    B + " #TargetHolidayBeauty", end=("IMG_0215.MOV", ["Glowing.", "Allegedly."], {"z": 0.12, "speed": 0.4})),
 # --- Holiday Beauty story (198q) ---
 "beauty-story": timeline(["Hair prep for the", "holiday party:"], [
    ("IMG_0221.MOV", ["Eva NYC Therapy Session", "Deep Conditioning Mask"], {"speed": 0.35}),
    ("IMG_0222.MOV", ["Kristin Ess Deep Clean", "Clarifying Shampoo  $4.99"], {"speed": 0.35})],
    B + " #TargetHolidayBeauty", seg_dur=4.0, end=("IMG_0221.MOV", ["Shop it: link in bio"], {"z": 0.1, "speed": 0.3})),
 # --- Last-Minute Gifts reel (198k): Dr. Doom movie prep ---
 "doom-reel": timeline(["Avengers: Doomsday", "hits theaters Dec 18."], [
    ("IMG_0126.MOV", ["Target is SO ready", "for it"], {"speed": 0.4}),
    ("IMG_0131.MOV", ["Last-minute gift for the", "Marvel kid: Doom mask", "+ Thor's hammer"], {"speed": 0.35}),
    ("IMG_0232.MOV", ["+ Dot's pretzels for", "the movie  $6.99"], {"speed": 0.4})],
    B + " #TargetLastMinuteGifts", seg_dur=3.4, end=("IMG_0131.MOV", ["Movie night:", "handled."], {"z": 0.12, "speed": 0.3})),
 # --- Last-Minute Gifts story (198h): trendy Swedish candy ---
 "swedish-story": timeline(["Trendy Swedish candy", "is at Target now"], [
    ("IMG_0189.MOV", ["Sockerbit Sour Mix  $3.99"], {"speed": 0.35}),
    ("IMG_0193.MOV", ["BUBS Sour Strawberry", "Vanilla Diamonds  $4.99"], {"speed": 0.35})],
    B + " #TargetLastMinuteGifts", seg_dur=4.0, end=("IMG_0193.MOV", ["Stocking gift for the teen", "who has everything.", "Link in bio"], {"z": 0.1, "speed": 0.3})),
 # --- Holiday Crunch Time reel (198d): wrapping ---
 "wrap-reel": timeline(["Wrapping at 11pm", "on the 23rd:"], [
    ("IMG_0153.MOV", ["Red + white stripe", "ribbon  $7"]),
    ("IMG_0156.MOV", ["70ct peel-and-stick", "gift tags  $6"]),
    ("IMG_0159.MOV", ["Minted foil gift bows", "3ct  $4"]),
    ("IMG_0154.MOV", ["Gift bag for the", "weird-shaped one"])],
    B + " #TargetHolidayHelpers", end=("IMG_0159.MOV", ["Done.", "Nobody saw anything."], {"z": 0.12, "speed": 0.4})),
 # --- Holiday Crunch Time story (198f): ready-to-serve treat ---
 "trailmix-story": ([("IMG_0179.HEIC", 5.2, {"z": 0.08}), ("IMG_0179.HEIC", 5.2, {"z": 0.08, "crop": (140, 420, 800, 1422)})],
    [(card(["Guests in an hour?"], ["Favorite Day Jingle Blend", "trail mix  $10"], B + " #TargetHolidayHelpers"), 0, 5.2),
     (card(["Pour it in a bowl.", "Call it hosting."], ["Link in bio"], B + " #TargetHolidayHelpers"), 5.2, 10.4)]),
 # --- Christmas Morning Magic reel (198w): healthy stocking stuffer snacks ---
 "stocking-reel": timeline(["Stocking snacks that", "won't cause a sugar", "crash by 8am:"], [
    ("IMG_0229.MOV", ["SmartSweets Candy Salad", "$7.99"]),
    ("IMG_0234.MOV", ["FitJoy peanut butter", "pretzel nuggets  $4.99"]),
    ("IMG_0235.MOV", ["Snackish protein", "potato crisps  $4.99"]),
    ("IMG_0237.MOV", ["Khloud protein popcorn", "$4.99"])],
    B + " #TargetChristmasMorning", end=("IMG_0229.MOV", ["The real candy still", "goes in. Balance."], {"z": 0.12, "speed": 0.4})),
 # --- Christmas Morning Magic story (198v): Elf + popcorn tradition ---
 "elf-story": ([("IMG_0162.MOV", 5.2, {"speed": 0.3}), ("IMG_0162.MOV", 5.2, {"speed": 0.3, "z": 0.1, "crop": (90, 500, 900, 1600)})],
    [(card(["Christmas morning", "tradition:"], ["PJs. Elf. Maple popcorn."], B + " #TargetChristmasMorning"), 0, 5.2),
     (card(["SkinnyPop Elf Maple", "Syrup popcorn  $3.79"], ["Link in bio"], B + " #TargetChristmasMorning"), 5.2, 10.4)]),
 # --- extras (no challenge) ---
 "pasta-reel": ([("IMG_0197.MOV", 3.4, {"speed": 0.35}), ("IMG_0197.MOV", 3.4, {"speed": 0.3, "z": 0.1, "crop": (100, 300, 880, 1564)}),
                 ("IMG_0197.MOV", 3.4, {"speed": 0.3, "z": 0.12})],
    [(card(["Pasta night,", "your way:"], ["Sauz Brown Butter", "Alfredo  $7.99"], B), 0, 3.4),
     (card(["Boil pasta.", "Pour."], None, B), 3.4, 6.8),
     (card(["Accept compliments", "like you made it."], None, B), 6.8, 10.2)]),
 "swedish-reel": timeline(["The Swedish candy", "everyone's obsessed with"], [
    ("IMG_0193.MOV", ["BUBS Sour Strawberry", "Vanilla Diamonds  $4.99"], {"speed": 0.35}),
    ("IMG_0189.MOV", ["Sockerbit Sour Mix  $3.99"], {"speed": 0.35})],
    B, seg_dur=3.6, end=("IMG_0189.MOV", ["Found at Target.", "Mostly for me."], {"z": 0.12, "speed": 0.3})),
}

if __name__ == "__main__" and "--b" not in sys.argv:
    for n in sys.argv[1:] or JOBS:
        build(n, *JOBS[n])
