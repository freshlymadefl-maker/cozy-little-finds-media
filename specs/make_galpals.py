"""Dec 28 2026: Galentine's Amazon list reel, 'gatekeep' hook layout (small italic line over huge stacked white caps).
List https://amzn.to/49Ns2In , keyword GALPALS. Clips: disco, pink champagne, cherries. Each clip once."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
ROOT = G.C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"gal"; OUT = ROOT/"posts"/"valentine"
FONT = '<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@800&family=Libre+Baskerville:ital@1&display=swap" rel="stylesheet">'
CLIPS = [("5751103","0.2",2.7),("18486442","0.5",2.5),("6979558","1",2.6),("8481420","0.5",2.6),("34317039","0.5",3.6)]
T = sum(c[2] for c in CLIPS); T1 = 5.2; T2 = 10.4
def txt(name, small, lines, size, foot="", top=400):
    f = f'<div style="font:italic 400 46px \'Libre Baskerville\';margin-top:46px">{foot}</div>' if foot else ""
    return G.png(name, f'{FONT}<div style="position:absolute;inset:0;width:1080px;height:1920px;background:linear-gradient(rgba(25,10,14,.16),rgba(25,10,14,.40) 35%,rgba(25,10,14,.40) 65%,rgba(25,10,14,.16))"></div>'
        f'<div style="position:absolute;top:{top}px;left:120px;right:120px;text-align:center;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.5)">'
        f'<div style="font:italic 400 54px \'Libre Baskerville\';margin-bottom:52px">{small}</div>'
        f'<div style="font:800 {size}px \'League Spartan\';line-height:1.02;letter-spacing:-1px;white-space:nowrap">{"<br>".join(lines)}</div>{f}</div>')
a = txt("gp1","Amazon",["GALENTINE’S","FINDS I","ALMOST","DIDN’T TELL","MY FRIENDS","ABOUT"],132)
b = txt("gp2","to be clear",["HEART MUGS.","HEART ICE.","A HEART","WAFFLE MAKER.","I AM A","GROWN WOMAN."],99,"",450)
c = txt("gp3","fine, I’ll share",["COMMENT","GALPALS"],150,"and I’ll send you the whole list",760)
d = M.doodle(OUT/"_gp.png","lemon",4,thick=.13,seed=11)
ins=[]; p=[]
for i,(f,ss,n) in enumerate(CLIPS):
    ins += ["-ss",ss,"-t",str(n+.2),"-i",str(ST/f"{f}.mp4")]
    p.append(f"[{i}:v]fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,trim=duration={n},setpts=PTS-STARTPTS,scale=w='trunc(1120*(1+0.05*t/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
for x in (a,b,c): ins += ["-i",str(x)]
ins += ["-loop","1","-framerate","30","-t",str(T),"-i",str(d),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
fc = ";".join(p)+f";[c0][c1][c2][c3][c4]concat=n=5:v=1:a=0[v];[v][5:v]overlay=0:0:enable='lt(t,{T1})'[x1];[x1][6:v]overlay=0:0:enable='gte(t,{T1})*lt(t,{T2})'[x2];[x2][7:v]overlay=0:0:enable='gte(t,{T2})'[m0];[8:v]split=4[s0][s1][s2][s3]"
MARKS=[(150,880,430,0,0,T1),(130,195,1335,1,T1,T2),(190,850,1400,0,T2,99),(110,215,1330,2,T2,99)]
for i,(z,x,y,ph,t0,t1) in enumerate(MARKS):
    fc += f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}:enable='gte(t,{t0})*lt(t,{t1})'[m{i+1}]"
fc += ";[m4]format=yuv420p[o]"; out = OUT/"galpals.mp4"
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-map","9:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",str(out)],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"galpals-fb.mp4")],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"galpals_cover.jpg")],check=True)
for x in (a,b,c,d): pathlib.Path(x).unlink()
print(T)
