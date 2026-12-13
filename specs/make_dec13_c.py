"""Dec 13 2026 batch 3: leftover themes from the owner's Target clips (see make_dec13_b.py)."""
import sys
sys.argv.append("--b")
import make_dec13_b as b
m, S, B = b.m, b.S, b.B

MONT = ["0158", "0147", "0129", "0133", "0160", "0165", "0177", "0202", "0213", "0140", "0123", "0168", "0228", "0184", "0155", "0174"]
JOBS = {
 "teengifts": m.timeline(["Gifts teen boys", "actually open first"], [
    S("0198", ["Camo Xbox controller"], ss=0.3),
    S("0216", ["Pit Viper sunglasses"], ss=0.2),
    S("0209", ["Paco Rabanne", "1 Million Elixir"], ss=9.0),
    S("0208", ["Carolina Herrera", "Bad Boy cologne"]),
    S("0212", ["Versace Eros Flame"]),
    S("0206", ["I Funny by", "James Patterson"], ss=4.0)],
    B, seg_dur=3.0, end=S("0209", ["He'll smell like", "a department store.", "Worth it."], ss=11.0, z=0.12)),
 "wrap2": m.timeline(["Gift wrap that does", "the work for you"], [
    S("0151", ["Wondershop ribbon"]),
    S("0152", ["Plaid + gold ribbon"]),
    S("0155", ["Curly bows"]),
    S("0157", ["Merry gift bag"])],
    B, seg_dur=3.0, end=S("0155", ["Wrapped at 11pm.", "Looks like noon."], z=0.12)),
 "meyers": m.timeline(["Mrs. Meyer's holiday", "scents are back"], [
    S("0184", ["Snowdrop dish soap"]),
    S("0185", ["Gingerbread hand soap"])],
    B, seg_dur=3.4, end=S("0185", ["Kitchen smells like", "I baked. I didn't."], z=0.12)),
 "grownupstuff": m.timeline(["Stocking stuffers", "for the grown-ups"], [
    S("0228", ["Percy Pig gummies"]),
    S("0231", ["Chomps beef sticks"], ss=0.5),
    S("0233", ["Unreal chocolate pretzels"]),
    S("0236", ["David protein bar"]),
    S("0166", ["Chunk Nibbles", "toffee clusters"])],
    B, seg_dur=3.0, end=S("0230", ["When in doubt:", "gift card."], ss=1.0, z=0.12)),
 "beautylittle": m.timeline(["Little beauty gifts", "she'll actually use"], [
    S("0186", ["Pearl headband"], ss=0.5),
    S("0187", ["NYX Duck Plump", "lip gloss"], ss=8.0),
    S("0188", ["Mixik matcha mist"], ss=2.0),
    S("0217", ["Haeze perfume"]),
    S("0227", ["BYOMA moisturizer"])],
    B, seg_dur=3.0, end=S("0186", ["Hair: done.", "Gift: also done."], ss=3.0, z=0.12)),
 "hosting2": m.timeline(["Holiday hosting,", "the lazy way"], [
    S("0176", ["Christmas plates", "+ napkins"]),
    S("0167", ["Hickory Farms", "cheese + sausage set"]),
    S("0181", ["Candy jar with a bow"]),
    S("0171", ["Hot drink bomb"]),
    S("0195", ["Incohearent", "holiday party game"], ss=1.0)],
    B, seg_dur=3.0, end=S("0176", ["No dishes.", "Big win."], z=0.12)),
 "manners": m.timeline(["The teen stocking stuffer", "that's secretly a lesson"], [
    S("0183", ["52 Modern Manners", "for Today's Teens"], ss=0.6),
    S("0183", ["Actual page:", "\"Don't share", "hurtful things.\""], ss=10.5),
    S("0182", ["\"Keep private", "information private.\""], ss=5.0)],
    B, seg_dur=3.4, end=S("0183", ["He'll roll his eyes.", "He'll read it anyway."], ss=13.0, z=0.12)),
 "allofthese": m.timeline(["If it saves you time:", "I took all of these", "at Target today"],
    [S(c, None, speed=1.0) for c in MONT], B, seg_dur=1.0,
    end=S("0158", ["Save this for", "your Target run"], speed=1.0, z=0.1)),
}

if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if a != "--b"] or list(JOBS):
        m.build(n, *JOBS[n])
