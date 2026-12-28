"""Dec 28 2026: Amazon product videos from the owner's clips. Silent, no words, real speed, colors as recorded (iPhone HDR conversion only)."""
import subprocess, pathlib
B=pathlib.Path(__file__).resolve().parent.parent.parent; R=B/"amzvid/raw/dec28amz"; O=B/"amazon-upload-dec28"
TM="zscale=m=gbr:r=pc,format=gbrp10le,lut3d=file=specs/iphone_hlg.cube:interp=tetrahedral,zscale=p=709:t=709:m=709:r=tv:pin=709:tin=709:min=gbr:rin=pc,format=yuv420p,"
V={"03-kendama":[("0975.mov",0,1.45),("0973.mp4",16.0,2.0),("0973.mp4",20.5,2.6),("0973.mp4",24.0,6.0),("0973.mp4",32.2,2.0)],   # 0974 skipped: bare feet
   "04-cologne-organizer":[("0976.mov",0,4.65),("0977.mp4",0,9.0)],
   "05-funkaway-beads":[("0978.mp4",0,6.0),("0979.mp4",9.8,7.6),("0980.mov",0,3.3),("0981.mov",0,3.3)]}
for k,segs in V.items():
    ins=[]; fc=""
    for i,(f,s,d) in enumerate(segs):
        ins+=["-ss",str(s),"-t",str(d),"-i",str(R/f"IMG_{f}")]
        fc+=f"[{i}:v]{TM if f.endswith('mov') else ''}scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p,setpts=PTS-STARTPTS[v{i}];"
    fc+="".join(f"[v{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=0[v]"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[v]","-an","-c:v","libx264","-preset","veryfast","-crf","18","-maxrate","10M","-bufsize","16M","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",str(O/f"{k}.mp4")],check=True); print("ok",k,flush=True)
