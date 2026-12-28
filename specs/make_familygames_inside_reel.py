"""Dec 28 2026: Family Game Night 'what's inside' reel (owner: explain better what the book has). Replaces the Jan 3 toy card-game reel."""
import pymupdf
import make_familygames_bold_reel as FG
from PIL import Image
B = FG.B; O = FG.O; B.TMP = O / "tmp_inside"; B.TMP.mkdir(exist_ok=True)
def page(n, box):
    f = B.TMP / f"p{n}.png"
    if not f.exists():
        x = pymupdf.open(FG.F / "book_interior.pdf")[n - 1].get_pixmap(dpi=230); im = Image.frombytes("RGB", (x.width, x.height), x.samples)
        im.crop((int(box[0]*im.width), int(box[1]*im.height), int(box[2]*im.width), int(box[3]*im.height))).save(f)
    return f
P, W, C = FG.POP, FG.BOWL, FG.CANDY
B.S = [
    (P, (.35, .5, 1.0), 2.1, 290, [("s", "what’s inside", 104), ("b", "FAMILY GAME NIGHT", 84)], (640, 640)),
    (W, (.5, .5, 1.5), 3.2, 330, [("b", "50 GAMES", 150), ("s", "at the dinner table", 76), ("s", "in the car", 76), ("s", "while you wait", 76), ("s", "off the couch", 76), ("s", "raid the kitchen", 76), ("s", "try not to laugh", 76), ("s", "right before bed", 76)], None),
    (C, (.55, .65, 1.2), 2.5, 290, [("b", "JUST PICK ONE", 118), ("s", "open it, point, play", 84)], (600, 860, page(8, (.05, .045, .96, .60)))),
    (P, (.7, .5, 1.5), 2.5, 290, [("b", "NOTHING TO BUY", 104), ("s", "paper, pencils, maybe a sock", 68)], (610, 840, page(20, (.05, .045, .96, .50)))),
    (W, (.4, .4, 1.3), 2.6, 290, [("b", "90 CARDS", 146), ("s", "+ coupons for the winner", 78)], (610, 800, page(97, (.09, .06, .91, .66)))),
    (P, (.5, .5, 1.1), 2.6, 290, [("s", "phones down, please", 96), ("s", "paperback on amazon", 80)], (610, 710)),
]
if __name__ == "__main__": B.build(O / "reel-familygames-inside.mp4", O / "inside-frames.jpg")
