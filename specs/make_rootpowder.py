"""Dec 28 2026: Boldify root powder reel from the owner's own clips. OWNER RULE: no face, not even eyes; tippy top of forehead is OK.
Hair clips are cropped to the top of the head only (HAIR crop below), never loosen it."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
C=G.C; ROOT=C.ROOT; OUT=ROOT/"posts"/"rootpowder"; OUT.mkdir(parents=True,exist_ok=True); G.OUT=OUT
R=ROOT.parent/"amzvid"/"raw"/"dec28new"
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
HAIR=TM+"crop=1406:2500:640:380,scale=1080:1920,eq=contrast=1.05:saturation=1.08"
CLIP="scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,eq=brightness=0.02:contrast=1.03"
SC=[(R/"IMG_0913.mov",0.0,1.9,HAIR,"hair appointment: 3 weeks away","ROOTS?<br>WHAT ROOTS?",290),
    (R/"IMG_0910.mp4",8.8,1.6,CLIP,"the secret","A TINY POT<br>OF POWDER",1280),
    (R/"IMG_0912.mp4",1.3,1.8,CLIP,"it even has a little","MIRROR",1385),
    (R/"IMG_0912.mp4",13.9,1.9,CLIP,"step one","DAB THE PUFF",1385),
    (R/"IMG_0913.mov",5.1,2.1,HAIR,"step two","DAB YOUR PART.<br>TELL NO ONE.",290),
    (R/"boldify-photo.jpg",0,2.9,None,"want it?","COMMENT<br>TOUCHUP",300)]
def text(i,small,big,top):
    b=(f'{C.FONT}<div style="position:absolute;left:110px;right:110px;top:{top}px;text-align:center;color:#fff;text-shadow:0 3px 6px rgba(0,0,0,.75),0 0 30px rgba(0,0,0,.6)">'
       f'<div style="font:italic 600 54px \'Playfair Display\',Georgia,serif;margin-bottom:14px">{small}</div>'
       f'<div style="font:900 96px Inter,Arial;line-height:.98;letter-spacing:-5px">{big}</div></div>')
    if i==5: b+='<div style="position:absolute;left:480px;width:120px;top:590px;text-align:center;background:#fff;color:#111;font:700 34px Inter,Arial;padding:8px 0;border-radius:12px">#ad</div>'
    return G.png(f"t{i}",b)
def reel():
    ins=[];fc=[];n=len(SC)
    for i,(f,ss,d,vf,*t) in enumerate(SC):
        if vf: ins+=["-ss",str(ss),"-t",str(d),"-i",str(f)]; fc.append(f"[{i}:v]{vf},setsar=1,fps=30,setpts=PTS-STARTPTS[b{i}]")
        else:
            ins+=["-i",str(f)]; fc.append(f"[{i}:v]scale=2160:-2,crop=1620:2880:270:0,zoompan=z='1+0.0009*on':x='iw/2-(iw/zoom/2)':y='ih*0.62-(ih/zoom*0.62)':d={round(d*30)}:s=1080x1920:fps=30,format=yuv420p,setsar=1[b{i}]")
    for i,s in enumerate(SC): ins+=["-i",str(text(i,*s[4:]))]; fc.append(f"[b{i}][{n+i}:v]overlay=0:0,format=yuv420p[c{i}]")
    fc.append("".join(f"[c{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[o]"); T=sum(s[2] for s in SC); out=OUT/"rootpowder.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",";".join(fc),"-map","[o]","-map",f"{2*n}:a","-t",str(T),
        "-c:v","libx264","-crf","18","-preset","fast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-movflags","+faststart",str(out)],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/funkorama.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"rootpowder-fb.mp4")],check=True)
    print(T)
if __name__=="__main__": reel()
