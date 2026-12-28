"""Dec 28 2026: '5 things to do in January' useful list test (trial reel Dec 31). Own wording, color boxes, no dark panel.
Facts: Feb 14 2027 is a Sunday, Easter is March 28 2027. If it passes 1,000 views, re-post a week later over new CLIPS."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
C = G.C; ROOT = C.ROOT; ST = ROOT.parent/"amzvid"/"stock"/"calm"
OUT = ROOT/"posts"/"january5"; OUT.mkdir(parents=True, exist_ok=True)
TITLE = "5 things to do in January<br>so the whole year is easier"
TIPS = [("ask off for spring break.", "Easter 2027 is early: March 28. your coworker already asked"),
        ("look up camp sign-up dates.", "set an alarm. it&rsquo;s concert tickets with sunscreen"),
        ("put every birthday in your phone.", "with a reminder one week before, not that morning"),
        ("book all the dentist visits at once.", "one bad morning and you&rsquo;re done"),
        ("order the class valentines.", "future you is tired. be nice to her")]
CLIPS = ["8604914", "16565432", "6821999"]; D = 5.4; T = 16
F = C.FONT + '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">'
def build():
    rows = "".join(f'<div style="margin:0 0 26px"><b>{i+1}. {a}</b><br><span style="color:#5d4c44">{b}</span></div>' for i, (a, b) in enumerate(TIPS))
    t = G.png("j5", F + f'<div style="position:absolute;top:300px;left:0;right:0;text-align:center"><div style="display:inline-block;background:#F3C3CB;color:#2A1F1B;'
        f'font:500 62px Lora;line-height:1.2;letter-spacing:-1px;padding:20px 34px 26px">{TITLE}</div></div>'
        f'<div style="position:absolute;top:530px;left:130px;right:130px;background:#fff;border-radius:34px;padding:40px 40px 14px;color:#2A1F1B;font:500 42px \'DM Sans\';line-height:1.24">{rows}</div>')
    a = M.doodle(OUT/"_a.png", "lemon", 4, thick=.13, seed=7); ins = []; p = []
    for i, f in enumerate(CLIPS):
        ins += ["-ss", "0.5", "-t", str(D), "-i", str(ST/f"{f}.mp4")]
        # zoom-punch in the first 0.3s of clip 1, then a slow drift
        z = f"1+0.12*min(t/0.3,1)+0.03*t/{D}" if i == 0 else f"1+0.05*t/{D}"
        p.append(f"[{i}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration={D},trim=duration={D},setpts=PTS-STARTPTS,"
                 f"scale=w='trunc(1080*({z})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[c{i}]")
    ins += ["-i", str(t), "-loop", "1", "-framerate", "30", "-t", str(T), "-i", str(a), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    fc = ";".join(p) + ";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0[m0];[4:v]split=2[s0][s1]"
    for i, (sz, x, y, ph) in enumerate([(200, 925, 250, 0), (125, 170, 1500, 1)]):
        fc += f";[s{i}]scale={sz}:{sz},format=rgba,rotate='0.16*(mod(floor(t*3)+{ph},3)-1)':c=none[r{i}];[m{i}][r{i}]overlay={x-sz//2}:{y-sz//2}[m{i+1}]"
    out = OUT/"january5.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc+";[m2]format=yuv420p[o]","-map","[o]","-map","5:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","19","-c:a","aac","-movflags","+faststart",str(out)],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/easy_lemon.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        f"atrim=0:{T},afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",str(T),"-movflags","+faststart",str(OUT/"january5-fb.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(out),"-frames:v","1","-q:v","3",str(OUT/"january5_cover.jpg")],check=True)
    t.unlink(); pathlib.Path(a).unlink()
if __name__ == "__main__": build()
