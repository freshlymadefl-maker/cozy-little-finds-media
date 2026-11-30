import subprocess, sys, json, os
D = os.path.dirname(os.path.abspath(__file__))
# mode, params
CFG = {
 'A1': dict(mode='still', fy=1440, z=1.12),
 'A3': dict(mode='list', hook=0.0, cut=2.3, fy=360, z=1.05),
 'A4': dict(mode='list', hook=0.0, cut=2.6, fy=840, z=1.12),
 'B1': dict(mode='list', hook=0.6, cut=2.5, fy=720, z=1.10),
 'B2': dict(mode='still', fy=180, z=1.12),
 'B3': dict(mode='list', hook=0.0, cut=2.4, fy=540, z=1.10),
 'B4': dict(mode='list', hook=0.0, cut=2.3, fy=900, z=1.12),
 'C1': dict(mode='list', hook=0.6, cut=2.5, fy=660, z=1.10),
 'C2': dict(mode='still', fy=180, z=1.12),
 'C3': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'C4': dict(mode='list', hook=0.0, cut=2.4, fy=900, z=1.12),
 'D1': dict(mode='list', hook=0.0, cut=2.4, fy=480, z=1.12),
 'D2': dict(mode='still', fy=180, z=1.12),
 'D3': dict(mode='list', hook=0.0, cut=2.4, fy=480, z=1.10),
 'D4': dict(mode='list', hook=0.0, cut=2.3, fy=900, z=1.12),
 'E1': dict(mode='still', fy=340, z=1.12),
 'E2': dict(mode='list', hook=0.0, cut=2.3, fy=900, z=1.12),
 'F1': dict(mode='clip', speed=1.3, fy=330, z=1.12),
 'F2': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'G1': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'H1': dict(mode='clip', speed=1.6, fy=400, z=1.12),
 'D5': dict(mode='clip', speed=1.6, fy=300, z=1.12),
}
FPS=30
def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode().strip())
def has_audio(f):
    return bool(subprocess.check_output(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f]).decode().strip())
def punch(z, t0=0.0, tp=0.3, t1=99, drift=0.03):
    # 1.0 -> z over tp (ease-out) starting t0, then drift to z+drift until t1
    T='(on/30)'
    u=f'(({T}-{t0})/{tp})'
    return (f"if(lt({T},{t0}),1,if(lt({T},{t0+tp}),1+{z-1}*(1-(1-{u})*(1-{u})),"
            f"{z}+{drift}*min(1,({T}-{t0+tp})/{max(0.1,t1-t0-tp)})))")
def zp(expr, fy, fx=540):
    # keep focal point fixed; work at 2x
    return (f"scale=2160:3840,zoompan=z='{expr}':x='{2*fx}*(1-1/zoom)':y='{2*fy}*(1-1/zoom)':d=1:s=1080x1920:fps={FPS}")
def build(k, src, out):
    c=CFG[k]; L=dur(src); aud=has_audio(src)
    fc=[]; enc=['-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-r',str(FPS),'-movflags','+faststart']
    if c['mode']=='still':
        T=min(L,9.5)
        # 3 shots: punch-in 0-2.3, wide drift 2.3-4.6, punch-in 4.6-end
        z=c['z']
        e=(f"if(lt(on/30,2.3),{punch(z,0,0.3,2.3)},if(lt(on/30,4.6),1+0.04*(on/30-2.3)/2.3,{punch(z,4.6,0.3,T)}))")
        fc=f"[0:v]trim=0:{T},setpts=PTS-STARTPTS,fps={FPS},{zp(e,c['fy'])},format=yuv420p[v]"
        cmd=['ffmpeg','-y','-v','error','-i',src,'-filter_complex',fc,'-map','[v]','-an',*enc,out]
    elif c['mode']=='list':
        h=c['hook']; cut=c['cut']; HD=1.2
        rest=L-cut; sp=max(1.0, rest/(9.6-HD))
        e=punch(c['z'],0,0.3,HD,0.02)
        fc=(f"[0:v]trim={h}:{h+HD},setpts=PTS-STARTPTS,fps={FPS},{zp(e,c['fy'])},setsar=1[a];"
            f"[0:v]trim={cut}:{L},setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale=1080:1920,setsar=1[b];"
            f"[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]")
        cmd=['ffmpeg','-y','-v','error','-i',src,'-filter_complex',fc,'-map','[v]','-an',*enc,out]
    elif c['mode']=='clip':
        sp=c['speed']
        e=punch(c['z'],0,0.3,1.5,0.0)+''
        e=f"if(lt(on/30,1.5),{e},1)"
        fc=f"[0:v]setpts=PTS/{sp},fps={FPS},{zp(e,c['fy'])},format=yuv420p[v]"
        maps=['-map','[v]']
        if False:
            fc+=f";[0:a]atempo={sp}[a]"; maps+=['-map','[a]','-c:a','aac','-b:a','128k']
        else: maps+=['-an']
        cmd=['ffmpeg','-y','-v','error','-i',src,'-filter_complex',fc,*maps,*enc,out]
    subprocess.run(cmd,check=True)
    cover=out[:-4]+'_cover.jpg'
    subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-frames:v','1','-q:v','2',cover],check=True)
    print(k, 'old', round(L,1), 'new', round(dur(out),1), 'MB', round(os.path.getsize(out)/1e6,2))
if __name__=='__main__':
    for k in sys.argv[1:]:
        build(k, os.path.join(D,'dl',k+'.mp4'), os.path.join(D,'out',k+'.mp4'))
