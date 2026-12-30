"""Club Target Dec 27 2026: 4 new challenge pairs (story + reel share a render). Color kit + Lora box from make_target_dec26.
play  -> 1c5b/1c59 #TargetBullseyesPlayground: Mini Calendar 95295384 $3, Desktop Calendar w/ Sticky Notes 95295361 $5, Stationery Set 95295349 $5
bored -> 1c58/1c56 #TargetBoredomBusters: Mondo Llama Ceramic Butterfly 83914756 $5, Coloring Roll 92032754 $5, 8ct Melty Beads 94808352 $10
well  -> 1c55/1c53 #TargetWellnessReset: Owala 24oz FreeSip 1012180040 $29.99, G&G Honey Oat Protein Granola 94884530 $4.99, All In Motion 3mm Yoga Mat 94937663 $15
reset -> 1c52/1c50 #TargetFreshStart: Blue Sky 2027 Arness Planner 95078255 $7.99, Brightroom 3pk Medium Trays 85665005 $3, 3pk Long Trays 85665006 $2
Prices = target.com Dec 27 2026. Also writes *_ttm.mp4 (Kevin MacLeod mux) for Facebook."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import make_target_dec26 as M, make_tt_music as T
from make_target_dec26 import RED, LEMON, BLUE, CREAM, INK, shot, ov, card, full, TMP
M.SRC = M.ROOT / "src/target/dec27"; OUT = M.ROOT / "posts/target/dec27"; OUT.mkdir(parents=True, exist_ok=True)
T.TRACKS = [("lobby_time.mp3", 2), ("easy_lemon.mp3", 2), ("funkorama.mp3", 2)]
PINK, BLOOD = "#F3C3CB", "#6E1423"   # owner Dec 28: never red + yellow together
TAG = "#TargetPartner #ClubTarget #Target"


def end(box, lst, t):
    return (f'<body style="background:{BLOOD}">', ov(box, t, y=640, bg=CREAM, extra=f'<div class="c" style="top:930px;font:500 42px/1.5 Lora;color:{CREAM}">{lst}</div>'), 3)


def scenes(k):
    if k == "play":
        t = f'<span style="font-size:28px">{TAG}BullseyesPlayground</span>'
        return [(card("mini2.jpg", PINK), ov("why is the Target<br>dollar spot this cute", t, bg=RED, fg=CREAM), 2.6),
                (card("mini3.jpg", BLUE), ov("$3 mini calendar.<br>it comes in its own frame", t), 2.4),
                (card("desk2.jpg", LEMON), ov("$5 desk calendar with<br>the sticky notes built in", t, bg=CREAM), 2.4),
                (card("stat1.jpg", BLUE), ov("and this?<br>not a book", t), 1.9),
                (card("stat3.jpg", BLUE), ov("a $5 stationery set.<br>I gasped", t), 2.4),
                end("came for milk.<br>left with a desk makeover", "Mini Calendar $3<br>Desktop Calendar with Sticky Notes $5<br>Stationery Set $5<br>all Bullseye's Playground", t)]
    if k == "bored":
        t = TAG + "BoredomBusters"
        return [(full("roll3.jpg"), ov("the kids are bored.<br>send crafts", t), 2.4),
                (card("butt3.jpg", PINK), ov("$5: paint your own<br>ceramic butterfly", t, bg=RED, fg=CREAM), 2.6),
                (card("roll4.jpg", LEMON), ov("$5: a whole roll<br>of coloring", t, bg=CREAM), 2.4),
                (card("bead2.jpg", BLUE), ov("$10: melty beads that<br>turn into tiny sushi", t, bg=CREAM), 2.6),
                end("3 quiet afternoons.<br>$20 total", "Mondo Llama Ceramic Butterfly Kit $5<br>Mondo Llama Coloring Roll $5<br>Mondo Llama Melty Beads Kit $10", t)]
    if k == "well":
        t = TAG + "WellnessReset"
        return [(full("mat1.jpg"), ov("my wellness plan<br>has three steps", t), 2.2),
                (card("owala.jpg", BLUE), ov("1. drink the water", t, y=390), 2.3),
                (card("gran1.jpg", LEMON), ov("2. eat the protein granola<br>($4.99, honey oat)", t, bg=CREAM), 2.4),
                (card("mat3.jpg", BLUE), ov("3. unroll the $15 mat", t, y=390), 2.2),
                (card("mat1.jpg", PINK), ov("standing on it counts", t, y=390, bg=RED, fg=CREAM), 2.0),
                end("small habits.<br>very small", "Owala 24oz FreeSip $29.99<br>Good &amp; Gather Protein Granola $4.99<br>All In Motion Yoga Mat $15", t)]
    t = TAG + "FreshStart"
    return [(card("plan1.jpg", BLUE), ov("my whole 2027 reset<br>cost $12.99", t), 2.6),
            (card("plan3.jpg", PINK), ov("$7.99 planner, so my<br>brain can clock out", t, bg=RED, fg=CREAM), 2.8),
            (card("tray1.jpg", BLUE), ov("$3 for three<br>drawer trays", t), 2.4),
            (card("long1.jpg", LEMON), ov("$2 for the long ones", t, y=390, bg=CREAM), 2.4),
            end("one drawer at a time.<br>that's the resolution", "Blue Sky 2027 Weekly Planner $7.99<br>Brightroom 3pk Medium Trays $3<br>Brightroom 3pk Long Trays $2", t)]


def build(k, i, pool):
    S = scenes(k); list(pool.map(lambda j: shot(*j), [(b, TMP / f"{k}b{n}.png", False) for n, (b, o, d) in enumerate(S)] + [(o, TMP / f"{k}o{n}.png", True) for n, (b, o, d) in enumerate(S)]))

    def clip(n):
        f = int(S[n][2] * 30); v = TMP / f"{k}{n}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(TMP / f"{k}b{n}.png"), "-i", str(TMP / f"{k}o{n}.png"), "-filter_complex",
                        f"[0]scale=2160:3840,zoompan=z='1+0.05*on/{f}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={f}:s=1080x1920:fps=30[z];[z][1]overlay=0:0,format=yuv420p",
                        "-frames:v", str(f), "-c:v", "libx264", "-crf", "19", str(v)], check=True); return v
    V = list(pool.map(clip, range(len(S)))); (TMP / f"{k}.txt").write_text("".join(f"file '{v.as_posix()}'\n" for v in V)); out = OUT / f"{k}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(TMP / f"{k}.txt"), "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    print(out, T.dur(out), T.mux(out, i).name, flush=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-vf", "fps=30,select='not(mod(n-35\\,75))',scale=270:-1,tile=7x1", "-frames:v", "1", str(TMP / f"{k}_sheet.png")], check=True); return TMP / f"{k}_sheet.png"


if __name__ == "__main__":
    from PIL import Image
    with ThreadPoolExecutor(5) as pool: P = [build(k, i, pool) for i, k in enumerate(["play", "bored", "well", "reset"]) if k in (sys.argv[2:] or [k])]
    ims = [Image.open(p) for p in P]; s = Image.new("RGB", (ims[0].width, sum(i.height for i in ims))); y = 0
    for i in ims: s.paste(i, (0, y)); y += i.height
    s.save(sys.argv[1])
