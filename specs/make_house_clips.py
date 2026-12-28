"""Dec 28 2026: funny reels from the owner's own house clips (IDEAS: owner said don't swap anything for these).
One real clip playing straight through, native-looking white caption boxes that pop on the beat. No faces, no feet, no mail."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
ROOT=G.C.ROOT; R=ROOT.parent/"amzvid"/"raw"/"dec28house"; OUT=ROOT/"posts"/"house"; OUT.mkdir(parents=True,exist_ok=True)
TM="zscale=m=gbr:r=pc,format=gbrp10le,lut3d=file=specs/iphone_hlg.cube:interp=tetrahedral,zscale=p=709:t=709:m=709:r=tv:pin=709:tin=709:min=gbr:rin=pc,format=yuv420p,"   # iphone_lut.py: rich color, clean whites (run from the media repo)
UP="scale=1080:1920:flags=lanczos,setsar=1,"
# COLOR (owner, Dec 28 2026): "keep all the videos the color that they are as they were recorded". TM only makes iPhone HDR play correctly (same light, same color). NO eq, no grade, ever.
ASIS=TM+UP+"null"; ASIS709=UP+"null"
# segs: file, start, length, speed (>1 = slower), filter ; caps: (from, to, top, text)
V={
 "tape":([("IMG_0931.mov",0,4.1,1.5,ASIS)],
   [(0,2.7,1290,"christmas tree: down for 9 minutes"),(2.7,99,1290,"me: so I&rsquo;m thinking we move the wall")],"lobby_time"),
 "fruit":([("IMG_0938.mp4",0,7.0,1.0,ASIS709)],
   [(0,2.9,330,"POV: you&rsquo;ve eaten like a raccoon since november"),(2.9,5.2,330,"so you bought every fruit they had"),(5.2,99,330,"dinner is still cheese")],"funkorama"),
 "bed":([("IMG_0941.mov",0,7.9,1.0,ASIS)],
   [(0,99,300,"how I make my bed in january"),(0.7,3.0,1330,"step 1: throw a pillow at it"),(3.0,5.1,1330,"step 2: blanket, emotionally"),(5.1,99,1330,"step 3: one fancy pillow so it looks on purpose")],"easy_lemon"),
 "martini":([("IMG_0933.mov",0,2.6,1.0,ASIS),("IMG_0934.mov",3.4,2.8,1.0,ASIS),
   ("IMG_0935.mov",3.4,2.6,1.0,ASIS),("IMG_0936.mov",0.2,3.8,1.0,ASIS)],
   [(0,2.6,1290,"I&rsquo;m doing dry january"),(2.6,5.4,1290,"so I bought four martini glasses"),(5.4,8.0,1290,"for the water"),(8.0,99,1290,"hydration, but with posture")],"lobby_time"),
 "cloud":([("IMG_0944.mov",0,5.9,1.15,ASIS)],
   [(0,2.5,1290,"my bathroom counter: we don&rsquo;t talk about it"),(2.5,4.9,1290,"my face towel: a literal cloud"),(4.9,99,1290,"it&rsquo;s called priorities")],"easy_lemon"),
 "tushy":([("IMG_0945.mov",0,8.2,1.0,ASIS)],
   [(0,2.1,1310,"january bathroom goals: a spa"),(2.1,4.5,1310,"please ignore the box"),(4.5,99,1440,"ok we&rsquo;re a bidet family now")],"lobby_time"),
 "laundry":([("IMG_0946.mov",0,8.6,1.0,ASIS)],
   [(0,2.8,1330,"christmas: over"),(2.8,5.9,1330,"the christmas laundry: just getting started"),(5.9,99,1330,"see you in march")],"funkorama"),
 "pillow":([("IMG_0948.mov",0,6.9,1.1,ASIS)],
   [(0,3.2,1310,"they said chop the pillow, it looks expensive"),(3.2,4.7,1310,"*chop*"),(4.7,99,1310,"it looks like it just got bad news")],"easy_lemon"),
 "tmi":([("IMG_0950.mov",0,9.7,1.0,ASIS)],
   [(0,2.0,300,"this is totally TMI"),(2.0,5.6,300,"but these smell amazing"),(5.6,99,300,"rosewater. in this bathroom. we&rsquo;ve made it")],"lobby_time"),
 "towels":([("IMG_0949.mov",0,5.3,1.15,ASIS)],
   [(0,3.2,290,"POV: you need a better towel hanging system"),(3.2,99,290,"the shower door would like a raise")],"funkorama"),
 "momfit":([("IMG_0952.mov",0,5.0,1.3,ASIS),("IMG_0953.mov",1.0,4.6,1.0,ASIS)],   # feet OK here: owner asked for the toenail joke
   [(0,2.1,300,"mom outfit of the day, every day this month"),(2.1,4.2,300,"big shirt. bike shorts. a decision was not made"),(4.2,6.5,300,"toenails: natural, by which I mean neglected"),
    (6.5,8.8,300,"but look, I found the nail polish"),(8.8,99,300,"anyway, back in the drawer")],"easy_lemon"),
 "balance":([("IMG_0954.mp4",0,8.0,1.0,ASIS709),("IMG_0954.mp4",27.0,3.0,1.0,ASIS709)],
   [(0,2.6,300,"my january workout plan"),(2.6,5.4,300,"stand in front of the TV"),(5.4,8.0,300,"wobble during the good parts"),(8.0,99,300,"it counts. I checked with me")],"lobby_time"),
 "couch":([("IMG_0955.mov",0,5.6,1.4,TM+"transpose=1,"+UP+"null")],
   [(0,3.4,300,"I was going to be productive today"),(3.4,99,300,"then the sun hit the couch")],"easy_lemon"),
 "fan":([("IMG_0957.mov",0,7.4,1.0,ASIS)],   # eyebrow/forehead OK, never eyes (owner, Dec 28)
   [(0,2.8,1000,"I laid down for five minutes"),(2.8,5.2,1000,"that was at noon"),(5.2,99,1000,"the fan and I are very close now")],"easy_lemon"),
 "laptop":([("IMG_0961.mov",0,9.1,1.0,ASIS)],
   [(0,2.8,300,"POV: I have 45 things to do today"),(2.8,5.6,300,"but it&rsquo;s sunny and this couch is cozy"),(5.6,99,300,"the laptop can see me")],"lobby_time"),
 "rps":([("IMG_0963.mp4",0,10.9,1.0,ASIS709)],
   [(0,99,290,"deciding what to do today"),(0,2.2,1300,"scissors: online shopping"),(2.2,3.7,1300,"paper: 5 more minutes of online shopping"),(3.7,6.2,1300,"rock: put the clothes in the dryer"),
    (6.2,8.2,1300,"best two out of three"),(8.2,9.7,1300,"paper wins. rules are rules"),(9.7,99,1300,"sorry, clothes")],"funkorama"),
 "funkaway":([("../dec28amz/IMG_0981.mov",0,3.3,1.0,ASIS),("../dec28amz/IMG_0978.mp4",0,3.0,1.0,ASIS709),("../dec28amz/IMG_0979.mp4",14.2,3.2,1.0,ASIS709),("../dec28amz/IMG_0980.mov",0,3.3,1.0,ASIS)],
   [(0,3.3,300,"to whoever owns these shoes: I love you"),(3.3,6.3,300,"but the shoes need supervision"),(6.3,9.5,300,"so I hired a jar"),(9.5,99,300,"it also works closets. very dedicated")],"easy_lemon"),
 "cologne":([("../dec28amz/IMG_0976.mov",0,4.6,1.0,ASIS),("../dec28amz/IMG_0977.mp4",0,8.8,1.0,ASIS709)],
   [(0,2.4,300,"me: we&rsquo;re decluttering this month"),(2.4,4.6,300,"him: every one of these is essential"),(4.6,7.2,300,"so his colognes got an apartment"),(7.2,10.0,300,"with drawers"),(10.0,99,300,"nobody decluttered. it just looks on purpose now")],"lobby_time"),
 "kendama":([("../dec28amz/IMG_0975.mov",0,1.45,1.75,ASIS)]+[("../dec28amz/IMG_0973.mp4",a,d,1.0,"crop=iw*.92:ih*.92:iw*.04:0,"+ASIS709) for a,d in ((16.0,2.6),(20.5,2.6),(24.0,5.8))],   # owner OK Dec 28: toy exception
   [(0,2.5,300,"my teenager: too old for toys"),(2.5,5.1,300,"also my teenager:"),(5.1,7.7,300,"&ldquo;one more try&rdquo;"),(7.7,10.3,300,"(it was not one more try)"),(10.3,99,300,"his phone is somewhere. he hasn&rsquo;t noticed")],"funkorama"),
 "followwalk":([("IMG_0927.mov",0,4.0,1.9,ASIS)],[(0,99,0,"FOLLOW")],"lobby_time"),   # owner asked for this follow-back trend, trial reel only
 "drawer":([("IMG_0940.mp4",0.7,5.6,1.0,"crop=540:960:90:0,"+UP+"null")],
   [(0,2.4,1330,"the drawer I organized last january"),(2.4,99,1330,"we keep pretzel salt. we have never made a pretzel.")],"funkorama"),
}
MARK={"followwalk":(800,770)}   # wiggling butter doodle
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
def cap(key,i,top,t):
    if t=="FOLLOW":   # brand look: color caption boxes, no black shadow (owner: "black shadow is way too heavy")
        bx=lambda c,f,txt,ink="#2A1F1B": f'<div style="margin:0 0 14px"><span style="display:inline-block;background:{c};color:{ink};font:{f};padding:10px 28px 14px;border-radius:18px">{txt}</span></div>'
        return G.png("hc_follow",f'{G.C.FONT}<div style="position:absolute;left:110px;right:110px;top:930px;text-align:center">'
          +bx("#F3C3CB","italic 700 92px/1.05 \'Playfair Display\'","Girl to girl","#6E1423")+bx("#fff","700 50px/1.2 Montserrat","I have 1,752 followers")+bx("#fff","700 50px/1.2 Montserrat","my goal is 2,000")
          +bx("#fff","700 50px/1.2 Montserrat","send me this reel and")+bx("#fff","700 50px/1.2 Montserrat","I&rsquo;ll follow you back")+bx("#F4EDB4","italic 600 54px/1.15 \'Playfair Display\'","let&rsquo;s be friends. I have snacks.")+'</div>')
    tag='<div style="position:absolute;left:0;right:0;top:1500px;text-align:center"><span style="background:rgba(0,0,0,.45);color:#fff;font:600 26px Montserrat;padding:5px 14px;border-radius:10px">#TargetPartner</span></div>' if key=="martini" else ""
    return G.png(f"hc_{key}{i}",f'{G.C.FONT}<div style="position:absolute;left:130px;right:130px;top:{top}px;text-align:center;text-wrap:balance"><span style="display:inline;background:#fff;color:#111;font:700 56px/1.42 Montserrat,Arial;letter-spacing:-1px;padding:8px 24px;border-radius:16px;-webkit-box-decoration-break:clone;box-decoration-break:clone">{t}</span></div>{tag}')
def build(key):
    segs,caps,song=V[key]; T=round(sum(d*k for _,_,d,k,_ in segs),2); ins=[]; tmp=[]
    for i,(f,ss,d,k,vf) in enumerate(segs):
        s=OUT/f"_{key}{i}.mp4"; tmp.append(s)
        run("-threads","2","-ss",ss,"-t",d,"-i",R/f,"-an","-vf",vf+f",setpts={k}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,trim=duration={d*k},setpts=PTS-STARTPTS,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",s); ins+=["-i",s]
    o=[cap(key,i,c[2],c[3]) for i,c in enumerate(caps)]
    for p in o: ins+=["-i",p]
    n=len(segs); fc="".join(f"[{i}:v]" for i in range(n))+f"concat=n={n}:v=1:a=0[m0]"
    for i,c in enumerate(caps): fc+=f";[m{i}][{n+i}:v]overlay=0:0:enable='gte(t,{c[0]})*lt(t,{c[1]})'[m{i+1}]"
    last=f"m{len(caps)}"; na=n+len(caps)
    if key in MARK:
        import brand_marks as B
        for j in range(3):
            q=OUT/f"_{key}d{j}.png"; B.doodle(q,"lemon",4,210,.13,seed=5+j); tmp.append(q); ins+=["-i",q]
            fc+=f";[{last}][{na}:v]overlay={MARK[key][0]}:{MARK[key][1]}:enable='eq(mod(floor(t*6),3),{j})'[k{j}]"; last=f"k{j}"; na+=1
    fc+=f";[{last}]format=yuv420p[v]"; out=OUT/f"{key}.mp4"
    run(*ins,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",fc,"-map","[v]","-map",f"{na}:a","-t",T,"-c:v","libx264","-preset","fast","-crf","18","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-movflags","+faststart",out)
    run("-i",out,"-ss","2","-i",ROOT.parent/f"music-incompetech/{song}.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",T,"-movflags","+faststart",OUT/f"{key}-fb.mp4")
    for x in tmp+o: pathlib.Path(x).unlink()
    print("ok",key,T,flush=True)
if __name__=="__main__":
    for k in sys.argv[1:] or V: build(k)
