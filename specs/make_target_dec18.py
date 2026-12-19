"""Club Target Dec 18 2026 evening run (standing order: build stories for open story challenges).
find       -> 0p0g IG Story Share a Target Find (#TargetFave)  format: 'the $ slippers 5k people bought' + why-fave
storefront -> tjv SHARE: Your Storefront link (fresh storefront scroll; make_target_dec10.storefront)
Auden Paris X-Band Scuff slippers TCIN 94851223 (target.com Dec 18: 5k+ bought last month, reg $18)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_target_dec9_stories as S
from make_target_dec9_stories import Scene, text, pill, render, RED, CREAM
S.SRC = S.ROOT / "src" / "target" / "dec18"
S.OUT = S.ROOT / "posts" / "target" / "dec18"; S.OUT.mkdir(parents=True, exist_ok=True); S.TMP = S.OUT / "_t"
INK = (60, 30, 20)


def find():
    T = "#TargetPartner #ClubTarget #TargetFave"; sc = []
    s = Scene(CREAM, 2.2); s.put("slipper", (140, 600), (800, 800))
    text(s.d, "5,000 people bought", 330, 74, fill=(150, 0, 0), shadow=False); text(s.d, "these last month", 430, 74, fill=(150, 0, 0), shadow=False); sc.append(s)
    s = Scene(CREAM, 2.2); s.put("slipper2", (140, 600), (800, 800))
    text(s.d, "and now I get it", 360, 74, fill=INK, shadow=False); sc.append(s)
    s = Scene(CREAM, 3.0); s.put("slipper", (140, 600), (800, 800)); pill(s.d, "under $20", 540, 400, 100)
    text(s.d, "Auden Paris X-Band Scuff slippers", 1430, 44, fill=INK, shadow=False, w=700); sc.append(s)
    s = Scene(RED, 3.2); text(s.d, "why they're my fave:", 600, 70); text(s.d, "faux fur, cloud soft,", 720, 60, w=700)
    text(s.d, "and they look cute", 805, 60, w=700); text(s.d, "with leggings", 890, 60, w=700); sc.append(s)
    return render("slipper-find", sc, T)


if __name__ == "__main__":
    k = (sys.argv[1:] or ["find"])[0]
    if k == "storefront":
        import make_target_dec10 as D; D.S.OUT = S.OUT; D.S.TMP = S.TMP; print(D.storefront(sys.argv[2]))
    else:
        print(globals()[k]())
