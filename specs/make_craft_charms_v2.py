"""Dec 21 2026: CHARM reel v2 - the owner's letter-bead bag charm, now showing ALL the supplies and the whole PROCESS.
Owner loved the Dec 13 reel (make_craft_charms.py v9) and wanted a better one: payoff first, then every supply with a small
label, then the steps in order, then 'everything I used: link in bio' (CHARMKIT DM also works).
Rules kept from v9 + skill: owner's warm GRADE, hands only, every clip used ONCE (no replays), one continuous slow zoom per clip,
cuts every 1-2s, text >=130px from sides, top >=280, nothing below y=1560, white serif text with soft shadow.
Raw: amzvid/raw/dec13craft. 0258/0260/0261/0262/0263 are 4K landscape overhead -> rotated to portrait. 0273 (candle only) unused."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_craft_charms import GRADE, RAW, FONT, FONTI  # owner's Dec 13 warm grade

TMP = RAW / "tmp2"; TMP.mkdir(exist_ok=True)
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "craft"
ROT = {"0260": 1, "0261": 1, "0262": 1, "0258": 2, "0263": 2}

# (clip, start, length, speed, label, label_kind)  label_kind: hook / sup (supply) / step / end
CLIPS = [
    ("0274", 1.2, 1.3, 1.0, None, None),                        # payoff: finished pair (hook text on top)
    ("0246", 0.6, 1.1, 1.0, "paracord", "sup"),
    ("0248", 0.3, 1.0, 1.0, "skinny scarves", "sup"),
    ("0250", 2.2, 1.0, 1.0, "gold clasps", "sup"),
    ("0252", 1.6, 1.0, 1.0, "flower beads", "sup"),
    ("0253", 1.2, 1.0, 1.0, "gold spacer beads", "sup"),
    ("0254", 1.6, 1.1, 1.0, "letter beads", "sup"),
    ("0268", 2.0, 2.0, 6.0, "1. spell the name", "step"),       # 12s timelapse -> 2s
    ("0260", 1.0, 1.6, 2.0, "2. loop cord on the clasp", "step"),
    ("0261", 55.0, 1.8, 4.0, "3. stack the beads", "step"),
    ("0270", 14.0, 1.8, 4.0, "4. thread the letters", "step"),
    ("0263", 1.0, 1.7, 2.0, "5. wrap the scarf", "step"),
    ("0262", 1.2, 1.5, 1.0, "6. tie a bow. done.", "step"),
    ("0275", 0.0, 2.6, 1.0, None, "end"),                       # clean finished pair + CTA
]
ZOOM = 0.07  # slow push-in per clip


def seg(i, c, ss, d, speed):
    out = TMP / f"c2_{i}.mp4"
    rot = f"transpose={ROT[c]}," if c in ROT else ""
    z = f"scale=w='2*trunc(540*(1+{ZOOM}*t/{d}))':h=-2:eval=frame:flags=bicubic,crop=1080:1920"
    vf = (f"setpts=PTS/{speed},{rot}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{z},"
          f"{GRADE},noise=alls=5:allf=t,fps=30,setsar=1")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d * speed + 0.2), "-i", str(RAW / f"IMG_{c}.MOV"), "-vf", vf,
                    "-an", "-t", str(d), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def text(lines, y, size=64, italic=()):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    fonts = []
    for k, ln in enumerate(lines):
        sz = size
        while True:
            f = ImageFont.truetype(str(FONTI if k in italic else FONT), sz)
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
    assert yy <= 1560, (lines, yy)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.8)))
    return Image.alpha_composite(sh, im)


def build():
    parts = [seg(i, c, ss, d, sp) for i, (c, ss, d, sp, _, _) in enumerate(CLIPS)]
    lst = TMP / "c2.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    base = TMP / "c2_base.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(base)], check=True)
    T = sum(c[2] for c in CLIPS)
    starts = [sum(c[2] for c in CLIPS[:k]) for k in range(len(CLIPS))]
    ovs = [(text(["the trending bag charm", "every supply + every step"], y=300, size=72, italic=(1,)), 0, starts[2])]  # frame 1, stays ~2.4s
    ovs.append((text(["what you need:"], y=300, size=58, italic=(0,)), starts[2], starts[7]))
    for k, (c, ss, d, sp, lab, kind) in enumerate(CLIPS):
        if kind in ("sup", "step"):
            ovs.append((text([lab], y=1420, size=66 if kind == "sup" else 62), starts[k], starts[k] + d))
    ovs.append((text(["everything I used:", "link in bio", "(or comment CHARMKIT)"], y=300, size=70, italic=(2,)), starts[-1], T))
    args = ["ffmpeg", "-v", "error", "-y", "-i", str(base)]; fc = []; last = "0:v"
    for i, (im, t0, t1) in enumerate(ovs):
        p = TMP / f"c2_ov{i}.png"; im.save(p); args += ["-i", str(p)]
        fc.append(f"[{last}][{i + 1}:v]overlay=0:0:enable='gte(t,{t0:.3f})*lt(t,{t1:.3f})'[v{i}]"); last = f"v{i}"
    out = OUT / "charms_v2.mp4"
    subprocess.run(args + ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    # frame sheet: one frame from the middle of every clip
    ims = []
    for k, (c, *_r) in enumerate(CLIPS):
        p = TMP / f"c2_chk{k}.jpg"
        t = 0.05 if k == 0 else starts[k] + CLIPS[k][2] / 2
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out), "-frames:v", "1", "-vf", "scale=270:480", str(p)], check=True)
        ims.append(Image.open(p))
    sheet = Image.new("RGB", (270 * 7, 480 * 2), "white")
    for k, im in enumerate(ims): sheet.paste(im, ((k % 7) * 270, (k // 7) * 480))
    sheet.save(OUT / "charms_v2_frames.jpg", quality=88)
    print("charms_v2", round(T, 2), "s")


if __name__ == "__main__":
    build()
