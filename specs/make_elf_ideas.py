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
.stack{position:absolute;left:120px;right:120px;text-align:center}
.tw{font-family:'Courier Prime',monospace;font-weight:700;display:inline;padding:6px 18px;line-height:1.55;
-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:8px}"""
E = {  # name: (headline, funny line, photo height px). Dec 1 owner: funny line instead of how-to; keep text well inside edges.
 "fridge": ("elf idea: caught raiding the fridge", "the evidence is literally on their faces", 806),
 "snow": ("elf idea: snow day", "Florida&rsquo;s only snow day this year", 1000),
 "spa": ("elf idea: the grannies", "Janet and Rita have entered the chat", 1000),
 "movie": ("elf idea: YouTube night", "read the tube. they&rsquo;re watching YOU tube.", 1000),
 "date": ("elf idea: dressed for date night", "he says they&rsquo;re &ldquo;just friends&rdquo;", 1000),
 "surprise": ("elf idea: Christmas morning surprise", "Santa approved the extension", 1000),
 "gbvillage": ("elf idea: gingerbread village heist", "the village has been compromised", 1000),
 "planes": ("elf idea: paper plane arrival", "flying economy to the North Pole", 1000),
 "art": ("elf idea: art class", "first gallery showing. prints are $40.", 1000),
 "story": ("elf idea: story time", "the only quiet night in December", 1000),
 "bows": ("elf idea: they wrapped themselves", "regifted. by themselves.", 1000),
 "tape": ("elf idea: the tape tree trap", "trapped by painter&rsquo;s tape. embarrassing.", 1000),
 "santa": ("elf idea: drawing with Santa", "Santa did not ask for this portrait", 1000),
 "chandelier": ("elf idea: light fixture snowball fight", "good luck changing that lightbulb", 1000),
 "golf": ("elf idea: mini golf", "his handicap is being 6 inches tall", 1000),
 "tp": ("elf idea: toilet paper snowflakes", "most decorated room in the house", 1000),
 "gbhouse": ("elf idea: their own gingerbread house", "already better than mine", 1000),
 "hoop": ("elf idea: the slam dunk", "been practicing all season", 1000),
 "flour": ("elf idea: flour snow angels", "the cleanup is a you problem", 1000),
 "gum": ("elf idea: bubble gum contest", "he swallowed it. clearly.", 1000),
 "sixseven": ("elf idea: the 6-7 elves", "6... 7... yes, even the elves", 1000),
 "oranges": ("elf idea: orange faces", "vitamin C, elf-approved", 806),
 "thinice": ("elf idea: thin ice", "he was warned. there was a sign.", 1000),
 "ziploc": ("elf idea: bagged with the cookie cutters", "fresh-sealed for cookie day", 1000),
 "kiss": ("elf idea: the giant chocolate kiss", "100% foil. 0% chocolate.", 1000),
 "lucky": ("elf idea: cereal box cameo", "he&rsquo;s the mascot now", 1000),
 "foosball": ("elf idea: dad joke night", "the jokes are worse than the game", 1000),
 "pringles": ("elf idea: the chip ring challenge", "took them all night", 1000),
 "bottle": ("elf idea: bottled elf", "100% purified elf", 1000),
 "taco": ("elf idea: taco tuesday", "wrapped and ready. no salsa please.", 1000),
 "whipped": ("elf idea: whipped cream food coma", "the morning after the party", 1000),
 "beyblade": ("elf idea: battle arena", "he did not survive round one", 1000),
 "snow2": ("elf idea: sledding with reindeer", "sugar snow &gt; real snow", 1000),
 "fridge2": ("elf idea: hiding in the fridge door", "they found the whipped cream first", 1000),
 "flour2": ("elf idea: follow the footprints", "left a trail. rookie mistake.", 1000),
}
def shot(n, head, tip, h):
    top = 520 if h >= 1000 else 620  # Dec 1 owner: text clear of IG top bar
    h = 900 if h >= 1000 else h
    body = (f'<div class="bg" style="background-image:url({S(n + ".jpg")})"></div>'
            f'<img class="ph" src="{S(n + ".jpg")}" style="top:{top}px;height:{h}px">'
            f'<div class="stack" style="top:{260 if top == 520 else 340}px;font-size:58px"><span class="tw" style="background:#fff;color:#111">{head}</span></div>'
            f'<div class="stack" style="top:{top + h + 45}px;font-size:46px"><span class="tw" style="background:#9E2B32;color:#fff">{tip}</span></div>')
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
