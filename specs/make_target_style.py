"""Club Target 'The Holiday Style Edit' (Dec 2 2026). target.com product photos (back views / flat, no faces) + owner's Daise clip.
style-story -> IG Story | The Holiday Style Edit (0wvk)      party outfit formula, ends on Daise Lowkey mist clip
style-reel  -> IG Reel/Post | The Holiday Style Edit (0wvj)  cozy family dinner formula, different items
Prices = live target.com Dec 2 2026. Tags sit below the IG header (y 225-287) so screenshots show them."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "target" / "style"
OUT = ROOT / "posts" / "target" / "style"; OUT.mkdir(parents=True, exist_ok=True)
SM = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\small")
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
BG = (243, 236, 226)
TAGS = "#TargetPartner #ClubTarget #TargetHolidayStyle"
CUR = {"tags": TAGS}
SETS = {
    "style-story": dict(hook=["my holiday party", "outfit formula:"], foot="tap 'Shop Target Deals' in my bio",
        items=[("cashmere", "red cashmere sweater $45"), ("slip", "+ a slip skirt $28"),
               ("madeline", "+ tall boots $55"), ("bowpins", "+ bow bobby pins $10")],
        clip=("daise-body-mist", 0.5, "finish: Daise Lowkey mist $6.99")),
    "style-reel": dict(hook=["the cozy family dinner", "outfit formula"], foot="Comment BULLSEYE for the links",
        items=[("turtle", "burgundy turtleneck $30"), ("circle", "+ black midi skirt $35"),
               ("kenzie", "+ cozy ankle boots $30"), ("gildclip", "+ gold bow claw clip $13.99")],
        end=["warm, comfy,", "still gets compliments"]),
    "foodie-story": dict(tags="#TargetPartner #ClubTarget #TargetFoodieGifts", hook=["host gifts under $20", "(that look like more)"],
        foot="tap 'Shop Target Deals' in my bio",
        items=[("kosterina", "Kosterina olive oil $17.99"), ("housetin", "Favorite Day house tin $10"),
               ("pepcocoa", "Ghirardelli peppermint cocoa $8.79"), ("barktin", "peppermint bark tin $12")],
        end=["bring one. get invited back."]),
}


def boxes(d, lines, y, size=54):
    f = ImageFont.truetype(COUR, size)
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f) + 40; x = (1080 - w) / 2; yy = y + i * (size + 26)
        d.rectangle([x, yy, x + w, yy + size + 16], fill="white"); d.text((x + 20, yy + 7), l, font=f, fill="black")


def chrome(d, foot, tags=None):
    tags = tags or CUR['tags']; g = ImageFont.truetype(SEG, 40); w = d.textlength(tags, font=g) + 36; x = (1080 - w) / 2
    d.rectangle([x, 225, x + w, 287], fill="white"); d.text((x + 18, 230), tags, font=g, fill="black")
    f = ImageFont.truetype(COUR, 38); w = d.textlength(foot, font=f) + 30; x = (1080 - w) / 2
    d.rectangle([x, 1680, x + w, 1730], fill="white"); d.text((x + 15, 1685), foot, font=f, fill="black")


def slide(img, label, foot, hook=None):
    c = Image.new("RGB", (1080, 1920), BG); im = ImageOps.contain(Image.open(SRC / f"{img}.jpg").convert("RGB"), (940, 940))
    c.paste(im, ((1080 - im.width) // 2, 520)); d = ImageDraw.Draw(c); chrome(d, foot)
    if hook: boxes(d, hook, 330)
    boxes(d, [label], 1500, 46); return c


def collage(items, foot, lines):
    c = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(c)
    for i, (img, _) in enumerate(items):
        im = ImageOps.contain(Image.open(SRC / f"{img}.jpg").convert("RGB"), (470, 470)); x = 60 + (i % 2) * 490; y = 560 + (i // 2) * 490
        c.paste(im, (x + (470 - im.width) // 2, y + (470 - im.height) // 2))
    chrome(d, foot); boxes(d, lines, 340); return c


def build(key):
    s = SETS[key]; CUR["tags"] = s.get("tags", TAGS); tmp = OUT / f"_{key}"; tmp.mkdir(exist_ok=True); frames = []
    for i, (img, label) in enumerate(s["items"]):
        p = tmp / f"f{i}.png"; slide(img, label, s["foot"], s["hook"] if i == 0 else None).save(p); frames.append((p, 2.6 if i == 0 else 2.2))
    if s.get("end"):
        p = tmp / "end.png"; collage(s["items"], s["foot"], s["end"]).save(p); frames.append((p, 2.8))
    lst = tmp / "l.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\nduration {du}\n" for f, du in frames) + f"file '{frames[-1][0].as_posix()}'\n")
    slides = tmp / "slides.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", "fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "20", str(slides)], check=True)
    out = OUT / f"{key}.mp4"
    if s.get("clip"):
        name, st, label = s["clip"]; cl = tmp / "clip.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", "3.4", "-i", str(SM / f"{name}.mp4"), "-vf",
                        "crop=608:1080:56:200,scale=1080:1920,eq=brightness=0.03:contrast=1.04,fps=30,format=yuv420p", "-an",
                        "-c:v", "libx264", "-crf", "19", str(cl)], check=True)
        ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); chrome(d, s["foot"]); boxes(d, [label], 1500, 46)
        ovp = tmp / "ov.png"; ov.save(ovp); cl2 = tmp / "clip2.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(cl), "-i", str(ovp), "-filter_complex", "[0][1]overlay=0:0,format=yuv420p",
                        "-c:v", "libx264", "-crf", "19", str(cl2)], check=True)
        (tmp / "c.txt").write_text(f"file '{slides.as_posix()}'\nfile '{cl2.as_posix()}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "c.txt"), "-c:v", "libx264", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(slides), "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); return out


if __name__ == "__main__":
    for k in sys.argv[1:] or SETS: print(build(k))
