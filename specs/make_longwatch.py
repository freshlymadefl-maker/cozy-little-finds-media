"""Dec 22 2026: longer-watch list reels (hacks look). Proof: every IG reel over 1,000 views Dec 12-22 had 5.2s+ avg watch time.
Usage: python specs/make_longwatch.py [key ...]  -> posts/longwatch/<key>.mp4 (IG, silent) + <key>-fb.mp4 (CC BY music)"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
C = G.C; ROOT = C.ROOT; ST = ROOT.parent / "amzvid" / "stock"
OUT = ROOT / "posts" / "longwatch"; OUT.mkdir(parents=True, exist_ok=True)
L = {
 "weekbetween": ("things I say between<br>Christmas and New Year&rsquo;s", ["&lsquo;what day is it?&rsquo; (every day)",
   "&lsquo;is this cheese still good?&rsquo; (it&rsquo;s fine)", "&lsquo;yes, cookies count as breakfast&rsquo;",
   "&lsquo;we are NOT buying anything else&rsquo; *adds to cart*", "&lsquo;go play with one of your 47 new toys&rsquo;"],
   ["lw/6610061", "lw/17041569", "lw/20736942"], "easy_lemon"),
 "winterbreak": ("how to survive the rest<br>of winter break", ["snack basket at 9am. when it&rsquo;s empty, it&rsquo;s empty",
   "one outing a day. the mailbox counts", "&lsquo;quiet time&rsquo; is for everyone. especially you",
   "bath at 2pm. it&rsquo;s basically a water park", "hide one new toy now. bring it out Thursday"],
   ["lw/12742709", "lw/41489970", "lw/10758625"], "lobby_time"),
 "nyetimeline": ("my New Year&rsquo;s Eve,<br>hour by hour", ["7:00 cheese board. feeling glamorous", "7:45 pajamas. still glamorous",
   "8:30 play the kids last year&rsquo;s countdown. they cheer", "9:15 asleep on the couch, mouth open",
   "12:00 woken up by fireworks. personally offended"],
   ["lw/18486442", "lw/8472663", "lw/19732710"], "funkorama"),
 "resolutions": ("my realistic<br>2027 resolutions", ["drink the coffee while it&rsquo;s hot. once", "answer texts the same month I get them",
   "stop saying &lsquo;5 more minutes&rsquo; when I mean 40", "wash, dry AND fold on the same day. dream big",
   "go to Target for one thing. leave with four"],
   ["lw/6187193", "lw/37542103", "lw/6185247"], "easy_lemon"),
 "schoolnight": ("night-before-school hacks<br>moms swear by", ["find BOTH shoes tonight. put them by the door",
   "check the backpack. there&rsquo;s a sandwich from December in it", "pack lunches while you clean up dinner",
   "set out clothes for the whole week, one pile a day", "alarm 15 minutes early. drink your coffee alone"],
   ["lw/12893529", "lw/6391707", "lw/34208854"], "lobby_time"),
 "ninepm": ("things kids only<br>remember at 9pm", ["the poster board. due tomorrow", "&lsquo;I signed you up to bring 24 cupcakes&rsquo;",
   "the library book from October", "their shoes haven&rsquo;t fit since Thanksgiving", "tomorrow is pajama day. or it was today"],
   ["lw/30133842", "lw/7577435", "lw/19798257"], "funkorama"),
 "treedown": ("things I did instead of<br>taking down the tree", ["alphabetized the spices", "looked up what a gutter guard costs",
   "made a chart for who takes down the tree", "sat by the tree. honestly, it looks great", "renamed it the winter tree. problem solved"],
   ["lw/5919082", "lw/6663326", "xmas/6173546"], "easy_lemon"),
 "dinnerhacks": ("weeknight dinner hacks<br>moms swear by", ["breakfast for dinner is still dinner", "put raw veggies out while they&rsquo;re starving. gone",
   "double the soup. freeze half for a bad Tuesday", "one rotisserie chicken = 3 dinners", "name it something fun. &lsquo;leftovers&rsquo; is now &lsquo;buffet night&rsquo;"],
   ["lw/37876542", "lw/13152669", "lw/40909650_crop"], "lobby_time"),
}
def build(key):
    title, tips, clips, song = L[key]
    items = "".join(f'<div style="margin:0 0 26px">{'' if key == 'nyetimeline' else f'{i+1}. '}{t}</div>' for i, t in enumerate(tips))
    body = (f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px;border-radius:30px;background:rgba(20,14,10,.58);color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
            f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:60px">{title}</div>'
            f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    t = G.png("lw_" + key, body); ins = []; p = []
    for i, f in enumerate(clips):
        ins += ["-ss", "1", "-t", "4", "-i", str(ST / f"{f}.mp4")]
        p.append(f"[{i}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=4,trim=duration=4,setpts=PTS-STARTPTS,eq=brightness=-0.06:saturation=0.95[c{i}]")
    fc = ";".join(p) + ";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0,format=yuv420p[o]"
    out = OUT / f"{key}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-i",str(t),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",fc,"-map","[o]","-map","4:a",
                    "-t","12","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/f"music-incompetech/{song}.mp3"),"-map","0:v","-map","1:a","-c:v","copy",
                    "-af","atrim=0:12,afade=t=in:d=0.3,afade=t=out:st=11:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t","12","-movflags","+faststart",str(OUT/f"{key}-fb.mp4")], check=True)
    t.unlink(); print("ok", key)
if __name__ == "__main__":
    for k in sys.argv[1:] or L: build(k)
