"""Club Target highlight story (Dec 2 2026): 'My holiday gift guide, all under $15' on Target's official Gift Guide template
(Holiday Toolkit, src/target/toolkit). Panels pop in one by one (fast beats), 11s. For 'IG: Add to your Target Highlight' (tk6)."""
import pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = pathlib.Path(__file__).resolve().parent.parent
TK = ROOT / "src" / "target" / "toolkit"; IMG = ROOT / "src" / "target" / "style"
OUT = ROOT / "posts" / "target" / "giftguide2"; OUT.mkdir(parents=True, exist_ok=True)
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
S = 1080 / 1125
PANELS = [(100, 465, 555, 1060), (580, 465, 1025, 1060), (100, 1082, 555, 1677), (580, 1082, 1025, 1677)]
PICKS = [("couture", "best friend", "$12.99"), ("lugtin", "the coworker", "$10"),
         ("dblcocoa", "the teacher", "$8.79"), ("ginger", "the kids", "$4")]


def label(d, x, y, lines, size=34):
    f = ImageFont.truetype(COUR, size)
    for j, l in enumerate(lines):
        w = d.textlength(l, font=f) + 20; d.rectangle([x, y + j * 46, x + w, y + j * 46 + 42], fill="white")
        d.text((x + 10, y + j * 46 + 4), l, font=f, fill="black")


def frame(n):
    t = Image.open(TK / "gift guide story template.png").convert("RGB").resize((1080, 1920)); d = ImageDraw.Draw(t)
    for i, ((x0, y0, x1, y1), (img, who, price)) in enumerate(zip(PANELS, PICKS)):
        if i >= n: break
        X0, Y0, X1, Y1 = [int(v * S) for v in (x0, y0, x1, y1)]
        c = Image.new("RGB", (X1 - X0, Y1 - Y0), "white"); p = ImageOps.contain(Image.open(IMG / f"{img}.jpg").convert("RGB"), (X1 - X0 - 30, Y1 - Y0 - 120))
        c.paste(p, ((c.width - p.width) // 2, 15)); t.paste(c, (X0, Y0)); label(d, X0 + 10, Y1 - 100, [who, price])
    g = ImageFont.truetype(SEG, 38); tg = "#TargetPartner #ClubTarget"; w = d.textlength(tg, font=g) + 30
    d.rectangle([(1080 - w) / 2, 1640, (1080 + w) / 2, 1700], fill="white"); d.text(((1080 - w) / 2 + 15, 1645), tg, font=g, fill="black")
    f = ImageFont.truetype(COUR, 40); ft = "all under $15. tap 'Shop Target Deals' in my bio"
    f = ImageFont.truetype(COUR, 32); w = d.textlength(ft, font=f) + 30
    d.rectangle([(1080 - w) / 2, 1720, (1080 + w) / 2, 1768], fill="white"); d.text(((1080 - w) / 2 + 15, 1726), ft, font=f, fill="black")
    return t


def main():
    tmp = OUT / "_t"; tmp.mkdir(exist_ok=True); durs = [1.2, 1.6, 1.6, 1.6, 5.2]; files = []
    for n, du in enumerate(durs):
        p = tmp / f"f{n}.png"; frame(n).save(p); files.append((p, du))
    lst = tmp / "l.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\nduration {d}\n" for f, d in files) + f"file '{files[-1][0].as_posix()}'\n")
    out = OUT / "giftguide2-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", "fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "19", "-movflags", "+faststart", str(out)], check=True)
    frame(4).save(OUT / "giftguide2-final.jpg", quality=92)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); print(out)


if __name__ == "__main__":
    main()
