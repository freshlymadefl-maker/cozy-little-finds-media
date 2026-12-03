"""'Guys are so much easier. Just buy him a gadget.' (Dec 3 2026) - owner's own text-thread line + her 8 Amazon picks.
Same Bloom-and-Babe format as make_husband_list.py. Product photos cropped from her phone screenshots (src/gadgets),
HOTO from hototools.com. Cover: src/dec2/whiskey.jpg. Keyword GENT."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_husband_list as h

ROOT = h.ROOT
h.OUT = ROOT / "posts" / "gadget-list"
h.OUT.mkdir(parents=True, exist_ok=True)
BG = (ROOT / "src" / "dec2" / "whiskey.jpg").as_uri()
h.BASE = h.BASE.replace(h.BG, BG)
h.BG = BG
OLD = "".join(f"<div>{l}</div>" for l in ["The", "Amazon", "List I Sent", "My", "Husband", "So He", "Stops", "Asking", "What I", "Want"])

def cover():
    lines = ["Guys Are", "So Much", "Easier.", "Just Buy", "Him A", "Gadget."]
    return (h.cover().replace(OLD, "".join(f"<div>{l}</div>" for l in lines))
            .replace("top:95px", "top:150px").replace("font-size:116px", "font-size:138px")
            .replace("swipe for the list →", "8 he'll actually use →").replace("bottom:28px", "bottom:120px").replace('<head>', '<head><meta charset="utf-8">'))

ITEMS = [
    ("gadgets/hoto_t.png", "A <i>pocket laser measure</i>. He will measure every room by Dec 26."),
    ("gadgets/fanttik_t.png", "A 53-in-1 <i>electric screwdriver</i>. Bye bye, honey-do list."),
    ("gadgets/meat_t.png", "A <i>wireless meat thermometer</i>. No more &ldquo;is it done yet?&rdquo;"),
    ("gadgets/saw_t.png", "A <i>mini chainsaw</i>. The yard never stood a chance."),
    ("gadgets/spice_t.png", "BBQ rubs, so he can say <i>&ldquo;it&rsquo;s all in the rub&rdquo;</i> all year."),
    ("gadgets/oaksip_t.png", "A charred <i>wooden bourbon glass</i>. Fancy whiskey, fancier cup."),
    ("gadgets/lighter_t.png", "A <i>lightsaber</i> lighter. Grill night, now with Jedi energy."),
    ("gadgets/blanky_t.png", "And a <i>wearable blanket</i>&hellip; that you will 100% steal."),
]

def last():
    return (h.last().replace("Send this to him (or just screenshot it).", "Screenshot it for whoever&rsquo;s shopping for him.")
            .replace("Comment SPOIL", "Comment GENT").replace('<head>', '<head><meta charset="utf-8">'))

if __name__ == "__main__":
    h.render("01-cover", cover())
    for i, (img, line) in enumerate(ITEMS, start=2):
        h.render(f"{i:02d}-item", h.item(img, line).replace('<head>', '<head><meta charset="utf-8">').replace('.card img{max-width:86%;max-height:86%;object-fit:contain}', '.card img{width:84%;height:84%;object-fit:contain}'))
    h.render("10-last", last())
    print("done")
