"""Club Target IG Story challenge (Nov 30 2026): ONE underrated Target item, fresh content (not the debut reel).
#TargetPartner on every frame; she adds the link sticker by hand (Metricool push notification)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_target_debut as D
D.ITEMS = []
def big(text):
    return D.page(f'<div class="serif" style="font-size:96px;line-height:1.05;padding:330px 70px 0">{text}</div>')
if __name__ == "__main__":
    sys.path.insert(0, str(D.ROOT / "posts" / "notes"))
    import make_cm_now_reels as R
    R.OUT = D.OUT
    f = [D.render("story-01", big('The most underrated thing<br>at Target <i>right now:</i>')),
         D.render("story-02", D.item("pillow", "Threshold faux fur pillow", "Instantly makes the couch look <i>expensive.</i>")),
         D.render("story-02b", big('Soft. Fluffy.<br><i>Goes with everything.</i>')),
         D.render("story-02c", big('Grabbed mine on a<br><i>paper towel run.</i>')),
         D.render("story-03", big('Throw two on the couch.<br><i>Thank me later.</i><br><br><span class="tw" style="font-size:44px">tap the link ↓</span>'))]
    R.reel("target-story", [x.name for x in f], (0xb3, 0x26, 0x2d), "jingle")
