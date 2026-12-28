"""Amazon onsite version of the root powder reel: no words, no music, no social CTA, no face. Same HAIR crop as the reel."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_rootpowder as P
R=P.R; out=P.ROOT.parent/"amazon-upload-dec28"/"01-boldify-root-powder.mp4"
SC=[(R/"IMG_0913.mov",0.0,1.9,P.HAIR),(R/"IMG_0910.mp4",8.2,2.6,P.CLIP),(R/"IMG_0912.mp4",1.0,2.4,P.CLIP),(R/"IMG_0912.mp4",8.8,1.9,P.CLIP),(R/"IMG_0912.mp4",13.0,4.0,P.CLIP),(R/"IMG_0913.mov",5.1,2.15,P.HAIR),(R/"boldify-photo.jpg",0,3.5,None)]
ins=[];fc=[]
for i,(f,ss,d,vf) in enumerate(SC):
    if vf: ins+=["-ss",str(ss),"-t",str(d),"-i",str(f)]; fc.append(f"[{i}:v]{vf},setsar=1,fps=30,setpts=PTS-STARTPTS,format=yuv420p[b{i}]")
    else: ins+=["-i",str(f)]; fc.append(f"[{i}:v]scale=2160:-2,crop=1620:2880:270:0,zoompan=z='1+0.0009*on':x='iw/2-(iw/zoom/2)':y='ih*0.62-(ih/zoom*0.62)':d={round(d*30)}:s=1080x1920:fps=30,format=yuv420p,setsar=1[b{i}]")
fc.append("".join(f"[b{i}]" for i in range(len(SC)))+f"concat=n={len(SC)}:v=1:a=0[o]")
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(fc),"-map","[o]","-c:v","libx264","-crf","18","-preset","fast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",str(out)],check=True)
print(out)
