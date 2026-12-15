"""Dec 13 2026 v2 of the Target store-run reels (owner notes): story-first hooks (Target Social Storytelling guide:
start with the story, not the product), a festive red/white 'holiday Target' overlay (red hook banner + gift-tag product labels
+ sparkles), a zoom-punch on every cut for faster beats, and a CTA end card so reels don't end abruptly.
Re-renders the batch 1/2/3 jobs from make_dec13_target / _b / _c with the new look. Output: posts/dec13/v2/<name>.mp4"""
import pathlib, sys, re
from PIL import Image, ImageDraw
sys.argv.append("--b")
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_dec13_target as m
from target_tags import draw_tags, font as mfont

RED = (204, 0, 0, 255); WHITE = (255, 255, 255, 255); CREAM = (255, 250, 242, 250); INK = (150, 0, 0, 255)
m.OUT = m.OUT / "v2"; m.OUT.mkdir(exist_ok=True)

HOOKS = {  # old first hook line -> new story-first hook
 "Holiday party in 3 hours.": ["Holiday party in 3 hours", "and my skin said no."],
 "Avengers: Doomsday": ["Doomsday hits theaters", "and Target is SO ready"],
 "Wrapping at 11pm": ["It's 11pm on the 23rd", "and nothing is wrapped"],
 "Stocking snacks that": ["Stocking snacks that", "won't cause a meltdown"],
 "The Swedish candy": ["Everyone's hunting for", "this Swedish candy"],
 "The Target Christmas": ["I went in for tape.", "Then I saw this aisle."],
 "Gingerbread season": ["Our gingerbread house", "collapses every year"],
 "Apparently Drizzilicious": ["Apparently THESE are", "trending right now?!"],
 "Last-minute hosting,": ["Guests in an hour", "and I have nothing"],
 "Stocking stuffers kids": ["Stocking stuffers that", "won't hit the trash"],
 "Adorable last-minute gifts": ["Gifts for girls you", "didn't know existed"],
 "Books every kid": ["Books every kid", "should own. Fight me."],
 "New energy drink": ["What's getting me", "through December:"],
 "Beauty gifts that look": ["Gifts that look", "WAY more expensive"],
 "Pasta night,": ["Dinner in 15 minutes", "and nobody complains"],
 "Gifts teen boys": ["What do you even", "buy a teen boy?"],
 "Gift wrap that does": ["Bad at wrapping?", "Same. These help."],
 "Mrs. Meyer's holiday": ["The holiday soap", "everyone restocks"],
 "Stocking stuffers": ["Grown-ups deserve", "stocking stuffers too"],
 "Little beauty gifts": ["She says she wants", "nothing. Get her these."],
 "Holiday hosting,": ["Hosting this year?", "Do it the lazy way."],
 "The teen stocking stuffer": ["The stocking stuffer", "my teen won't expect"],
}


def fit(text, size, weight, maxw):
    while True:
        f = mfont(size, weight)
        if f.getlength(text) <= maxw or size <= 30: return f
        size -= 2


def star(d, cx, cy, r, fill):
    k = r * 0.28
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=fill)


def hook_banner(im, lines, y=290):
    d = ImageDraw.Draw(im)
    fs = [fit(l, 62, 800, 760) for l in lines]; size = min(f.size for f in fs); f = mfont(size, 800)
    lh = size + 14; h = lh * len(lines) + 44; w = max(f.getlength(l) for l in lines) + 90
    x0 = (1080 - w) / 2
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0 + 6, y + 10, x0 + w + 6, y + h + 10], 28, fill=(0, 0, 0, 70))
    im.alpha_composite(sh)
    d.rounded_rectangle([x0, y, x0 + w, y + h], 28, fill=RED)
    d.rounded_rectangle([x0 + 10, y + 10, x0 + w - 10, y + h - 10], 20, outline=(255, 255, 255, 150), width=3)
    for i, l in enumerate(lines):
        d.text(((1080 - f.getlength(l)) / 2, y + 22 + i * lh), l, font=f, fill=WHITE)
    star(d, x0 + w - 8, y + 6, 26, WHITE); star(d, x0 + w + 26, y + 40, 12, WHITE); star(d, x0 + 4, y + h - 2, 18, WHITE)
    return y + h


def gift_tag(im, lines, y=1300):
    d = ImageDraw.Draw(im); f = mfont(42, 700)
    for l in lines: f = min(f, fit(l, 42, 700, 640), key=lambda q: q.size)
    lh = f.size + 10; h = lh * len(lines) + 34; w = max(f.getlength(l) for l in lines) + 130
    x0 = (1080 - w) / 2; x1 = x0 + w
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([x0 + 5, y + 8, x1 + 5, y + h + 8], 18, fill=(0, 0, 0, 60)); im.alpha_composite(sh)
    # tag body with a notched left end + punch hole + string
    d.rounded_rectangle([x0 + 30, y, x1, y + h], 18, fill=CREAM)
    d.polygon([(x0, y + h / 2), (x0 + 40, y), (x0 + 40, y + h)], fill=CREAM)
    d.ellipse([x0 + 26, y + h / 2 - 10, x0 + 46, y + h / 2 + 10], fill=(204, 0, 0, 255))
    d.ellipse([x0 + 31, y + h / 2 - 5, x0 + 41, y + h / 2 + 5], fill=CREAM)
    d.line([(x0 + 36, y + h / 2), (x0 - 30, y - 30)], fill=(204, 0, 0, 255), width=4)
    tx = x0 + 70
    for i, l in enumerate(lines):
        d.text((tx + (w - 100 - f.getlength(l)) / 2, y + 16 + i * lh), l, font=f, fill=INK)


