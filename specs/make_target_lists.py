"""Club Target carousels (Dec 1 2026), Bloom-and-Babe format, Target products only (target.com photos + live prices Dec 1).
stocking = 'IG Reel/Post | Stocking Stuffers for Less' (#TargetStockingStuffers)
foodie   = 'IG Reel/Post | Gifts for Foodies & Hosts' (#TargetFoodieGifts)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_husband_list as h

ROOT = h.ROOT
SETS = {
    "stocking": dict(cover="dec2/stocking.jpg", pos="center 72%",
                     lines=["Target", "Stocking", "Stuffers", "Under $10", "She'll", "Actually", "Use"],
                     items=[("burts", "Burt's Bees Holiday Hive set, <i>$5</i>. Lip balm + lotion for the price of a latte."),
                            ("treehut", "Tree Hut mini scrub, <i>$5</i>. Smells like vanilla frosting."),
                            ("socks", "Wondershop fair isle socks, <i>$6</i>. Peak Christmas-morning energy."),
                            ("scrunch", "Kitsch satin sleep scrunchies, <i>$7.99</i>. No more hair dents."),
                            ("lipoil", "e.l.f. Glow Reviver lip oil, <i>$9</i>. She'll lose it. Buy two.")]),
    "foodie": dict(cover="dec2/wrap.jpg", pos="center 60%",
                   lines=["The Target", "Gifts For", "The Friend", "Who Hosts", "Every", "Holiday"],
                   items=[("fishwife", "Fishwife holiday set, <i>$17.99</i>. For the friend in her tinned-fish era."),
                          ("truff", "TRUFF holiday 2-pack, <i>$18.99</i>. Fancy hot sauce is an instant host gift."),
                          ("fbj", "Fly By Jing chili crisp, <i>$10.49</i>. They'll put it on everything."),
                          ("hotones", "Hot Ones gift set + the Last Dab mini, <i>$19.99</i>. Chaos included."),
                          ("graza", "Graza Drizzle olive oil, <i>$18.99</i>. The squeeze bottle everyone wants."),
                          ("board", "Threshold sleigh cheese board, <i>$25</i>. Charcuterie, but festive.")]),
}


def build(key):
    s = SETS[key]
    h.OUT = ROOT / "posts" / "target" / key; h.OUT.mkdir(parents=True, exist_ok=True)
    bg = (ROOT / "src" / s["cover"]).as_uri()
    h.BASE = h.BASE.replace(h.BG, bg).replace("center 35%", s["pos"]); h.BG = bg
    old = "".join(f"<div>{l}</div>" for l in
                  ["The", "Amazon", "List I Sent", "My", "Husband", "So He", "Stops", "Asking", "What I", "Want"])
    new = "".join(f"<div>{l}</div>" for l in s["lines"])
    tp = '<div style="position:absolute;top:30px;left:36px;font-family:Oswald;font-weight:600;color:#fff;font-size:30px;text-shadow:0 2px 8px rgba(0,0,0,.6)">#TargetPartner</div>'
    def fix(html):
        return html.replace("<html><head>", '<html><head><meta charset="utf-8">').replace("</body>", tp + "</body>")
    h.render("01-cover", fix(h.cover().replace(old, new).replace("top:95px", "top:170px").replace("font-size:116px", "font-size:128px")))
    for i, (img, line) in enumerate(s["items"], start=2):
        html = h.item(f"target/dec1/{img}.jpg", line).replace('<div class="ad">#AD</div>', "").replace(
            ".card img{max-width:86%;max-height:86%;object-fit:contain}",
            ".card img{width:86%;height:86%;object-fit:contain;mix-blend-mode:multiply}")
        h.render(f"{i:02d}-item", fix(html))
    last = (h.last().replace("Want the whole list?", "Shop my Target picks")
            .replace("Send this to him (or just screenshot it).", "Prices checked Dec 1. They change fast.")
            .replace("Comment SPOIL for the links", "Comment BULLSEYE for the links"))
    last = last.replace("Prices checked Dec 1. They change fast.", "or tap ‘Shop Target Deals’ in my bio")
    h.render(f"{len(s['items'])+2:02d}-last", fix(last))
    for p in h.OUT.glob("*.html"): p.unlink()
    return sorted(h.OUT.glob("*.png"))


if __name__ == "__main__":
    for k in sys.argv[1:] or SETS:
        print(k, [p.name for p in build(k)])
