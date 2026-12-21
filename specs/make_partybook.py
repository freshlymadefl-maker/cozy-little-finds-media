"""Dec 21 2026: promo for 'The Fun One' party book (KDP paperback + Etsy printable + single-chapter plans).
Pins 1000x1500 (real book pages + typewriter headline) and 9:16 reels (stock mood clip hook -> real pages, slow zoom).
python make_partybook.py pins | reels"""
import pathlib, subprocess, sys
import pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOK = ROOT.parent / "amazon-kdp-party-book" / "book_interior.pdf"
ST = ROOT.parent / "amzvid" / "stock"
OUT = ROOT / "posts" / "partybook"; OUT.mkdir(exist_ok=True); TMP = OUT / "tmp"; TMP.mkdir(exist_ok=True)
MONO = r"C:\Windows\Fonts\courbd.ttf"
BG, RED, INK = (238, 230, 226), (153, 60, 55), (26, 26, 26)
CH = {"galentines": 7, "nye": 17, "birthday": 27, "bridal": 37, "bachelorette": 47, "baby": 57, "biggame": 67, "girls": 77}


def page(n, w):
    p = TMP / f"p{n:03d}.png"
    if not p.exists():
        pymupdf.open(BOOK)[n - 1].get_pixmap(dpi=150).save(p)
    im = Image.open(p).convert("RGB")
    return im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)


def shadowed(canvas, im, x, y, angle):
    im = im.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda a: int(a * .28)))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas.alpha_composite(sh, (x + 10, y + 18)); canvas.alpha_composite(im, (x, y))


def text_block(d, lines, y, size, fill, maxw, cx):
    for ln in lines:
        s = size
        while ImageFont.truetype(MONO, s).getlength(ln) > maxw: s -= 2
        F = ImageFont.truetype(MONO, s)
        d.text((cx - F.getlength(ln) / 2, y), ln, font=F, fill=fill); y += int(s * 1.18)
    return y


PINS = {  # name: (kicker, headline lines, pages, footer)
    "galentines-a": ("galentine's party plan", ["galentine's night,", "fully planned."], [7, 9, 15], "menu · timeline · 3 games · cut-outs"),
    "galentines-b": ("galentine's party ideas", ["the galentine's", "menu + games", "i'm stealing."], [10, 14, 15], "printable · instant download"),
    "book-a": ("party planner printable", ["every party", "this year,", "already planned."], [7, 47, 67], "10 parties · 40+ games · 30 recipes"),
    "book-b": ("hosting ideas", ["10 party plans", "for the friend", "who always hosts."], [17, 37, 77], "invites · menus · games · cut-outs"),
    "biggame": ("big game party ideas", ["football party,", "fully planned."], [67, 69, 75], "menu · bingo · prop bets · timeline"),
    "bridal": ("bridal shower ideas", ["the bridal shower", "plan, done."], [37, 39, 45], "menu · timeline · 3 games · cut-outs"),
    "baby": ("baby shower ideas", ["the baby shower", "plan, done."], [57, 59, 65], "menu · timeline · 3 games · cut-outs"),
    "bachelorette": ("bachelorette party ideas", ["the bachelorette", "plan, done."], [47, 49, 55], "menu · timeline · 3 games · cut-outs"),
}


def pins():
    for name, (kick, lines, pgs, foot) in PINS.items():
        c = Image.new("RGBA", (1000, 1500), BG + (255,)); d = ImageDraw.Draw(c)
        F = ImageFont.truetype(MONO, 40); d.text((500 - F.getlength(kick) / 2, 110), kick, font=F, fill=RED)
        y = text_block(d, lines, 175, 82, INK, 840, 500)
        top = max(y + 50, 520)
        shadowed(c, page(pgs[0], 500), 20, top + 50, 4)
        shadowed(c, page(pgs[2], 500), 470, top + 50, -4)
        shadowed(c, page(pgs[1], 560), 220, top, 0)
        F2 = ImageFont.truetype(MONO, 34); w = F2.getlength(foot)
        d.rounded_rectangle((500 - w / 2 - 30, 1365, 500 + w / 2 + 30, 1430), 32, fill=INK); d.text((500 - w / 2, 1378), foot, font=F2, fill="white")
        c.convert("RGB").save(OUT / f"pin-{name}.jpg", quality=92)
        print("pin", name)


