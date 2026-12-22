"""Dec 22 2026: 'what to buy with your Amazon gift card' list reel (hacks look, owner's own product clips behind) + 3 pins."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_copy_trends as C
from PIL import Image, ImageDraw, ImageFont
B = C.B; ROOT = C.ROOT
OUT = ROOT / "posts" / "giftcard"; OUT.mkdir(parents=True, exist_ok=True)
SRC = ROOT.parent / "amazon-upload-dec18"
NES, LAMP, BEAD = SRC/"01-nespresso-vertuo-pop-plus.mp4", SRC/"02-candle-warmer-lamp.mp4", SRC/"05-owala-freesip.mp4"
TITLE = "what to buy with your<br>Amazon gift card"
TIPS = ["the good coffee machine. you&rsquo;ve waited long enough", "a candle warmer lamp. all the cozy, no open flame",
        "a water bottle your kids will steal immediately", "a heatless curl set. do your hair while you sleep",
        "one thing that&rsquo;s only for you. house rule"]
def png(name, body):
    """Like B.png, but with its own Edge profile (the shared one writes nothing while Edge is open)."""
    import tempfile, time
    h = OUT / f"_{name}.html"; p = OUT / f"_{name}.png"; p.unlink(missing_ok=True)
    h.write_text('<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&display=swap" rel="stylesheet">'
                 '<style>html,body{margin:0;width:1080px;height:1920px;background:transparent}</style></head><body>' + body + '</body></html>', encoding="utf-8")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        subprocess.run([B.EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={prof}", "--default-background-color=00000000",
                        "--window-size=1080,1920", "--virtual-time-budget=5000", f"--screenshot={p}", h.as_uri()], check=True, capture_output=True)
        for _ in range(40):
            if p.exists() and p.stat().st_size: break
            time.sleep(.5)
    h.unlink(); return p
def reel():
    items = "".join(f'<div style="margin:0 0 26px">{i+1}. {t}</div>' for i, t in enumerate(TIPS))
    body = (f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px;border-radius:30px;background:rgba(20,14,10,.55);color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6)">'
            f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:60px">{TITLE}</div>'
            f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    t = png("text", body); ins = []; p = []
    for i, (f, ss) in enumerate([(NES, 4.5), (LAMP, 1), (BEAD, 1)]):
        ins += ["-ss", str(ss), "-t", "4", "-i", str(f)]
        p.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.05[c{i}]")
    fc = ";".join(p) + ";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0,format=yuv420p[o]"
    out = OUT / "giftcard.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-i",str(t),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",fc,
        "-map","[o]","-map","4:a","-t","12","-c:v","libx264","-crf","19","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-ss","2","-i",str(ROOT.parent/"music-incompetech/lobby_time.mp3"),"-map","0:v","-map","1:a","-c:v","copy",
        "-af","atrim=0:12,afade=t=in:d=0.3,afade=t=out:st=11:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t","12","-movflags","+faststart",str(OUT/"giftcard-fb.mp4")], check=True)
def pin(name, vid, ss, lines, foot):
    f = OUT / f"_{name}.png"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-i",str(vid),"-frames:v","1",str(f)], check=True)
    im = Image.open(f).convert("RGB"); w, h = im.size; k = 1000 / w
    im = im.resize((1000, round(h*k)), Image.LANCZOS); y0 = (im.height - 1500)//2
    im = im.crop((0, y0, 1000, y0 + 1500)); d = ImageDraw.Draw(im); f.unlink()
    def boxes(ls, y, size, fill, ink, pad=16):
        ft = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", size)
        for ln in ls:
            tw = d.textlength(ln, font=ft); x = (1000 - tw)/2
            d.rectangle([x-pad, y, x+tw+pad, y+size+pad], fill=fill); d.text((x, y+pad//2-size*.08), ln, font=ft, fill=ink); y += size+pad+6
    boxes(lines, 110, 58, "white", (30, 27, 25)); boxes([foot], 1340, 38, (30, 27, 25), "white")
    im.save(OUT / f"{name}.jpg", quality=92)
if __name__ == "__main__":
    reel()
    f = OUT / "_l.png"  # list pin = reel frame, so the pin shows the 5 things it promises
    subprocess.run(["ffmpeg","-v","error","-y","-ss","9","-i",str(OUT/"giftcard.mp4"),"-frames:v","1",str(f)], check=True)
    Image.open(f).convert("RGB").crop((0,130,1080,1750)).resize((1000,1500), Image.LANCZOS).save(OUT/"pin-list.jpg", quality=92); f.unlink()
    pin("pin-lamp", LAMP, 6, ["spend the gift card", "on the cozy lamp"], "tap to see it")
    pin("pin-nespresso", NES, 1, ["what my amazon", "gift card would", "want me to buy"], "tap to see the machine")
