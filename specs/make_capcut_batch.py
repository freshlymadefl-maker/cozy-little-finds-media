"""CapCut meme templates the owner exported (Dec 1 2026, 14 .mov uploads) -> on-brand trial reels.
Each: crop off CapCut watermark, swap the green/pink placeholder (chromakey) or sample clips for our own
Pexels photo/clip, add our meme text. Template audio kept (the meme IS the audio).
Skipped: 83e82079 (face-tracking photo stickers), 6a4f6cf3 (duplicate of 27acc2a5), d546eb8b (needs owner footage)."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
U = pathlib.Path(r"C:\Users\18134\.claude\uploads\78d6c385-dc0e-4620-b74d-8e3ffd40b3b3")
SRC = ROOT / "src" / "capcut"; ELF = ROOT / "src" / "elf"
OUT = ROOT / "posts" / "capcut-memes"; OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
CROP = "crop=iw*0.851:ih*0.851:iw*0.0745:ih*0.0745,scale=1080:1920,setsar=1"  # trims ~95px top/bottom of 1280 -> drops both watermarks

STROKE = ("font-family:Montserrat;font-weight:800;color:#fff;-webkit-text-stroke:3px #000;paint-order:stroke fill;"
          "text-shadow:0 3px 12px rgba(0,0,0,.6)")

def png(name, body):
    h = OUT / f"_{name}.html"
    h.write_text('<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&display=swap" rel="stylesheet">'
                 '<style>html,body{margin:0;width:1080px;height:1920px;background:transparent}</style></head><body>' + body + '</body></html>', encoding="utf-8")
    p = OUT / f"_{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--window-size=1080,1920",
                    "--virtual-time-budget=5000", f"--screenshot={p}", h.as_uri()], check=True, capture_output=True)
    h.unlink(); return p

def top(name, txt, size=64, y=280, shade=False):  # Dec 1 owner: keep text clear of the IG top bar
    if shade:  # dark pill behind the words for light backgrounds
        return png(name, f'<div style="position:absolute;top:{y}px;left:90px;right:90px;text-align:center;font-size:{size}px;line-height:1.45">'
                   f'<span style="background:rgba(0,0,0,.78);color:#fff;font-family:Montserrat;font-weight:800;padding:8px 22px;border-radius:14px;'
                   f'-webkit-box-decoration-break:clone;box-decoration-break:clone">{txt}</span></div>')
    return png(name, f'<div style="position:absolute;top:{y}px;left:120px;right:120px;text-align:center;font-size:{size}px;line-height:1.12;{STROKE}">{txt}</div>')

def bg(img):  # 9:16 cover crop to a temp jpg
    from PIL import Image
    im = Image.open(SRC / img).convert("RGB"); w, h = im.size; t = 1080 / 1920
    if w / h > t: nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    p = OUT / f"_bg_{img}"; im.resize((1080, 1920)).save(p, quality=92); return p

def run(key, inputs, fc, dur, cover_t):
    args = ["ffmpeg", "-v", "error", "-y"]
    for i in inputs: args += i
    args += ["-filter_complex", fc + ",format=yuv420p[o]", "-map", "[o]", "-map", "0:a", "-t", str(dur),
             "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(OUT / f"{key}.mp4")]
    subprocess.run(args, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cover_t), "-i", str(OUT / f"{key}.mp4"), "-frames:v", "1", "-q:v", "3", str(OUT / f"{key}_cover.jpg")], check=True)

T = lambda i: ["-i", str(U / f"{i}-watermark.mov")]
L = lambda p: ["-loop", "1", "-i", str(p)]
KEYG = "chromakey=0x00F100:0.30:0.08"

def keyed(key, tid, img, txt, dur, cover_t, extra_txt=None, kg=KEYG, shade=False, pre=""):
    """green-screen template over our background photo + top text (optionally a second text after time t)."""
    ins = [T(tid), L(bg(img)), L(top(key, txt, shade=shade))]
    fc = f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{pre}{CROP},fps=30,{kg}[k];[b][k]overlay=0:0:shortest=1[v];[v][2:v]overlay=0:0"
    if extra_txt:
        t, txt2 = extra_txt; ins.append(L(top(key + "2", txt2)))
        fc = (f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{CROP},fps=30,{kg}[k];[b][k]overlay=0:0:shortest=1[v];"
              f"[v][2:v]overlay=0:0:enable='lt(t,{t})'[v1];[v1][3:v]overlay=0:0:enable='gte(t,{t})'")
    run(key, ins, fc, dur, cover_t)

JOBS = {}
def job(f): JOBS[f.__name__] = f; return f

@job
def cinderella():
    keyed("cinderella", "4aa02c5a", "presents.jpg", "me with $47 and an Amazon cart", 12.2, 11.0,
          (8.9, "my living room 3 days later"))
@job
def kevin_candle():
    ins = [T("535e70fa"), L(bg("candle.jpg")), L(top("kevin_candle", "when someone&rsquo;s white elephant gift is <i>another</i> candle", 60))]
    fc = f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{CROP},fps=30,chromakey=0xCF0251:0.09:0.03[k];[b][k]overlay=0:0:shortest=1[v];[v][2:v]overlay=0:0"
    run("kevin_candle", ins, fc, 6.3, 2.0)
@job
def baby_boxes():
    keyed("baby_boxes", "d79af81b", "boxes.jpg", "me when all 14 packages show up the day he works from home", 5.3, 2.5)
def mitchell_panic():  # superseded by specs/make_mitchell_santa.py (Santa version) - not in JOBS
    ins = [T("e2b03a07"), L(top("mitchell_panic", "me realizing Christmas is in 24 days and I&rsquo;ve bought nothing"))]
    run("mitchell_panic", ins, f"[0:v]{CROP},fps=30[v];[v][1:v]overlay=0:0", 16.4, 3.0)
@job
def pratt_wrapping():
    keyed("pratt_wrapping", "cf080fea", "g34932733.jpg", "me wrapping presents at 1am with no tape left", 5.2, 2.0)
@job
def rachel_decor():
    box = png("rachel_decor", '<div style="position:absolute;top:290px;left:40px;right:40px;height:340px;background:#fff;border-radius:26px;'
              'display:flex;align-items:center;justify-content:center;text-align:center;color:#111;font-family:Montserrat;font-weight:700;'
              'font-size:52px;line-height:1.2;padding:0 40px;box-sizing:border-box">'
              'When my calendar has 2 cookie exchanges, a Secret Santa and the Christmas chorus concert&hellip; in one week</div>')
    ins = [T("99097eac"), L(box)]
    run("rachel_decor", ins, f"[0:v]{CROP},fps=30[v];[v][1:v]overlay=0:0", 5.5, 2.0)
@job
def spongebob_bank():
    keyed("spongebob_bank", "27acc2a5", "m14655998.jpg", "finding a picture of my bank account from before Black Friday", 12.1, 6.0, kg="chromakey=0x00F100:0.13:0.03")
@job
def kid_cookies():
    keyed("kid_cookies", "cd2b1020", "c965623.jpg", "me &ldquo;quality checking&rdquo; the kids&rsquo; advent calendar chocolate at 11pm", 18.2, 4.0, kg="chromakey=0x00F100:0.13:0.03", shade=True)
@job
def coffee_hamm():
    ins = [T("0ca7ab83"), ["-i", str(SRC / "v_coffee.mp4")], L(top("coffee_hamm", "the first peppermint mocha of December hitting my bloodstream"))]
    fc = (f"[1:v]trim=0:4.93,setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[c];"
          f"[0:v]trim=4.93,setpts=PTS-STARTPTS,{CROP},fps=30[h];[c][h]concat=n=2:v=1:a=0[v];[v][2:v]overlay=0:0")
    run("coffee_hamm", ins, fc, 7.7, 6.0)
@job
def prada_trees():
    # owner Dec 1: after Miranda, every shot = a different decorated Christmas tree, cut on the template's beat
    cuts = [3.6, 4.9, 5.8, 6.77, 7.9, 8.63, 9.53, 10.5, 12.1]
    clips = [("t1.mp4", 1), ("t2.mp4", 3), ("t3.mp4", 1), ("t4.mp4", 1), ("t5.mp4", 2), ("u1.mp4", 1), ("u4.mp4", 1), ("t8.mp4", 2)]
    segs = [cuts[k + 1] - cuts[k] for k in range(len(clips))]
    ins = [T("c90468b2")] + [["-ss", str(s0), "-t", f"{d + 0.2:.3f}", "-i", str(SRC / f)] for (f, s0), d in zip(clips, segs)] + [L(top("prada_trees", "when he asks why the house needs 4 Christmas trees"))]
    parts = "".join(f"[{k+1}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,trim=0:{d:.3f},setpts=PTS-STARTPTS[c{k}];" for k, d in enumerate(segs))
    fc = (f"[0:v]trim=0:3.6,setpts=PTS-STARTPTS,{CROP},fps=30[p];" + parts +
          "[p]" + "".join(f"[c{k}]" for k in range(len(clips))) + f"concat=n={len(clips)+1}:v=1:a=0[v];[v][{len(clips)+1}:v]overlay=0:0")
    run("prada_trees", ins, fc, 12.1, 2.0)

@job
def gallery_elves():
    pics = ["tape", "chandelier", "fridge", "spa", "snow", "golf", "bows", "planes", "gum", "hoop", "flour", "lucky", "taco", "sixseven"]
    seg = (14.1 - 4.67) / len(pics)
    intro = png("gallery_intro", '<div style="position:absolute;inset:0;background:#000"></div><div style="position:absolute;top:880px;left:120px;right:120px;'
                'text-align:center;color:#fff;font-family:Montserrat;font-weight:700;font-size:58px;line-height:1.2">POV: you open a mom&rsquo;s camera roll in December</div>')
    ins = [T("172e60d3"), L(intro)] + [L(ELF / f"{p}.jpg") for p in pics]
    parts = "".join(f"[{k+2}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,trim=0:{seg:.3f},setpts=PTS-STARTPTS[e{k}];" for k in range(len(pics)))
    fc = (f"[1:v]scale=1080:1920,setsar=1,fps=30,trim=0:4.67,setpts=PTS-STARTPTS[i];" + parts +
          "[i]" + "".join(f"[e{k}]" for k in range(len(pics))) + f"concat=n={len(pics)+1}:v=1:a=0")
    run("gallery_elves", ins, fc, 14.1, 6.0)


# ---- batch 2 (Dec 2): six green-screen templates from the owner; jokes for moms 25-50 ----
@job
def dance_done():
    keyed("dance_done", "1fc89624", "b_presents2.jpg", "me after finishing ALL my Christmas shopping before December 10th", 12.5, 3.0,
          kg="chromakey=0x38F800:0.16:0.04", shade=True)
@job
def strut_cookies():
    keyed("strut_cookies", "a19132b5", "cookies.jpg", "me walking into the cookie exchange with store-bought cookies on a cute plate", 9.7, 5.0,
          kg="chromakey=0x00F800:0.16:0.04", shade=True)
@job
def rudd_santa():
    keyed("rudd_santa", "9aa7ecad", "b_santaletter.jpg", "my kid on December 23rd: &ldquo;I want something different from Santa now&rdquo;", 9.6, 2.0,
          kg="chromakey=0xC8F058:0.10:0.03", shade=True)
@job
def hart_presents():
    keyed("hart_presents", "7be8e3f4", "b_presents.jpg", "me telling the kids not to shake the presents for the 47th time today", 18.0, 1.0,
          kg="chromakey=0x00F000:0.16:0.04", shade=True)
@job
def never_host():
    keyed("never_host", "6ff23ffe", "b_dishes.jpg", "me after saying &ldquo;sure, we&rsquo;ll host Christmas this year&rdquo;", 6.9, 2.0,
          kg="chromakey=0x10F800:0.16:0.04", shade=True, pre="drawbox=x=0:y=40:w=iw:h=240:color=0x10F800:t=fill,")
@job
def in_or_out():
    keyed("in_or_out", "50e1a1a4", "b_cupcakes.jpg", "the room mom asking if I&rsquo;m in for the class Christmas party", 12.3, 5.0,
          kg="chromakey=0x00F000:0.16:0.04", shade=True)

if __name__ == "__main__":
    for n, f in JOBS.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        f(); print("built", n)
    for p in OUT.glob("_*"): p.unlink()
