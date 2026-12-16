"""Weekly-posts run Dec 16 2026: remakes of the Dec breakout product-in-motion reels with new
gift-card / January-reset hooks (Dec 26 + Jan 7-13). Fidget-breakout look: big white Times caps
with black outline on frame 1, zoom-punch, 4 cuts, white box CTA. Silent (IG library song at post time;
FB gets a muxed Kevin MacLeod track via make_tt_music-style mux below)."""
import os, shutil, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT.parent / "amzvid" / "raw"
OUT = ROOT / "posts" / "jan-remakes"; OUT.mkdir(parents=True, exist_ok=True); os.chdir(OUT)
shutil.copy(r"C:\Windows\Fonts\timesbd.ttf", "f.ttf"); shutil.copy(r"C:\Windows\Fonts\courbd.ttf", "c.ttf")
G = "eq=brightness=0.11:contrast=1.07:gamma=1.15:saturation=1.1,colorbalance=rs=-0.05:bs=0.07:rm=-0.06:bm=0.07:rh=-0.03:bh=0.04"
ZP = "scale=2160:3840,zoompan=z='if(lt(on,9),1+0.15*on/9,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"

# name: (hook lines, mid box, end boxes, segments [(file, start, dur, kind)], transpose)
JOBS = {
    "giftcard-flipslide": (["GOT AN AMAZON", "GIFT CARD?", "START HERE."], "20 minutes of quiet. no screen.",
                           ["comment FLIPSLIDE for the link", "follow for the finds"],
                           [("IMG_0420.MOV", 1.5, 2.0, "hook"), ("IMG_0420.MOV", 7.5, 1.6, "hook"),
                            ("IMG_0420.MOV", 9.6, 2.2, "mid"), ("IMG_0420.MOV", 11.5, 3.0, "end")], True),
    "newdesk-gyro": (["NEW YEAR.", "NEW DESK.", "SAME HUSBAND."], "he spins it on every call",
                     ["comment GYRO for the link", "follow for the finds"],
                     [("IMG_0424.MOV", 11.0, 2.0, "hook"), ("IMG_0424.MOV", 13.0, 1.8, "hook"),
                      ("IMG_0424.MOV", 15.4, 2.2, "mid"), ("IMG_0424.MOV", 0.3, 3.0, "end")], False),
    "nospend-nespresso": (["NO-SPEND", "JANUARY.", "EXCEPT THIS."], "no drive-thru. no pants.",
                          ["comment VERTUO for the link", "follow for the finds"],
                          [("dec12/IMG_0064.MOV", 0.3, 1.4, "hook"), ("dec12/IMG_0065.MOV", 0.1, 1.3, "hook"),
                           ("dec12/IMG_0072.MOV", 42.0, 2.4, "mid"), ("dec12/IMG_0073.MOV", 0.6, 3.0, "end")], False),
    "doomscroll-fidget": (["MY 2027", "DOOMSCROLL", "REPLACEMENT."], "magnetic. weirdly calming.",
                          ["link in bio > Amazon", "follow for the finds"],
                          [("IMG_0500.MOV", 8.0, 2.0, "hook"), ("IMG_0500.MOV", 11.0, 1.8, "hook"),
                           ("IMG_0500.MOV", 14.0, 2.2, "mid"), ("IMG_0500.MOV", 17.0, 3.0, "end")], False),
    "screenfree-superskills": (["SCREEN-FREE", "JANUARY", "STARTS HERE."], "120 silly challenges",
                               ["link in bio > Amazon", "follow for the finds"],
                               [("IMG_0423.MOV", 0.2, 1.6, "hook"), ("IMG_0423.MOV", 3.3, 1.5, "hook"),
                                ("IMG_0423.MOV", 12.2, 2.4, "mid"), ("IMG_0423.MOV", 23.2, 3.0, "end")], False),
}

H = "fontfile=f.ttf:fontsize=100:fontcolor=white:borderw=5:bordercolor=black:x=(w-tw)/2"
AD = "drawtext=fontfile=c.ttf:text='#ad':fontsize=30:fontcolor=white@0.85:x=w-tw-150:y=1440"
BOX = lambda f, y: f"drawtext=fontfile=c.ttf:textfile={f}:fontsize=50:fontcolor=black:box=1:boxcolor=white@0.95:boxborderw=18:x=(w-tw)/2:y={y}"

for name, (hook, mid, end, segs, tp) in JOBS.items():
    for i, t in enumerate(hook): open(f"h{i}.txt", "w").write(t)
    open("m.txt", "w").write(mid); open("e0.txt", "w").write(end[0]); open("e1.txt", "w").write(end[1])
    HOOK = ",".join(f"drawtext={H}:textfile=h{i}.txt:y={330 + 120 * i}" for i in range(len(hook)))
    OV = {"hook": HOOK, "mid": BOX("m.txt", 1250), "end": BOX("e0.txt", 1150) + "," + BOX("e1.txt", 1250)}
    parts = []
    for i, (f, s, d, kind) in enumerate(segs):
        zp = ZP if i in (0, 2) else ""
        vf = f"{'transpose=1,' if tp else ''}scale=1080:1920,setsar=1,fps=30,{zp}{G},{OV[kind]},{AD},format=yuv420p"
        p = f"seg{i}.mp4"; parts.append(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-t", str(d), "-i", str(RAW / f), "-vf", vf, "-an",
                        "-c:v", "libx264", "-crf", "19", p], check=True)
    open("list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{name}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.6", "-i", f"{name}.mp4", "-frames:v", "1", "-q:v", "2", f"{name}-cover.jpg"], check=True)
    for p in parts + ["list.txt"]: os.remove(p)
for f in ["f.ttf", "c.ttf", "m.txt", "e0.txt", "e1.txt", "h0.txt", "h1.txt", "h2.txt"]:
    if os.path.exists(f): os.remove(f)
print("ok")
