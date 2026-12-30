"""Dec 30 2026: 'what's in my fridge on December 31' = remake of the inventory list that hit 1,592 views / 8.5s watch (jan-swaps 'leftovers').
Light cream card (no dark panel), cherry title, pink doodles, pretty unused clips. -> posts/fridge/fridge.mp4 (silent) + -fb.mp4 (CC BY music) + _cover.jpg"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"; OUT = ROOT/"posts"/"fridge"; OUT.mkdir(parents=True, exist_ok=True)
TIPS = ["half a ham. it&rsquo;s family now", "a pickle jar with one pickle. nobody will finish it", "champagne, hidden behind the juice boxes",
        "a container we&rsquo;re all scared to open", "a salad for my january reset. it expires tonight"]
CLIPS = [("gal2/31542720",1), ("fondue/7033625",1), ("feb/6961975",1)]; D = 4.4; T = 13
def run(*a): subprocess.run(["ffmpeg","-nostdin","-v","error","-y",*map(str,a)], check=True)
def build():
    items = "".join(f'<div style="display:flex;margin:0 0 30px"><span style="color:#6E1423;font-weight:800;width:58px;flex:none">{i+1}.</span><span>{t}</span></div>' for i,t in enumerate(TIPS))
    t = G.png("fridge", f'''{C.FONT}<div style="position:absolute;top:340px;left:130px;right:130px;padding:46px 42px 24px;box-sizing:border-box;border-radius:30px;background:rgba(251,246,238,.94);color:#2A1F1B">
      <div style="font:600 72px 'Playfair Display';line-height:1.05;letter-spacing:-2px;text-align:center;color:#6E1423;margin-bottom:48px">what&rsquo;s in my fridge<br>on December 31</div>
      <div style="font:600 46px Montserrat;line-height:1.24">{items}</div></div>''')
    d = M.doodle(OUT/"_d.png","pink",4,thick=.13,seed=7); segs = []; ins = []
    for i,(f,ss) in enumerate(CLIPS):
        s = OUT/f"_s{i}.mp4"; segs.append(s); z = f"1+0.10*min(t/0.3,1)+0.04*t/{D}" if i == 0 else f"1+0.05*t/{D}"
        run("-threads","4","-ss",ss,"-t",D+.3,"-i",ST/f"{f}.mp4","-an","-vf",f"fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration={D},trim=duration={D},setpts=PTS-STARTPTS,"
            f"scale=w='trunc(1080*({z})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16",s); ins += ["-i",s]
    ins += ["-i",t,"-loop","1","-framerate","30","-t",T,"-i",d,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    fc = "[0:v][1:v][2:v]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0[m0];[4:v]split=2[s0][s1]"
    for i,(z,x,y) in enumerate([(200,925,325),(125,160,1390)]):
        fc += f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{i},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}[m{i+1}]"
    out = OUT/"fridge.mp4"
    run(*ins,"-filter_complex",fc+";[m2]format=yuv420p[o]","-map","[o]","-map","5:a","-t",T,"-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",out)
    run("-i",out,"-ss","2","-i",ROOT.parent/"music-incompetech/funkorama.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",T,"-movflags","+faststart",OUT/"fridge-fb.mp4")
    run("-ss","1","-i",out,"-frames:v","1","-q:v","3",OUT/"fridge_cover.jpg")
    for x in (t,d,*segs): pathlib.Path(x).unlink()
if __name__ == "__main__": build()
