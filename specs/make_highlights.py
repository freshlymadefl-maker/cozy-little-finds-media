"""Dec 28 2026: Instagram highlight covers. Every circle = its own doodle + its own pattern (owner: same asterisk on all was boring).
Never red + yellow together. No Target bullseye (trademark): a full cart instead. Usage: python specs/make_highlights.py <scratch>"""
import sys; sys.argv = sys.argv if len(sys.argv) > 1 else sys.argv + ["."]
from make_cover_kit import *
DST = ROOT/"posts/highlights"; DST.mkdir(parents=True, exist_ok=True)
CR = "#FBF6EE"
def dots(c): return "".join(f'<circle cx="{x*150+(75 if y%2 else 0)}" cy="{y*130}" r="26" fill="{c}"/>' for x in range(9) for y in range(16))
def check(c): return "".join(f'<rect x="{x*180}" y="{y*180}" width="180" height="180" fill="{c}"/>' for x in range(7) for y in range(12) if (x+y)%2)
def stripes(c): return "".join(f'<rect x="{x*180}" width="90" height="1920" fill="{c}"/>' for x in range(7))
def rays(c):
    import math
    return "".join(f'<path d="M540 960 L{540+1600*math.cos(a)} {960+1600*math.sin(a)} L{540+1600*math.cos(a+.2)} {960+1600*math.sin(a+.2)}Z" fill="{c}"/>' for a in [i*.3927 for i in range(16)])
# icons drawn in a 400x400 box: (paths, fills)
CART = '<path d="M30 70 L85 72 L125 262 L318 258 L356 122 L98 124"/><path d="M112 192 L336 188"/><path d="M182 126 L192 260 M262 124 L256 258"/><path d="M150 118 L158 58 L212 50 L220 118 M236 118 L262 40 L306 62 L292 118"/><circle cx="158" cy="322" r="25"/><circle cx="288" cy="320" r="25"/>'
BOX = '<path d="M50 132 L200 74 L352 130 L348 296 L202 358 L54 300Z"/><path d="M50 132 L202 192 L352 130 M202 192 L202 358"/><path d="M124 102 L276 162 L274 214"/><path d="M82 250 L126 268"/>'
DICE = '<path d="M46 156 L206 118 L246 276 L88 316Z"/><path d="M226 80 L330 52 L362 164 L262 196"/>'
DDOT = '<circle cx="102" cy="190" r="15"/><circle cx="190" cy="168" r="15"/><circle cx="146" cy="217" r="15"/><circle cx="115" cy="266" r="15"/><circle cx="203" cy="244" r="15"/><circle cx="274" cy="100" r="13"/><circle cx="316" cy="146" r="13"/>'
BOOK = '<path d="M200 118 C150 72 82 74 36 92 L40 300 C90 284 152 286 200 326 C250 284 312 282 362 298 L364 90 C318 72 250 74 200 118Z"/><path d="M200 118 L200 326"/><path d="M78 146 L156 158 M80 198 L154 210 M246 158 L322 144 M248 210 L320 196"/>'
BULB = '<path d="M150 262 C148 222 98 200 100 142 C102 84 148 54 200 54 C254 54 300 88 300 144 C300 202 252 222 250 262Z"/><path d="M156 300 L246 298 M168 336 L234 334"/><path d="M172 162 L190 196 L210 160 L228 196"/><path d="M42 142 L66 144 M334 144 L360 142 M78 46 L98 66 M322 46 L304 66"/>'
H = [("Target", R, "#D95648", dots, CR, CART, ""), ("Amazon", O, "#F0AE74", check, INK, BOX, ""), ("Games", L, "#FAFBB4", rays, INK, DICE, DDOT), ("Books", P, "#F9D6D3", stripes, R, BOOK, ""), ("Hacks", B, "#BCCDD2", dots, INK, BULB, "")]
def svg(n, bg, pc, pat, c, icon, fill):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920" style="display:block"><defs><filter id="w{n}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="13"/></filter></defs>'
            f'<rect width="1080" height="1920" fill="{bg}"/>{pat(pc)}<g transform="translate(290 710) scale(1.25)" filter="url(#w{n})"><g fill="{bg}" stroke="{c}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round">{icon}</g><g fill="{c}">{fill}</g></g></svg>')
for h in H: shot(svg(*h), DST/f"{h[0].lower()}.png", 1080, 1920)
tile = "".join(f'<div style="text-align:center;font:500 40px \'DM Sans\';color:#111"><div style="width:330px;height:330px;border-radius:50%;background:url({(DST/(h[0].lower()+".png")).as_uri()}) center/102%;border:9px solid #fff;outline:4px solid #ddd;margin-bottom:26px"></div>{h[0]}</div>' for h in H)
shot(f'<div style="background:#fff;width:2000px;height:520px;display:flex;justify-content:space-around;align-items:center">{tile}</div>', DST/"preview.png", 2000, 520)
