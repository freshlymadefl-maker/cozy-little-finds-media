"""Club Target 'Deck the Halls' reel (Dec 1 2026): owner's hands-only clips of the Hearth & Hand hinged glass
ornament filled with Grinch Hershey's Kisses. Silent render; IG audio added in Metricool.
#TargetPartner on every frame (Scope of Work)."""
import pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont

RAW = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\orn")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "target"; OUT.mkdir(parents=True, exist_ok=True)
TMP = OUT / "_dh"; TMP.mkdir(exist_ok=True)
GRADE = "eq=brightness=0.06:contrast=1.06:gamma=1.05,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
# (file, start, dur, speed)
CUTS = [("0554", 0.8, 2.2, 1.0),   # ornament in hand, hinge opens
        ("0555", 3.2, 1.0, 1.0),   # Grinch Kisses bag
        ("0555", 16.6, 2.8, 1.4),  # kisses go in
        ("0555", 20.0, 1.2, 1.0),  # close it
        ("0556", 0.0, 2.5, 1.0),   # hang it on the tree
        ("0557", 0.0, 2.0, 1.0),   # glow shot
        ("0558", 1.5, 3.0, 1.0)]   # hero
# (text, start, end) on the final timeline
TEXTS = [("the Target ornament\nthat OPENS", 0.0, 2.2),
         ("fill it with\nGrinch Hershey's Kisses", 2.2, 6.4),
         ("then hang it\non the tree", 7.6, 10.1),
         ("cutest little\ntree surprise", 10.1, 14.2),
         ("Hearth & Hand ornament\nlink in bio", 12.2, 14.2)]
COUR = r"C:\Windows\Fonts\courbd.ttf"
SEG = r"C:\Windows\Fonts\seguibl.ttf"


def label(text, size=54, path=None, small=False):
    font = ImageFont.truetype(SEG if small else COUR, size)
    lines = text.split("\n")
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = max(d.textbbox((0, 0), l, font=font, embedded_color=True)[2] for l in lines) + 44
    lh = size + 16
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if small:
        dr.text((40, 70), text, font=font, fill="white", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    else:
        y0 = 300
        for i, l in enumerate(lines):
            lw = d.textbbox((0, 0), l, font=font, embedded_color=True)[2] + 36
            x = (1080 - lw) // 2; y = y0 + i * (lh + 6)
            dr.rectangle([x, y, x + lw, y + lh], fill="white")
            dr.text((x + 18, y + 6), l, font=font, fill="black", embedded_color=True)
    im.save(path); return path


def main():
    segs = []
    for i, (f, s, d, sp) in enumerate(CUTS):
        o = TMP / f"s{i}.mp4"
        vf = f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-t", str(d), "-i", str(RAW / f"IMG_{f}.MOV"),
                        "-vf", vf, "-an", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", str(o)], check=True)
        segs.append(o)
    lst = TMP / "list.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    base = TMP / "base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(base)], check=True)
    pngs = [label("#TargetPartner", 48, TMP / "tp.png", small=True)]
    pngs += [label(t, 64, TMP / f"t{i}.png") for i, (t, *_) in enumerate(TEXTS)]
    inputs = ["-i", str(base)]
    for p in pngs: inputs += ["-i", str(p)]
    chain = "[0][1]overlay=0:0[v0]"
    for i, (_, a, b) in enumerate(TEXTS):
        y = "0" if i < 4 else "1080"
        chain += f";[v{i}][{i+2}]overlay=0:{y}:enable='between(t,{a},{b})'[v{i+1}]"
    out = OUT / "deck-halls-reel.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", chain, "-map", f"[v{len(TEXTS)}]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    main()
