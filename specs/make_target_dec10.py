"""Club Target Dec 10 2026 (owner: 'Yes, build them').
hosting-reel   -> 15s7 IG Reel/Post Holiday Hosting Made Easy (#TargetHolidayHosting)  format: Bullseye's Playground under-$5 price pops
wellness-reel  -> 15s1 IG Reel/Post Gifts That Keep Them Moving (#TargetWellnessGifts) format: POV hook
storefront-story -> tjv SHARE: Your Storefront link (story)                              format: storefront scroll w/ link
Reuses the Scene/render helpers from make_target_dec9_stories (Montserrat, target_tags pill). Products differ from the Dec 10 stories."""
import pathlib, subprocess, sys
from PIL import Image, ImageChops
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_target_dec9_stories as S
from make_target_dec9_stories import Scene, text, pill, render, RED, CREAM, NAVY
from target_tags import draw_tags

SRC = S.SRC


def trim(name, pad=40):
    im = Image.open(SRC / f"{name}.jpg").convert("RGB"); bg = Image.new("RGB", im.size, (255, 255, 255))
    box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if box:
        l, t, r, b = box; im = im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))
    im.save(SRC / f"{name}_t.jpg", quality=92); return f"{name}_t"


def hosting():
    T = "#TargetPartner #ClubTarget #TargetHolidayHosting"; sc = []
    items = [(trim("snacktray"), "4pc snack tray", "$5"), (trim("bow"), "the serveware bow platter", "$5"),
             (trim("disco"), "mini disco ball ornaments", "$3"), (trim("santamug"), "Santa milk + cookies mugs", "$3")]
    s = Scene(RED, 1.8); text(s.d, "hosting this year?", 620, 88); text(s.d, "everything here is $5 or less", 740, 52, w=700); sc.append(s)
    for img, name, price in items:
        s = Scene((255, 255, 255), 2.0); s.put(img, (110, 470), (860, 860))
        pill(s.d, price, 540, 360, 120); text(s.d, name, 1390, 52, fill=(30, 30, 30), shadow=False, w=700); sc.append(s)
    s = Scene(RED, 2.4); text(s.d, "the $5 section is", 640, 84); text(s.d, "carrying my party", 750, 84); sc.append(s)
    return render("hosting-reel", sc, T)


def wellness():
    T = "#TargetPartner #ClubTarget #TargetWellnessGifts"; sc = []; INK = (20, 30, 40); ICE = (226, 236, 240)
    s = Scene(ICE, 2.0); text(s.d, "POV: she said", 600, 86, fill=INK, shadow=False); text(s.d, "'new year, new me'", 710, 86, fill=INK, shadow=False)
    text(s.d, "(again)", 830, 60, fill=(120, 130, 140), shadow=False, w=600); sc.append(s)
    for img, top, name, price in ((trim("vest"), "make it official", "Blogilates 10 lb weighted vest", "$34.99"),
                                  ("roller", "for the 'I'm sore' era", "All In Motion travel foam roller", "$15"),
                                  ("plush_a", "and leggings warm enough", "All In Motion super plush leggings", "$35")):
        s = Scene(ICE, 2.4); s.put(img, (140, 520), (800, 820)); text(s.d, top, 330, 70, fill=INK, shadow=False)
        text(s.d, name, 1395, 44, fill=INK, shadow=False, w=700); pill(s.d, price, 860, 560, 52); sc.append(s)
    s = Scene(INK, 2.4); text(s.d, "she'll actually use", 660, 80); text(s.d, "all three", 770, 80); sc.append(s)
    return render("wellness-reel", sc, T)


def storefront(shot):
    """story: scroll of the real storefront page (headless Edge screenshot) + link"""
    T = "#TargetPartner #ClubTarget"; tmp = S.TMP; tmp.mkdir(exist_ok=True)
    im = Image.open(shot).convert("RGB"); im = im.crop((0, 0, 1080, min(im.height, 6500))); tall = tmp / "tall.png"; im.save(tall)
    travel = im.height - 1920; hold, scroll = 2.0, 7.5
    expr = f"if(lt(t,{hold}),0,min({travel},({travel})*(t-{hold})/{scroll}))"
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); from PIL import ImageDraw; d = ImageDraw.Draw(ov)
    pill(d, "my Target storefront", 540, 330, 60, bg=(204, 0, 0)); pill(d, "every find, one link", 540, 440, 44, bg=(20, 20, 20))
    draw_tags(ov, T, y=1560); draw_tags(ov, "club.target.com/a/cozy.little.finds", y=1640, size=30)
    draw_tags(ov, "or tap 'Shop Target Deals' in my bio", y=1710, size=28)
    op = tmp / "ov.png"; ov.save(op); out = S.OUT / "storefront-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(hold + scroll + 1.0), "-i", str(tall), "-i", str(op),
                    "-filter_complex", f"[0]crop=1080:1920:0:'{expr}'[c];[c][1]overlay=0:0,format=yuv420p", "-c:v", "libx264", "-crf", "19",
                    "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); return out


if __name__ == "__main__":
    a = sys.argv[1:] or ["hosting", "wellness"]
    for k in a:
        print(storefront(sys.argv[2]) if k == "storefront" else globals()[k]())
