"""Dec 1 2026 family memes from owner's photos (toy stack, gingerbread night). Same look as elf ideas; static frames."""
import pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = ROOT / "posts" / "elf-ideas"
S = lambda n: (ROOT / "src" / "elf" / n).as_uri()
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&display=swap">'
CSS = """*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#1a1714}
.bg{position:absolute;inset:-60px;background-size:cover;background-position:center;filter:blur(38px) brightness(.62)}
.ph{position:absolute;left:0;width:1080px;object-fit:cover}
.stack{position:absolute;left:120px;right:120px;text-align:center}
.tw{font-family:'Courier Prime',monospace;font-weight:700;display:inline;padding:6px 18px;line-height:1.55;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:8px}"""
def frame(name, img, head, line, h=1000, top=420, pos="center"):
    body = (f'<div class="bg" style="background-image:url({S(img)})"></div><img class="ph" src="{S(img)}" style="top:{top}px;height:{h}px;object-position:{pos}">'
            f'<div class="stack" style="top:150px;font-size:58px"><span class="tw" style="background:#fff;color:#111">{head}</span></div>'
            + (f'<div class="stack" style="top:{top+h+45}px;font-size:46px"><span class="tw" style="background:#9E2B32;color:#fff">{line}</span></div>' if line else ''))
    f = OUT / f"_{name}.html"; f.write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1920", "--virtual-time-budget=6000", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
    f.unlink(); return png
def film(key, frames, dur):
    a = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, d in zip(frames, dur): a += ["-loop", "1", "-t", str(d), "-i", str(p)]
    n = len(frames); a += ["-filter_complex", "".join(f"[{i}:v]" for i in range(n)) + f"concat=n={n}:v=1:a=0,fps=30,format=yuv420p[o]", "-map", "[o]",
          "-c:v", "libx264", "-crf", "18", "-tune", "stillimage", "-movflags", "+faststart", str(OUT / f"{key}.mp4")]
    subprocess.run(a, check=True)
    from PIL import Image; Image.open(frames[0]).convert("RGB").save(OUT / f"{key}_cover.jpg", quality=90)
t = frame("toystack", "toystack.jpg", "&ldquo;we&rsquo;re doing a small Christmas this year&rdquo;", "the small Christmas, pictured above", 1080, 400, "center 30%")
film("toystack", [t], [7])
a = frame("gb1", "candytable.jpg", "Pinterest: &ldquo;easy, fun family gingerbread night&rdquo;", "the setup: adorable", 1000, 420, "center 40%")
b = frame("gb2", "gbfail.jpg", "the house, 45 minutes later:", "structurally, it&rsquo;s a no", 1000, 420)
film("gbfail", [a, b], [3.5, 4.5])
print("done")
