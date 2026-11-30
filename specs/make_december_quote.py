"""Dec 1 2026 mood post (owner Nov 30: loved a hand-lettered 'Christmas lights' quote post; make our own).
Original wording + our own garland drawing. Outputs posts/december-quote/:
  dq-feed.png 1080x1350, dq-story.png 1080x1920, dq-reel.mp4 (twinkling bulbs, silent) and dq-reel_ttm.mp4 (Kevin MacLeod)."""
import pathlib, subprocess, random
ROOT = pathlib.Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = ROOT / "posts" / "december-quote"; OUT.mkdir(parents=True, exist_ok=True)
MUSIC = ROOT.parent / "music-incompetech" / "jingle_bells_calm.mp3"
BG, INK = "#7b1e2a", "#f6c3cc"
QUOTE = "I hope your December is more <span>twinkle lights</span> than to-do list."


def html(w, h, seed):
    return f"""<html><head><link href="https://fonts.googleapis.com/css2?family=Caveat+Brush&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0}} body{{width:{w}px;height:{h}px;background:{BG};overflow:hidden;position:relative}}
.q{{position:absolute;left:120px;right:120px;top:50%;transform:translateY(-50%) rotate(-3deg);font-family:'Caveat Brush',cursive;
 color:{INK};font-size:112px;line-height:1.08;text-align:center}} .q span{{color:#fff3d6}}
svg{{position:absolute;left:0;top:0}}</style></head><body>
<svg id="s" width="{w}" height="{h}"></svg><div class="q">{QUOTE}</div>
<script>(function(){{
const W={w},H={h},NS='http://www.w3.org/2000/svg',s=document.getElementById('s');
let seed={seed};function rnd(){{seed=(seed*9301+49297)%233280;return seed/233280}}
const cy=H/2, ty=cy-{430 if h > 1400 else 380}, by=cy+{430 if h > 1400 else 380};
const paths=[`M -40 ${{ty-60}} C 200 ${{ty+90}}, 380 ${{ty+90}}, 540 ${{ty-10}} S 880 ${{ty-120}}, {w+40} ${{ty+40}}`,
             `M -40 ${{by+30}} C 220 ${{by-120}}, 400 ${{by+110}}, 600 ${{by+20}} S 900 ${{by-90}}, {w+40} ${{by+70}}`];
for(const d of paths){{
  const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('fill','none');
  p.setAttribute('stroke','{INK}');p.setAttribute('stroke-width','5');p.setAttribute('stroke-linecap','round');s.appendChild(p);
  const L=p.getTotalLength(),n=11;
  for(let i=1;i<n;i++){{
    const t=i/n*L,a=p.getPointAtLength(t),b=p.getPointAtLength(Math.min(L,t+2));
    const ang=Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+(i%2?90:-90);
    const on=rnd()>0.35;
    const g=document.createElementNS(NS,'g');g.setAttribute('transform',`translate(${{a.x}},${{a.y}}) rotate(${{ang-90}})`);
    if(on){{const glow=document.createElementNS(NS,'circle');glow.setAttribute('cx',0);glow.setAttribute('cy',26);glow.setAttribute('r',34);
      glow.setAttribute('fill','#ffd9e0');glow.setAttribute('opacity','0.28');g.appendChild(glow);}}
    const cap=document.createElementNS(NS,'rect');cap.setAttribute('x',-7);cap.setAttribute('y',0);cap.setAttribute('width',14);cap.setAttribute('height',12);
    cap.setAttribute('rx',3);cap.setAttribute('fill','{INK}');g.appendChild(cap);
    const bulb=document.createElementNS(NS,'ellipse');bulb.setAttribute('cx',0);bulb.setAttribute('cy',28);bulb.setAttribute('rx',12);bulb.setAttribute('ry',18);
    bulb.setAttribute('fill',on?'#fff3d6':'{INK}');bulb.setAttribute('stroke','{INK}');bulb.setAttribute('stroke-width','3');g.appendChild(bulb);
    s.appendChild(g);
  }}
}}
// sparkles + dots
for(let i=0;i<14;i++){{const x=60+rnd()*(W-120),y=40+rnd()*(H-80);if(Math.abs(y-cy)<300)continue;
  const t=document.createElementNS(NS,'text');t.setAttribute('x',x);t.setAttribute('y',y);t.setAttribute('fill','{INK}');
  t.setAttribute('font-size',rnd()>0.5?34:18);t.textContent=rnd()>0.5?'✦':'•';s.appendChild(t);}}
}})();</script></body></html>"""


def render(name, w, h, seed):
    p = OUT / f"_{name}.html"; p.write_text(html(w, h, seed), encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", "--virtual-time-budget=6000", f"--screenshot={png}", p.as_uri()],
                   check=True, capture_output=True)
    p.unlink(missing_ok=True); return png


if __name__ == "__main__":
    render("dq-feed", 1080, 1350, 7)
    render("dq-story", 1080, 1920, 7)
    frames = [render(f"_f{i}", 1080, 1920, s) for i, s in enumerate([7, 19, 31, 43])]
    seq = (frames * 4)[:15]  # 15 x 0.6s twinkle cycle
    seg, fade = 0.85, 0.25
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for f in seq: cmd += ["-loop", "1", "-t", str(seg), "-i", str(f)]
    fc, last, off = [], "[0:v]", 0.0
    for i in range(1, len(seq)):
        off += seg - fade
        fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={fade}:offset={off:.2f}[x{i}]"); last = f"[x{i}]"
    fc.append(f"{last}fps=30,format=yuv420p[v]")
    reel = OUT / "dq-reel.mp4"
    subprocess.run(cmd + ["-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "20",
                          "-movflags", "+faststart", str(reel)], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(reel)]))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(reel), "-i", str(MUSIC), "-filter_complex",
                    f"[1:a]atrim=0:{dur},afade=t=in:d=0.5,afade=t=out:st={dur-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    str(OUT / "dq-reel_ttm.mp4")], check=True)
    for f in frames: f.unlink(missing_ok=True)
    print("ok", round(dur, 1))
