"""Dec 18 2026: remakes of the winning 'last-minute Christmas hacks moms swear by' trial reel (margaret()).
Same look: Playfair title + numbered Montserrat tips in a dark see-through box over 3 people-free stock clips."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_copy_trends as C
B = C.B
H = {
 "hacks_xmaseve": ("Christmas Eve hacks<br>moms swear by", ["lay out tomorrow&rsquo;s outfits tonight. future you says thanks",
   "trash bag by the tree BEFORE anyone opens a thing", "charge every device + controller now. trust me",
   "breakfast casserole in the fridge tonight. bake it at 7am", "Santa&rsquo;s cookies? eat 2, leave crumbs. kids check"],
   ["6269871.mp4", "6210387.mp4", "34687879.mp4"]),
 "hacks_cleanup": ("after-Christmas cleanup<br>hacks moms swear by", ["snap a photo of who gave what. thank-you notes = done",
   "one bin per kid. if it doesn&rsquo;t fit, it doesn&rsquo;t stay", "flatten the boxes tonight. recycling day waits for no one",
   "freeze the leftover cookies. January you will thank you", "the tree comes down when YOU say so"],
   ["6173546.mp4", "6173548.mp4", "41159929.mp4"]),
 "hacks_nye": ("NYE hosting hacks<br>moms swear by", ["snack board + frozen apps. nobody wants a sit-down dinner",
   "champagne in the bathtub with ice. instant cooler", "kids&rsquo; midnight at 9pm. play last year&rsquo;s ball drop",
   "one signature drink. not a full bar", "paper plates. it&rsquo;s a holiday, not a test"],
   ["8114934.mp4", "34687879.mp4", "7707975.mp4"]),
 "hacks_january": ("January reset hacks<br>moms swear by", ["reset one drawer a day. small wins count",
   "plan 3 dinners, not 7. leftovers do the rest", "return the gifts this week before the window closes",
   "take the decorations down with music on. it&rsquo;s a party now", "10-minute nightly reset. timer on, couch after"],
   ["7707975.mp4", "34687879.mp4", "41159929.mp4"]),
 "ss_story": ("Amazon Super Saturday<br>+ Super Sunday", ["Dec 19 + 20 only",
   "up to 50% off select home + kitchen", "up to 45% off select last-minute gifts",
   "look for the &lsquo;Arrives before Christmas&rsquo; label", "my gift lists = link in bio #ad"],
   ["6210387.mp4", "34687879.mp4", "6269871.mp4"]),
 "ny_reset": ("January reset finds<br>for tired moms", ["a lazy susan for the pantry chaos",
   "drawer organizers in every size", "clear bins for the toy explosion",
   "a cordless stick vac for the crumbs", "one new candle. it&rsquo;s self-care"],
   ["ny/40817852.mp4", "ny/39121933.mp4", "ny/34774896.mp4"]),
 "ny_cozy": ("cozy new-year home<br>finds for tired moms", ["a ribbed glass lamp for soft light",
   "a chunky knit throw for the couch", "a candle that smells expensive",
   "fabric cubes that hide the mess", "a wall clock that looks vintage"],
   ["ny/6263194.mp4", "ny/6343809.mp4", "ny/20393311.mp4"]),
}
def build(key):
    title, tips, clips = H[key]; out = C.OUT / f"{key}.mp4"
    items = "".join(f'<div style="margin:0 0 26px">{i+1}. {t}</div>' for i, t in enumerate(tips))
    body = (f'{C.FONT}<div style="position:absolute;top:290px;left:130px;right:130px;padding:40px 36px;border-radius:30px;background:rgba(20,14,10,.52);color:#fff;'
            f'text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 14px rgba(0,0,0,.6),0 0 28px rgba(0,0,0,.35)">'
            f'<div style="font:600 64px \'Playfair Display\';line-height:1.05;letter-spacing:-2px;text-align:center;margin-bottom:60px">{title}</div>'
            f'<div style="font:600 44px Montserrat;line-height:1.25">{items}</div></div>')
    t = B.png("ct_" + key, body); seg = 4.0; ins = []; parts = []
    for i, f in enumerate(clips):
        ins += ["-ss", "1.0", "-t", str(seg), "-i", str(C.STOCK / f if (C.STOCK / f).exists() else C.STOCK.parent / f)]
        parts.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.10:saturation=0.9[c{i}]")
    fc = ";".join(parts) + ";[c0][c1][c2]concat=n=3:v=1:a=0[v];[v][3:v]overlay=0:0,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-i", str(t), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-filter_complex", fc, "-map", "4:a", "-t", str(seg * 3), "-c:v", "libx264", "-crf", "19", "-c:a", "aac",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(C.OUT / f"{key}_cover.jpg")], check=True)
    print("ok", key)
if __name__ == "__main__":
    for k in sys.argv[1:] or H: build(k)
