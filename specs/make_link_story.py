"""Dec 28 2026: bright Story with a blank middle band for Meta's real link sticker (it lands dead center, y~960).
Owner's old style: loud illustrated pattern, short facts in black boxes. Kit colors, no red+yellow."""
import sys, pathlib, random, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
from PIL import Image
C=G.C; OUT=C.ROOT/"posts"/"stories"; random.seed(4)
CH,PK,HOT,BL,NV,CR,GR="#6E1423","#F3C3CB","#E8799A","#B4C9D3","#2F4B66","#FBF6EE","#5E7F5B"
def flower(x,y,r,c,m,a):
    return f'<g transform="translate({x},{y}) rotate({a})">'+"".join(f'<ellipse rx="{r*.42}" ry="{r*.62}" cy="{-r*.62}" transform="rotate({i*60})" fill="{c}" stroke="{NV}" stroke-width="5"/>' for i in range(6))+f'<circle r="{r*.36}" fill="{m}" stroke="{NV}" stroke-width="5"/></g>'
def cherry(x,y,s,a):
    return f'<g transform="translate({x},{y}) rotate({a}) scale({s})"><path d="M-45,40 C-40,-30 0,-80 40,-110 M50,50 C55,-10 50,-60 40,-110" fill="none" stroke="{GR}" stroke-width="11" stroke-linecap="round"/><path d="M40,-110 C90,-150 140,-130 150,-95 C110,-75 65,-80 40,-110Z" fill="{GR}"/><circle cx="-48" cy="78" r="50" fill="{CH}"/><circle cx="54" cy="90" r="50" fill="{CH}"/><path d="M-75,62 a30,30 0 0 1 20,-18 M27,74 a30,30 0 0 1 20,-18" stroke="{PK}" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
def heart(x,y,s,c,a):
    return f'<g transform="translate({x},{y}) rotate({a}) scale({s})"><path d="M0,70 C-110,-10 -70,-95 0,-40 C70,-95 110,-10 0,70Z" fill="{c}" stroke="{NV}" stroke-width="5"/></g>'
def disco(x,y,r):
    g=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BL}" stroke="{NV}" stroke-width="6"/>'
    for i in range(-3,4):
        h=r*i/4; w=math.sqrt(r*r-h*h); g+=f'<path d="M{x-w},{y+h} Q{x},{y+h+r*.12} {x+w},{y+h}" fill="none" stroke="{NV}" stroke-width="4"/>'
    for k in (.3,.7): g+=f'<ellipse cx="{x}" cy="{y}" rx="{r*k}" ry="{r}" fill="none" stroke="{NV}" stroke-width="4"/>'
    return g+f'<path d="M{x-r*.6},{y-r*.45} l{r*.22},{-r*.16}" stroke="{CR}" stroke-width="16" stroke-linecap="round"/>'
p=f'<rect width="1080" height="1920" fill="{HOT}"/>'
for a,c in ((-40,PK),(560,BL),(1130,PK),(1640,CR)): p+=f'<path d="M-60,{a} C240,{a-170} 420,{a+240} 660,{a+60} S1000,{a-60} 1160,{a+110} L1160,{a+330} C900,{a+190} 760,{a+420} 520,{a+310} S100,{a+190} -60,{a+320}Z" fill="{c}"/>'
p+=flower(120,150,125,CR,HOT,10)+cherry(900,235,1.25,8)+disco(925,640,150)+flower(960,1010,130,PK,CH,20)+heart(70,560,1.1,CH,-14)+flower(95,1010,115,CR,HOT,0)+cherry(190,1390,1.35,-12)+heart(890,1330,1.5,CR,14)+disco(560,1730,170)+flower(955,1700,150,CR,HOT,15)+heart(130,1790,1.3,PK,-10)+flower(480,70,90,BL,CH,0)
box=lambda t,y:f'<div style="position:absolute;left:130px;top:{y}px;background:#111;color:#fff;font:700 62px Inter,Arial;letter-spacing:-1.5px;padding:18px 28px 20px;border-radius:14px;white-space:nowrap">{t}</div>'
html=f'{C.FONT}<svg style="position:absolute;inset:0" width="1080" height="1920" viewBox="0 0 1080 1920">{p}<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .2 0 0 0 0 .1 0 0 0 0 .1 0 0 0 .55 -.2"/></filter><rect width="1080" height="1920" filter="url(#n)" opacity=".45"/></svg>'
html+=box("galentine’s finds",310)+box("heart mugs",438)+box("heart ice",566)+box("a heart waffle maker",694)
html+=box("I have no notes",1130)
html+='<div style="position:absolute;left:130px;top:1470px;background:#fff;color:#111;font:600 32px Inter,Arial;padding:14px 22px;border-radius:12px">#ad As an Amazon Associate I earn<br>from qualifying purchases.</div>'
t=G.png("lnk",html); Image.open(t).convert("RGB").save(OUT/"galpals-link-story.jpg",quality=92); pathlib.Path(t).unlink()
