"""Dec 28 2026: hosting hacks list reel (winning 'hacks moms swear by' look) + The Fun One cover at the end.
All 5 tips are real tips from the book (content_parties.py)."""
import sys, pathlib, subprocess, base64
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"drinks"; BK = ROOT.parent/"amazon-kdp-party-book"
OUT = ROOT/"posts"/"partybook"; OUT.mkdir(parents=True, exist_ok=True)
TIPS = ["snacks across the room from the drinks. now people mingle", "ice goes in the cups, not the pitcher. no sad watery punch",
        "sticky note on every serving dish the night before", "ice + water chills the bubbly faster than ice alone",
        "nobody leaving? lights up 10%. load the dishwasher loudly"]
CLIPS = ["4482124", "5380055", "5929443"]
def build():
    items = "".join(f'<div style="margin:0 0 26px">{i+1}. {t}</div>' for i, t in enumerate(TIPS))
    t = G.png("hh_tips", f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px;border-radius:30px;background:rgba(20,14,10,.60);color:#fff;'
        f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
        f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:54px">party hosting hacks<br>moms swear by</div>'
        f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    cov = base64.b64encode((BK/"cover_front_v3.png").read_bytes()).decode()
    e = G.png("hh_end", f'{C.FONT}<div style="position:absolute;top:285px;left:130px;right:130px;text-align:center;color:#fff;text-shadow:0 2px 4px rgba(0,0,0,.6),0 0 24px rgba(0,0,0,.55)">'
        f'<div style="font:600 66px \'Playfair Display\';line-height:1.05;letter-spacing:-2px">all 5 are from this book</div>'
        f'<img src="data:image/png;base64,{cov}" style="width:600px;display:block;margin:38px auto 40px;box-shadow:0 18px 50px rgba(0,0,0,.45)">'
        f'<div style="font:800 54px Montserrat;line-height:1.1">10 PARTIES,<br>FULLY PLANNED</div></div>')
    ins = []; p = []
    for i, f in enumerate(CLIPS):
        ins += ["-ss", "0.5", "-t", "4", "-i", str(ST/f"{f}.mp4")]
        p.append(f"[{i}:v]fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,tpad=stop_mode=clone:stop_duration=4,trim=duration=4,setpts=PTS-STARTPTS,scale=w='trunc(1120*(1+0.05*t/4)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,eq=brightness=-0.06:saturation=0.95[c{i}]")
    ins += ["-loop", "1", "-t", "3.5", "-i", str(BK/"photo_10477130.jpg"), "-i", str(t), "-loop", "1", "-t", "3.5", "-i", str(e), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    a8 = M.doodle(OUT/"_a8.png", "lemon", 4, thick=.13, seed=7); a6 = M.doodle(OUT/"_a6.png", "lemon", 3, thick=.16, seed=5)
    ins += ["-loop","1","-framerate","30","-t","15.5","-i",str(a8),"-loop","1","-framerate","30","-t","15.5","-i",str(a6)]
    # (input, size, center x, center y, wiggle phase, start, end): stop-motion wiggle, 3 steps a second
    MARKS = [(7,245,940,275,0,0,12),(8,135,165,1240,1,0,12),(7,98,258,1340,2,0,12),
             (8,205,865,470,0,12,15.5),(7,145,215,1075,1,12,15.5),(8,92,880,1235,2,12,15.5)]
    fc = ";".join(p) + (";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][4:v]overlay=0:0,format=yuv420p,setsar=1[a];"
        "[3:v]fps=30,scale=1296:2304:force_original_aspect_ratio=increase,crop=1296:2304,boxblur=22,eq=brightness=-0.20,scale=1080:1920,setsar=1[b];"
        "[b][5:v]overlay=0:0:shortest=1,scale=w='trunc(1080*(1+0.02*t/3.5)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30,format=yuv420p[d];[a][d]concat=n=2:v=1:a=0[m0]")
    n7 = sum(m[0]==7 for m in MARKS); n8 = len(MARKS)-n7
    fc += f";[7:v]split={n7}" + "".join(f"[s7_{k}]" for k in range(n7)) + f";[8:v]split={n8}" + "".join(f"[s8_{k}]" for k in range(n8))
    k = {7:0, 8:0}
    for i, (inp, sz, x, y, ph, t0, t1) in enumerate(MARKS):
        fc += (f";[s{inp}_{k[inp]}]scale={sz}:{sz},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}]"
               f";[m{i}][r{i}]overlay={x-sz//2}:{y-sz//2}:enable='gte(t,{t0})*lt(t,{t1})'[m{i+1}]"); k[inp] += 1
    fc += f";[m{len(MARKS)}]format=yuv420p[o]"
    out = OUT/"hostinghacks.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-map","6:a","-t","15.5","-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",str(out)],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        "atrim=0:15.5,afade=t=in:d=0.3,afade=t=out:st=14.5:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t","15.5","-movflags","+faststart",str(OUT/"hostinghacks-fb.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"hostinghacks_cover.jpg")],check=True)
    t.unlink(); e.unlink(); a8.unlink(); a6.unlink()
if __name__ == "__main__": build()