def frame(lines, sub=None, pg=None, box_bg=True):
    """1080x1920 RGBA overlay: headline box top (y>=300), optional caption box, optional centered page."""
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if pg:
        shadowed(im, page(pg, 820), 130, 640, 0)
    y = 320
    for ln in lines:
        s = 74
        while ImageFont.truetype(MONO, s).getlength(ln) > 780: s -= 2
        F = ImageFont.truetype(MONO, s); w = F.getlength(ln)
        d.rectangle((540 - w / 2 - 22, y - 12, 540 + w / 2 + 22, y + s + 14), fill=(255, 255, 255, 240)); d.text((540 - w / 2, y), ln, font=F, fill=INK); y += s + 30
    if sub:
        F = ImageFont.truetype(MONO, 44); w = F.getlength(sub)
        d.rectangle((540 - w / 2 - 20, 1470, 540 + w / 2 + 20, 1470 + 70), fill=(153, 60, 55, 240)); d.text((540 - w / 2, 1482), sub, font=F, fill="white")
    return im


def clip(name, ov, dur, src=None, ss=0, z=0.06):
    png = TMP / f"{name}.png"; ov.save(png)
    n = int(dur * 30)
    zz = f"zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
    o = TMP / f"{name}.mp4"
    if src:
        fc = (f"[0:v]eq=contrast=1.03,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,{zz}[b];"
              f"[b][1:v]overlay=0:0,format=yuv420p[v]")
        args = ["-ss", str(ss), "-t", str(dur), "-i", str(src), "-i", str(png)]
    else:  # page scene on brand background, slow zoom on the whole frame
        bg = Image.new("RGBA", (1080, 1920), BG + (255,)); bg.alpha_composite(ov); bgp = TMP / f"{name}_bg.png"; bg.convert("RGB").save(bgp)
        fc = f"[0:v]scale=1080:1920,setsar=1,{zz},format=yuv420p[v]"
        args = ["-loop", "1", "-t", str(dur), "-i", str(bgp)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", fc, "-map", "[v]", "-t", str(dur), "-an",
                    "-c:v", "libx264", "-crf", "19", "-r", "30", str(o)], check=True)
    return o


NY = ST / "ny"
REELS = {
    "book-newyear": [
        (NY / "40817861.mp4", 0.5, 2.2, ["new year.", "new hosting era."], None, None),
        (None, 0, 2.0, ["10 parties.", "already planned."], "invites · menus · games", 7),
        (None, 0, 1.8, ["the menu,", "the shopping list,"], None, 9),
        (None, 0, 1.8, ["the timeline,"], "down to the minute", 12),
        (None, 0, 2.2, ["and the games."], "cut-out cards included", 15),
        (None, 0, 2.0, ["\"the fun one.\""], "link in bio > etsy shop", None),
    ],
    "galentines": [
        (NY / "39121933.mp4", 0.5, 2.2, ["galentine's", "is in 7 weeks."], None, None),
        (None, 0, 2.0, ["so i planned it", "in one evening."], None, 7),
        (None, 0, 1.8, ["pink spritz pitcher.", "baked brie."], "every drink has an NA option", 10),
        (None, 0, 1.8, ["secret missions."], "\"start a toast about yourself\"", 15),
        (None, 0, 2.0, ["galentine's bingo."], "print, cut, done", 13),
        (None, 0, 1.8, ["the plan is $4.99."], "link in bio > etsy shop", None),
    ],
    "biggame": [
        (NY / "34774896.mp4", 0.5, 2.2, ["hosting the", "big game?"], None, None),
        (None, 0, 2.0, ["i don't watch", "football."], "i watch the snacks", 67),
        (None, 0, 1.8, ["the menu,", "planned."], None, 69),
        (None, 0, 1.8, ["bingo for people", "who don't know"], "the rules (me)", 73),
        (None, 0, 2.0, ["prop bets."], "\"how long is the anthem?\"", 74),
        (None, 0, 1.8, ["whole plan, $4.99."], "link in bio > etsy shop", None),
    ],
}


def reels():
    for name, scenes in REELS.items():
        parts = []
        for i, (src, ss, dur, lines, sub, pg) in enumerate(scenes):
            if src is None and pg is None:  # end card: book cover front
                ov = frame(lines, sub)
                cov = Image.open(ROOT.parent / "amazon-kdp-party-book" / "cover_front.png").convert("RGBA")
                cov = cov.resize((640, int(640 * cov.height / cov.width)), Image.LANCZOS); shadowed(ov, cov, 220, 560, 0)
                parts.append(clip(f"{name}_{i}", ov, dur))
            else:
                parts.append(clip(f"{name}_{i}", frame(lines, sub, pg if src is None else None), dur, src, ss))
        lst = TMP / f"{name}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
        o = OUT / f"reel-{name}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(o)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.6", "-i", str(o), "-frames:v", "1", str(TMP / f"{name}_cover.jpg")], check=True)
        print("reel", name)


if __name__ == "__main__":
    {"pins": pins, "reels": reels}[sys.argv[1]]()
