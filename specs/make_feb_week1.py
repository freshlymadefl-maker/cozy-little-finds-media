"""Dec 29 2026: three Valentine's reels for Feb 1-7, three different looks. Use: python specs/make_feb_week1.py dates|party|joke
dates = list card -> The Kids Are Asleep (tips are real dates in the book). party = one step per clip -> The Fun One. joke = white box, nothing for sale.
Every clip appears once, no people's faces."""
import sys, pathlib, subprocess, base64, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"; OUT = ROOT/"posts"/"valentine"; MUS = ROOT.parent/"music-incompetech"
INTER = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600&display=block" rel="stylesheet">'
def b64(im):
    im = im.convert("RGB"); im.thumbnail((1000,1400)); b = io.BytesIO(); im.save(b,"JPEG",quality=92); return base64.b64encode(b.getvalue()).decode()
def cov_dates():
    import fitz
    p = fitz.open(str(ROOT.parent/"amazon-kdp-kids-asleep"/"cover_full.pdf"))[0].get_pixmap(dpi=200); im = Image.frombytes("RGB",(p.width,p.height),p.samples)
    w, b = 1700, 25; return b64(im.crop((im.width-b-w, b, im.width-b, im.height-b)))
def cov_party(): return b64(Image.open(ROOT.parent/"amazon-kdp-party-book"/"cover_front_v3.png"))
def end(cov, head, l1, l2, cta):
    return f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;text-align:center;color:#2A1F1B">
      <div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:16px 34px 22px;font:600 58px 'Playfair Display';letter-spacing:-1.5px;border-radius:14px">{head}</div>
      <img src="data:image/jpeg;base64,{cov}" style="width:510px;display:block;margin:30px auto 30px;box-shadow:0 10px 30px rgba(80,20,35,.28)">
      <div style="display:inline-block;background:#FBF6EE;padding:16px 28px;border-radius:14px;font:700 38px/1.25 Montserrat">{l1}<br><span style="color:#6E1423">{l2}</span></div><br>
      <div style="display:inline-block;margin-top:20px;background:#6E1423;color:#FBF6EE;padding:18px 34px;border-radius:14px;font:700 44px Montserrat">comment {cta}</div></div>'''
def dates():
    tips = ["takeout in the car. the car doesn’t move", "two songs in the kitchen. no skipping mine", "one giant cookie. two spoons. no witnesses",
            "ten tiny contests. loser does the dishes", "clean out one bad drawer. weirdly romantic"]
    items = "".join(f'<div style="display:flex;margin:0 0 24px"><span style="color:#6E1423;font-weight:800;width:56px;flex:none">{i+1}.</span><span>{t}</span></div>' for i,t in enumerate(tips))
    a = f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;padding:44px 40px 22px;box-sizing:border-box;border-radius:30px;background:rgba(251,246,238,.93);color:#2A1F1B">
      <div style="font:600 66px 'Playfair Display';line-height:1.04;letter-spacing:-2px;text-align:center;color:#6E1423;margin-bottom:14px">date nights for when<br>the kids are asleep</div>
      <div style="font:italic 500 40px 'Playfair Display';text-align:center;margin-bottom:38px">no sitter. no real pants.</div><div style="font:600 43px Montserrat;line-height:1.22">{items}</div></div>'''
    return dict(name="couchdate", music="lobby_time.mp3", color="blue",
        clips=[("feb/4786632",1.5,4.4),("feb/7677686",1,4.0),("feb/40077209",1,4.0),("feb/5614408",2,4.2)],
        cards=[(a,0,12.4),(end(cov_dates(),"there are 50 of these","for tired parents","a real paperback on Amazon","COUCHDATE"),12.4,99)],
        marks=[(190,945,300,0,12.4),(110,150,1275,0,12.4),(170,865,470,12.4,99),(110,185,1300,12.4,99)])
