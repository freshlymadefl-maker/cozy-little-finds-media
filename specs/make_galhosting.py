"""Dec 29 2026: Galentine's hosting hacks list reel -> The Fun One. Light cream card (no dark panel), cherry/pink kit, doodles.
All 5 tips are from the book's Galentine's chapter (content_parties.py). None repeat make_hostinghacks.py. Each clip once."""
import sys, pathlib, subprocess, base64, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"gal2"; BK = ROOT.parent/"amazon-kdp-party-book"
OUT = ROOT/"posts"/"valentine"
TIPS = ["frozen raspberries double as ice cubes. pretty ones", "close the doors to the rooms you didn’t clean",
        "brie in the oven 20 minutes before. act like it was nothing",
        "hand everyone a drink and a secret mission. explain nothing",
        "make 24 chocolate strawberries. hide 4 for yourself"]
CLIPS = [("38502130",0.5,4.7),("34910156",0.2,3.3),("5380056",0.5,4.5),("38502132",1.0,4.0)]
T1 = sum(c[2] for c in CLIPS[:3]); T = T1 + CLIPS[3][2]
def pngs():
    items = "".join(f'<div style="display:flex;margin:0 0 24px"><span style="color:#6E1423;font-weight:800;width:56px;flex:none">{i+1}.</span><span>{t}</span></div>' for i, t in enumerate(TIPS))
    a = f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;padding:44px 40px 22px;box-sizing:border-box;border-radius:30px;background:rgba(251,246,238,.93);color:#2A1F1B">
      <div style="font:600 68px 'Playfair Display';line-height:1.03;letter-spacing:-2px;text-align:center;color:#6E1423;margin-bottom:14px">galentine’s<br>hosting hacks</div>
      <div style="font:italic 500 40px 'Playfair Display';text-align:center;margin-bottom:38px">from the friend who always hosts</div>
      <div style="font:600 42px Montserrat;line-height:1.22">{items}</div></div>'''
    im = Image.open(BK/"cover_front_v3.png").convert("RGB"); im.thumbnail((1000,1400)); b = io.BytesIO(); im.save(b,"JPEG",quality=92)
    cov = base64.b64encode(b.getvalue()).decode()
    e = f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;text-align:center;color:#2A1F1B">
      <div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:16px 34px 22px;font:600 60px 'Playfair Display';letter-spacing:-1.5px;border-radius:14px">all 5 are from this book</div>
      <img src="data:image/jpeg;base64,{cov}" style="width:510px;display:block;margin:30px auto 30px;box-shadow:0 10px 30px rgba(80,20,35,.28)">
      <div style="display:inline-block;background:#FBF6EE;padding:16px 28px;border-radius:14px;font:700 38px Montserrat">30 recipes, 40+ games, 150+ cards<br><span style="color:#6E1423">on Amazon, with Prime</span></div><br>
      <div style="display:inline-block;margin-top:20px;background:#6E1423;color:#FBF6EE;padding:18px 34px;border-radius:14px;font:700 44px Montserrat">comment FUNBOOK</div></div>'''
    with ThreadPoolExecutor(2) as x: return list(x.map(lambda z: G.png(*z), [("gh_tips",a),("gh_end",e)]))
def build():
    t, e = pngs(); ins = []; p = []
    for i,(f,ss,n) in enumerate(CLIPS):
        ins += ["-ss",str(ss),"-t",str(n+.3),"-i",str(ST/f"{f}.mp4")]
        p.append(f"[{i}:v]fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,trim=duration={n},setpts=PTS-STARTPTS,scale=w='trunc(1120*(1+0.04*t/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
    d1 = M.doodle(OUT/"_g1.png","red",4,thick=.13,seed=7); d2 = M.doodle(OUT/"_g2.png","red",3,thick=.16,seed=5)
    ins += ["-i",str(t),"-i",str(e)]
    for d in (d1,d2): ins += ["-loop","1","-framerate","30","-t",str(T),"-i",str(d)]
    ins += ["-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    MARKS = [(6,190,945,295,0,0,T1),(7,110,150,H_CARD,1,0,T1),(6,170,865,470,0,T1,99),(7,110,185,1300,1,T1,99)]
    fc = ";".join(p)+f";[c0][c1][c2][c3]concat=n=4:v=1:a=0[v];[v][4:v]overlay=0:0:enable='lt(t,{T1})'[x];[x][5:v]overlay=0:0:enable='gte(t,{T1})'[m0];[6:v]split=2[s6_0][s6_1];[7:v]split=2[s7_0][s7_1]"
    k = {6:0,7:0}
    for i,(inp,z,x,y,ph,t0,t1) in enumerate(MARKS):
        fc += f";[s{inp}_{k[inp]}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}:enable='gte(t,{t0})*lt(t,{t1})'[m{i+1}]"; k[inp] += 1
    fc += ";[m4]format=yuv420p[o]"; out = OUT/"galhosting.mp4"
    run = lambda *a: subprocess.run(["ffmpeg","-v","error","-y",*a],check=True)
    run(*ins,"-filter_complex",fc,"-map","[o]","-map","8:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-movflags","+faststart",str(out))
    run("-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"galhosting-fb.mp4"))
    run("-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"galhosting_cover.jpg"))
    for x in (t,e,d1,d2): pathlib.Path(x).unlink()
    print(T)
H_CARD = 1235
if __name__ == "__main__": build()
