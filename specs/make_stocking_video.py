"""Club Target from owner's clips (Dec 1 2026), hands only, silent (IG library audio added in Metricool; TikTok/FB via make_tt_music).
stocking-reel  : IMG_0623 stocking stuffers montage, hook 'friendly PSA'
stocking-story : same montage as a Story (submitted to 'IG or TikTok Story | Stocking Stuffers for Less')
st-<item>      : one short Story per item (phone push so owner adds the link sticker)
unbox-reel     : IMG_0621 Target order unboxing reel (not submitted to a challenge)"""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
RAW = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\raw\haul")
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "target" / "stocking-vid"; OUT.mkdir(parents=True, exist_ok=True)
GRADE = "eq=brightness=0.06:contrast=1.06:gamma=1.05,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
ITEMS = [("candycane", 0.0, 1.8, "candy cane tube"), ("barebells", 5.0, 2.6, "Barebells peppermint bark"),
         ("reeses", 12.0, 3.0, "Reese's trees"), ("mikeike", 17.4, 2.2, "Mike and Ike"),
         ("nerds", 28.0, 3.0, "Nerds Rope"), ("skittles", 35.6, 3.0, "Skittles Littles"),
         ("coins", 48.0, 4.0, "chocolate coins"), ("lmnt", 57.2, 2.4, "LMNT electrolytes")]
HOOK = ["friendly PSA:", "stocking stuffers can be", "inexpensive and simple"]


def png(path, tags=None, lines=None, y=300, foot=None, size=54):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(COUR, size)
    if tags: d.text((40, 70), tags, font=ImageFont.truetype(SEG, 34), fill="white", stroke_width=3, stroke_fill="black")
    for i, l in enumerate(lines or []):
        w = d.textlength(l, font=f) + 40; x = (1080 - w) / 2; yy = y + i * (size + 26)
        d.rectangle([x, yy, x + w, yy + size + 16], fill="white"); d.text((x + 20, yy + 7), l, font=f, fill="black")
    if foot:
        g = ImageFont.truetype(COUR, 38); w = d.textlength(foot, font=g) + 30; x = (1080 - w) / 2
        d.rectangle([x, 1660, x + w, 1710], fill="white"); d.text((x + 15, 1665), foot, font=g, fill="black")
    im.save(path); return path


def seg(src, st, du, sp, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", str(du), "-i", str(src), "-vf",
                    f"setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{GRADE},fps=30",
                    "-an", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def assemble(segs, overlays, out):
    """overlays: list of (png, start, end) ; first one full length"""
    tmp = OUT / "_t"; lst = tmp / "l.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    base = tmp / "base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(base)], check=True)
    ins = ["-i", str(base)]; chain = ""; last = "0"
    for i, (p, a, b) in enumerate(overlays):
        ins += ["-i", str(p)]; en = f":enable='between(t,{a},{b})'" if b else ""
        chain += f"{';' if chain else ''}[{last}][{i+1}]overlay=0:0{en}[v{i}]"; last = f"v{i}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain, "-map", f"[{last}]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    return out


def montage(name, tags, foot):
    tmp = OUT / "_t"; tmp.mkdir(exist_ok=True)
    src = RAW / "IMG_0623.MOV"; segs = []; ov = [(png(tmp / "base.png", tags=tags, foot=foot), 0, None)]; t = 0.0
    for i, (k, st, du, label) in enumerate(ITEMS):
        sp = 1.3 if du >= 4 else 1.0
        segs.append(seg(src, st, du, sp, tmp / f"m{i}.mp4")); d = du / sp
        if i == 0:
            ov.append((png(tmp / "hook.png", lines=HOOK), 0, t + d + 1.0))
        else:
            ov.append((png(tmp / f"l{i}.png", lines=[label], y=1450), t, t + d))
        t += d
    return assemble(segs, ov, OUT / f"{name}.mp4")


def item_stories():
    tmp = OUT / "_t"; tmp.mkdir(exist_ok=True); outs = []
    for k, st, du, label in ITEMS:
        s = seg(RAW / "IMG_0623.MOV", st, du, 0.6 if du < 3 else 0.8, tmp / f"i_{k}.mp4")
        ov = [(png(tmp / f"ib_{k}.png", tags="#TargetPartner #ClubTarget #TargetStockingStuffers",
                   lines=["friendly PSA: stocking", "stuffers can be simple"], y=260, size=46), 0, None),
              (png(tmp / f"il_{k}.png", lines=[label], y=1450), 0, None)]
        outs.append(assemble([s], ov, OUT / f"st-{k}.mp4"))
    return outs


def unbox():
    tmp = OUT / "_t"; tmp.mkdir(exist_ok=True); src = RAW / "IMG_0621.MOV"
    cuts = [(9.0, 4.0, 1.4, ["my Target order", "just showed up"]), (20.0, 3.5, 1.0, ["Athena Club", "Love Letter lotion"]),
            (31.0, 3.5, 1.0, ["Carpe deodorant", "(tropical berry)"]), (41.0, 3.0, 1.0, ["the travel-size razor"]),
            (55.0, 3.5, 1.0, ["+ the matching", "body wash"]), (80.0, 3.5, 1.0, ["the whole haul"])]
    segs = []; ov = [(png(tmp / "ub.png", tags="#TargetPartner #ClubTarget", foot="Comment BULLSEYE for the links"), 0, None)]; t = 0.0
    for i, (st, du, sp, lines) in enumerate(cuts):
        segs.append(seg(src, st, du, sp, tmp / f"u{i}.mp4")); d = du / sp
        ov.append((png(tmp / f"ul{i}.png", lines=lines), t, t + d)); t += d
    return assemble(segs, ov, OUT / "unbox-reel.mp4")


def cleanup():
    tmp = OUT / "_t"
    if tmp.exists():
        for p in tmp.iterdir(): p.unlink()
        tmp.rmdir()


if __name__ == "__main__":
    print(montage("stocking-reel", "#TargetPartner #ClubTarget", "Comment BULLSEYE for the links"))
    print(montage("stocking-story", "#TargetPartner #ClubTarget #TargetStockingStuffers", "tap 'Shop Target Deals' in my bio"))
    print(item_stories()); print(unbox()); cleanup()
