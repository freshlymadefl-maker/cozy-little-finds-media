"""Daily multi-product Story, Dec 1 2026: Amazon kids list grid (auto-publish, Reply KIDLIST).
No prices (not verified live). Template: make_bf_stories.grid_story()."""
import subprocess, pathlib
from make_bf_stories import FONTS, BOW, BASE_CSS, EDGE

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "daily-story"
SRC = ROOT / "src" / "kids"

GRID = [("beyblade", "Beyblade X"), ("lego", "LEGO Bluey"), ("magna", "Magna-Tiles"),
        ("needoh", "NeeDoh bear"), ("pokemon", "Pokemon box"), ("tonies", "Toniebox"),
        ("yoto", "Yoto Mini"), ("grinch", "Squishmallow"), ("crayola", "art case")]

def story():
    tiles = "".join(f'<div class="tile"><div class="ph"><img src="{(SRC/(f+".jpg")).as_uri()}"></div>'
                    f'<div class="lbl">{n}</div></div>' for f, n in GRID)
    return f"""<html><head>{FONTS}<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&display=swap" rel="stylesheet"><style>{BASE_CSS}
body{{background:#b8323a}}
h1{{font-family:'DM Serif Display',serif;color:#fff;font-size:120px;line-height:.98;text-align:center;letter-spacing:-2px;margin-top:4px}}
h1 i{{color:#fbecc9}}
.sub{{text-align:center;color:#fff;font-size:34px;font-weight:700;margin-top:14px}}
.grid{{margin:40px 40px 0;background:rgba(0,0,0,.09);border-radius:40px;padding:26px 20px 22px;
 display:grid;grid-template-columns:repeat(3,1fr);gap:22px 14px}}
.tile{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.ph{{width:276px;height:276px;background:#fff;border-radius:28px;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.ph img{{max-width:90%;max-height:90%;object-fit:contain}}
.lbl{{color:#fff;font-size:27px;font-weight:700}}
.tw{{font-family:'Courier Prime',monospace;font-weight:700;background:#fff;color:#1d1d1d;font-size:42px;padding:10px 22px;display:inline-block}}
.cta{{text-align:center;margin-top:34px}}
</style></head><body>
<div style="padding-top:70px">{BOW.format(w=280, c='#f4ebdd')}</div>
<h1>What the kids<br><i>actually</i> asked for</h1>
<div class="sub">translated from 47 voice memos and one very long note</div>
<div class="grid">{tiles}</div>
<div class="cta"><span class="tw">Reply KIDLIST for the list</span></div>
<div class="paid" style="left:0;width:1080px;text-align:center;bottom:42px;font-size:30px">#ad As an Amazon Associate I earn from qualifying purchases.</div>
</body></html>"""

if __name__ == "__main__":
    page = OUT / "2026-12-01-kids-grid.html"
    page.write_text(story(), encoding="utf-8")
    png = OUT / "2026-12-01-kids-grid.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={png.as_posix()}", page.as_uri()], check=True,
                   capture_output=True)
    print(png)
