"""Dec 26 2026 (owner: this->that list as a reel, like our winning list reels, + drink photo with one small color caption).
Color caption box (Cozy kit red, serif) from frame 1, white list card from 1.4s. Clips: amzvid/stock/drinks (hands only)."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"drinks"
OUT = ROOT/"posts"/"kit2027"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "little ways I&rsquo;m upgrading<br>my life in 2027"
ROWS = [("&lsquo;we should do dinner soon&rsquo;", "actually picking a day"), ("scrolling in bed", "reading in bed. for four minutes"),
        ("hiding in the bathroom", "hiding in the bathroom with a snack"), ("cleaning before people come over", "dimming the lights"),
        ("saying &lsquo;I&rsquo;m fine&rsquo;", "saying &lsquo;I&rsquo;m hungry&rsquo;"), ("owning 14 tote bags", "remembering one"),
        ("buying another planner", "opening the one I have")]
CLIPS = [("6624860", 0.2, 3.2), ("8958038", 0.5, 5.3), ("8677724", 0.5, 5.5)]
F = C.FONT + '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">'
cap = (f'<div style="position:absolute;top:290px;left:0;right:0;text-align:center"><div style="display:inline-block;background:#D13F2F;color:#FBF6EE;'
       f'font:500 62px Lora;line-height:1.22;letter-spacing:-1px;padding:20px 34px 26px">{TITLE}</div></div>')
rows = "".join(f'<div style="margin:0 0 17px"><span style="color:#6d625a">{a}</span> <b style="color:#D13F2F">&rarr;</b><br><b>{b}</b></div>' for a, b in ROWS)
card = (f'<div style="position:absolute;top:540px;left:130px;right:130px;background:#fff;border-radius:34px;padding:38px 40px 20px;color:#2B2622;'
        f'font:500 42px \'DM Sans\';line-height:1.24">{rows}</div>')
def main():
    t1 = G.png("up_cap", F + cap); t2 = G.png("up_card", F + card); ins = []; p = []
    for i, (f, ss, d) in enumerate(CLIPS):
        ins += ["-ss", str(ss), "-t", str(d), "-i", str(ST/f"{f}.mp4")]
        p.append(f"[{i}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=5,trim=duration={d},setpts=PTS-STARTPTS[c{i}]")
    T = sum(d for *_, d in CLIPS)
    fc = ";".join(p) + f";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0[w];[w][4:v]overlay=0:0:enable='gte(t,1.4)',format=yuv420p[o]"
    out = OUT/"upgrades.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-i",str(t1),"-i",str(t2),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",fc,"-map","[o]","-map","5:a",
        "-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/funkorama.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"upgrades-fb.mp4")], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"upgrades_cover.jpg")], check=True)
    t1.unlink(); t2.unlink(); print("ok", T)
if __name__ == "__main__": main()
