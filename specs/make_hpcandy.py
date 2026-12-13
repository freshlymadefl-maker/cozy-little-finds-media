"""Dec 12 2026: owner's Harry Potter x Target candy haul (amzvid/raw/hpcandy/IMG_0080.MOV, 51s, hands only).
Builds: hp-haul-story (tka Target Haul story, 10s+) and hp-haul-reel (regular reel, no challenge = no clip reuse).
Only Exploding Bon Bons (A-95063493, $5.99) is live on target.com; Fudge Flies + Harry's wand show 'Item not available'."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import make_dec12_reels as m
m.RAW = pathlib.Path(r"C:/Users/18134/OneDrive/Desktop/Claude/Cozy Little Finds/amzvid/raw/hpcandy")
m.OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "hpcandy"; m.OUT.mkdir(parents=True, exist_ok=True)
m.TMP = m.RAW / "tmp"; m.TMP.mkdir(exist_ok=True)
V = "IMG_0080.MOV"; T = "#TargetPartner #ClubTarget"; TH = "#TargetPartner #ClubTarget #TargetHaul"  # tka needs #TargetHaul on screen
CUTS = [(V, 0.4, 1.2), (V, 7.2, 1.8), (V, 24.3, 1.7), (V, 32.4, 2.1), (V, 45.2, 2.4), (V, 48.6, 1.6)]
JOBS = {
 "hp-haul-story": (CUTS, [(m.box_text(["My Target haul:", "Hogwarts edition"], 340, tags=T), 0, 6.8),
                          (m.box_text(["Exploding Bon Bons", "$5.99 at Target", "Link in bio"], 340, tags=T), 6.8, 10.9)]),
 "hp-haul-story2": (CUTS, [(m.box_text(["My Target haul:", "Hogwarts edition"], 340, tags=TH), 0, 6.8),
                          (m.box_text(["Exploding Bon Bons", "$5.99 at Target", "Link in bio"], 340, tags=TH), 6.8, 10.9)]),
 "hp-haul-reel": (CUTS, [(m.box_text(["Went to Target for", "paper towels.", "Came home with a wand."], 300), 0, 6.8),
                         (m.box_text(["No paper towels.", "Zero regrets."], 300), 6.8, 10.9)]),
}
from PIL import ImageFont
SM = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 30)
for _k in ("hp-haul-story", "hp-haul-story2"): JOBS[_k][1].append((m.box_text(["Music: Kevin MacLeod (incompetech.com) CC BY"], 1480, font=SM, fill=(255,255,255,200)), 0, 10.9))
MUS = pathlib.Path(__file__).resolve().parent.parent.parent / "music-incompetech" / "wizardtorium.mp3"

def music(name, start=0):
    import subprocess
    v = m.OUT / f"{name}.mp4"; out = m.OUT / f"{name}_ttm.mp4"
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(v)],capture_output=True,text=True).stdout)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(v),"-ss",str(start),"-i",str(MUS),"-map","0:v","-map","1:a","-c:v","copy",
                    "-af",f"atrim=0:{d},afade=t=in:d=0.3,afade=t=out:st={d-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k",
                    "-shortest","-movflags","+faststart",str(out)],check=True)
    print(out.name)

if __name__ == "__main__":
    for n in sys.argv[1:] or JOBS: m.build(n, *JOBS[n]); music(n)
