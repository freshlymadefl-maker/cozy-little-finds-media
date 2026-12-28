"""Cozy brand graphics (Dec 28 2026): chunky rounded asterisks in the color-kit colors, as transparent PNGs."""
import math
from PIL import Image, ImageDraw
KIT = dict(lemon="#F3F56B", red="#D13F2F", clementine="#E99043", blue="#A9BFC6", pink="#F2B5B5", cream="#FBF6EE", ink="#2B2622")
def asterisk(path, color="lemon", arms=8, size=400, thick=.15):
    S = size*4; im = Image.new("RGBA", (S, S), KIT[color]+"00"); d = ImageDraw.Draw(im)
    w = S*thick; R = S*.40; c = S/2
    for i in range(arms):
        a = 2*math.pi*i/arms - math.pi/2; x, y = c+R*math.cos(a), c+R*math.sin(a)
        d.line([(c, c), (x, y)], fill=KIT[color], width=int(w)); d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=KIT[color])
    im.resize((size, size), Image.LANCZOS).save(path); return path
def doodle(path, color="lemon", strokes=4, size=400, thick=.115, seed=3):
    """Hand-drawn version (owner, Dec 28: 'slightly less perfect more like a doodle'): full marker strokes that cross
    a bit off-center, with uneven lengths, a slight bend and changing pressure."""
    import random
    r = random.Random(seed); S = size*4; im = Image.new("RGBA", (S, S), KIT[color]+"00"); d = ImageDraw.Draw(im)
    for i in range(strokes):
        a = math.pi*i/strokes - math.pi/2 + r.uniform(-.13, .13)
        ox, oy = S/2 + r.uniform(-.022, .022)*S, S/2 + r.uniform(-.022, .022)*S
        l0, l1 = S*r.uniform(.31, .42), S*r.uniform(.31, .42); bend = S*r.uniform(-.045, .045)
        w0, w1 = S*thick*r.uniform(.85, 1.15), S*thick*r.uniform(.72, 1.0); ph = r.uniform(0, 6)
        for k in range(401):
            u = k/400; s = -l0 + (l0+l1)*u; b = bend*(1-(2*u-1)**2) + S*.004*math.sin(u*9+ph)
            x = ox + s*math.cos(a) - b*math.sin(a); y = oy + s*math.sin(a) + b*math.cos(a)
            w = (w0 + (w1-w0)*u)*(1+.05*math.sin(u*13+ph))/2
            d.ellipse([x-w, y-w, x+w, y+w], fill=KIT[color])
    im.resize((size, size), Image.LANCZOS).save(path); return path
