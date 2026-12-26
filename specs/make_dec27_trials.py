"""Trial reels for Dec 27 2026: (1) boxstore = long kid-story text (butter-meme style), (2) scissors = owner clip, product in use.
Usage: python specs/make_dec27_trials.py [boxstore|scissors] -> posts/dec27/<name>.mp4 (IG, silent) + -fb.mp4 (CC BY music) + -cover.jpg"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G, make_jan11_reels as J
ROOT = J.ROOT; OUT = ROOT / "posts" / "dec27"; OUT.mkdir(parents=True, exist_ok=True); ST = ROOT.parent / "amzvid" / "stock"
def boxstore():
    ls = ["The kids have been playing with the box since Friday.", "It&rsquo;s a store now.", "I&rsquo;ve spent $14 there.", "They don&rsquo;t do returns."]
    body = (f'{G.C.FONT}<div style="position:absolute;top:400px;left:130px;width:760px;padding:52px 40px 34px;border-radius:30px;background:rgba(20,14,10,.62);color:#fff;'
            'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
            '<div style="font:600 70px \'Playfair Display\';line-height:1.08;letter-spacing:-2px;margin-bottom:54px">I spent three months picking the perfect presents.</div>'
            + "".join(f'<div style="font:600 50px Montserrat;line-height:1.25;margin-bottom:34px">{l}</div>' for l in ls) + '</div>')
    G.OUT = OUT; t = G.png("boxstore", body); o = OUT / "boxstore.mp4"
    fc = (f"[0:v]setpts=PTS-STARTPTS[a0];[1:v]setpts=PTS-STARTPTS[a1];"
          + ";".join(f"[a{i}]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=5,trim=duration=5,setpts=PTS-STARTPTS,eq=brightness=-0.03[c{i}]" for i in (0, 1))
          + ";[c0][c1]concat=n=2:v=1:a=0[v];[v][2:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","1","-t","5","-i",str(ST/"gift/6308497.mp4"),"-ss","1","-t","5","-i",str(ST/"gift/35084696.mp4"),"-i",str(t),
        "-filter_complex",fc,"-map","[o]","-t","10","-c:v","libx264","-preset","veryfast","-crf","20","-movflags","+faststart",str(o)], check=True)
    t.unlink(); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(o),"-ss","2","-i",str(J.MUS/"easy_lemon.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        "atrim=0:10,afade=t=in:d=0.3,afade=t=out:st=9:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-ar","44100","-t","10","-movflags","+faststart",str(OUT/"boxstore-fb.mp4")], check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","1","-i",str(o),"-frames:v","1","-q:v","2",str(OUT/"boxstore-cover.jpg")], check=True)
def scissors():
    J.OUT = OUT
    J.J["scissors"] = ("small/scotch-titanium-scissors.mp4", J.CROP, ["I BOUGHT", "NEW SCISSORS.", "I'VE TOLD NO ONE."], "the last pair lived 9 days.", J.BIO,
        [(13.6, 2.4, "hook"), (4.0, 2.2, "hook"), (11.0, 2.6, "mid"), (19.6, 2.4, "end")], "lobby_time")
    J.build("scissors")
if __name__ == "__main__":
    for n in sys.argv[1:] or ["boxstore", "scissors"]: globals()[n]()
