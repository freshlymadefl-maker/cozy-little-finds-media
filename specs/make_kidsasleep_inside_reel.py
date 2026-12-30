"""Dec 29 2026: The Kids Are Asleep 'what's inside' reel (owner's bold book style, real pages, cover on frame 1, real photo colors)."""
import pymupdf, sys
import make_partybook_bold_reel as B
from PIL import Image
F = B.ROOT.parent / "amazon-kdp-kids-asleep"; O = B.ROOT / "posts" / "kidsasleep"; B.TMP = O / "tmp"; B.TMP.mkdir(parents=True, exist_ok=True)
B.SHADE = (200, 214); B.TINT, B.SAT, B.GLOW = (0, 0, 0), 1.08, .55
def rend(pdf, n, dpi):
    x = pymupdf.open(F / pdf)[n - 1].get_pixmap(dpi=dpi); return Image.frombytes("RGB", (x.width, x.height), x.samples)
def page(n, box):
    f = B.TMP / f"p{n}.png"
    if not f.exists():
        im = rend("book_interior.pdf", n, 230); im.crop((int(box[0]*im.width), int(box[1]*im.height), int(box[2]*im.width), int(box[3]*im.height))).save(f)
    return f
cov = B.TMP / "cover.png"
if not cov.exists():
    im = rend("cover_full.pdf", 1, 200); w = int(8.5 * 200); b = 25; im.crop((im.width - b - w, b, im.width - b, im.height - b)).save(cov)
B.COVER = cov
ph = lambda n: F / f"photo_{n}.jpg"
M, STR, SHEET, TIN, HEARTS = ph(10049810), ph(7619935), ph(14944284), ph(7679940), ph(5469264)
B.S = [
    (M, (.5, .5, 1.0), 2.4, 290, [("s", "date night, but", 104), ("b", "YOU’RE TIRED", 122)], (640, 690)),
    (STR, (.5, .6, 1.0), 3.2, 330, [("b", "50 DATES", 150), ("s", "too tired to stand up", 76), ("s", "ten minutes, tops", 76), ("s", "at the kitchen counter", 76), ("s", "dinner after bedtime", 76),
        ("s", "mildly competitive", 76), ("s", "out the back door", 76), ("s", "the kids are at grandma’s", 76)], None),
    (SHEET, (.5, .5, 1.0), 2.6, 290, [("b", "ONE EPISODE BINGO", 100), ("s", "you were watching it anyway", 74)], (600, 800, page(8, (.05, .045, .96, .70)))),
    (TIN, (.5, .5, 1.1), 2.6, 290, [("b", "MOSTLY FREE", 124), ("s", "no sitter. no reservations.", 78)], (610, 840, page(34, (.05, .045, .96, .60)))),
    (HEARTS, (.5, .5, 1.1), 2.6, 290, [("b", "72 CARDS", 150), ("s", "love coupons you’ll actually use", 74)], (610, 800, page(79, (.09, .06, .91, .66)))),
    (M, (.5, .5, 1.1), 2.6, 290, [("s", "for valentine’s, or a tuesday", 76), ("s", "on amazon, with prime", 80)], (600, 710)),
]
if __name__ == "__main__": B.build(O / "kidsasleep-inside.mp4", O / "frames.jpg")
