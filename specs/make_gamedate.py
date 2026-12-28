"""Dec 28 2026: Feb 14 2027 is Valentine's Day AND the big football game. Winning list look + GAMEDATE card.
Never write the game's trademarked name; the trophy in clip 7005925 is cropped out. Each clip once, no people."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C=G.C; ROOT=C.ROOT; ST=ROOT.parent/"amzvid"/"stock"; OUT=ROOT/"posts"/"valentine"
TIPS=["wings in the oven. lipstick on","candles lit, so the wings feel special","he watches the game. I’m here for the commercials","romance is scheduled for halftime","chocolate is half off by Monday. everybody wins"]
# file, start, seconds, pre-crop
CLIPS=[("fball/7005925","0.3",4.3,"crop=iw*0.50:ih*0.50:iw*0.50:ih*0.33,eq=brightness=-0.05:saturation=0.72,"),("fball/36695819","0.5",4.3,""),("gal/36646285","1",4.4,""),("val/6575922","1",3.6,"eq=saturation=0.78,")]
T1=13.0; T=sum(c[2] for c in CLIPS); SH="text-shadow:0 2px 4px rgba(0,0,0,.65),0 0 26px rgba(0,0,0,.6)"
t=G.png("gd1",f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:42px 38px 24px;border-radius:30px;background:rgba(42,31,27,.68);color:#fff;text-shadow:0 2px 3px rgba(0,0,0,.8)">'
  f'<div style="font:600 62px \'Playfair Display\';line-height:1.08;letter-spacing:-2px;text-align:center;margin-bottom:46px">Valentine’s Day<br>and the big game<br>are the same day</div>'
  f'<div style="font:600 45px Montserrat;line-height:1.25">'+"".join(f'<div style="margin:0 0 26px;text-wrap:balance">{i+1}. {x}</div>' for i,x in enumerate(TIPS))+'</div></div>')
e=G.png("gd2",f'{C.FONT}<div style="position:absolute;inset:0;width:1080px;height:1920px;background:rgba(30,12,14,.42)"></div><div style="position:absolute;top:430px;left:130px;right:130px;text-align:center;color:#fff;{SH}">'
  f'<div style="font:600 74px \'Playfair Display\';line-height:1.08;letter-spacing:-2px">I planned both,<br>so you can sit down</div><div style="font:800 64px Montserrat;line-height:1.15;margin-top:60px">COMMENT<br>GAMEDATE</div>'
  f'<div style="font:600 42px Montserrat;margin-top:44px">print it. host it. nap.</div></div>')
d=M.doodle(OUT/"_gd.png","pink",4,thick=.13,seed=5)
ins=[];p=[]
for i,(f,ss,n,cr) in enumerate(CLIPS):
    ins+=["-ss",ss,"-t",str(n+.2),"-i",str(ST/f"{f}.mp4")]
    p.append(f"[{i}:v]fps=30,{cr}scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,trim=duration={n},setpts=PTS-STARTPTS,scale=w='trunc(1120*(1+0.05*t/{n})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
ins+=["-i",str(t),"-i",str(e),"-loop","1","-framerate","30","-t",str(T),"-i",str(d),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
fc=";".join(p)+f";[c0][c1][c2][c3]concat=n=4:v=1:a=0[v];[v][4:v]overlay=0:0:enable='lt(t,{T1})'[x];[x][5:v]overlay=0:0:enable='gte(t,{T1})'[m0];[6:v]split=4[s0][s1][s2][s3]"
MARKS=[(215,930,290,0,0,T1),(115,170,1330,1,0,T1),(170,850,1200,0,T1,99),(110,220,400,2,T1,99)]
for i,(z,x,y,ph,a,b) in enumerate(MARKS):
    fc+=f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}:enable='gte(t,{a})*lt(t,{b})'[m{i+1}]"
fc+=";[m4]format=yuv420p[o]"; out=OUT/"gamedate.mp4"
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-map","7:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",str(out)],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"gamedate-fb.mp4")],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"gamedate_cover.jpg")],check=True)
for x in (t,e,d): pathlib.Path(x).unlink()
