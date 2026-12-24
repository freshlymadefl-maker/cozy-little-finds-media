"""Dec 24 2026: owner wants the parked avatar memes scheduled. Same yellow bold look, text >=115px from every edge."""
import subprocess, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_avatar_memes2 as A
OUT = A.ROOT / "posts" / "undraft"; OUT.mkdir(parents=True, exist_ok=True)
N = "d02 b09 f02 f04 h_citylights b13 b03 b12 g03 j_elevator h_pizza h_carflowers i_car i_pasta i_mirrorkiss b08 h_brunch i_peonies j_nails k_takeout l_bench l_laundry l_breakfast j_keys".split()
J = {n: A.M[n] for n in N}; J["b09"] = ("Shopping for everyone<br>else is exhausting.<br>Cake is medically<br>necessary.", "bottom"); J["wrap"] = ("Me: I'll wrap early<br>this year<br>Also me, Dec 24, 11pm:", "bottom")
def go(n):
    t, w = J[n]
    h = A.html((A.ROOT/'src'/'avatar'/f'{n}.png').as_uri(), t, w).replace("bottom:70px","bottom:118px").replace("top:60px","top:112px").replace("left:40px;right:40px","left:112px;right:112px;white-space:nowrap").replace("font-size:72px","font-size:%dpx" % (60 if max(len(x) for x in t.split("<br>"))>21 else 68)).replace("height:46%","height:52%")
    p = OUT/f"{n}.html"; p.write_text(h, encoding="utf-8")
    subprocess.run([A.EDGE,"--headless=new","--disable-gpu","--hide-scrollbars",f"--user-data-dir={(OUT/('ud_'+n)).as_posix()}","--window-size=1080,1350","--virtual-time-budget=5000",f"--screenshot={(OUT/f'{n}.png').as_posix()}",p.as_uri()],check=True,capture_output=True)
with ThreadPoolExecutor(5) as ex: list(ex.map(go, J))
p = OUT/"nospend.html"
p.write_text("""<html><style>body{margin:0;width:1080px;height:1350px;background:#fbfaf8;display:flex;align-items:center;font-family:'Segoe UI';font-size:60px;line-height:1.35;color:#111}div{margin:0 130px}</style><body><div>me: i'm doing a no-spend january<br><br>also me, by january 6th: adding things to my cart "for february me"</div></body></html>""",encoding="utf-8")
subprocess.run([A.EDGE,"--headless=new","--disable-gpu","--hide-scrollbars",f"--user-data-dir={(OUT/'ud_x').as_posix()}","--window-size=1080,1350",f"--screenshot={(OUT/'nospend.png').as_posix()}",p.as_uri()],check=True,capture_output=True)
