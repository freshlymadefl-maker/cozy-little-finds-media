"""Link-sticker Stories on REAL Pexels photos (owner, Dec 28 2026: no illustrated patterns, no people or faces).
Short facts in black boxes; y 830-1110 stays empty because Meta's link sticker lands dead center.
Use: python specs/photo_story.py out-name photo.jpg|pexelsID amazon|target|own "line 1" "line 2" ["line 3"] -- "line under the sticker" """
import sys, pathlib, base64, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image
OUT = G.C.ROOT/"posts"/"stories"
def make(name, photo, disc, top, under):
    p = pathlib.Path(photo)
    if photo.isdigit():
        p = OUT/f"_{photo}.jpg"
        subprocess.run(["curl","-sL","-A","Mozilla/5.0","-o",str(p),f"https://images.pexels.com/photos/{photo}/pexels-photo-{photo}.jpeg?auto=compress&cs=tinysrgb&w=2000"], check=True)
    im = Image.open(p).convert("RGB"); k = max(1080/im.width, 1920/im.height)
    im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS); x, y = (im.width-1080)//2, (im.height-1920)//2
    im = im.crop((x, y, x+1080, y+1920))
    if photo.isdigit(): p.unlink()
    box = lambda t, y: f'<div style="position:absolute;left:130px;top:{y}px;background:#111;color:#fff;font:700 62px Inter,Arial;letter-spacing:-1.5px;padding:18px 28px 20px;border-radius:14px;white-space:nowrap">{t}</div>'
    d = {"amazon":"#ad","target":"#TargetPartner","own":""}[disc]
    h = G.C.FONT + "".join(box(t, 694-128*(len(top)-1-i)) for i, t in enumerate(top)) + box(under, 1130)
    # Club Target rule: the tag must be easy to see and near the link; Amazon's stays lower and lighter
    ty, op = (1268, .66) if disc == "target" else (1470, .38)
    h += f'<div style="position:absolute;left:130px;top:{ty}px;background:rgba(20,14,12,{op});color:#fff;font:600 28px Inter,Arial;padding:7px 16px 8px;border-radius:30px">{d}</div>'
    if not d: h = h[:h.rindex('<div style="position:absolute;left:130px')]
    t = G.png("ps", h); ov = Image.open(t).convert("RGBA"); im.paste(ov, (0,0), ov); ov.close(); pathlib.Path(t).unlink()
    out = OUT/f"{name}.jpg"; im.save(out, quality=92); print(out)
if __name__ == "__main__":
    a = sys.argv[1:]; k = a.index("--"); make(a[0], a[1], a[2], a[3:k], a[k+1])
