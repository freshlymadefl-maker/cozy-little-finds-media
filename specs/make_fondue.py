"""Dec 26 2026: Valentine's gift idea reel, Evelots 2-pack fondue mugs (B08L6XDW2Z). Owner's hook: no fondue pot to scrub.
One small color caption box per scene (Cozy kit). Stock clips amzvid/stock/fondue + seller photos src/fondue. No clip repeats."""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"fondue"; PH = ROOT/"src"/"fondue"
OUT = ROOT/"posts"/"valentine"; OUT.mkdir(parents=True, exist_ok=True)
F = '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600&display=swap" rel="stylesheet">'
# kind, file, start, seconds, crop filter, text, top px
S = [("v","41243746.mp4",3.0,2.7,"crop=iw*0.70:ih*0.70:iw*0.16:ih*0.29","valentine&rsquo;s gift idea:<br>fondue for two",300),
     ("v","6247912.mp4",1.0,2.6,"crop=iw*0.86:ih*0.86:x='iw*0.02+iw*0.10*t/2.6':y='ih*0.13-ih*0.08*t/2.6'","without scrubbing a<br>fondue pot at 10pm",300),
     ("p","p_81uEZl3UE8L.jpg",0,3.1,"crop=844:1500:x='30+330*t/3.1':y=0","it&rsquo;s just a mug with<br>a candle under it",300),
     ("p","p_71GHzOhgINL.jpg",0,3.1,"crop=726:1290:x='120+430*t/3.1':y=0","2 mugs, 4 forks, 8 candles.<br>wine not included. rude.",300),
     ("v","8803783.mp4",0.6,3.5,"crop=iw*0.94:ih*0.94","add strawberries.<br>call it dinner.",300)]
def box(t, top, bg="#D13F2F", fg="#FBF6EE", size=70):
    return (f'<div style="position:absolute;top:{top}px;left:0;right:0;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};'
            f'font:500 {size}px Lora;line-height:1.2;letter-spacing:-1px;padding:20px 34px 26px">{t}</div></div>')
def main():
    T = sum(s[3] for s in S); ins = []; p = []; t = 0; ov = []
    bodies = [(f"fd{i}", F + box(s[5], s[6])) for i, s in enumerate(S)] + [("fdc", F + box("comment <b style='font-weight:600'>FONDUE</b><br>for the link", 560, "#F2B5B5", "#2B2622", 66))]
    with ThreadPoolExecutor(3) as ex: pngs = list(ex.map(lambda b: G.png(*b), bodies))
    for i, (k, f, ss, d, crop, *_ ) in enumerate(S):
        if k == "v": ins += ["-ss", str(ss), "-t", str(d+.2), "-i", str(ST/f)]; pre = "fps=30,"
        else: ins += ["-loop","1","-framerate","30","-t",str(d+.2),"-i",str(PH/f)]; pre = ""
        p.append(f"[{i}:v]{pre}setpts=PTS-STARTPTS,{crop},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=2,trim=duration={d},setpts=PTS-STARTPTS[c{i}]")
    n = len(S); p.append("".join(f"[c{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v0]")
    for i, s in enumerate(S): ov.append((t, t + s[3])); t += s[3]
    ov.append((T - 2.2, T + 1))
    for i, (a, b) in enumerate(ov): p.append(f"[v{i}][{n+i}:v]overlay=0:0:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[v{i+1}]")
    for q in pngs: ins += ["-i", str(q)]
    out = OUT/"fondue.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",";".join(p)+f";[v{len(ov)}]format=yuv420p[o]","-map","[o]","-map",f"{n+len(pngs)}:a",
        "-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","1","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"fondue-fb.mp4")], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss","0.8","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"fondue_cover.jpg")], check=True)
    for q in pngs: q.unlink()
    print("ok", T)
if __name__ == "__main__": main()
