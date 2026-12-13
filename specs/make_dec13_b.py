"""Dec 13 2026 batch 2: owner's ~100 Target clips (amzvid/raw/dec13, IMG_0118-0237), themes she named:
Doom, Christmas decor, gingerbread, Drizzilicious (trending), snack/hosting, kids stocking stuffers, girls gifts,
kids books, energy drinks, beauty gift sets, pasta night. Same look + >=3s-per-label rule as make_dec13_target.py.
Labels carry no prices unless verified live on target.com (shelf tags aren't 'live')."""
import pathlib, subprocess, sys
sys.argv.append("--b")
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_dec13_target as m

RAW = m.RAW
DUR = {}
for ln in (RAW / "durs.txt").read_text().split("\n"):
    if ln.strip():
        a, b = ln.split(); DUR[a[4:8]] = float(b)
for c in ["0126", "0131", "0215", "0162"]:
    DUR.setdefault(c, 1.0)


def S(c, label, ss=0, **kw):
    d = DUR.get(c, 1.0) - ss
    opt = {"speed": 1.0 if d >= 3.0 else max(0.35, round(d / 3.0, 2)), "ss": ss}
    opt.update(kw)
    return (f"IMG_{c}.MOV", label, opt)


B = "#TargetPartner #ClubTarget"
JOBS = {
 "doom2": m.timeline(["Avengers: Doomsday", "hits theaters Dec 18."], [
    S("0126", ["Target went FULL Doom"]),
    S("0127", ["Doctor Doom mask"]),
    S("0128", ["Light-up Doom mask"]),
    S("0130", ["Doom role play set"]),
    S("0129", ["Doom Squishmallow.", "Yes, really."]),
    S("0131", ["+ Thor's hammer", "for the sibling"])],
    B, seg_dur=3.0, end=S("0129", ["Last-minute gift for", "the Marvel kid: done."], z=0.12)),
 "xmasdecor": m.timeline(["The Target Christmas", "aisle is undefeated:"], [
    S("0158", None),
    S("0145", ["Snowflake star ornaments"], ss=3.0),
    S("0146", ["Glitter tree ornament"]),
    S("0147", ["Disco ball ornament"]),
    S("0148", ["Fuzzy snowman ornament"]),
    S("0150", ["Wondershop ornament set"])],
    B, seg_dur=3.0, end=S("0149", ["Tree: full.", "Cart: also full."], z=0.12)),
 "gingerbread": m.timeline(["Gingerbread season", "is officially here"], [
    S("0177", ["Holiday barn", "gingerbread kit"], ss=0.0),
    S("0178", ["Frosted forest house", "cookie kit"]),
    S("0177", ["Cookie decorating kit"], ss=4.5)],
    B, seg_dur=3.2, end=S("0178", ["Will it collapse?", "Yes. It's tradition."], z=0.12, ss=1.0)),
 "drizz": m.timeline(["Apparently Drizzilicious", "is trending right now"], [
    S("0160", ["Drizzilicious", "Gingerbread Bites"]),
    S("0161", ["Drizzilicious", "Peppermint Bites"])],
    B, seg_dur=3.4, end=S("0160", ["I see why.", "Bag's already open."], z=0.12)),
 "snacks": m.timeline(["Last-minute hosting,", "snack edition:"], [
    S("0168", ["Hickory Farms snowflake", "charcuterie kit"]),
    S("0165", ["Milano Espresso Martini", "cookies"]),
    S("0164", ["Tate's gluten-free", "chocolate chip cookies"]),
    S("0163", ["Pirate's Booty Arr-tic", "white cheddar"]),
    S("0174", ["Favorite Day", "hot cocoa bar"]),
    S("0173", ["Hot drink bombs"])],
    B, seg_dur=3.0, end=S("0174", ["Guests think you tried.", "You did not."], z=0.12)),
 "stuffers": m.timeline(["Stocking stuffers kids", "will actually use"], [
    S("0142", ["Tippy Tap game"]),
    S("0140", ["Taba-tastic squishies"]),
    S("0141", ["Mini Taba peel squishies"]),
    S("0138", ["Capy Cafe surprise ball"], upto=1.1),
    S("0143", ["Peelerz gummy candy"]),
    S("0172", ["Peppermint candy", "cane spoons"])],
    B, seg_dur=3.0, end=S("0141", ["Junk drawer:", "spared."], z=0.12)),
 "girlgifts": m.timeline(["Adorable last-minute gifts", "for girls you never", "knew existed"], [
    S("0132", ["Sensory slime jars"]),
    S("0133", ["Vivitar SnapShot camera"]),
    S("0135", ["Karaoke speaker + mics"], upto=0.9),
    S("0137", ["go-glo mini cheek palettes"]),
    S("0139", ["Bead jar kit"]),
    S("0144", ["Cube Tech pop star cubes"])],
    B, seg_dur=3.0, end=S("0133", ["Aunt of the year.", "Again."], z=0.12)),
 "books": m.timeline(["Books every kid", "needs to read"], [
    S("0118", ["The Book With No Pictures"], ss=0.5),
    S("0119", ["The Toast of the Town"]),
    S("0123", ["Corduroy"]),
    S("0122", ["I'll Love You Till the", "Crocodiles Smile"]),
    S("0124", ["The Day the Crayons", "Made Friends"]),
    S("0125", ["I Love You Forever", "and a Day"])],
    B, seg_dur=3.0, end=S("0118", ["Bedtime: extended.", "Again."], ss=3.5, z=0.1)),
 "energy": m.timeline(["New energy drink", "must-haves"], [
    S("0202", ["Alani Nu", "Winter Wonderland"]),
    S("0203", ["Alani Nu Lime Slush"]),
    S("0205", ["Nello Energy", "Winter Colada"])],
    B, seg_dur=3.2, end=S("0202", ["Mom fuel.", "Festive edition."], z=0.12)),
 "beautygifts": m.timeline(["Beauty gifts that look", "way more expensive"], [
    S("0210", ["BYOMA Hydrated + Bright", "Lab Kit"]),
    S("0211", ["BYOMA Hydrating Heroes", "Lab Kit"]),
    S("0219", ["Haeze scent discovery set"], crop=(135, 480, 810, 1440)),
    S("0218", ["Being Frenshe", "shimmer oil"]),
    S("0213", ["Que Bella holiday masks"]),
    S("0214", ["LOOPS Ultra Hydrating", "face mask"])],
    B, seg_dur=3.0, end=S("0214", ["Stockings: stuffed.", "Budget: intact."], z=0.12)),
 "pasta2": m.timeline(["Pasta night,", "your way:"], [
    S("0199", ["Brami protein pasta"], upto=0.6),
    ("IMG_0197.MOV", ["Sauz Brown Butter Alfredo"], {"speed": 0.35}),
    S("0200", ["Dan-O's Original", "seasoning"]),
    S("0201", ["Dan-O's Italian-O"])],
    B, seg_dur=3.0, end=("IMG_0197.MOV", ["Boil. Pour. Sprinkle.", "Accept compliments."], {"speed": 0.3, "z": 0.12})),
}

if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if a != "--b"] or list(JOBS)
    for n in names:
        m.build(n, *JOBS[n])
