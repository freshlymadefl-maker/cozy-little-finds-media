"""Dec 23 2026: Family Game Night reel in the owner's book style (see make_partybook_bold_reel.py). No game pieces, no faces."""
import make_partybook_bold_reel as B
F = B.ROOT.parent / "amazon-kdp-family-games"; O = B.ROOT / "posts" / "familygames"
B.TMP = O / "tmp_bold"; B.TMP.mkdir(exist_ok=True); B.COVER = O / "tmp" / "cover_front.png"; B.SHADE = (205, 215); B.TINT, B.SAT, B.GLOW = (0, 0, 0), 1.0, .66
POP, BOWL, CANDY = F / "photo_7676074_full.jpg", F / "photo_7234218.jpg", F / "photo_6674400.jpg"
B.S = [
    (POP, (.35, .5, 1.0), 2.8, 290, [("s", "for the next time", 96), ("s", "they say", 96), ("b", "I’M BORED", 150)], (740, 620)),
    (BOWL, (.5, .5, 1.5), 2.0, 620, [("b", "50 GAMES", 150), ("s", "no screens.", 112)], None),
    (CANDY, (.55, .65, 1.2), 2.6, 520, [("b", "IN THE CAR", 134), ("s", "the quiet contest.", 98), ("s", "(that one’s for us.)", 92)], None),
    (POP, (.7, .5, 1.5), 2.9, 520, [("b", "AT DINNER", 146), ("s", "the kids are the waiters.", 80), ("s", "the service is terrible.", 80)], None),
    (POP, (.2, .4, 1.25), 2.4, 560, [("s", "just open it and", 98), ("b", "PICK ONE", 160)], None),
    (POP, (.5, .5, 1.1), 2.9, 290, [("b", "FAMILY", 150), ("b", "GAME NIGHT", 134), ("s", "paperback on amazon", 80)], (735, 620)),
]
if __name__ == "__main__": B.build(O / "reel-familygames-bold.mp4", O / "bold-frames.jpg")
