"""Dec 3 2026 December repeat cleanup: fresh ShopMy 'Morning find' posts replace drafted Amazon repeats (7:30am)."""
import json
D = [  # date, img, brand, label, line, collection
 ("2026-12-05", "src/smy/hom5.jpg", "SMEG", "The kettle", "Counter jewelry. *Also boils water.*", "9614315"),
 ("2026-12-07", "src/smy/mom5.jpg", "WOLF", "The jewelry case", "Finally, the necklaces *stop tangling.*", "9614397"),
 ("2026-12-08", "src/smy/bea1.jpg", "RARE BEAUTY", "The blush", "One dot. *Seriously, one.*", "9614861"),
 ("2026-12-09", "src/smy/hos3.jpg", "MARBLE", "The cheese board", "For the cheese you will *both* eat.", "9614675"),
 ("2026-12-10", "src/smy/hom1.jpg", "LE CREUSET", "The dutch oven", "Soup season, *but make it heirloom.*", "9614315"),
 ("2026-12-14", "src/smy/bea5.jpg", "CHARLOTTE TILBURY", "The lip set", "The lip everyone *asks about.*", "9614861"),
 ("2026-12-15", "src/smy/bea4_w.jpg", "TATCHA", "The cream", "The jar that makes the shelf *look rich.*", "9614861"),
 ("2026-12-18", "src/smy/hos4.jpg", "BRIGHTLAND", "The olive oil", "Hostess gift, *upgraded.*", "9614675"),
 ("2026-12-19", "src/smy/bea6.jpg", "DYSON", "The Airwrap", "The hair tool on *every* wishlist.", "9614861"),
 ("2026-12-20", "src/smy/bea2.jpg", "GLOW RECIPE", "The serum", "Glass skin *in a pink bottle.*", "9614861"),
]
out, meta = [], []
for dt, img, eb, label, line, col in D:
    name = f"mfs-{dt[5:]}"
    out.append({"name": name, "type": "product", "n": "☕", "img": img, "fit": "contain", "eyebrow": "MORNING FIND · " + eb, "label": label, "line": line})
    meta.append({"name": name, "date": dt + "T07:30", "brand": eb.title(), "label": label, "line": line.replace("*", ""), "col": col})
json.dump(out, open("specs/morning-smy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(meta, open("specs/morning-smy-meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
