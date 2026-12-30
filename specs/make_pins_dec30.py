"""Dec 30 2026 daily pins: Target $4 clear bin (TCIN 93286395, 4.44 stars) and Family Game Night 'what's inside' video with pin tap cues."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from make_pins_sleep_parts import F, label, tag
from PIL import Image
ROOT = G.C.ROOT; OUT = ROOT/"posts"/"pins-dec30"; OUT.mkdir(parents=True, exist_ok=True)
bg = Image.open(ROOT/"src/target/dec26/bin.jpg").convert("RGB").resize((1500,1500), Image.LANCZOS).crop((0,0,1000,1500))
ROWS = ["chargers for phones we don&rsquo;t own", "batteries, status unknown", "birthday candles, lightly used", "the one tiny screwdriver"]
rows = "".join(f'<div style="margin:0 0 12px">{i+1}. {t}</div>' for i,t in enumerate(ROWS))
t = G.png("p_bin", F + label("clear storage bins for<br>the drawer we don&rsquo;t open", 110, "#6E1423", "#FBF6EE", 70)
  + f'<div style="position:absolute;top:945px;left:120px;width:760px;box-sizing:border-box;background:#FBF6EE;border-radius:34px;padding:30px 44px 20px;color:#2A1F1B;font:600 38px \'DM Sans\';line-height:1.2">{rows}</div>'
  + tag("tap to see it at Target &rarr;", 1235, "#F4EDB4")
  + '<div style="position:absolute;top:1350px;left:0;width:1000px;text-align:center"><span style="background:#2A1F1B;color:#FBF6EE;font:600 30px \'DM Sans\';padding:8px 20px 10px;border-radius:30px">#TargetPartner</span></div>')
o = Image.open(t).convert("RGBA").crop((0,0,1000,1500)); o.load(); bg.paste(o,(0,0),o); bg.save(OUT/"bin.jpg", quality=93); t.unlink()
def pill(txt, y, c): return F + f'<div style="position:absolute;top:{y}px;left:0;width:1080px;text-align:center"><div style="display:inline-block;background:{c};color:#2A1F1B;font:600 50px \'DM Sans\';padding:18px 38px 22px;border-radius:46px">{txt}</div></div>'
a = G.png("a", pill("50 screen-free family games", 1590, "#F4EDB4")); b = G.png("b", pill("tap for the book on Amazon &rarr;", 1590, "#F4EDB4"))
subprocess.run(["ffmpeg","-v","error","-y","-i",str(ROOT/"posts/familygames/reel-familygames-inside-fb.mp4"),"-i",str(a),"-i",str(b),"-filter_complex",
  "[0:v][1:v]overlay=0:0:enable='lt(t,2.1)'[x];[x][2:v]overlay=0:0:enable='gte(t,12.9)',format=yuv420p[o]","-map","[o]","-map","0:a","-c:v","libx264","-crf","19","-c:a","copy","-movflags","+faststart",str(OUT/"familygames-pin.mp4")],check=True)
a.unlink(); b.unlink()
