"""Daily multi-product Story, Dec 23 2026: "couch week" grid for the days after Christmas, Amazon "Trending Gifts She'll Actually Use" (Idea List 824J9OPRGFVM, TRENDLIST keyword, photos in src/tl16 from the list page).
Auto-publish, 'link in bio' on image (no link sticker). No prices (Amazon blocked in the browser).
Neck wrap photo is cropped so no faces show.
Safe margins (Dec 2 rule): text >=130px from sides, >=280 from top, nothing below y=1560."""
import subprocess, pathlib
from PIL import Image
from make_bf_stories import FONTS, BOW, BASE_CSS, EDGE

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "daily-story"
SRC = ROOT / "src" / "tl16"

GRID = [("eye", "Heated eye mask"), ("light", "Neck reading light"), ("wrap_c", "Heated neck wrap"),
        ("warmer", "Candle warmer lamp"), ("steam", "Shower steamers"), ("owala", "Owala FreeSip")]

Image.open(SRC / "wrap.jpg").crop((14, 200, 307, 493)).save(SRC / "wrap_c.jpg", quality=95)

def story():
    tiles = "".join(f'<div class="tile"><div class="ph"><img src="{(SRC/(f+".jpg")).as_uri()}"></div>'
                    f'<div class="lbl">{n}</div></div>' for f, n in GRID)
    return f"""<html><head><meta charset="utf-8">{FONTS}<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&display=swap" rel="stylesheet"><style>{BASE_CSS}
body{{background:#2f4a3a}}
.bow{{position:absolute;top:150px;left:0;width:1080px}}
.top{{position:absolute;top:290px;left:130px;width:820px;text-align:center}}
h1{{font-family:'DM Serif Display',serif;color:#fffaf0;font-size:92px;line-height:1.0;letter-spacing:-1px;margin:0}}
h1 i{{color:#f2c9bd}}
.sub{{color:#fffaf0;font-size:32px;font-weight:700;margin-top:16px}}
.grid{{position:absolute;top:610px;left:120px;width:840px;box-sizing:border-box;background:rgba(255,255,255,.18);border-radius:36px;
 padding:24px 18px 20px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px 14px}}
.tile{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.ph{{width:250px;height:250px;background:#fff;border-radius:26px;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.ph img{{max-width:88%;max-height:88%;object-fit:contain}}
.lbl{{color:#fffaf0;font-size:24px;font-weight:700;text-align:center}}
.cta{{position:absolute;top:1300px;left:130px;width:820px;text-align:center}}
.tw{{font-family:'Courier Prime',monospace;font-weight:700;background:#b8323a;color:#fff;font-size:40px;padding:10px 22px;display:inline-block;line-height:1.25}}
.paid2{{position:absolute;top:1450px;left:130px;width:820px;text-align:center;font-family:'DM Serif Display',serif;color:#fffaf0;font-size:28px}}
</style></head><body>
<div class="bow">{BOW.format(w=230, c='#fffaf0')}</div>
<div class="top"><h1>The couch week<br><i>starter kit.</i></h1>
<div class="sub">(None of it has to arrive by Friday. Relax.)</div></div>
<div class="grid">{tiles}</div>
<div class="cta"><span class="tw">Reply TRENDLIST for the list</span><br><span class="tw" style="margin-top:12px;font-size:32px">or link in bio &rarr; Amazon</span></div>
<div class="paid2">Paid link · #ad As an Amazon Associate I earn from qualifying purchases.</div>
</body></html>"""

if __name__ == "__main__":
    page = OUT / "2026-12-23-couchweek-grid.html"
    page.write_text(story(), encoding="utf-8")
    png = OUT / "2026-12-23-couchweek-grid.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={png.as_posix()}", page.as_uri()], check=True,
                   capture_output=True)
    print(png)
