"""Moving Story pair (owner, Dec 28 2026: "include moving elements... or even stock videos in the background sometimes").
Meta can't put a link sticker on a VIDEO Story, so make 2: a ~5s video whose lines pop in one by one, then a still of the same clip that carries the link sticker.
make(name, clip, start, ["line 1","line 2","line 3"], top_of_still=["line"], under="line", disc="amazon|target|own", mark=(x,y))"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import photo_story as P, brand_marks as B
G, OUT = P.G, P.OUT
def make(name, clip, ss, lines, top, under, disc, mark=(760, 330), T=5.0):
    H = G.C.FONT; n = len(lines); fit = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    ins = ["-ss", str(ss), "-t", str(T), "-i", str(clip)]; fc = [f"[0:v]{fit},setsar=1,fps=30,setpts=PTS-STARTPTS[v0]"]; tmp = []
    for i, t in enumerate(lines):
        y = 700+128*i
        p = pathlib.Path(G.png(f"mv{i}", H+f'<div style="position:absolute;left:130px;top:{y}px;background:#111;color:#fff;font:700 62px Inter,Arial;letter-spacing:-1.5px;padding:18px 28px 20px;border-radius:14px;white-space:nowrap">{t}</div>')); tmp.append(p)
        ins += ["-i", str(p)]; a = 0 if i == 0 else 1.1*i+.2     # first line on screen from frame 1
        fc.append(f"[v{i}][{i+1}:v]overlay=0:'if(lt(t,{a+.12}),14,0)':enable='gte(t,{a})'[v{i+1}]")
    for j in range(3):
        p = OUT/f"_d{j}.png"; B.doodle(p, "lemon", 4, 230, .13, seed=5+j); tmp.append(p); ins += ["-i", str(p)]
        fc.append(f"[v{n+j}][{n+1+j}:v]overlay={mark[0]}:{mark[1]}:enable='eq(mod(floor(t*6),3),{j})'[v{n+j+1}]")
    out = OUT/f"{name}-1.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",";".join(fc),"-map",f"[v{n+3}]","-map",f"{n+4}:a","-t",str(T),"-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    still = OUT/"_still.png"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss+T-.05),"-i",str(clip),"-frames:v","1","-vf",fit,str(still)], check=True)
    P.make(f"{name}-2", str(still), disc, top, under)
    for p in tmp+[still]: p.unlink(missing_ok=True)
if __name__ == "__main__":
    make("sample-candles", G.C.ROOT.parent/"amzvid/stock/gal/20382698.mp4", 10.5, ["reasons i'm fine:", "one candle", "two candles"], ["ok, eleven candles"], "still fine", "amazon", (770, 420))
