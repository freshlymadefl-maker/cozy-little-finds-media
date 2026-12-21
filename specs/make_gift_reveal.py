"""Dec 20 2026: copy of the trend the owner loved (travelwithsamanthas 'gift that won't end up in a landfill' reel):
Christmas tree clip, hook text builds word by word (small serif + huge bold caps), hard cut to the payoff clip.
IG audio = the exact trending sound she sent (Back that azz up x merry Christmas, 25213945501547664)."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_copy_trends as C
B = C.B
GIFT = C.STOCK.parent / "gift"
SH = "text-shadow:0 3px 18px rgba(0,0,0,.55),0 1px 3px rgba(0,0,0,.6)"
SERIF = f"font:600 66px 'Playfair Display';color:#fff;{SH};line-height:1.1"
BOLD = f"font:800 150px Montserrat;color:#fff;{SH};line-height:.95;letter-spacing:2px"
HOOK = [("serif", "You know what gift"), ("bold", "WON&rsquo;T"), ("serif", "end up in the"),
        ("bold", "JUNK<br>DRAWER"), ("serif", "by January??")]
V = {  # key: (payoff lines, payoff clip, intro tree clip)
 "gift_coffee": (["Really good coffee.", "Gone by New Year&rsquo;s.<br>In the best way."], "27938665.mp4", "6308497.mp4"),
 "gift_bath":   (["A locked door.", "A hot bath.<br>Nobody yelling &ldquo;MOM.&rdquo;"], "5607537.mp4", "6308497.mp4"),
}
def block(lines):
    return "".join(f'<div style="{SERIF if k=="serif" else BOLD};margin:10px 0">{t}</div>' for k, t in lines)
def card(name, inner, top=560):
    return B.png(name, f'{C.FONT}<div style="position:absolute;top:{top}px;left:130px;right:130px;text-align:center">{inner}</div>')
def build(key):
    pay, clip2, clip1 = V[key]; out = C.OUT / f"{key}.mp4"
    times = [0.0, 0.45, 0.95, 1.4, 2.05]; cut = 3.5; end = 7.5
    pngs = [card(f"{key}_h{i}", block(HOOK[:i + 1])) for i in range(len(HOOK))]
    p1 = card(f"{key}_p1", f'<div style="{SERIF};font-size:84px">{pay[0]}</div>', 760)
    p2 = card(f"{key}_p2", f'<div style="{SERIF};font-size:84px">{pay[0]}</div><div style="{SERIF};font-size:62px;margin-top:40px">{pay[1]}</div>', 760)
    ins = ["-ss", "1.0", "-t", str(cut), "-i", str(GIFT / clip1), "-ss", "1.0", "-t", str(end - cut), "-i", str(GIFT / clip2)]
    for p in pngs + [p1, p2]: ins += ["-i", str(p)]
    g = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.06:saturation=0.95"
    fc = f"[0:v]{g},zoompan=z='1+0.0009*on':d=1:s=1080x1920:fps=30[a];[1:v]{g},zoompan=z='1+0.0007*on':d=1:s=1080x1920:fps=30[b];[a][b]concat=n=2:v=1:a=0[v0]"
    last = "v0"; spans = [(times[i], times[i + 1] if i + 1 < len(times) else cut) for i in range(len(times))]
    spans += [(cut + 0.25, cut + 1.3), (cut + 1.3, end)]
    for i, (s, e) in enumerate(spans):
        fc += f";[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{s},{e - 0.001})'[v{i + 1}]"; last = f"v{i + 1}"
    fc += f";[{last}]format=yuv420p[vout]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc,
                    "-map", "[vout]", "-map", f"{len(pngs) + 4}:a", "-t", str(end), "-c:v", "libx264", "-crf", "19", "-c:a", "aac",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(C.OUT / f"{key}_cover.jpg")], check=True)
    for p in pngs + [p1, p2]: p.unlink()
    print("ok", key)
if __name__ == "__main__":
    for k in sys.argv[1:] or V: build(k)