def card(hook, label=None, tags=None, label_y=None):
    """Dec 15 owner: text was covering the products. Hook only on the first clip; product tag sits at the TOP
    (right under the hook, or alone at y=290), never mid-frame."""
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); y = 290
    if hook: y = hook_banner(im, HOOKS.get(hook[0], hook)) + 24
    if label: gift_tag(im, label, label_y or y)
    if tags: draw_tags(im, tags, y=1560)
    return im


def payoff(lines, tags):
    """Payoff line (the old end quip): white banner, red text, centered."""
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = mfont(58, 800)
    for l in lines: f = min(f, fit(l, 58, 800, 760), key=lambda q: q.size)
    lh = f.size + 14; h = lh * len(lines) + 44; w = max(f.getlength(l) for l in lines) + 90; x0 = (1080 - w) / 2; y = 290
    d.rounded_rectangle([x0, y, x0 + w, y + h], 28, fill=(255, 255, 255, 245))
    for i, l in enumerate(lines): d.text(((1080 - f.getlength(l)) / 2, y + 22 + i * lh), l, font=f, fill=RED)
    star(d, x0 + w - 6, y + 4, 24, (204, 0, 0, 255)); star(d, x0 + 6, y + h - 4, 16, (204, 0, 0, 255))
    if tags: draw_tags(im, tags, y=1560)
    return im


def cta(tags):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    dim = Image.new("RGBA", im.size, (0, 0, 0, 90)); im.alpha_composite(dim)
    d = ImageDraw.Draw(im); x0, x1, y0, y1 = 150, 930, 560, 1240
    d.rounded_rectangle([x0, y0, x1, y1], 40, fill=RED)
    d.rounded_rectangle([x0 + 14, y0 + 14, x1 - 14, y1 - 14], 30, outline=(255, 255, 255, 170), width=3)
    def ctr(t, y, f, fill=WHITE): d.text(((1080 - f.getlength(t)) / 2, y), t, font=f, fill=fill)
    ctr("Want the links?", y0 + 60, mfont(46, 700))
    ctr("Comment", y0 + 140, mfont(56, 600))
    ctr("BULLSEYE", y0 + 210, fit("BULLSEYE", 120, 900, 640))
    ctr("and I'll DM them to you", y0 + 360, mfont(40, 600))
    f = mfont(36, 700); t = "or tap Shop Target Deals in bio"; w = f.getlength(t) + 60
    d.rounded_rectangle([(1080 - w) / 2, y0 + 450, (1080 + w) / 2, y0 + 520], 35, fill=WHITE); ctr(t, y0 + 464, f, fill=RED)
    for (cx, cy, r) in [(x1 - 10, y0 + 10, 34), (x1 + 28, y0 + 60, 14), (x0 + 10, y1 - 10, 26), (x0 - 20, y1 - 60, 12)]: star(d, cx, cy, r, WHITE)
    if tags: draw_tags(im, tags, y=1560)
    return im


_seg = m.seg
def seg(src, dur, name, speed=0.5, z=0.07, crop=None, upto=None, ss=0):
    """Same as v1 plus a zoom punch: each cut opens at 1.10x and snaps back over 0.2s, then a slow push-in."""
    n = int(dur * 30)
    old = m.subprocess.run
    def run(cmd, **kw):
        cmd = [c.replace(f"zoompan=z='1+{z}*on/{n}'", f"zoompan=z='max(1+{z}*on/{n},1.10-0.017*on)'") if isinstance(c, str) else c for c in cmd]
        return old(cmd, **kw)
    m.subprocess.run = run
    try: return _seg(src, dur, name, speed, z, crop, upto, ss)
    finally: m.subprocess.run = old


def timeline(hook, items, tags, seg_dur=3.2, end=None):
    """Dec 15 owner: no clip twice. Hook on clip 1 only; the end quip + CTA ride on the LAST clip (its zoom just continues)."""
    segs, ovs, t = [], [], 0.0
    for k, (clip, label, *opt) in enumerate(items):
        segs.append((clip, seg_dur, opt[0] if opt else {}))
        ovs.append((card(hook if k == 0 else None, label, tags), t, t + seg_dur)); t += seg_dur
    if end:
        last = items[-1][0]; lines = end[1]
        segs.append((last, 3.0, {"z": 0.03})); ovs.append((payoff(lines, tags), t, t + 3.0)); t += 3.0
        segs.append((last, 3.4, {"z": 0.02})); ovs.append((cta(tags), t, t + 3.4)); t += 3.4
    ovs[0] = (ovs[0][0], 0, ovs[0][2])
    return segs, ovs


m.card, m.seg, m.timeline = card, seg, timeline
# rebuild batch-1 JOBS with the patched functions
src = pathlib.Path(m.__file__).read_text(encoding="utf-8")
exec(src[src.index('B = "#TargetPartner'):src.index('if __name__')], m.__dict__)
J = dict(m.JOBS)
J["pasta-reel"] = timeline(["Fancy pasta night.", "Zero effort. Shh."], [
    ("IMG_0197.MOV", ["Sauz Brown Butter", "Alfredo  $7.99"], {"speed": 0.35}),
    ("IMG_0197.MOV", ["Boil pasta. Pour."], {"speed": 0.3, "z": 0.1, "crop": (100, 300, 880, 1564)})],
    m.B, seg_dur=3.4, end=("IMG_0197.MOV", ["Accept compliments", "like you made it."], {"speed": 0.3, "z": 0.12}))
for k in ["beauty-story", "swedish-story", "trailmix-story", "elf-story"]: J.pop(k)
import make_dec13_b as b, make_dec13_c as c
J.update({k: v for k, v in b.JOBS.items() if k != "doom2"})
J.update({k: v for k, v in c.JOBS.items() if k != "allofthese"})

if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if a != "--b"] or list(J):
        m.build(n, *J[n])
