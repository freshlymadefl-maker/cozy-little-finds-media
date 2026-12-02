"""Club Target 'SHARE: Your Storefront link' (task tjv, Dec 2 2026): IG Reel scrolling the owner's real storefront
(club.target.com/a/cozy.little.finds, mobile screenshot via headless Edge) with hook + payoff/CTA end card. Silent (IG audio in Metricool)."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "target" / "storefront"; OUT.mkdir(parents=True, exist_ok=True)
SRC = pathlib.Path(sys.argv[1])  # tall 1080-wide storefront screenshot
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
TAGS = "#TargetPartner #ClubTarget"
LINK = "club.target.com/a/cozy.little.finds"


def boxes(d, lines, y, size=56):
    f = ImageFont.truetype(COUR, size)
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f) + 40; x = (1080 - w) / 2; yy = y + i * (size + 26)
        d.rectangle([x, yy, x + w, yy + size + 16], fill="white"); d.text((x + 20, yy + 7), l, font=f, fill="black")


def tags(d):
    g = ImageFont.truetype(SEG, 42); w = d.textlength(TAGS, font=g) + 36; x = (1080 - w) / 2
    d.rectangle([x, 225, x + w, 290], fill="white"); d.text((x + 18, 230), TAGS, font=g, fill="black")


def ov(path, lines=None, y=1180, foot=None):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); tags(d)
    if lines: boxes(d, lines, y)
    if foot: boxes(d, foot, 1640, 40)
    im.save(path); return path


def main():
    tmp = OUT / "_t"; tmp.mkdir(exist_ok=True)
    im = Image.open(SRC).convert("RGB")
    bottom = im.height
    # trim trailing blank area
    px = im.load()
    for y in range(im.height - 1, 0, -20):
        if any(sum(px[x, y]) < 700 for x in range(0, 1080, 30)): bottom = min(im.height, y + 200); break
    im = im.crop((0, 0, 1080, bottom)); tall = tmp / "tall.png"; im.save(tall)
    H = im.height; travel = H - 1920; hold = 2.6; scroll = 8.4
    expr = f"if(lt(t,{hold}),0,min({travel},({travel})*(t-{hold})/{scroll}))"
    base = tmp / "scroll.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(hold + scroll + 0.4), "-i", str(tall),
                    "-vf", f"crop=1080:1920:0:'{expr}',format=yuv420p", "-c:v", "libx264", "-crf", "19", str(base)], check=True)
    o1 = ov(tmp / "o1.png", ["I'm officially", "in Club Target"], 1200)
    o2 = ov(tmp / "o2.png", ["every Target find I", "post, all in one place"], 1180)
    # end card
    end = Image.new("RGB", (1080, 1920), (204, 0, 0)); d = ImageDraw.Draw(end); tags(d)
    boxes(d, ["shop my Target picks"], 640, 60)
    boxes(d, ["Comment BULLSEYE", "for the link"], 860, 60)
    boxes(d, ["or tap 'Shop Target Deals'", "in my bio"], 1120, 44)
    boxes(d, [LINK], 1400, 38)
    endp = tmp / "end.png"; end.save(endp); endv = tmp / "end.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "2.8", "-i", str(endp), "-vf",
                    "zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "19", str(endv)], check=True)
    mid = tmp / "mid.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(base), "-i", str(o1), "-i", str(o2), "-filter_complex",
                    f"[0][1]overlay=0:0:enable='between(t,0,{hold})'[a];[a][2]overlay=0:0:enable='gte(t,{hold})',format=yuv420p",
                    "-c:v", "libx264", "-crf", "19", str(mid)], check=True)
    (tmp / "l.txt").write_text(f"file '{mid.as_posix()}'\nfile '{endv.as_posix()}'\n")
    out = OUT / "storefront-reel.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-c:v", "libx264", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); print(out)


if __name__ == "__main__":
    main()
