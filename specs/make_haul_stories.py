"""Club Target stories from the owner's Target order unboxing (IMG_0621, Dec 1 2026). Hands only.
haul -> 'IG STORY: Post your Target Haul' (#TargetHaul)   fave -> 'IG Story: Share a Target Find' (#TargetFave, Carpe only)
The two cuts share NO source seconds (Club Target rejects reused content)."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
SRC = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\haul\IMG_0621.MOV")
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "target" / "haul"; OUT.mkdir(parents=True, exist_ok=True)
GRADE = "eq=brightness=0.06:contrast=1.06:gamma=1.05,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
SETS = {
    "haul": dict(cuts=[(9.0, 4.0, 1.3), (20.0, 3.5, 1.0), (41.0, 3.0, 1.0), (55.0, 3.5, 1.0), (80.0, 4.0, 1.0)],
                 tags="#TargetPartner #ClubTarget #TargetHaul",
                 texts=[(["my Target order", "just showed up"], 0.0, 3.1), (["Athena Club", "Love Letter lotion"], 3.1, 6.6),
                        (["the travel-size razor", "(so cute)"], 6.6, 9.6), (["+ the matching", "body wash"], 9.6, 13.1),
                        (["the whole haul"], 13.1, 17.2)],
                 foot=["tap 'Shop Target Deals' in my bio"]),
    "fave": dict(cuts=[(29.0, 4.5, 0.85), (33.5, 4.5, 0.85)],
                 tags="#TargetPartner #ClubTarget #TargetFave",
                 texts=[(["my Target fave:", "Carpe deodorant"], 0.0, 5.3),
                        (["why I love it: it's made", "for sweaty days", "+ smells like tropical berry"], 5.3, 10.7)],
                 foot=["tap 'Shop Target Deals' in my bio"]),
}


def overlay(lines, y, path, tags=None, foot=None):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(COUR, 54)
    if tags: d.text((40, 70), tags, font=ImageFont.truetype(SEG, 34), fill="white", stroke_width=3, stroke_fill="black")
    for i, l in enumerate(lines or []):
        w = d.textlength(l, font=f) + 40; x = (1080 - w) / 2; yy = y + i * 80
        d.rectangle([x, yy, x + w, yy + 70], fill="white"); d.text((x + 20, yy + 7), l, font=f, fill="black")
    if foot:
        g = ImageFont.truetype(COUR, 38)
        for i, l in enumerate(foot):
            w = d.textlength(l, font=g) + 30; x = (1080 - w) / 2; yy = 1660 + i * 56
            d.rectangle([x, yy, x + w, yy + 50], fill="white"); d.text((x + 15, yy + 5), l, font=g, fill="black")
    im.save(path); return path


def build(key):
    s = SETS[key]; tmp = OUT / f"_{key}"; tmp.mkdir(exist_ok=True); segs = []
    for i, (st, du, sp) in enumerate(s["cuts"]):
        o = tmp / f"s{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", str(du), "-i", str(SRC), "-vf",
                        f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30",
                        "-an", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", str(o)], check=True)
        segs.append(o)
    (tmp / "l.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    base = tmp / "base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-c", "copy", str(base)], check=True)
    ins = ["-i", str(base), "-i", str(overlay(None, 0, tmp / "base.png", s["tags"], s["foot"]))]
    chain = "[0][1]overlay=0:0[v0]"
    for i, (lines, a, b) in enumerate(s["texts"]):
        ins += ["-i", str(overlay(lines, 300, tmp / f"t{i}.png"))]
        chain += f";[v{i}][{i+2}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"
    out = OUT / f"{key}-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain, "-map", f"[v{len(s['texts'])}]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); return out


if __name__ == "__main__":
    for k in sys.argv[1:] or SETS: print(build(k))
