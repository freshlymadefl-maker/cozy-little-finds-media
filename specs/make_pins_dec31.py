"""Dec 31 2026 daily pins: Galentine's hosting hacks VIDEO (-> The Fun One, tap ending instead of 'comment'), class valentine tips (-> class party Amazon list), cozy January home (-> Cozy New Year Home list)."""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from make_pins_sleep_parts import F, label, tag
from PIL import Image, ImageOps
ROOT = G.C.ROOT; OUT = ROOT/"posts"/"pins-dec31"; OUT.mkdir(parents=True, exist_ok=True); ST = ROOT.parent/"amzvid/stock"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)], check=True)
def card(rows, top, left, width, size=38, num="#6E1423"):
    r = "".join(f'<div style="display:flex;margin:0 0 18px"><span style="color:{num};width:50px;flex:none">{i+1}.</span><span>{t}</span></div>' for i,t in enumerate(rows))
    return f'<div style="position:absolute;top:{top}px;left:{left}px;width:{width}px;box-sizing:border-box;background:#FBF6EE;border-radius:34px;padding:38px 44px 20px;color:#2A1F1B;font:600 {size}px \'DM Sans\';line-height:1.22">{r}</div>'
def pin(name, clip, ss, body):
    b = OUT/f"_{name}.png"; run("-ss",ss,"-i",ST/f"{clip}.mp4","-frames:v","1",b); bg = ImageOps.fit(Image.open(b).convert("RGB"),(1000,1500),Image.LANCZOS); b.unlink()
    t = pathlib.Path(G.png("p_"+name, F+body)); o = Image.open(t).convert("RGBA").crop((0,0,1000,1500)); o.load(); bg.paste(o,(0,0),o); bg.save(OUT/f"{name}.jpg",quality=93); t.unlink()
def video():
    e = pathlib.Path(G.png("p_end", '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700&display=swap" rel="stylesheet"><div style="position:absolute;top:1278px;left:190px;width:700px;height:104px;text-align:center;background:#6E1423;color:#FBF6EE;border-radius:14px;font:700 44px/100px Montserrat">tap for it on Amazon &rarr;</div>'))
    run("-i",ROOT/"posts/valentine/galhosting-fb.mp4","-i",e,"-filter_complex","[0:v][1:v]overlay=0:0:enable='gte(t,12.49)',format=yuv420p[o]","-map","[o]","-map","0:a","-c:v","libx264","-preset","fast","-crf","19","-c:a","copy","-movflags","+faststart",OUT/"galhosting-pin.mp4"); e.unlink()
jobs = [video,
 lambda: pin("classvalentine", "feb/5874368", 1, label("class valentines,<br>done before bedtime", 120, "#6E1423", "#FBF6EE", 76)
   + card(["get the class list first. spelling counts", "bubbles or pencils, not candy", "order extras. there is always one more kid", "five names a night, or it&rsquo;s 24 on the 13th"], 480, 110, 780, 46)
   + tag("tap for the class party list &rarr;", 1270, "#F3C3CB")),
 lambda: pin("januaryhome", "calm/9969031", 1, label("the tree is down.<br>now the house looks sad.", 130, "#F4EDB4", "#2A1F1B", 63)
   + tag("tap for the cozy fix &rarr;", 1290))]
with ThreadPoolExecutor(3) as x:
    for f in [x.submit(j) for j in jobs]: f.result()
