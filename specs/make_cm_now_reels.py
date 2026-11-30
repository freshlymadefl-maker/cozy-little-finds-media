"""Reels (trial + regular) from the Nov 30 cm-now carousels: 1350 slides padded to 9:16, crossfades, baked carol."""
import os, pathlib, subprocess, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "posts" / "cm-now"
sys.path.insert(0, str(ROOT / "posts" / "notes")); sys.path.insert(0, str(ROOT / "specs"))
import musicbox
from make_feed47 import build

def pad(f, bg):
    im = Image.open(OUT / f).convert("RGB"); c = Image.new("RGB", (1080, 1920), bg); c.paste(im, (0, 285))
    p = OUT / f"_v_{f}"; c.save(p); return p

def reel(name, files, bg, carol):
    fr = [pad(f, bg) for f in files]
    dur = [3.0] + [2.4] * (len(fr) - 2) + [3.0]
    silent = OUT / f"_{name}_s.mp4"; build(fr, dur, silent)
    total = sum(dur) - 0.4 * (len(fr) - 1)
    cwd = os.getcwd(); os.chdir(OUT); wav = OUT / musicbox.render(carol, length=total); os.chdir(cwd)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT / f"{name}.mp4")], check=True)
    for p in fr + [silent, wav]: p.unlink()
    print(name, round(total, 1))

AMZ = ["amz-00-cover.png"] + [f"fb-{k}.png" for k in ["beats", "shark", "kindle", "bedsure", "revlon", "yeti", "laneige", "sdj"]] + ["amz-99-end.png"]
SM = ["shopmy-grid.png"] + [f"sm-{i:02d}.png" for i in range(1, 10)] + ["sm-99-end.png"]
if __name__ == "__main__":
    reel("amz-reel", AMZ, (122, 31, 36), "jingle")
    reel("sm-reel", SM, (143, 167, 155), "wish")
