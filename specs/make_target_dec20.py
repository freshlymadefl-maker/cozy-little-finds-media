"""Club Target Dec 20 2026 (club-target-submit-dec3 run): auto IG stories for the 4 new story challenges.
cold    -> 1bpp Cold Weather Must-Haves (#TargetColdWeatherFinds)  format: '20k people bought this' social proof
nye     -> 1bpw New Year's Eve, Your Way (#TargetNewYearsEve)     format: NYE at home under $20 build-the-bundle
marvel  -> 1bps Avengers: Assemble Your Favorites (#TargetAvengers) format: pick your gift level (stocking / under $30 / splurge)
paris   -> 198n Emily in Paris Edit (#TargetEmilyInParis)        format: outfit roundup with prices
Prices/TCINs = target.com Dec 20 2026:
scarf Universal Thread Triangle Scarf 95095366 $9 (reg $18); balaclava UT Ribbed Balaclava 95100150 $10 (reg $20); beanie UT Cable Knit Beanie 95100151 $7.50 (reg $15)
backdrop Spritz Foil Fringe Backdrop 95047203 $6; garland Spritz Gold Tinsel Fringe Garland 94809343 $6; glow Spritz 6ct Glow Necklaces 82384344 $4.25
hulkmask Savage Hulk Electronic Mask 94796757 $29.99; ironmanfig Marvel Legends Iron Man Mark III 94744357 $27.99; legoironman LEGO Iron Man Mark 3 76344 94756941 $129.99
cardigan EiP Bow Cardigan 1012044982 $40; overcoat EiP Longline Overcoat Black Plaid 1012045021 $75; pinkplaid EiP Pullover Sweater Pink Plaid 1012044925 $35; bodysuit EiP Bodysuit 1012045039 $25"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_target_dec9_stories as S
from make_target_dec9_stories import Scene, text, pill, render, RED, CREAM, NAVY, BLUSH
S.SRC = S.ROOT / "src" / "target" / "dec20"
S.OUT = S.ROOT / "posts" / "target" / "dec20"; S.OUT.mkdir(parents=True, exist_ok=True); S.TMP = S.OUT / "_t"
INK = (40, 30, 30)
GOLD = (196, 160, 60)


def cold():
    T = "#TargetPartner #ClubTarget #TargetColdWeatherFinds"; sc = []
    s = Scene(CREAM, 2.4); s.put("beanie", (140, 620), (800, 800))
    text(s.d, "20,000 people bought", 300, 72, fill=(150, 0, 0), shadow=False); text(s.d, "this beanie last month", 395, 72, fill=(150, 0, 0), shadow=False); sc.append(s)
    for img, name, price in (("beanie", "Universal Thread Cable Knit Beanie", "$7.50"),
                             ("balaclava", "Universal Thread Ribbed Balaclava", "$10"),
                             ("scarf", "Universal Thread Triangle Scarf", "$9")):
        s = Scene(CREAM, 2.6); s.put(img, (140, 520), (800, 800)); pill(s.d, price, 860, 560, 54)
        text(s.d, name, 1360, 44, fill=INK, shadow=False, w=700); sc.append(s)
    s = Scene(RED, 2.6); text(s.d, "the whole cozy set", 640, 70); text(s.d, "for under $30", 740, 70)
    text(s.d, "(all on sale right now)", 880, 46, w=600); sc.append(s)
    return render("cold-weather", sc, T)


def nye():
    T = "#TargetPartner #ClubTarget #TargetNewYearsEve"; sc = []
    s = Scene(NAVY, 2.4); s.put("backdrop", (140, 620), (800, 800))
    text(s.d, "NYE at home", 300, 90, fill=GOLD); text(s.d, "for under $20", 410, 80); sc.append(s)
    for img, name, price in (("backdrop", "Spritz Foil Fringe Backdrop", "$6"),
                             ("garland", "Spritz Gold Tinsel Fringe Garland", "$6"),
                             ("glow", "Spritz 6ct Glow Necklaces", "$4.25")):
        s = Scene(NAVY, 2.6); s.put(img, (140, 520), (800, 800)); pill(s.d, price, 860, 560, 54)
        text(s.d, name, 1360, 44, w=700); sc.append(s)
    s = Scene(NAVY, 2.6); text(s.d, "$16.25 total.", 640, 84, fill=GOLD); text(s.d, "PJs on by 10.", 760, 70)
    text(s.d, "Ball drop on the couch.", 860, 56, w=700); sc.append(s)
    return render("nye", sc, T)


def marvel():
    T = "#TargetPartner #ClubTarget #TargetAvengers"; sc = []
    s = Scene(RED, 2.4); s.put("legoironman", (140, 620), (800, 800))
    text(s.d, "Avengers gifts,", 300, 84); text(s.d, "pick your budget:", 405, 72); sc.append(s)
    for lvl, img, name, price in (("under $30", "ironmanfig", "Marvel Legends Iron Man Mark III", "$27.99"),
                                  ("the fun one", "hulkmask", "Savage Hulk Electronic Mask", "$29.99"),
                                  ("the splurge", "legoironman", "LEGO Marvel Iron Man Mark 3 76344", "$129.99")):
        s = Scene(CREAM, 2.6); s.put(img, (140, 520), (800, 800))
        text(s.d, lvl, 330, 80, fill=(170, 0, 0), shadow=False); pill(s.d, price, 860, 560, 54)
        text(s.d, name, 1360, 44, fill=INK, shadow=False, w=700); sc.append(s)
    s = Scene(RED, 2.6); text(s.d, "which hero is", 680, 76); text(s.d, "your house team?", 785, 76); sc.append(s)
    return render("avengers", sc, T)


def paris():
    T = "#TargetPartner #ClubTarget #TargetEmilyInParis"; sc = []
    s = Scene(BLUSH, 2.4); s.put("overcoat", (140, 620), (800, 800))
    text(s.d, "Emily in Paris", 300, 88, fill=INK, shadow=False); text(s.d, "is at Target now", 405, 72, fill=INK, shadow=False); sc.append(s)
    for img, name, price in (("cardigan", "Emily in Paris Bow Cardigan", "$40"),
                             ("pinkplaid", "Emily in Paris Pink Plaid Sweater", "$35"),
                             ("overcoat", "Emily in Paris Longline Overcoat", "$75"),
                             ("bodysuit", "Emily in Paris Bodysuit", "$25")):
        s = Scene(BLUSH, 2.3); s.put(img, (140, 520), (800, 800)); pill(s.d, price, 860, 560, 54)
        text(s.d, name, 1360, 44, fill=INK, shadow=False, w=700); sc.append(s)
    s = Scene(INK, 2.4); text(s.d, "Paris on a", 680, 80); text(s.d, "Target budget.", 785, 80); sc.append(s)
    return render("emily-paris", sc, T)


if __name__ == "__main__":
    for k in sys.argv[1:] or ["cold", "nye", "marvel", "paris"]:
        print(globals()[k]())
