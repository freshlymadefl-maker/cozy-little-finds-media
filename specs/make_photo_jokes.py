"""Dec 28 2026: text jokes on a real photo with a small white box (the Dec 31 sequin look the owner called GREAT). Never plain white again.
1080x1350. Pexels photos, no people. Use: python specs/make_photo_jokes.py"""
import sys, pathlib, subprocess, io
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image, ImageOps
OUT = G.C.ROOT/"posts"/"photo-jokes"; OUT.mkdir(parents=True, exist_ok=True)
J = {  # name: (pexels id, crop centering, lines, box top)
 "cheese": ("11406466", (.5,.5), ["dec 28. cheese for breakfast,","cheese for lunch and","&lsquo;a little snack.&rsquo;","no further questions."], 500),
 "pajamas": ("18267776", (.5,.6), ["new year, same me.","better pajamas though."], 150),
 "return": ("30569741", (.6,.6), ["went to return one sweater.","came home with two.","that&rsquo;s called balance."], 250),
 "candles": ("7260249", (.5,.4), ["my resolution: buy fewer candles.","me, holding three candles:","starting tomorrow."], 1010),
 "nospend": ("14275561", (.5,.5), ["no-spend january is going great.","everything is in the cart","for february me."], 960),
 "reset": ("6633533", (.5,.5), ["january 3. i have said","the word &lsquo;reset&rsquo; eleven times.","nothing has been reset."], 170),
}
def make(k):
    ph, cen, lines, top = J[k]; raw = subprocess.run(["curl","-sL","-A","Mozilla/5.0",f"https://images.pexels.com/photos/{ph}/pexels-photo-{ph}.jpeg?auto=compress&cs=tinysrgb&w=1800"], capture_output=True, check=True).stdout
    im = ImageOps.fit(Image.open(io.BytesIO(raw)).convert("RGB"), (1080,1350), Image.LANCZOS, centering=cen)
    h = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600&display=block" rel="stylesheet">'
         f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:#fff;color:#141414;font:600 48px/1.32 Inter;letter-spacing:-1.2px;padding:34px 46px 38px;box-shadow:0 10px 30px rgba(0,0,0,.18)">{"<br>".join(lines)}</div></div>')
    p = G.png("pj_"+k, h); ov = Image.open(p).convert("RGBA").crop((0,0,1080,1350)); im.paste(ov,(0,0),ov); ov.close(); pathlib.Path(p).unlink(); im.save(OUT/f"{k}.jpg", quality=93)
if __name__ == "__main__":
    for k in sys.argv[1:] or J: make(k)
    s = Image.new("RGB",(len(J)*440,540),"white")
    for i,k in enumerate(J): s.paste(Image.open(OUT/f"{k}.jpg").resize((432,540)),(i*440,0))
    s.save(OUT/"_sheet.jpg")
