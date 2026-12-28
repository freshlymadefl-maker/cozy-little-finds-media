"""Cozy brand graphics (Dec 28 2026): chunky rounded asterisks in the color-kit colors, as transparent PNGs."""
import math
from PIL import Image, ImageDraw
KIT = dict(lemon="#F3F56B", red="#D13F2F", clementine="#E99043", blue="#A9BFC6", pink="#F2B5B5")
def asterisk(path, color="lemon", arms=8, size=400, thick=.15):
    S = size*4; im = Image.new("RGBA", (S, S), KIT[color]+"00"); d = ImageDraw.Draw(im)
    w = S*thick; R = S*.40; c = S/2
    for i in range(arms):
        a = 2*math.pi*i/arms - math.pi/2; x, y = c+R*math.cos(a), c+R*math.sin(a)
        d.line([(c, c), (x, y)], fill=KIT[color], width=int(w)); d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=KIT[color])
    im.resize((size, size), Image.LANCZOS).save(path); return path
