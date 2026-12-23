"""Weekly-posts run Dec 23 2026: product-in-motion reels for Jan 12-17 from never-posted owner clips.
Same look as make_jan_remakes.py. The 'small' clips carry an old caption at the top, so they are cropped below it.
Usage: python specs/make_jan11_reels.py [name ...] -> posts/jan11/<name>.mp4 (silent) + <name>-fb.mp4 (CC BY music) + cover"""
import sys, subprocess, pathlib, tempfile, os, shutil
from PIL import ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent; AV = ROOT.parent / "amzvid"; MUS = ROOT.parent / "music-incompetech"
OUT = ROOT / "posts" / "jan11"; OUT.mkdir(parents=True, exist_ok=True)
CROP = "crop=604:1075:58:205,"
G = "eq=brightness=0.04:contrast=1.05:gamma=1.06:saturation=1.08,colorbalance=rs=-0.03:bs=0.04:rm=-0.03:bm=0.04"
ZP = "scale=2160:3840,zoompan=z='if(lt(on,9),1+0.12*on/9,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
BIO = ["link in bio > Amazon", "follow for the finds"]
# name: (clip, crop, hook, mid, end, segments[(start, dur, kind)], song)
J = {
 "arcade": ("small/pacman-mini-arcade.mp4", CROP, ["i'm not addicted.", "i'm on level 2."], "fits on a desk. ruins a workday.", ["comment ARCADE for the link", "follow for the finds"],
            [(4.0, 2.2, "hook"), (18.0, 1.8, "hook"), (28.0, 2.8, "mid"), (42.0, 3.2, "end")], "funkorama"),
 "sharpener": ("small/jarlink-pencil-sharpener.mp4", CROP, ["40 PENCILS", "IN THIS HOUSE.", "NOT ONE SHARP."], "homework excuse: gone.", BIO,
            [(3.0, 2.4, "hook"), (7.6, 1.8, "hook"), (20.2, 2.8, "mid"), (24.6, 3.0, "end")], "easy_lemon"),
 "whisk": ("raw/IMG_0381.MOV", "", ["IT'S FLAT.", "TWIST IT.", "NOW IT'S A WHISK."], "the drawer closes again.", BIO,
            [(13.4, 2.2, "hook"), (16.9, 2.2, "hook"), (20.0, 2.8, "mid"), (28.2, 2.7, "end")], "lobby_time"),
 "wingspin": ("small/gold-wing-spinner.mp4", CROP, ["BOUGHT IT", "TO RELAX.", "NOW IT'S WAR."], "house record: not mine.", ["comment WINGSPIN for link", "follow for the finds"],
            [(10.4, 2.2, "hook"), (12.8, 1.9, "hook"), (15.0, 2.8, "mid"), (4.2, 3.0, "end")], "funkorama"),
 "watercolor": ("small/watercolor-four-steps.mp4", CROP, ["new hobby.", "low stakes.", "no talent needed."], "150 little things to paint.", BIO,
            [(0.9, 3.2, "hook"), (4.1, 3.6, "mid"), (10.4, 2.6, "end")], "easy_lemon"),
}
BOXED = {"arcade": 1310, "watercolor": 310}  # busy background: hook + cards go in white boxes from this y
for _n in list(J):  # TikTok copies: no comment DMs or bio link there
    J[_n + "-tt"] = (*J[_n][:4], ["linked on my Instagram", "follow for the finds"], *J[_n][5:])
BOXED |= {k + "-tt": v for k, v in list(BOXED.items())}
def fit(ls, path, size, width):
    while max(ImageFont.truetype(path, size).getlength(l) for l in ls) > width: size -= 2
    return size
def build(name):
    clip, crop, hook, mid, end, segs, song = J[name]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
        t = pathlib.Path(td); shutil.copy(r"C:\Windows\Fonts\timesbd.ttf", t/"f.ttf"); shutil.copy(r"C:\Windows\Fonts\courbd.ttf", t/"c.ttf")
        for n, s in [("m", mid), ("e0", end[0]), ("e1", end[1])] + [(f"h{i}", h) for i, h in enumerate(hook)]: (t/f"{n}.txt").write_text(s)
        hs = fit(hook, str(t/"f.ttf"), 104, 800); ms = fit([mid], str(t/"c.ttf"), 50, 760)
        box = lambda f, y, s: f"drawtext=fontfile=c.ttf:textfile={f}.txt:fontsize={s}:fontcolor=black:box=1:boxcolor=white@0.95:boxborderw=18:x=(w-tw)/2:y={y}"
        H = ",".join(f"drawtext=fontfile=f.ttf:fontsize={hs}:fontcolor=white:borderw=6:bordercolor=black:x=(w-tw)/2:textfile=h{i}.txt:y={320+118*i}" for i in range(len(hook)))
        # top placement: never over the product mid-frame
        ov = {"hook": H, "mid": box("m", 330, ms), "end": box("e0", 330, 50) + "," + box("e1", 430, 50)}
        if name in BOXED:
            y = BOXED[name]; bs = fit(hook, str(t/"c.ttf"), 72, 760)
            ov = {"hook": ",".join(box(f"h{i}", y + i*(bs+44), bs) for i in range(len(hook))), "mid": box("m", y, ms), "end": box("e0", y, 50) + "," + box("e1", y+96, 50)}
        ad = "drawtext=fontfile=c.ttf:text='#ad':fontsize=40:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=10:x=140:y=" + ("290" if name.startswith("arcade") else "1470")
        for i, (s, d, k) in enumerate(segs):
            vf = f"{crop}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,{ZP if i == 0 else ''}{G},{ov[k]},{ad},format=yuv420p"
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(s),"-t",str(d),"-i",str(AV/clip),"-vf",vf,"-an","-threads","3","-c:v","libx264","-preset","veryfast","-crf","19",f"s{i}.mp4"], check=True, cwd=td)
        (t/"l.txt").write_text("".join(f"file 's{i}.mp4'\n" for i in range(len(segs))))
        o = OUT/f"{name}.mp4"
        subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i","l.txt","-c","copy","-movflags","+faststart",str(o)], check=True, cwd=td)
    L = sum(s[1] for s in segs)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(o),"-ss","2","-i",str(MUS/f"{song}.mp3"),"-map","0:v","-map","1:a","-c:v","copy","-af",
        f"atrim=0:{L},afade=t=in:d=0.3,afade=t=out:st={L-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-ar","44100","-t",str(L),"-movflags","+faststart",str(OUT/f"{name}-fb.mp4")], check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","1","-i",str(o),"-frames:v","1","-q:v","2",str(OUT/f"{name}-cover.jpg")], check=True)
    print("ok", name)
if __name__ == "__main__":
    for n in sys.argv[1:] or J: build(n)
