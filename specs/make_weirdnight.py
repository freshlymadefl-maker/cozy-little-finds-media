"""Dec 30 2026: crafts reel redo (owner: deadpan, sarcastic, disco balls, 2000s rap). girls' night idea: crafts, kits from Target.
Real Target product photos (adult kits, Mondo Llama: punch needle 89040481 $15, blanket 89040487 $30, coasters 89040498 $15; owner: no little-kid crafts) as stickers on disco clips. Each clip once. Run from the media repo."""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image, ImageFilter, ImageDraw
C=G.C; R=C.ROOT; OUT=R/"posts"/"weirdnight"; OUT.mkdir(exist_ok=True); ST=R.parent/"amzvid"/"stock"; SRC=R/"src"/"target"/"dec27"
MUS=R.parent/"music-incompetech"/"funkorama.mp3"
def find(i): return next(ST.rglob(f"{i}.mp4"))
def edge(c,h,tilt):
    c=c.resize((round(c.width*h/c.height),h),Image.LANCZOS); p=Image.new("RGBA",(c.width+60,h+60)); p.paste(c,(30,30))
    m=p.getchannel("A").filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.2)); s=Image.new("RGBA",p.size,(255,253,250,0)); s.putalpha(m); s.alpha_composite(p)
    return s.rotate(tilt,expand=True,resample=Image.BICUBIC)
def stickers():
    """the real KIT BOXES as big stickers (owner: nobody realizes you can buy these from Target)"""
    from rembg import remove
    K=R/"src"/"target"/"kits"; B={}
    for k in ("punch","knit","coast"):
        c=remove(Image.open(K/f"{k}box.jpg").convert("RGB")); m=c.getchannel("A").point(lambda v:0 if v<200 else 255); c.putalpha(m.filter(ImageFilter.GaussianBlur(1))); B[k]=c.crop(m.getbbox())
        h=min(760,round(800*B[k].height/B[k].width)); edge(B[k],h,{"punch":-4,"knit":4,"coast":-3}[k]).save(OUT/f"{k}.png")
    f=Image.new("RGBA",(1080,800)); 
    for k,h,t,x,y in (("knit",560,0,290,0),("punch",430,9,20,300),("coast",430,-9,560,300)): e=edge(B[k],h,t); f.alpha_composite(e,(max(0,min(1080-e.width,x)),min(800-e.height,y)))
    f.save(OUT/"fan.png")
CL=[("34485264",0,3.0,"fan"),("34317039",0,2.8,"punch"),("5751103",0,2.8,"knit"),("9991554",0,2.8,"coast"),("8114934",0,3.0,None)]
TX=[("3 craft kits from Target","no talent required"),("punch needle kit, $15","stabbing, but relaxing"),("giant knit blanket kit, $30","no needles. just hands."),("flower coaster kit, $15","pouring resin, not shots"),("in bed by 9:40","best girls' night ever")]
TAG='<div style="position:absolute;top:1505px;left:0;right:0;text-align:center"><span style="background:rgba(20,14,12,.6);color:#fff;font:600 28px Inter,Arial;padding:7px 18px 8px;border-radius:30px">#TargetPartner #ClubTarget #TargetBoredomBusters</span></div>'
def head(s): return f'<div style="position:absolute;top:285px;left:120px;right:120px;text-align:center"><div style="display:inline-block;background:#FBF6EE;color:#6E1423;padding:12px 32px 22px;border-radius:16px;font:600 {s}px/1.05 \'Playfair Display\';letter-spacing:-1.5px">girls\' night idea:<br>crafts. we\'re tired.</div></div>'
def card(i):
    a,b=TX[i]; y=1255 if CL[i][3] else 800
    return C.FONT+head(84 if i==0 else 62)+f'<div style="position:absolute;top:{y}px;left:90px;right:90px;text-align:center"><div style="display:inline-block;background:#FBF6EE;color:#2A1F1B;padding:16px 30px 20px;border-radius:16px;font:700 50px/1.15 Montserrat;white-space:nowrap">{a}</div><br><div style="display:inline-block;transform:rotate(-2deg);margin-top:14px;background:#F3C3CB;color:#6E1423;padding:14px 30px 16px;border-radius:12px;font:700 48px/1.15 Montserrat;white-space:nowrap">{b}</div></div>'+TAG
def seg(i):
    k,ss,d,s=CL[i]; o=OUT/f"_w{i}.mp4"; p=G.png(f"wn{i}",card(i))
    ins=["-ss",str(ss),"-t",str(d+.3),"-i",str(find(k)),"-i",str(p)]
    fc=f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=2,trim=duration={d}[b]"
    if s:
        ins+=["-loop","1","-framerate","30","-t",str(d),"-i",str(OUT/f"{s}.png")]
        fc+=f";[2:v]format=rgba,rotate='{0.05 if i else 0.02}*sin(2*PI*t*1.6)':c=none:ow=rotw(0.06):oh=roth(0.06)[s];[b][s]overlay=x=(W-w)/2:y='{880 if i else 890}-h/2+{900 if i else 0}*exp(-9*t)*cos(9*t)'[c];[c][1:v]overlay=0:0,format=yuv420p[o]"
    else: fc+=";[b][1:v]overlay=0:0,format=yuv420p[o]"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-t",str(d),"-r","30","-c:v","libx264","-preset","veryfast","-crf","17",str(o)],check=True); pathlib.Path(p).unlink(); return o
if __name__=="__main__":
    stickers()
    with ThreadPoolExecutor(3) as x: S=list(x.map(seg,range(len(CL))))
    T=sum(c[2] for c in CL); L=OUT/"_l.txt"; L.write_text("".join(f"file '{s.as_posix()}'\n" for s in S)); run=lambda *a:subprocess.run(["ffmpeg","-v","error","-y",*a],check=True); o=OUT/"weirdnight.mp4"
    run("-f","concat","-safe","0","-i",str(L),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-t",str(T),"-movflags","+faststart",str(o))
    run("-i",str(o),"-ss","6","-i",str(MUS),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.2,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"weirdnight-fb.mp4"))
    run("-ss","1","-i",str(o),"-frames:v","1","-q:v","3",str(OUT/"weirdnight_cover.jpg"))
    for f in S+[L]: f.unlink()
    print("OKDONE",T)
