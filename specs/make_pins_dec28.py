"""Dec 28 2026 daily pins: 5-minute resets tip pin (new color kit). superskills-pin.mp4 = first 5.2s of jan-remakes/screenfree-superskills_ttm.mp4."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
ROOT = G.C.ROOT; OUT = ROOT/"posts"/"pins-dec28"; OUT.mkdir(parents=True, exist_ok=True)
F = '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@600&display=swap" rel="stylesheet">'
TIPS = ["clear one counter. the whole kitchen looks clean", "one drawer a day. start with the scary one",
        "a basket on the stairs. it goes up once a day", "a lazy susan in the pantry. meet your 4 paprikas", "light a candle. people assume you cleaned"]
rows = "".join(f'<div style="margin:0 0 20px;padding-left:52px;text-indent:-52px"><span style="display:inline-block;width:52px;text-indent:0;color:#6E1423">{i+1}.</span>{t}</div>' for i, t in enumerate(TIPS))
body = F + ('<div style="position:absolute;top:110px;left:0;width:1000px;text-align:center"><div style="display:inline-block;background:#6E1423;color:#FBF6EE;'
  'font:500 72px Lora;line-height:1.15;letter-spacing:-1px;padding:20px 38px 28px">5-minute resets<br>for a messy house</div></div>'
  '<div style="position:absolute;top:800px;left:95px;width:810px;box-sizing:border-box;background:#FBF6EE;border-radius:34px;padding:42px 44px 24px;color:#2A1F1B;'
  f'font:600 40px \'DM Sans\';line-height:1.22">{rows}</div>')
t = G.png("pin_reset", body)
subprocess.run(["ffmpeg","-v","error","-y","-ss","2","-i",str(ROOT.parent/"amzvid/stock/ny/39121933.mp4"),"-i",str(t),"-filter_complex",
  "[0]scale=1000:1500:force_original_aspect_ratio=increase,crop=1000:1500:(iw-1000)/2:0[a];[1]crop=1000:1500:0:0[b];[a][b]overlay","-frames:v","1","-q:v","2",str(OUT/"resets-pin.jpg")], check=True)
t.unlink()
