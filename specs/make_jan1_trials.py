"""Dec 31 2026: trial reels for Jan 1 2027. Use: python specs/make_jan1_trials.py buyjan|hottub -> posts/jan1/
buyjan = useful list (white card, soft blue title box). hottub = owner's never-posted retainer cleaner clip, deadpan story, color as recorded."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G, brand_marks as M
from make_house_clips import TM
C = G.C; ROOT = C.ROOT; AV = ROOT.parent/"amzvid"; MUS = ROOT.parent/"music-incompetech"; OUT = ROOT/"posts"/"jan1"; OUT.mkdir(parents=True, exist_ok=True)
F = C.FONT + '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">'
def run(*a): subprocess.run(["ffmpeg","-nostdin","-v","error","-y",*map(str,a)], check=True)
def buyjan():
    tips = [("next year&rsquo;s wrapping paper.", "the leftovers are marked down. hide it from yourself"),
            ("sheets + towels.", "january white sales are real. so are your 2014 towels"),
            ("winter coats.", "stores want swimsuits out already. let them"),
            ("a TV? wait a few weeks.", "the good sales show up before the big game"),
            ("whatever the gift cards cover.", "it&rsquo;s free. I don&rsquo;t make the rules")]
    rows = "".join(f'<div style="margin:0 0 26px"><b>{i+1}. {a}</b><br><span style="color:#5d4c44">{b}</span></div>' for i,(a,b) in enumerate(tips))
    card = (F+'<div style="position:absolute;top:300px;left:0;right:0;text-align:center"><div style="display:inline-block;background:#B4C9D3;color:#2A1F1B;font:500 66px Lora;line-height:1.16;letter-spacing:-1px;padding:20px 38px 28px">what to actually buy<br>in January</div></div>'
        '<div style="position:absolute;top:530px;left:130px;right:130px;background:#fff;border-radius:34px;padding:40px 40px 14px;color:#2A1F1B;font:500 42px \'DM Sans\';line-height:1.24">'+rows+'</div>')
    S = AV/"stock"/"shop"
    return dict(clips=[(S/"5924980.mp4",.5,5.2,""),(S/"28961414.mp4",.5,5.2,""),(S/"38870483.mp4",.5,5.1,"")], cards=[(card,0,99)], marks=[(190,920,270),(125,165,1490)], color="pink", song="easy_lemon")
def hottub():
    f = AV/"small"/"ultrasonic-retainer-cleaner.mp4"; cr = "crop=604:1074:58:206,"+TM   # only the approved iPhone conversion (undoing edit2.make's old grade looked dull + blotchy)
    L = [("we finally got<br>a hot tub",2.6),("stainless steel.<br>very spa",2.3),("it seats<br>one retainer",2.6),("he&rsquo;s the most relaxed<br>one in this house",3.1)]
    cards = []; t = 0
    for i,(x,d) in enumerate(L):
        cards.append((F+f'<div style="position:absolute;top:290px;left:130px;right:130px;text-align:center"><div style="display:inline-block;background:{"#F3C3CB" if i==0 else "#fff"};color:#2A1F1B;border-radius:18px;padding:22px 38px 30px;'
            f'font:{"600 92px" if i==0 else "600 62px"}/1.1 \'Playfair Display\';letter-spacing:-2px">{x}</div></div><div style="position:absolute;top:1470px;left:135px;background:rgba(42,31,27,.7);color:#fff;font:600 34px Montserrat;padding:6px 16px;border-radius:10px">#ad</div>',round(t,2),round(t+d,2))); t += d
    return dict(clips=[(f,s,d,cr) for s,(_,d) in zip([2.7,5.9,9.2,20.2],L)], cards=cards, marks=[(170,925,235)], color="lemon", song="lobby_time")
def build(k):
    s = globals()[k](); T = round(sum(c[2] for c in s["clips"]),2); n = len(s["clips"]); ins = []; p = []
    for i,(f,ss,d,pre) in enumerate(s["clips"]):
        ins += ["-ss",ss,"-t",d+.1,"-i",f]; z = f"1+0.12*min(t/0.3,1)+0.03*t/{d}" if i==0 else f"1+0.05*t/{d}"
        p.append(f"[{i}:v]{pre}fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setpts=PTS-STARTPTS,"
                 f"scale=w='trunc(1080*({z})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
    P = [G.png(f"j1_{k}{i}",c[0]) for i,c in enumerate(s["cards"])]
    for x in P: ins += ["-i",x]
    dd = M.doodle(OUT/f"_{k}.png",s["color"],4,thick=.14,seed=7); q = n+len(P); m = len(s["marks"])
    ins += ["-loop","1","-framerate","30","-t",T,"-i",dd,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    fc = ";".join(p)+";"+"".join(f"[c{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v0]"
    for j,(_,a,b) in enumerate(s["cards"]): fc += f";[v{j}][{n+j}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[v{j+1}]"
    fc += f";[v{len(P)}]null[m0];[{q}:v]split={m}"+"".join(f"[s{i}]" for i in range(m))
    for i,(z,x,y) in enumerate(s["marks"]): fc += f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{i},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}[m{i+1}]"
    out = OUT/f"{k}.mp4"; tag = ["-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709"]
    run(*ins,"-filter_complex",fc+f";[m{m}]format=yuv420p[o]","-map","[o]","-map",f"{q+1}:a","-t",T,"-c:v","libx264","-preset","veryfast","-crf","19",*tag,"-c:a","aac","-movflags","+faststart",out)
    run("-i",out,"-ss","2","-i",MUS/f"{s['song']}.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",T,"-movflags","+faststart",OUT/f"{k}-fb.mp4")
    run("-ss","1","-i",out,"-frames:v","1","-q:v","3",OUT/f"{k}_cover.jpg")
    for x in P+[dd]: pathlib.Path(x).unlink()
    print("ok",k,T)
if __name__ == "__main__": build(sys.argv[1])
