"""Tweet-style fun posts for Dec 28 2026 - Jan 3 2027 (weekly task, Dec 2). Near-white bg, plain sans, left-aligned, big type.
Our own lines in the page voice. Margins >= 130px. Output posts/tw-dec28/tNN.png (1080x1350)."""
import pathlib, subprocess, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = ROOT / "posts" / "tw-dec28"; OUT.mkdir(parents=True, exist_ok=True)
LINES = [
 "dec 28. i've had cheese for breakfast, lunch and \"a little snack.\" no further questions.",
 "me: i'm doing a no-spend january\n\nalso me, dec 29: adding things to my cart \"for january me\"",
 "new year's eve plans: face mask, good champagne, asleep by 10:47. wild.",
 "stranger: any resolutions?\nme: buy fewer candles\n\nalso me, holding three candles: starting tomorrow",
 "new year, same me. better pajamas though.",
 "went to return one sweater. came home with two. that's called balance.",
 "the tree comes down when i'm emotionally ready. current estimate: february.",
]
CSS = """*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1350px;background:#fbfaf8;display:flex;align-items:center;
font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif} .t{margin:0 140px;font-size:66px;line-height:1.3;color:#141414;font-weight:500;white-space:pre-wrap}"""
for i, line in enumerate(LINES, 1):
    p = OUT / f"_t{i:02d}.html"
    p.write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="t">{html.escape(line)}</div></body></html>', encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1350",
                    f"--screenshot={OUT / f't{i:02d}.png'}", p.as_uri()], check=True, capture_output=True)
    p.unlink()
print("ok")
