"""Dec 29 2026 daily pins: no-candy class valentines tips (Etsy 4650391870), Galentine's list video (galpals reel, pin ending instead of 'comment'), Target 2027 planner."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from make_pins_sleep_parts import F, label, tag
from PIL import Image, ImageOps
ROOT = G.C.ROOT; OUT = ROOT/"posts"/"pins-dec29"; OUT.mkdir(parents=True, exist_ok=True); ST = ROOT.parent/"amzvid/stock"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)], check=True)
def pin(name, clip, ss, body):
    b = OUT/"_b.png"; run("-ss",ss,"-i",ST/f"{clip}.mp4","-frames:v","1",b); bg = ImageOps.fit(Image.open(b).convert("RGB"),(1000,1500),Image.LANCZOS); b.unlink()
    t = G.png("p_"+name, F+body); o = Image.open(t).convert("RGBA").crop((0,0,1000,1500)); o.load(); bg.paste(o,(0,0),o); bg.save(OUT/f"{name}.jpg",quality=93); t.unlink()
TIPS = ["bubbles: &ldquo;you blow me away&rdquo;", "a pencil: &ldquo;just the write friend&rdquo;", "play dough: &ldquo;dough you know you&rsquo;re great?&rdquo;", "an eraser: &ldquo;everyone makes mistakes, you&rsquo;re not one&rdquo;"]
rows = "".join(f'<div style="margin:0 0 16px;padding-left:50px;text-indent:-50px"><span style="display:inline-block;width:50px;text-indent:0;color:#6E1423">{i+1}.</span>{t}</div>' for i,t in enumerate(TIPS))
page = (ROOT.parent/"etsy-packs/classparty/_assets/p003.png").as_uri()
pin("classvalentines", "val/5874142", 1, label("no-candy valentines<br>for the whole class", 100, "#6E1423", "#FBF6EE", 70)
  + f'<div style="position:absolute;top:330px;left:240px;width:520px;height:620px;overflow:hidden;background:#fff;transform:rotate(-3deg);box-shadow:0 20px 44px rgba(60,20,30,.35)"><img src="{page}" style="width:520px"></div>'
  + f'<div style="position:absolute;top:925px;left:95px;width:810px;box-sizing:border-box;background:#FBF6EE;border-radius:34px;padding:34px 40px 20px;color:#2A1F1B;font:600 38px \'DM Sans\';line-height:1.2">{rows}</div>'
  + tag("tap for the printable tags &rarr;", 1325, "#F4EDB4"))
plan = (ROOT/"src/target/dec27/plan1.jpg").as_uri()
pin("planner", "calm/8604914", 1, label("a 2027 planner<br>for my last brain cell", 110, "#B4C9D3", "#2A1F1B", 72)
  + f'<div style="position:absolute;top:410px;left:140px;width:720px;height:800px;background:#fff;border-radius:34px;transform:rotate(3deg);box-shadow:0 24px 54px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center"><img src="{plan}" style="width:700px"></div>'
  + tag("tap to see it at Target &rarr;", 1270)
  + '<div style="position:absolute;top:1375px;left:0;width:1000px;text-align:center"><span style="background:#2A1F1B;color:#FBF6EE;font:600 30px \'DM Sans\';padding:8px 20px 10px;border-radius:30px">#TargetPartner</span></div>')
FT = '<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@800&family=Libre+Baskerville:ital@1&display=swap" rel="stylesheet">'
e = G.png("end", FT+'<div style="position:absolute;top:820px;left:120px;right:120px;text-align:center;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)"><div style="font:italic 400 54px \'Libre Baskerville\';margin-bottom:46px">fine, I&rsquo;ll share</div>'
  '<div style="font:800 120px \'League Spartan\';line-height:1.02">THE WHOLE<br>LIST IS<br>LINKED</div><div style="font:italic 400 46px \'Libre Baskerville\';margin-top:46px">tap for my Amazon list &rarr;</div></div>')
T = 14.0; V = ROOT/"posts/valentine/galpals-fb.mp4"
run("-i",V,"-ss",.5,"-t",3.8,"-i",ST/"gal/34317039.mp4","-i",e,"-filter_complex",
  "[0:v]trim=0:10.4,setpts=PTS-STARTPTS,setsar=1,fps=30[a];[1:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.6,setpts=PTS-STARTPTS[b];[b][2:v]overlay=0:0,format=yuv420p[c];[a][c]concat=n=2:v=1:a=0[o]",
  "-map","[o]","-map","0:a","-t",T,"-c:v","libx264","-preset","fast","-crf",20,"-c:a","aac","-movflags","+faststart",OUT/"galentines-pin.mp4"); pathlib.Path(e).unlink()
