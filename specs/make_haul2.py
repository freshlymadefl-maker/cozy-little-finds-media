"""Dec 12 2026: owner's big Target beauty haul (amzvid/raw/haul2: IMG_0082 bag, IMG_0083 3-min haul) and
on-the-go trio (amzvid/raw/onthego: 0085 Carpe, 0086 BlenderBottle, 0087 Carpe, 0088 Owala).
Owner: haul footage too yellow -> stronger cool/bright grade. Face shows in parts of IMG_0083: only face-free seconds used.
girls-weekend: olives = punchline (owner idea). onthego-target: 15s1 Gifts That Keep Them Moving (#TargetWellnessGifts)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_dec12_reels as m
m.RAW = pathlib.Path(r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/amzvid/raw")
m.OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "haul2"; m.OUT.mkdir(parents=True, exist_ok=True)
m.TMP = m.RAW / "haul2" / "tmp"; m.TMP.mkdir(exist_ok=True)
COOL = "eq=brightness=0.12:contrast=1.05:gamma=1.15:saturation=0.92,colorbalance=rs=-0.10:gs=-0.02:bs=0.14:rm=-0.10:gm=-0.02:bm=0.13:rh=-0.05:bh=0.07"
LIGHT = "eq=brightness=0.02:contrast=1.04:saturation=1.05,colorbalance=rs=-0.03:bs=0.04"
H, B = "haul2/IMG_0083.MOV", "haul2/IMG_0082.MOV"
T = "#TargetPartner #ClubTarget"; TW = "#TargetPartner #ClubTarget #TargetWellnessGifts"
JOBS = {
 "girls-weekend": (COOL, [(B, 1.0, 1.0), (B, 5.0, 1.0), (H, 25.0, 1.0), (H, 55.3, 1.0), (H, 76.2, 1.0), (H, 90.3, 0.9),
                          (H, 109.2, 1.0), (H, 132.5, 1.1), (H, 142.4, 1.0), (H, 161.0, 2.0), (H, 171.0, 1.8)],
                   [(m.box_text(["Packing for a 2-night", "girls trip like:"], 300, tags=T), 0, 9.0),
                    (m.box_text(["The most important item:"], 300, tags=T), 9.0, 10.3),
                    (m.box_text(["Martini olives.", "We have priorities."], 300, tags=T), 10.3, 13.0)]),
 "onthego-target": (LIGHT, [("onthego/IMG_0086.MOV", 0.0, 1.6), ("onthego/IMG_0086.MOV", 4.0, 1.8),
                            ("onthego/IMG_0088.MOV", 0.0, 1.8), ("onthego/IMG_0088.MOV", 2.2, 1.6),
                            ("onthego/IMG_0085.MOV", 0.2, 1.6), ("onthego/IMG_0085.MOV", 9.0, 1.8)],
                    [(m.box_text(["3 things for the friend", "who never sits down"], 300, tags=TW), 0, 10.2),
                     (m.box_text(["1. Protein shake, to go"], 1180), 0, 3.4),
                     (m.box_text(["2. Water she will finish"], 1180), 3.4, 6.8),
                     (m.box_text(["3. 100-hour deodorant.", "Respectfully."], 1180), 6.8, 10.2)]),
}
OTG = JOBS["onthego-target"][1]
JOBS["onthego-plain"] = (LIGHT, OTG, [(m.box_text(["3 things for the friend", "who never sits down"], 300), 0, 10.2)] + JOBS["onthego-target"][2][1:])
JOBS["elf-primer-target"] = (COOL, [(H, 75.8, 3.0), (H, 171.0, 1.8)],
    [(m.box_text(["Pores? Never met her."], 300, tags=T), 0, 3.0),
     (m.box_text(["e.l.f. Liquid Poreless", "Putty Primer", "$11 at Target"], 300, tags=T), 3.0, 4.8)])
JOBS["nyx-plump-target"] = (COOL, [(H, 54.6, 3.0), (H, 171.0, 1.8)],
    [(m.box_text(["A lip plumper that tingles", "just enough to feel", "like it's working."], 300, tags=T), 0, 3.0),
     (m.box_text(["NYX Duck Plump gloss", "$12.99 at Target"], 300, tags=T), 3.0, 4.8)])

if __name__ == "__main__":
    for n in sys.argv[1:] or JOBS:
        g, segs, ovs = JOBS[n]; m.GRADE = g; m.build(n, segs, ovs)
