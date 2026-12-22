"""Daily multi-product Story, Dec 22 2026: Amazon little-gifts grid (Idea List 28EFTLVOUQR5C, LUXE keyword, photos in src/u25).
Amazon was blocked in the browser today, so saved list photos were reused; only the 5 items confirmed on the list are shown. No prices, no "under $25" claim (not verified live).
Auto-publish, 'link in bio' on image (no link sticker).
Safe margins (Dec 2 rule): text >=130px from sides, >=280 from top, nothing below y=1560."""
import subprocess, pathlib
from make_bf_stories import FONTS, BOW, BASE_CSS, EDGE

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "daily-story"
SRC = ROOT / "src" / "u25"

GRID = [("laneige", "Laneige lip mask"), ("sdj", "Sol de Janeiro mist"), ("pillow", "Satin pillowcase"),
        ("candle2", "Voluspa candle"), ("claw", "Kitsch claw clip")]

def story():
    tiles = "".join(f'<div class="tile"><div class="ph"><img src="{(SRC/(f+".jpg")).as_uri()}"></div>'
                    f'<div class="lbl">{n}</div></div>' for f, n in GRID)
    return f"""<html><head><meta charset="utf-8">{FONTS}<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&display=swap" rel="stylesheet"><style>{BASE_CSS}
body{{background:#f4ebdd}}
.bow{{position:absolute;top:150px;left:0;width:1080px}}
.top{{position:absolute;top:290px;left:130px;width:820px;text-align:center}}
h1{{font-family:'DM Serif Display',serif;color:#b8323a;font-size:86px;line-height:1.0;letter-spacing:-1.5px;white-space:nowrap;margin:0}}
h1 i{{color:#2f4a3a}}
.sub{{color:#3a2a24;font-size:32px;font-weight:700;margin-top:16px}}
.grid{{position:absolute;top:610px;left:120px;width:840px;box-sizing:border-box;background:rgba(184,50,58,.12);border-radius:36px;
 padding:24px 18px 20px;display:flex;flex-wrap:wrap;justify-content:center;gap:22px 14px}}
.tile{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.ph{{width:250px;height:250px;background:#fff;border-radius:26px;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.ph img{{width:100%;height:100%;object-fit:cover}}
.lbl{{color:#3a2a24;font-size:24px;font-weight:700;text-align:center}}
.cta{{position:absolute;top:1300px;left:130px;width:820px;text-align:center}}
.tw{{font-family:'Courier Prime',monospace;font-weight:700;background:#b8323a;color:#fffaf0;font-size:40px;padding:10px 22px;display:inline-block;line-height:1.25}}
.paid2{{position:absolute;top:1450px;left:130px;width:820px;text-align:center;font-family:'DM Serif Display',serif;color:#3a2a24;font-size:28px}}
</style></head><body>
<div class="bow">{BOW.format(w=230, c='#b8323a')}</div>
<div class="top"><h1>3 days left.<br><i>Make it look planned.</i></h1>
<div class="sub">(Check the arrives-by date. Then act natural.)</div></div>
<div class="grid">{tiles}</div>
<div class="cta"><span class="tw">Reply LUXE for the list</span><br><span class="tw" style="margin-top:12px;font-size:32px">or link in bio &rarr; Amazon</span></div>
<div class="paid2">Paid link · #ad As an Amazon Associate I earn from qualifying purchases.</div>
</body></html>"""

if __name__ == "__main__":
    page = OUT / "2026-12-22-luxe-grid.html"
    page.write_text(story(), encoding="utf-8")
    png = OUT / "2026-12-22-luxe-grid.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={png.as_posix()}", page.as_uri()], check=True,
                   capture_output=True)
    print(png)
