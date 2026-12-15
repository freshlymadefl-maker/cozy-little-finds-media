"""Dec 14 2026: Christmas Secret Missions trial reel (free MISSIONS lead magnet). Reuses make_game_reels look.
Usage: python make_missions_reel.py <stock dir with Pexels <id>.mp4>"""
import sys
import make_game_reels as g

RED = "#A3302B"; FT = "christmas secret missions"
end = g.endcard("free printable", RED, "christmas<br>secret<br>missions.", "dinner, christmas morning + kids.<br>name tents too.",
                [(120, -5, "your secret mission:", "get someone to say \"i'm stuffed\" before dessert.", 28),
                 (400, 2, "your secret mission:", "hum a christmas song until someone joins in.", 30),
                 (680, 6, "your secret mission:", "thank the cook. then again, slower.", 32)]).replace("top:1010px", "top:1060px")
end = end.replace("FreshlyMadeFL on Etsy", "comment MISSIONS &amp; i'll send it")
PLAN = [
    ("stock", 6210387, 0.5, 2.6, g.overlay("free printable:", "christmas dinner, but everyone gets a secret mission.", RED)),
    ("card", g.mission("compliment the gravy three separate times. mean it every time.", FT, 76), 3.2),
    ("stock", 6518082, 3.0, 1.8, g.overlay("", "nobody knows who has what.", RED)),
    ("card", g.mission("call the turkey by a first name all night.", FT, 84), 3.2),
    ("stock", 5814216, 3.0, 1.8, g.overlay("", "most missions before dessert wins.", RED)),
    ("card", end, 3.6),
]
g.build("missions-xmas", PLAN)
