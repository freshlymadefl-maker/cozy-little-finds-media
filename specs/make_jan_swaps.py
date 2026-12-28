"""Dec 28 2026: replacements for the scheduled toy posts (owner: no toys unless Valentine's or our own games).
Two looks so they don't all match: tips list (classparty look) and stacked caps (galpals look). No people, each clip once."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"; OUT = ROOT/"posts"/"jan-swaps"; OUT.mkdir(parents=True, exist_ok=True)
LISTS = {
 "leftovers": ("what&rsquo;s in my house<br>on December 28", ["half a cheese ball. nobody will claim it", "one gift I forgot to give someone",
   "six rolls of tape. last week: zero", "a bag of bows I&rsquo;m &lsquo;saving&rsquo;", "me, in the pantry, with the good chocolate"],
   [("lw/8472663",1),("gift/35084696",1),("lw/41489970",1)], "easy_lemon", "pink"),
 "morning": ("a school morning,<br>word for word", ["&lsquo;shoes.&rsquo;", "&lsquo;SHOES.&rsquo;", "&lsquo;that&rsquo;s not breakfast. fine. it&rsquo;s breakfast&rsquo;",
   "&lsquo;what do you mean, it&rsquo;s due today&rsquo;", "&lsquo;have the best day! I love you!&rsquo; *sits in silence*"],
   [("gift/27938665",1),("lw/12742709",1),("lw/20736942",1)], "funkorama", "lemon"),
 "hosts": ("signs you&rsquo;re the friend<br>who always hosts", ["you own three sizes of tongs", "the nice napkins have a hiding spot",
   "&lsquo;just bring yourself&rsquo; (you have a spreadsheet)", "there&rsquo;s laundry in the bathtub. curtain closed", "everyone leaves. you eat the dip standing up"],
   [("drinks/5380055",1),("drinks/8677724",1),("drinks/8345819",1)], "lobby_time", "lemon"),
 "datenight": ("date night at home,<br>hour by hour", ["8:00 bedtime. so close", "8:40 someone needs water", "9:05 we light the candle",
   "9:12 we discuss the dishwasher", "9:30 asleep. holding hands, technically"],
   [("gal/20382698",11),("val/6575922",1),("drinks/7270490",1)], "easy_lemon", "pink"),
 "cart": ("what&rsquo;s in my cart<br>at 11pm", ["one nice lamp. for the life I&rsquo;m about to have", "a second lamp. for balance",
   "vitamins I will take twice", "a label maker. I have labeled nothing", "tape. I only checked out the tape"],
   [("calm/10374888",1),("ny/6343809",1),("calm/6837581",1)], "lobby_time", "blue"),   # brighter Dec 28 (owner OK)
 "weekend": ("how to survive a<br>3-day weekend", ["one outing a day. the library is free and warm", "breakfast for dinner. nobody complains",
   "build the fort Friday. it lives there till Monday", "everyone gets a screen hour. make it your nap", "Monday bedtime is 7:30. yours too"],
   [("fondue/6618573",1),("calm/6791586",1),("fondue/34145275",1)], "easy_lemon", "pink"),
 "texts": ("texts every mom friend<br>has sent", ["&lsquo;omw!&rsquo; (still in the shower)", "&lsquo;we need to do dinner soon&rsquo; (since 2024)",
   "&lsquo;wait is it pajama day or picture day&rsquo;", "&lsquo;omg just seeing this&rsquo; (saw it Tuesday)", "&lsquo;wine?&rsquo; (a complete sentence)"],
   [("gal/7575691",1),("gal/8085048",1),("drinks/37141469",1)], "funkorama", "lemon"),
}
STACKS = {
 "alone": ([("lw/17713400",1),("lw/17041569",1),("lw/7577435",1),("gift/5607537",1)], "easy_lemon", "lemon",
   [("if I ever get",["20 MINUTES","ALONE"],150,""),("first, I’d",["SIT IN","THE PARKED","CAR"],150,"on purpose"),
    ("then I’d",["DRINK ONE","HOT COFFEE"],140,"with both hands"),("and then",["GO BACK IN"],150,"because I miss them. don’t tell them.")]),
 "room": ([("ny/39109105",1),("ny/40817852",1),("ny/39121933",1),("ny/40817861",1)], "funkorama", "pink",
   [("things I",["WALK INTO","A ROOM FOR"],138,""),("my phone.",["IT’S IN","MY HAND"],160,""),
    ("scissors.",["WE OWN NINE.","WE CAN FIND","NONE."],126,""),("no idea.",["SO I’LL HAVE","A SNACK"],134,"")]),
}
SF = '<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@800&family=Libre+Baskerville:ital@1&display=swap" rel="stylesheet">'
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)], check=True)
def finish(key, segs, over, T, song, color, marks):
    d = M.doodle(OUT/f"_{key}.png", color, 4, thick=.13, seed=7); ins=[]; p=[]; n=len(segs)
    for i,(f,ss,dur) in enumerate(segs):       # decode + shrink one 4k clip at a time (memory)
        s = OUT/f"_{key}{i}.mp4"
        run("-threads","2","-ss",ss,"-t",dur+.3,"-i",ST/f"{f}.mp4","-an","-vf",f"fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},setpts=PTS-STARTPTS,"
            f"scale=w='trunc(1120*(1+0.05*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,eq=brightness=-0.05,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16",s); ins += ["-i",s]
    for o,_,_ in over: ins += ["-i",o]
    ins += ["-loop","1","-framerate","30","-t",T,"-i",d,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    fc = "".join(f"[{i}:v]" for i in range(n))+f"concat=n={n}:v=1:a=0[o0]"
    for i,(o,a,b) in enumerate(over): fc += f";[o{i}][{n+i}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[o{i+1}]"
    k=len(over); fc += f";[o{k}]null[m0];[{n+k}:v]split={len(marks)}"+"".join(f"[s{i}]" for i in range(len(marks)))
    for i,(z,x,y) in enumerate(marks):
        fc += f";[s{i}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{i},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-z//2}:{y-z//2}[m{i+1}]"
    fc += f";[m{len(marks)}]format=yuv420p[v]"; out = OUT/f"{key}.mp4"
    run(*ins,"-filter_complex",fc,"-map","[v]","-map",f"{n+k+1}:a","-t",T,"-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",out)
    run("-i",out,"-ss","2","-i",ROOT.parent/f"music-incompetech/{song}.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",T,"-movflags","+faststart",OUT/f"{key}-fb.mp4")
    run("-ss","1","-i",out,"-frames:v","1","-q:v","3",OUT/f"{key}_cover.jpg")
    for x in [d]+[o for o,_,_ in over]+[OUT/f"_{key}{i}.mp4" for i in range(n)]: pathlib.Path(x).unlink()
    print("ok",key)
def lst(key):
    title,tips,clips,song,color = LISTS[key]
    items = "".join(f'<div style="margin:0 0 26px">{"" if key=="datenight" else f"{i+1}. "}{t}</div>' for i,t in enumerate(tips))
    t = G.png("js_"+key, f'{C.FONT}<div style="position:absolute;top:330px;left:130px;right:130px;padding:40px 36px 22px;border-radius:30px;background:rgba(42,31,27,.66);color:#fff;text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
        f'<div style="font:600 66px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:54px">{title}</div><div style="font:600 45px Montserrat;line-height:1.25">{items}</div></div>')
    finish(key,[(f,s,4) for f,s in clips],[(t,0,99)],12,song,color,[(210,930,330),(120,160,1400)])
def stk(key):
    clips,song,color,sc = STACKS[key]; over=[]; D=3
    for i,(small,lines,size,foot) in enumerate(sc):
        ft = f'<div style="font:italic 400 50px \'Libre Baskerville\';margin-top:44px">{foot}</div>' if foot else ""
        over.append((G.png(f"js_{key}{i}", f'{SF}<div style="position:absolute;inset:0;width:1080px;height:1920px;background:rgba(30,18,16,.36)"></div><div style="position:absolute;top:620px;left:110px;right:110px;text-align:center;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.6)">'
            f'<div style="font:italic 400 60px \'Libre Baskerville\';margin-bottom:46px">{small}</div><div style="font:800 {size}px \'League Spartan\';line-height:1.02;letter-spacing:-1px;white-space:nowrap">{"<br>".join(lines)}</div>{ft}</div>'),i*D,(i+1)*D if i<len(sc)-1 else 99))
    finish(key,[(f,s,D) for f,s in clips],over,D*len(sc),song,color,[(200,860,480),(120,230,1330)])
if __name__ == "__main__":
    for k in sys.argv[1:] or [*LISTS,*STACKS]: (lst if k in LISTS else stk)(k)
