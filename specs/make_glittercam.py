"""Dec 30 2026: sample reel with a TOUCH of the Explore look (owner: "dont swerve"): one odd real product in hand + tall narrow serif line + flat stars. Our caption box, colors, camera cutout sticker.
Owner's own Target clip IMG_0133 (Vivitar Glitter Camera, red, TCIN 1014682070, $20 on Dec 30), true iPhone color, slowed, no repeats. Run from the media repo."""
import sys, math, pathlib, subprocess, base64
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G, brand_marks as B
from PIL import Image, ImageDraw, ImageFilter
R=G.ROOT; OUT=R/"posts"/"glittercam"; OUT.mkdir(exist_ok=True); SRC=R/"src"/"target"/"glittercam"; ST=R.parent/"amzvid"/"stock"; K=B.KIT
TM="zscale=m=gbr:r=pc,format=gbrp10le,lut3d=file=specs/iphone_hlg.cube:interp=tetrahedral,zscale=p=709:t=709:m=709:r=tv:pin=709:tin=709:min=gbr:rin=pc,format=yuv420p"
MUS=R.parent/"music-incompetech"/"funkorama.mp3"; run=lambda *a:subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
def cutout():
    im=Image.open(SRC/"frame.png").convert("RGB"); o=(100,1000); q=[(230,463),(376,1268),(1655,1096),(1579,306)]   # TL BL BR TR of the red panel
    W,H=1200,714; c=im.transform((W*2,H*2),Image.QUAD,[v for p in q for v in (p[0]+o[0],p[1]+o[1])],Image.BICUBIC).resize((W,H),Image.LANCZOS).convert("RGBA")
    m=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((6,6,W*2-6,H*2-6),240,fill=255); c.putalpha(m.resize((W,H)))
    c=c.resize((680,round(680*H/W)),Image.LANCZOS); p=Image.new("RGBA",(c.width+60,c.height+60)); p.paste(c,(30,30))
    a=p.getchannel("A").filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(1.2)); s=Image.new("RGBA",p.size,(255,253,250,0)); s.putalpha(a); s.alpha_composite(p)
    s.rotate(-7,expand=True,resample=Image.BICUBIC).save(OUT/"cam.png")
def star(path,color,size,tilt):
    S=size*4; im=Image.new("RGBA",(S,S)); d=ImageDraw.Draw(im); c=S/2
    d.polygon([(c+math.sin(i*math.pi/5)*(S*.48 if i%2==0 else S*.23),c-math.cos(i*math.pi/5)*(S*.48 if i%2==0 else S*.23)) for i in range(10)],fill=K[color]); im.resize((size,size),Image.LANCZOS).rotate(tilt,resample=Image.BICUBIC,expand=True).save(path)
F="<style>@font-face{font-family:IS;src:url(data:font/ttf;base64,"+base64.b64encode((R/"fonts"/"InstrumentSerif-Regular.ttf").read_bytes()).decode()+")}</style>"
def box(y,a,sub="",size=112):
    s=f'<div style="font:600 42px/1.2 Montserrat;margin-top:14px;color:{K["ink"]}">{sub}</div>' if sub else ""
    return f'<div style="position:absolute;top:{y}px;left:100px;right:100px;text-align:center"><div style="display:inline-block;background:{K["cream"]};color:{K["red"]};padding:18px 40px 26px;border-radius:18px;font:400 {size}px/.94 IS;letter-spacing:-2px">{a}{s}</div></div>'
