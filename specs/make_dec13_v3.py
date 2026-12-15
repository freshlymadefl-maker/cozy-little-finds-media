"""Dec 14 2026 quality fix for the Target reels (owner: 'our video quality looks bad... esp the doom one').
Cause: most Target clips are iPhone Live-Photo videos (0.7-1.5s). v1/v2 slowed them 0.3-0.4x (=choppy ~10fps) then froze a
motion-blurred last frame, with a 1080p zoompan (pixel wobble) and a brightness lift that blew out bright store lighting.
v3 seg: real-speed motion, then hold on the SHARPEST frame with a supersampled (4K->1080) smooth push-in; no brightness lift.
Same text/overlays/timeline as v2. Output posts/dec13/v3."""
import pathlib, subprocess, sys
from PIL import Image, ImageFilter, ImageStat
import make_dec13_v2 as v
m = v.m
m.OUT = m.OUT.parent / "v3" if m.OUT.name == "v2" else m.OUT / "v3"; m.OUT.mkdir(exist_ok=True)
# Dec 14 v3b: owner - "lighting is SUPER bright, washed out, hard to see". Clips are iPhone HDR (HLG/bt2020):
# proper HDR->SDR tone-map (hable) + contrast/saturation instead of the plain conversion that blew out the store lights.
TM = "zscale=t=linear:npl=400,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
G = TM + ",eq=contrast=1.10:saturation=1.18:gamma=1.0,unsharp=5:5:0.35"
ENC = ["-an", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "30"]


def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)


def sharpest(src, ss, length, name):
    d = m.TMP / f"{name}_fr"; d.mkdir(exist_ok=True)
    for f in d.glob("*.png"): f.unlink()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(length), "-i", str(src), "-vf", "scale=270:-2", str(d / "%03d.png")], check=True)
    fr = sorted(d.glob("*.png"))
    best = max(fr, key=lambda p: ImageStat.Stat(Image.open(p).convert("L").filter(ImageFilter.FIND_EDGES)).var[0])
    return ss + (fr.index(best)) / 30.0


_USED = {}


def seg(src, dur, name, speed=0.5, z=0.04, crop=None, upto=None, ss=0, full=False):
    """Dec 15 owner: never show a clip twice. The clip plays at real speed up to its sharpest frame (picked in the
    clip's later half) and then HOLDS that same frame with a gentle push-in - no jump back. A clip that comes back
    (only the end quip/CTA on the last clip) just keeps zooming from where it stopped."""
    out = m.TMP / f"{name}.mp4"; src = m.RAW / src
    pre = "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840"
    if crop: pre += f",crop={crop[2]*2}:{crop[3]*2}:{crop[0]*2}:{crop[1]*2},scale=2160:3840"
    z = min(z, 0.05)
    job = name.rsplit("_", 1)[0]
    if _USED.get("job") != job: _USED.clear(); _USED["job"] = job
    z0 = 1.0
    if src in _USED:
        t = _USED[src]; mot = 0
        if _USED.get("last") == src: z0 = _USED["zend"]
    else:
        L = dur_of(src) - ss
        if upto: L = min(L, upto)
        W = min(L, dur - 0.5) if full else min(L, 2.4)
        t = sharpest(src, ss + W * 0.5, max(W * 0.5, 0.05), name) if W > 0.2 else ss
        mot = t - ss
        if mot < 0.1: mot = 0
    hold = dur - mot
    a = m.TMP / f"{name}_a.mp4"; b = m.TMP / f"{name}_b.mp4"
    if mot > 0: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(mot), "-i", str(src), "-vf",
                    f"{pre},{G},scale=1080:1920:flags=lanczos,fps=30,setsar=1", "-frames:v", str(round(mot * 30))] + ENC + [str(a)], check=True)
    png = m.TMP / f"{name}_still.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(src), "-frames:v", "1", "-vf", f"{pre},{G}", str(png)], check=True)
    n = round(hold * 30)
    _USED[src] = t; _USED["last"] = src; _USED["zend"] = z0 + z
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-vf",
                    f"scale=4320:7680:flags=lanczos,zoompan=z='{z0}+{z}*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,setsar=1",
                    "-frames:v", str(n)] + ENC + [str(b)], check=True)
    if mot == 0:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(b), "-c", "copy", str(out)], check=True); return out
    lst = m.TMP / f"{name}_ab.txt"; lst.write_text(f"file '{a.as_posix()}'\nfile '{b.as_posix()}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True)
    return out


m.seg = seg
import make_dec13_b as b
S = b.S
# Dec 14: the Dec 13 download had the OLD home clip for 14 colliding names; real Target clips are IMG_<n>t.MOV.
v.J["beautylittle"] = m.timeline(["Little beauty gifts", "she'll actually use"], [
    S("0209t", ["Kitsch heatless", "curling set"]),
    S("0206t", ["Kitsch bow bobby pins"]),
    S("0208t", ["Kitsch hair clips"]),
    S("0212t", ["Bubble skincare"]),
    S("0217", ["Haeze perfume"]),
    S("0227", ["BYOMA moisturizer"])],
    b.B, seg_dur=3.0, end=S("0209t", ["Hair: done.", "Gift: also done."], z=0.12))
v.J["hosting2"] = m.timeline(["Holiday hosting,", "the lazy way"], [
    S("0176", ["Christmas plates", "+ napkins"]),
    S("0167", ["Hickory Farms", "cheese + sausage set"]),
    S("0181", ["Candy jar with a bow"]),
    S("0171", ["Hot drink bomb"]),
    S("0195t", ["Starbucks coffee for", "the morning after"])],
    b.B, seg_dur=3.0, end=S("0176", ["No dishes.", "Big win."], z=0.12))
# Dec 15 owner: Sauz reel looped one 0.5s clip 3x; she shot several sauces + the pasta. Use them all, no restarts.
v.J["pasta2"] = m.timeline(["Pasta night,", "your way:"], [
    S("0199", ["Brami protein pasta"], ss=0.55),
    S("0196t", ["Sauz sauces:", "pick your favorite"], full=True),
    S("0197", ["Sauz Brown Butter", "Alfredo"]),
    S("0198t", ["Sauz Creamy", "Artichoke Alfredo"]),
    S("0200", ["Dan-O's Original", "seasoning"]),
    S("0201", ["Dan-O's Italian-O"])],
    b.B, seg_dur=3.0, end=S("0201", ["Boil. Pour. Sprinkle.", "Accept compliments."], z=0.10))
v.J["sauz2"] = m.timeline(["The jarred sauce", "that tastes homemade:"], [
    S("0197", ["Sauz Brown Butter", "Alfredo"]),
    S("0198t", ["Sauz Creamy", "Artichoke Alfredo"]),
    S("0196t", ["Sauz Hot Honey Marinara"]),
    S("0199", ["Brami protein pasta", "to go with it"], upto=0.6)],
    b.B, seg_dur=3.0, end=S("0199", ["Boil. Pour.", "Accept compliments."], z=0.10))
SKIP = {"teengifts", "manners"}  # no matching Target footage; stay drafted
if __name__ == "__main__":
    import make_tt_music as tt
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or [k for k in v.J if (m.OUT.parent / "v2" / f"{k}.mp4").exists() and k not in SKIP]
    for i, n in enumerate(names):
        m.build(n, *v.J[n]); tt.mux(m.OUT / f"{n}.mp4", i)
