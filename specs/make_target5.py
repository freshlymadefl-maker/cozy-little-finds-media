"""Dec 30 2026: "went to Target for 5 things. got one." Stay-to-the-end joke on the owner's own Target clips. Run from the media repo.
Every clip appears once; approved iPhone color, no grading. Products are real and filmed at Target."""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G, brand_marks as B
C=G.C; ROOT=C.ROOT; OUT=ROOT/"posts"/"target5"; OUT.mkdir(exist_ok=True); RAW=ROOT.parent/"amzvid"/"raw"; MUS=ROOT.parent/"music-incompetech"
TM="zscale=m=gbr:r=pc,format=gbrp10le,lut3d=file=specs/iphone_hlg.cube:interp=tetrahedral,zscale=p=709:t=709:m=709:r=tv:pin=709:tin=709:min=gbr:rin=pc,format=yuv420p"
# file, start, source seconds, seconds on screen
CL=[("haul2/IMG_0082.MOV",2.6,2.6,2.6),("dec13/IMG_0228.MOV",0,1.45,2.2),("dec13/IMG_0227.MOV",0,1.23,2.1),("dec13/IMG_0218.MOV",0,1.9,2.6),("dec13/IMG_0194.MOV",0,1.23,2.1),("dec13/IMG_0184.MOV",0,1.3,4.2)]
def head(s): return f'''<div style="position:absolute;top:290px;left:130px;right:130px;text-align:center"><div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:18px 38px 28px;border-radius:16px;font:600 {s}px/1.04 'Playfair Display';letter-spacing:-2px">went to Target for<br>5 things. got one.</div></div>'''
TAG='<div style="position:absolute;top:1510px;left:0;right:0;text-align:center"><span style="background:rgba(20,14,12,.6);color:#fff;font:600 28px Inter,Arial;padding:7px 18px 8px;border-radius:30px">#TargetPartner</span></div>'
def card(n,want,got,done=False):
    w=f'{n}. {want}' + (' <span style="color:#5E7F5B">✓</span>' if done else '')
    a=f'<div style="display:inline-block;background:#FBF6EE;color:#2A1F1B;padding:18px 36px 22px;border-radius:16px;font:700 56px/1.15 Montserrat">{w}</div>'
    b=f'<br><div style="display:inline-block;transform:rotate(-2deg);margin-top:18px;background:#F3C3CB;color:#6E1423;padding:16px 32px 18px;border-radius:12px;font:700 50px/1.15 Montserrat">{got}</div>' if got else ''
    return C.FONT+head(66)+f'<div style="position:absolute;top:1235px;left:130px;right:130px;text-align:center">{a}{b}</div>'+TAG
def build():
    st=[0]
    for c in CL: st.append(round(st[-1]+c[3],2))
    T=st[-1]
    cards=[(C.FONT+head(84)+TAG,0,st[1]),(card(1,"batteries","got: pig candy"),st[1],st[2]),(card(2,"trash bags","got: a milky toner"),st[2],st[3]),
      (card(3,"the birthday card","got: glittery body oil"),st[3],st[4]),(card(4,"light bulbs","got: more candy"),st[4],st[5]),
      (card(5,"dish soap","",True),st[5],st[5]+1.5),(card(5,"dish soap","we already had three",True),st[5]+1.5,99)]
    with ThreadPoolExecutor(3) as x: P=list(x.map(lambda z:G.png(f"t5{z[0]}",z[1][0]),enumerate(cards)))
    def seg(i):
        f,ss,src,d=CL[i]; o=OUT/f"_s{i}.mp4"; k=min(d,src*2)/src
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(src),"-i",str(RAW/f),"-vf",f"scale={1440 if i==1 else 1120}:{2560 if i==1 else 1992}:force_original_aspect_ratio=increase,crop=1120:1992:(iw-1120)/2:{0 if i==1 else '(ih-1992)/2'},{TM},setpts={k}*(PTS-STARTPTS),fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=4,trim=duration={d},scale=w='trunc(1120*(1+0.05*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1"+(",split[x][y];[y]crop=1080:420:0:0,gblur=sigma=34,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*clip((420-Y)/90,0,1)'[z];[x][z]overlay=0:0,format=yuv420p" if i==1 else ""),"-an","-c:v","libx264","-preset","veryfast","-crf","14",str(o)],check=True); return o
    with ThreadPoolExecutor(3) as x: S=list(x.map(seg,range(len(CL))))
    ins=[]
    for s in S: ins+=["-i",str(s)]
    for p in P: ins+=["-i",str(p)]
    n=len(S); dd=B.doodle(OUT/"_d.png","pink",4,thick=.14,seed=9); ins+=["-loop","1","-framerate","30","-t",str(T),"-i",str(dd),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    fc="".join(f"[{i}:v]" for i in range(n))+f"concat=n={n}:v=1:a=0[v0]"
    for j,(_,a,b) in enumerate(cards): fc+=f";[v{j}][{n+j}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[v{j+1}]"
    q=n+len(P); fc+=f";[{q}:v]split=2[a0][a1]"; last=f"v{len(P)}"
    for i,(z,x,y) in enumerate([(165,915,300),(110,165,560)]):
        fc+=f";[a{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{i},3)-1)':c=none[r{i}];[{last}][r{i}]overlay={x-z//2}:{y-z//2}[m{i}]"; last=f"m{i}"
    fc+=f";[{last}]format=yuv420p[o]"; out=OUT/"target5.mp4"; run=lambda *a:subprocess.run(["ffmpeg","-v","error","-y",*a],check=True)
    run(*ins,"-filter_complex",fc,"-map","[o]","-map",f"{q+1}:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-movflags","+faststart",str(out))
    run("-i",str(out),"-ss","2","-i",str(MUS/sys.argv[1]),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"target5-fb.mp4"))
    run("-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"target5_cover.jpg"))
    for x in P+S+[dd]: pathlib.Path(x).unlink()
    print(T,st)
if __name__=="__main__": build()
