"""Birthday card flip-through reel: 'tap + hold to stop on your card'.
python -I bday_flip.py <cards_dir> <out_dir>"""
import subprocess, sys, random
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
MUSIC = r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/music-incompetech/holiday_weasel.mp3"
CARDS, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
TMP = OUT / "flip_tmp"; TMP.mkdir(parents=True, exist_ok=True)
FLASH, END = 0.25, 3.4
FONT = '<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">'
CSS = ("*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#F3EEE7;"
       "font-family:'Courier Prime',monospace;color:#1A1A1A;position:relative}"
       ".hd{position:absolute;left:130px;right:130px;top:280px;text-align:center}"
       ".k{font-size:40px;color:#8A8178;letter-spacing:1px}"
       ".big{font-weight:700;font-size:128px;line-height:1;margin-top:8px;letter-spacing:-3px}"
       ".sub{font-size:64px;font-weight:700;margin-top:16px;line-height:1.08;letter-spacing:-1px}")


def render(name, body):
    f = TMP / f"{name}.html"
    f.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONT}<style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    png = TMP / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=8000",
                    "--window-size=1080,1920", "--force-device-scale-factor=1", f"--screenshot={png}", f.resolve().as_uri()],
                   check=True, capture_output=True, timeout=120)
    return png


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)


bg = render("bg", '<div class="hd"><div class="k">funny printable birthday cards</div>'
                  '<div class="big">tap + hold</div><div class="sub">to stop on the card<br>for you.</div></div>')
endbg = render("endbg", '<div class="hd"><div class="k">found yours?</div>'
                        '<div class="big" style="font-size:112px">print it tonight.</div>'
                        '<div class="sub" style="font-size:52px">FreshlyMadeFL on Etsy</div></div>')

cards = sorted(p for p in CARDS.glob("*.jpg") if not p.name.startswith(("18_", "31_")))
random.seed(7); random.shuffle(cards)
segs = []
SQ = 900; Y0 = 670  # card square spans ~600..1560
for i, c in enumerate(cards):
    s = TMP / f"s{i:02d}.mp4"
    ff("-loop", "1", "-t", f"{FLASH}", "-i", str(bg), "-loop", "1", "-t", f"{FLASH}", "-i", str(c),
       "-filter_complex",
       f"[1]crop=2024:2024:338:0,scale=w='trunc({SQ}*(1.06-0.06*t/{FLASH})/2)*2':h=-2:eval=frame[c];"
       f"[0][c]overlay=x=(W-w)/2:y={Y0}+({SQ}-h)/2,noise=alls=5:allf=t,format=yuv420p",
       "-r", "30", "-c:v", "libx264", "-crf", "18", str(s))
    segs.append(s)

# end card: 3x3 grid of cards, slow zoom
grid_in = cards[:9]
gi = []
for c in grid_in: gi += ["-i", str(c)]
grid = TMP / "grid.png"
ff(*gi, "-filter_complex",
   "".join(f"[{k}]crop=1500:1500:500:262,scale=312:312[g{k}];" for k in range(9)) +
   "".join(f"[g{k}]" for k in range(9)) + "xstack=inputs=9:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0|0_h0+h3|w0_h0+h3|w0+w1_h0+h3:fill=#F3EEE7[o]",
   "-map", "[o]", "-frames:v", "1", str(grid))
e = TMP / "end.mp4"
ff("-loop", "1", "-t", f"{END}", "-i", str(endbg), "-loop", "1", "-t", f"{END}", "-i", str(grid),
   "-filter_complex",
   f"[1]pad=iw+24:ih+24:12:12:color=#F3EEE7,scale=w='trunc({SQ}*(1+0.04*t/{END})/2)*2':h=-2:eval=frame[c];"
   f"[0][c]overlay=x=(W-w)/2:y={Y0}+({SQ}-h)/2,noise=alls=5:allf=t,format=yuv420p",
   "-r", "30", "-c:v", "libx264", "-crf", "18", str(e))
segs.append(e)

lst = TMP / "list.txt"
lst.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in segs))
silent = OUT / "bday-flip.mp4"
ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent))
dur = len(cards) * FLASH + END
ff("-i", str(silent), "-ss", "1", "-i", MUSIC, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
   "-af", f"afade=t=out:st={dur-1.2}:d=1.2,loudnorm=I=-14", "-c:a", "aac", "-b:a", "192k", "-shortest",
   str(OUT / "bday-flip_ttm.mp4"))
print(len(cards), "cards", round(dur, 2), "s")
