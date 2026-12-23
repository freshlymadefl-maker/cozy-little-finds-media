"""Dec 23 2026: The Fun One "what's inside" reel (owner: next one should explain better what the book has in it).
Bold style, real photo colors, cover on frame 1, zoomed-in REAL pages. No stock video."""
import pymupdf
import make_partybook_bold_reel as B
from PIL import Image
O = B.OUT; B.TMP = O / "tmp_inside"; B.TMP.mkdir(exist_ok=True)
B.SHADE = (178, 190); B.TINT, B.SAT, B.GLOW = (0, 0, 0), 1.0, .5
def page(n, box):
    f = B.TMP / f"p{n}.png"
    if not f.exists():
        x = pymupdf.open(B.K / "book_interior.pdf")[n - 1].get_pixmap(dpi=230); im = Image.frombytes("RGB", (x.width, x.height), x.samples)
        im.crop((int(box[0] * im.width), int(box[1] * im.height), int(box[2] * im.width), int(box[3] * im.height))).save(f)
    return f
P1, P2 = B.P1, B.P2
B.S = [
    (P1, (.5, .55, 1.0), 2.1, 290, [("s", "what’s inside", 104), ("b", "THE FUN ONE", 130)], (640, 690)),
    (P2, (.5, .5, 1.15), 3.2, 330, [("b", "10 PARTIES", 146), ("s", "galentine’s", 76), ("s", "the birthday", 76), ("s", "bridal + baby showers", 76), ("s", "the bachelorette", 76),
        ("s", "game day", 76), ("s", "girls’ night in", 76), ("s", "friendsgiving", 76), ("s", "christmas + new year’s", 76)], None),
    (P1, (.5, .6, 1.4), 2.4, 290, [("b", "30 RECIPES", 146), ("s", "drinks, snacks + dessert", 78)], (610, 800, page(10, (.05, .045, .496, .36)))),
    (P2, (.45, .4, 1.5), 2.4, 290, [("b", "A DAY-OF PLAN", 120), ("s", "what to do, and when", 84)], (610, 900, page(12, (.05, .045, .96, .615)))),
    (P1, (.5, .3, 1.6), 2.4, 290, [("b", "40+ GAMES", 146), ("s", "with almost no supplies", 78)], (640, 850, page(13, (.15, .434, .86, .775)))),
    (P2, (.6, .6, 1.5), 2.4, 290, [("b", "150+ CARDS", 146), ("s", "cut them out, hand them out", 72)], (610, 760, page(15, (.08, .083, .653, .615)))),
    (P1, (.5, .5, 1.1), 2.5, 290, [("s", "all in one book", 104), ("s", "paperback on amazon", 80)], (610, 710)),
]
if __name__ == "__main__": B.build(O / "reel6-inside.mp4", O / "reel6-inside-frames.jpg")
