"""Elf idea reels (Dec 1 2026): owner's own elf photos (src/elf/*.jpg, cropped from her phone screenshots).
Native look: blurred photo fill + photo + Courier typewriter boxes. Static single frame (no zoom jitter)."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = ROOT / "posts" / "elf-ideas"; OUT.mkdir(parents=True, exist_ok=True)
S = lambda n: (ROOT / "src" / "elf" / n).as_uri()
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&display=swap">'
CSS = """*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#1a1714}
.bg{position:absolute;inset:-60px;background-size:cover;background-position:center;filter:blur(38px) brightness(.62) saturate(1.1)}
.ph{position:absolute;left:0;width:1080px;object-fit:cover}
.stack{position:absolute;left:60px;right:60px;text-align:center}
.tw{font-family:'Courier Prime',monospace;font-weight:700;display:inline;padding:6px 18px;line-height:1.55;
-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:8px}"""
E = {  # name: (headline, tip, photo height px)
 "fridge": ("elf idea: caught raiding the fridge", "chocolate on their faces + one stolen candy cane", 806),
 "snow":   ("elf idea: snow day", "powdered sugar snow, mini deer + a coloring page they &ldquo;did&rdquo;", 1150),
 "spa":    ("elf idea: spa night", "washcloth robes + tiny glasses. they&rsquo;ve earned it.", 1150),
 "movie":  ("elf idea: movie night", "a cup of popcorn + reindeer dates in front of the TV", 1150),
 "date":   ("elf idea: dressed for date night", "tiny tie, suspenders + a plus-one", 1200),
 "surprise": ("elf idea: the Christmas morning surprise", "a note: Santa said we can stay one more day!", 1200),
 "gbvillage": ("elf idea: gingerbread village heist", "frosting on the face + a bite missing from the roof", 1150),
 "planes": ("elf idea: flying in on paper planes", "fold two planes + write North Pole Express on the wings", 1200),
 "art": ("elf idea: art class", "a watercolor set + a &ldquo;masterpiece&rdquo; left out to dry", 1200),
 "story": ("elf idea: story time", "a dish towel blanket + their favorite Christmas book", 1150),
 "bows": ("elf idea: they wrapped themselves", "ribbon, gift bows + stickers stuck everywhere", 1150),
 "tape": ("elf idea: the tape tree trap", "painter&rsquo;s tape in a tree shape. they got stuck.", 1150),
 "santa": ("elf idea: drawing lessons with Santa", "sticky notes + a pen. terrible drawings on purpose.", 1150),
 "chandelier": ("elf idea: snowball fight from the light fixture", "cotton balls on fishing line = falling snow", 1150),
 "golf": ("elf idea: mini golf", "a straw club, paper putting green + a golf ball", 1150),
 "tp": ("elf idea: toilet paper snowflakes", "cut snowflakes into the roll + leave the scissors out", 1150),
 "gbhouse": ("elf idea: their own gingerbread house", "a tiny house with ELF piped on the side", 1150),
 "hoop": ("elf idea: the slam dunk", "hang them off the door hoop holding a sign", 1150),
 "flour": ("elf idea: flour snow angels", "flour on a tray + cookie cutters. easy cleanup. kind of.", 1200),
 "gum": ("elf idea: bubble gum contest", "two green balloons + a note: pro tip, do not swallow gum", 1200),
 "sixseven": ("elf idea: the 6-7 elves", "paper numbers 6 + 7, hang them upside down. kids will lose it.", 1150),
 "oranges": ("elf idea: orange faces", "draw faces on oranges + a note: eat fruit and veggies", 806),
 "thinice": ("elf idea: thin ice", "flour snow in the sink + a tiny THIN ICE! sign", 1150),
 "ziploc": ("elf idea: bagged with the cookie cutters", "a zip bag, cookie cutters + a dusting of flour", 1200),
 "kiss": ("elf idea: the giant chocolate kiss", "wrap one elf in foil + scatter a few real ones", 1200),
 "lucky": ("elf idea: cereal box cameo", "cut out the mascot&rsquo;s face so your elf peeks through", 1200),
 "foosball": ("elf idea: dad joke night", "joke cards tied to the foosball table. welfy.", 1150),
 "pringles": ("elf idea: the chip ring challenge", "a ring of stacked chips + a &ldquo;Here!&rdquo; note", 1150),
 "bottle": ("elf idea: bottled elf", "slide them into an empty water bottle. no one knows how.", 1150),
 "taco": ("elf idea: taco tuesday", "a tortilla with a face hole + a note: eat an extra taco for us", 1150),
 "whipped": ("elf idea: whipped cream food coma", "an empty whipped cream can + jello cups. one elf down.", 1150),
 "beyblade": ("elf idea: battle arena", "your kid&rsquo;s toy arena + one elf knocked out cold", 1150),
}
def shot(n, head, tip, h):
    top = 430 if h > 1000 else 620
    body = (f'<div class="bg" style="background-image:url({S(n + ".jpg")})"></div>'
            f'<img class="ph" src="{S(n + ".jpg")}" style="top:{top}px;height:{h}px">'
            f'<div class="stack" style="top:{170 if h > 1000 else 300}px;font-size:64px"><span class="tw" style="background:#fff;color:#111">{head}</span></div>'
            f'<div class="stack" style="top:{top + h + 40}px;font-size:40px"><span class="tw" style="background:#9E2B32;color:#fff">{tip}</span></div>')
    f = OUT / f"_{n}.html"
    f.write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
    png = OUT / f"{n}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
    f.unlink()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "7", "-i", str(png), "-vf", "scale=1080:1920,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "18", "-tune", "stillimage", "-movflags", "+faststart", str(OUT / f"{n}.mp4")], check=True)
    from PIL import Image; Image.open(png).convert("RGB").save(OUT / f"{n}_cover.jpg", quality=90)
for n, v in E.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    shot(n, *v)
print("done")