TAG=lambda y:f'<div style="position:absolute;top:{y}px;left:0;right:0;text-align:center;font:600 26px Montserrat;color:rgba(255,255,255,.82)">#TargetPartner</div>'
STAMP="<div style=\"position:absolute;top:1440px;right:150px;font:700 50px Consolas;letter-spacing:3px;color:#FF9D45\">1 16 '07</div>"
CARDS={"a":box(1205,"Target is selling<br>digital cameras again","$20. glitter included."),"b":box(300,"so that's 64 photos<br>of the same drink")+STAMP,"c":box(300,"one album. it's called<br>&ldquo;girlz nite!!!&rdquo;")+STAMP,"d":box(300,"<span style='white-space:nowrap'>you've been tagged.</span>","the glitter camera, $20 at Target",size=122)+STAMP}
D=[3.5,3.3,5.4]; X="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1"; ENC=["-r","30","-c:v","libx264","-preset","veryfast","-crf","16"]
wig=lambda i,l,sp:f"[{i}:v]format=rgba,rotate='0.13*sin(2*PI*t*{sp})':c=none:ow=rotw(0.13):oh=roth(0.13)[{l}]"
def flash(ts): return ",".join(f"drawbox=c=white@{a}:t=fill:enable='between(t,{t+o:.3f},{t+o+.032:.3f})'" for t in ts for o,a in ((0,.95),(.033,.7),(.067,.45),(.1,.22)))
def seg(i):
    o=OUT/f"_s{i}.mp4"; d=D[i]; p=lambda k:G.png("gc_"+k,F+CARDS[k]+TAG(1534 if k=="a" else 1512)); lp=lambda f:["-loop","1","-framerate","30","-t",str(d),"-i",str(f)]
    if i==0:
        run("-t","1.42","-i",R.parent/"amzvid/raw/dec13/IMG_0133.MOV","-i",p("a"),*lp(OUT/"st1.png"),*lp(OUT/"st2.png"),"-filter_complex",
          f"[0:v]scale=1080:1920,{TM},setpts=2.5*PTS,minterpolate=fps=30:mi_mode=mci,trim=duration={d},setsar=1[b];{wig(2,'s',.7)};{wig(3,'t',.9)};[b][1:v]overlay[c];[c][s]overlay=100:1120[e];[e][t]overlay=850:1440,format=yuv420p[o]","-map","[o]","-t",d,*ENC,o)
    elif i==1:
        run("-ss","0.3","-t",d+.2,"-i",next(ST.rglob("20350299.mp4")),"-i",p("b"),*lp(OUT/"cam.png"),*lp(OUT/"st2.png"),"-filter_complex",
          f"[0:v]{X}[b];[2:v]format=rgba,rotate='0.03*sin(2*PI*t*1.1)':c=none:ow=rotw(0.04):oh=roth(0.04)[s];{wig(3,'t',.9)};[b][s]overlay=x=(W-w)/2:y='875+900*exp(-9*t)*cos(9*t)'[c];[c][1:v]overlay[e];[e][t]overlay=850:500,{flash([0,1.15,2.2])},format=yuv420p[o]","-map","[o]","-t",d,*ENC,o)
    else:
        run("-t",d+.2,"-i",next(ST.rglob("6271560.mp4")),"-i",p("c"),"-i",p("d"),*lp(OUT/"st1.png"),"-filter_complex",
          f"[0:v]{X}[b];{wig(3,'t',.8)};[b][1:v]overlay=enable='lt(t,3)'[c];[c][2:v]overlay=enable='gte(t,3)'[e];[e][t]overlay=110:530,{flash([0,3])},format=yuv420p[o]","-map","[o]","-t",d,*ENC,o)
    return o
if __name__=="__main__":
    cutout(); star(OUT/"st1.png","blue",130,-12); star(OUT/"st2.png","pink",150,14)
    with ThreadPoolExecutor(2) as x: S=list(x.map(seg,range(3)))
    T=sum(D); L=OUT/"_l.txt"; L.write_text("".join(f"file '{s.as_posix()}'\n" for s in S)); o=OUT/"glittercam.mp4"
    run("-f","concat","-safe","0","-i",L,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-t",T,"-movflags","+faststart",o)
    run("-i",o,"-ss","6","-i",MUS,"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.2,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",T,"-movflags","+faststart",OUT/"glittercam-fb.mp4")
    run("-ss","0.7","-i",o,"-frames:v","1","-q:v","3",OUT/"glittercam_cover.jpg")
    for f in S+[L]: f.unlink()
    print("OKDONE",T)
