"""Dec 28 2026: class Valentines tips list (winning 'moms swear by' look) + CLASSPARTY card.
List: https://amzn.to/4k1ptsj . Foil-heart stock clips, no people. Feb 14 2027 is a Sunday."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"val"
OUT = ROOT/"posts"/"valentine"; OUT.mkdir(parents=True, exist_ok=True)
TIPS = ["order them now. the week-of options are grim",
        "get the class list first. spelling counts, ask me how I know",
        "buy extras. there is always one more kid",
        "bubbles or pencils, not candy. nobody has to read a label",
        "five names a night. otherwise it's 24 at bedtime on the 13th"]
CLIPS = [("6761631","0.3"),("6761621","1"),("6761626","1")]; END = ("6761619","0.5")
SH = "text-shadow:0 2px 4px rgba(0,0,0,.65),0 0 26px rgba(0,0,0,.6)"
def vf(i, d, tag): return (f"[{i}:v]fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setpts=PTS-STARTPTS,"
    f"scale=w='trunc(1120*(1+0.05*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[{tag}]")
def build():
    items = "".join(f'<div style="margin:0 0 24px">{i+1}. {t}</div>' for i, t in enumerate(TIPS))
    t = G.png("cp_tips", f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px 26px;border-radius:30px;background:rgba(42,31,27,.66);color:#fff;'
        f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
        f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:50px">class valentine hacks<br>moms swear by</div>'
        f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    e = G.png("cp_end", f'{C.FONT}<div style="position:absolute;top:420px;left:130px;right:130px;text-align:center;color:#fff;{SH}">'
        f'<div style="font:600 72px \'Playfair Display\';line-height:1.08;letter-spacing:-2px">I put the good ones<br>in one list</div>'
        f'<div style="font:800 60px Montserrat;line-height:1.15;margin-top:60px">COMMENT<br>CLASSPARTY</div>'
        f'<div style="font:600 42px Montserrat;margin-top:44px">done before bedtime</div></div>')
    ins = []; p = []
    for i, (f, ss) in enumerate(CLIPS+[END]):
        d = 4.5 if i < 3 else 3.5
        ins += ["-ss", ss, "-t", str(d), "-i", str(ST/f"{f}.mp4")]; p.append(vf(i, d, f"c{i}"))
    ins += ["-i", str(t), "-i", str(e), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    a8 = M.doodle(OUT/"_a8.png", "butter" if "butter" in M.KIT else "lemon", 4, thick=.13, seed=7)
    ins += ["-loop","1","-framerate","30","-t","17","-i",str(a8)]
    MARKS = [(225,945,275,0,0,13.5),(120,165,1420,1,0,13.5),(170,860,1160,0,13.5,17),(110,225,390,2,13.5,17)]
    fc = ";".join(p)+(";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][4:v]overlay=0:0,format=yuv420p,setsar=1[a];[c3]eq=brightness=-0.08[c3d];[c3d][5:v]overlay=0:0,format=yuv420p,setsar=1[b];"
        "[a][b]concat=n=2:v=1:a=0[m0];[7:v]split=4[s0][s1][s2][s3]")
    for i,(sz,x,y,ph,t0,t1) in enumerate(MARKS):
        fc += f";[s{i}]scale={sz}:{sz},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-sz//2}:{y-sz//2}:enable='gte(t,{t0})*lt(t,{t1})'[m{i+1}]"
    fc += ";[m4]format=yuv420p[o]"
    out = OUT/"classparty.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-map","6:a","-t","17","-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",str(out)],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        "atrim=0:17,afade=t=in:d=0.3,afade=t=out:st=16:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t","17","-movflags","+faststart",str(OUT/"classparty-fb.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"classparty_cover.jpg")],check=True)
    for x in (t,e,a8): pathlib.Path(x).unlink()
if __name__ == "__main__": build()
