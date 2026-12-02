"""Club Target pieces from the owner's Amazon product clips (amzvid/small, 720x1280, product name burned in top ~16% -> cropped off).
Hands only. Silent renders (IG library audio in Metricool; FB/TikTok via make_tt_music). Prices = live target.com Dec 2 2026 (only where verified).
party-reel  -> IG Reel/Post | Party Mode: Holiday Style (13rj)  #TargetPartyMode
party-story -> IG or TikTok Story | Party Mode (13rk)            different products from the reel
travel-reel -> IG Reel/Post | Holiday Travel Go-Tos (0z8f)       #TargetHolidayTravel
travel-story-> IG or TikTok Story | Holiday Travel Go-Tos (0z8g) different products from the reel"""
import pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
SM = pathlib.Path(r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\small")
OUT = pathlib.Path(__file__).resolve().parent.parent / "posts" / "target" / "from-amazon"; OUT.mkdir(parents=True, exist_ok=True)
TMP = OUT / "_t"
COUR = r"C:\Windows\Fonts\courbd.ttf"; SEG = r"C:\Windows\Fonts\seguibl.ttf"
VF = "crop=608:1080:56:200,scale=1080:1920,eq=brightness=0.03:contrast=1.04,fps=30"
SETS = {
    "party-reel": dict(tags="#TargetPartner #ClubTarget #TargetPartyMode", foot="Comment BULLSEYE for the links",
        hook=["holiday party face,", "all from Target"],
        clips=[("elf-putty-primer", 2.0, "e.l.f. putty primer $11"), ("nyx-concealer-serum", 3.0, "NYX concealer serum $10.79"),
               ("sky-high-mascara", 2.0, "Sky High mascara $7"), ("lip-bar-bawse-lady", 3.0, "The Lip Bar red lip $14.69"),
               ("essie-gel-couture-top-coat", 4.0, "essie Gel Couture top coat $12.99")]),
    "party-story": dict(tags="#TargetPartner #ClubTarget #TargetPartyMode", foot="tap 'Shop Target Deals' in my bio",
        hook=["pre-party glow,", "Target edition"],
        clips=[("elf-whoa-glow", 2.0, "e.l.f. Whoa Glow SPF $15"), ("milani-clean-start", 2.0, "Milani Clean Start $10.99"),
               ("essie-polish-615", 3.0, "essie polish, holiday red")]),
    "travel-reel": dict(tags="#TargetPartner #ClubTarget #TargetHolidayTravel", foot="Comment BULLSEYE for the links",
        hook=["packing for the holidays", "at 11pm the night before"],
        clips=[("boka-toothpaste", 2.0, "Boka toothpaste $9.89"), ("hello-toothpaste", 2.0, "hello toothpaste $5.99"),
               ("cerave-am-spf30", 2.0, "CeraVe AM SPF 30 $14.99"), ("ogx-argan-oil", 2.0, "OGX argan oil $7.99"),
               ("everpro-gray-away", 2.0, "Everpro root touch-up $8.89"), ("cerave-acne-gel", 2.0, "CeraVe acne gel $15.79")],
        end=["one bag. zero", "'did you pack my...'"]),
    "travel-story": dict(tags="#TargetPartner #ClubTarget #TargetHolidayTravel", foot="tap 'Shop Target Deals' in my bio",
        hook=["staying at the in-laws?", "pack these"],
        clips=[("poo-pourri-beach-bum", 1.5, "Poo-Pourri $9.99 (trust me)"), ("flipslide-game", 2.0, "Flipslide for the car $14.99"),
               ("dr-squatch-holiday-soap", 2.0, "Dr. Squatch for him")]),
    "hl-meyers": dict(tags="#TargetPartner #ClubTarget", foot="tap 'Shop Target Deals' in my bio", dur=11.0,
        hook=["my house smells like", "the holidays thanks to", "this Target find"],
        clips=[("mrs-meyers-clementine", 1.0, "Mrs. Meyer's Clementine")]),
    "mem-reel": dict(tags="#TargetPartner #ClubTarget #TargetHolidayMemories", foot="Comment BULLSEYE for the links",
        hook=["our Christmas morning", "tradition: lattes", "before presents"],
        clips=[("nespresso-vertuo-pop", 0.5, "Nespresso Vertuo Pop"), ("nespresso-vertuo-pop", 13.0, "one button, done"),
               ("torani-sf-french-vanilla", 0.5, "Torani SF French Vanilla $4.99"), ("torani-sf-french-vanilla", 5.5, "coffee shop latte, at home")],
        end=["then we open", "presents. house rules."]),
    "mem-story": dict(tags="#TargetPartner #ClubTarget #TargetHolidayMemories", foot="tap 'Shop Target Deals' in my bio",
        hook=["cookie baking night", "is our tradition"],
        clips=[("joseph-twist-whisk", 14.5, "Joseph Joseph Twist Whisk $11"), ("joseph-twist-whisk", 19.0, "balloon or flat whisk"),
               ("joseph-twist-whisk", 26.0, "folds flat for the drawer")]),
}


def png(path, tags=None, lines=None, y=340, foot=None, size=54):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(COUR, size)
    if tags:  # below IG's story header (progress bar + name cover the top ~200px on screenshots)
        g = ImageFont.truetype(SEG, 40); w = d.textlength(tags, font=g) + 36; x = (1080 - w) / 2
        d.rectangle([x, 225, x + w, 287], fill="white"); d.text((x + 18, 230), tags, font=g, fill="black")
    for i, l in enumerate(lines or []):
        w = d.textlength(l, font=f) + 40; x = (1080 - w) / 2; yy = y + i * (size + 26)
        d.rectangle([x, yy, x + w, yy + size + 16], fill="white"); d.text((x + 20, yy + 7), l, font=f, fill="black")
    if foot:
        g = ImageFont.truetype(COUR, 38); w = d.textlength(foot, font=g) + 30; x = (1080 - w) / 2
        d.rectangle([x, 1680, x + w, 1730], fill="white"); d.text((x + 15, 1685), foot, font=g, fill="black")
    im.save(path); return path


def build(key, per=2.5):
    s = SETS[key]; TMP.mkdir(exist_ok=True); segs = []; ov = [(png(TMP / f"{key}_b.png", tags=s["tags"], foot=s["foot"]), 0, None)]; t = 0.0
    n = len(s["clips"]); dur = s.get("dur") or (per if n >= 5 else 3.6)
    for i, (name, st, label) in enumerate(s["clips"]):
        o = TMP / f"{key}_{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(st), "-t", str(dur), "-i", str(SM / f"{name}.mp4"), "-vf", VF,
                        "-an", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", str(o)], check=True)
        segs.append(o)
        ov.append((png(TMP / f"{key}_l{i}.png", lines=[label], y=1500, size=46), t, t + dur)); t += dur
    ov.append((png(TMP / f"{key}_h.png", lines=s["hook"]), 0, dur + 0.6))
    if s.get("end"): ov.append((png(TMP / f"{key}_e.png", lines=s["end"]), t - dur, t))
    (TMP / "l.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in segs))
    base = TMP / "base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(TMP / "l.txt"), "-c", "copy", str(base)], check=True)
    ins = ["-i", str(base)]; chain = ""; last = "0"
    for i, (p, a, b) in enumerate(ov):
        ins += ["-i", str(p)]; en = f":enable='between(t,{a},{b})'" if b else ""
        chain += f"{';' if chain else ''}[{last}][{i+1}]overlay=0:0{en}[v{i}]"; last = f"v{i}"
    out = OUT / f"{key}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", chain, "-map", f"[{last}]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for p in TMP.iterdir(): p.unlink()
    TMP.rmdir(); return out


if __name__ == "__main__":
    import sys
    for k in sys.argv[1:] or SETS: print(build(k))