def party():
    steps = [("the day before","text them: “mine, 7pm. bring a bottle and one piece of news”"),("that morning","make the playlist. shower like it’s a spa day"),
             ("2 hours before","flowers in little jars. candles out"),("1 hour before","get dressed. you’re the host, not the help"),
             ("the doorbell","big light off. always"),("after","dishes tomorrow.<br><span style='white-space:nowrap'>non-negotiable</span>")]
    n = [3.0,2.2,2.2,2.2,2.0,2.2]; cards = []; t = 0
    for (w,x),d in zip(steps,n):
        h = f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;text-align:center"><div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:18px 36px 26px;border-radius:16px;font:600 66px/1.04 'Playfair Display';letter-spacing:-2px">last-minute galentine’s,<br>hour by hour</div></div>
          <div style="position:absolute;top:1120px;left:130px;right:130px;text-align:center"><div style="display:inline-block;transform:rotate(-2deg);background:#F3C3CB;color:#6E1423;padding:14px 30px;border-radius:10px;font:700 46px Montserrat">{w}</div><br>
          <div style="display:inline-block;margin-top:16px;background:#FBF6EE;color:#2A1F1B;padding:26px 38px 30px;border-radius:18px;font:700 54px/1.2 Montserrat">{x}</div></div>'''
        cards.append((h,round(t,2),round(t+d,2))); t += d
    t = round(t,2); cards.append((end(cov_party(),"the whole party is in here","menu, recipes, games, timeline","on Amazon, with Prime","FUNBOOK"),t,99))
    cl = [("gal2/7930816",0.5),("gal2/31998197",2.4),("gal2/25907546",1),("gal/8765016",1),("gal2/7583163",3),("gal/15793205",2)]
    return dict(name="galhourly", music="lobby_time.mp3", color="pink", clips=[(f,s,d) for (f,s),d in zip(cl,n)]+[("gal2/31998973",0.1,3.2)],
        cards=cards, marks=[(170,925,300,0,t),(120,165,540,0,t),(170,865,470,t,99),(110,185,1300,t,99)])
def joke():
    L = ["3. flowers", "2. chocolates he hasn’t<br>already opened", "1. he booked the kids’ dentist.<br>without being asked."]
    def box(k):
        rows = "".join(f'<div style="margin-top:34px">{x}</div>' for x in L[:k])
        return f'''{INTER}<div style="position:absolute;top:520px;left:0;right:0;text-align:center"><div style="display:inline-block;width:800px;box-sizing:border-box;background:#fff;color:#141414;padding:44px 40px 50px;text-align:left;font:600 48px/1.28 Inter;letter-spacing:-1.2px"><div>valentine’s gifts, ranked by<br>how hard i’d cry:</div>{rows}</div></div>'''
    return dict(name="giftsranked", music="lobby_time.mp3", color="pink", clips=[("gal2/7311789",0.5,3.2),("feb/6761621",1,2.8),("xmas/8015190",1.5,5.0)],
        cards=[(box(1),0,3.2),(box(2),3.2,6.0),(box(3),6.0,99)], marks=[(170,925,520,0,99)])
def build(k):
    s = {"dates":dates,"party":party,"joke":joke}[k](); T = round(sum(c[2] for c in s["clips"]),2); n = len(s["clips"])
    with ThreadPoolExecutor(3) as x: P = list(x.map(lambda z: G.png(f"f1_{k}{z[0]}", z[1][0]), enumerate(s["cards"])))
    ins=[]; p=[]
    for i,(f,ss,d) in enumerate(s["clips"]):
        ins += ["-ss",str(ss),"-t",str(d+.1),"-i",str(ST/f"{f}.mp4")]
        p.append(f"[{i}:v]fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS,scale=w='trunc(1120*(1+0.04*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
    for x in P: ins += ["-i",str(x)]
    dd = M.doodle(OUT/f"_d{k}.png",s["color"],4,thick=.14,seed=7); ins += ["-loop","1","-framerate","30","-t",str(T),"-i",str(dd),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    fc = ";".join(p)+";"+"".join(f"[c{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v0]"
    for j,(_,a,b) in enumerate(s["cards"]): fc += f";[v{j}][{n+j}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[v{j+1}]"
    m = len(s["marks"]); q = n+len(P); fc += f";[v{len(P)}]null[m0];[{q}:v]split={m}"+"".join(f"[s{i}]" for i in range(m))
    for i,(z,x,y,a,b) in enumerate(s["marks"]):
        fc += f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{i},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}:enable='gte(t,{a})*lt(t,{b})'[m{i+1}]"
    fc += f";[m{m}]format=yuv420p[o]"; out = OUT/f"{s['name']}.mp4"; run = lambda *a: subprocess.run(["ffmpeg","-v","error","-y",*a],check=True)
    run(*ins,"-filter_complex",fc,"-map","[o]","-map",f"{q+1}:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-movflags","+faststart",str(out))
    run("-i",str(out),"-ss","2","-i",str(MUS/s["music"]),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/f"{s['name']}-fb.mp4"))
    run("-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/f"{s['name']}_cover.jpg"))
    for x in P+[dd]: pathlib.Path(x).unlink()
    print(k,T)
if __name__ == "__main__": build(sys.argv[1])
