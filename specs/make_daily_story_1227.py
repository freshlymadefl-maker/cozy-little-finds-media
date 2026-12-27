"""Daily multi-product Story, Dec 27 2026: "spend your Amazon gift card" grid no. 2, "She Has Everything" (Idea List 1CVX6K987JP1W, SPOIL keyword, saved list photos).
Auto-publish, 'link in bio' on image (no link sticker). Amazon blocked in the browser: no prices, ratings or "under $25" claim.
2027 color kit (clementine/cream/lemon/ink, Lora). Safe margins: text >=130px from sides, >=280 from top, nothing below y=1560."""
import subprocess, pathlib
from make_bf_stories import EDGE

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "daily-story"
SRC = ROOT / "src"

GRID = [("bfd/cardi_c.jpg", "Barefoot Dreams cardi"), ("bf/stanley.png", "Stanley tumbler"), ("bf/blissy_w.jpg", "Blissy silk pillowcase"),
        ("bag.png", "Quilted bag"), ("earrings.png", "Pearl drops"), ("bfd/BDWCC27064_STONE_MULTI_FRONT.jpg", "Barefoot Dreams socks")]

def story():
    tiles = "".join(f'<div class="tile"><div class="ph"><img class="{"fill" if f.startswith("bfd/") else ""}" src="{(SRC/f).as_uri()}"></div>'
                    f'<div class="lbl">{n}</div></div>' for f, n in GRID)
    return f"""<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600&display=swap" rel="stylesheet"><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;background:#E99043;color:#2B2622;font-family:Lora,serif;font-weight:500;position:relative;overflow:hidden}}
.top{{position:absolute;top:300px;left:130px;width:820px;text-align:center}}
.box{{display:inline-block;background:#F3F56B;padding:22px 36px;font-size:58px;line-height:1.2}}
.sub{{font-size:34px;margin-top:22px}}
.grid{{position:absolute;top:610px;left:110px;width:860px;background:#FBF6EE;border-radius:36px;padding:26px 20px 24px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px 14px}}
.tile{{display:flex;flex-direction:column;align-items:center;gap:10px}}
.ph{{width:260px;height:260px;background:#fff;border-radius:26px;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.ph img{{max-width:90%;max-height:90%;object-fit:contain}}
.fill{{width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;object-fit:cover!important}}
.lbl{{font-size:23px;font-weight:600;text-align:center;white-space:nowrap}}
.cta{{position:absolute;top:1318px;left:130px;width:820px;text-align:center}}
.b2{{display:inline-block;background:#FBF6EE;padding:12px 26px;font-size:40px;font-weight:600}}
.s2{{font-size:32px;margin-top:14px;font-weight:600}}
.paid{{position:absolute;top:1480px;left:130px;width:820px;text-align:center;font-size:23px;font-weight:600;white-space:nowrap}}
</style></head><body>
<div class="top"><div class="box">my Amazon gift card<br>lasted two days</div>
<div class="sub">a personal best, honestly</div></div>
<div class="grid">{tiles}</div>
<div class="cta"><div class="b2">reply SPOIL for the list</div><div class="s2">or link in bio &rarr; Amazon storefront</div></div>
<div class="paid">Paid link · #ad As an Amazon Associate I earn from qualifying purchases.</div>
</body></html>"""

if __name__ == "__main__":
    page = OUT / "2026-12-27-spoil-grid.html"
    page.write_text(story(), encoding="utf-8")
    png = OUT / "2026-12-27-spoil-grid.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--virtual-time-budget=6000", f"--screenshot={png.as_posix()}", page.as_uri()], check=True, capture_output=True)
    print(png)
