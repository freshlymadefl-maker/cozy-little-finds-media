"""Target product Stories (owner, Dec 30 2026: Target's product photos cut out on a fun real-photo background, always with a link to that exact product).
cutout(name, product_photo, background, labels, height, y, tilt): sticker-style cutout with a white edge. Link band y 880-1120 stays clear; #TargetPartner sits under the link."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import product_story as P
from PIL import Image, ImageFilter
from rembg import remove
def cutout(name, photo, bg, labels, height, y, tilt=0, x=None, edge=9):
    im = Image.open(bg).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    c = remove(Image.open(photo).convert("RGB")); a = c.getchannel("A").point(lambda v: 0 if v < 110 else min(255, (v-110)*3)); c.putalpha(a)
    c = c.crop(a.getbbox()); c = c.resize((round(c.width*height/c.height), height), Image.LANCZOS)
    pad = Image.new("RGBA", (c.width+60, c.height+60), (0, 0, 0, 0)); pad.paste(c, (30, 30)); m = pad.getchannel("A").filter(ImageFilter.MaxFilter(edge*2+1)).filter(ImageFilter.GaussianBlur(1.2))
    st = Image.new("RGBA", pad.size, (255, 253, 250, 0)); st.putalpha(m); st.alpha_composite(pad); st = st.rotate(tilt, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", st.size, (60, 15, 25, 0)); sh.putalpha(st.getchannel("A").filter(ImageFilter.GaussianBlur(12)).point(lambda v: v*.28))
    x = (1080-st.width)//2 if x is None else x; im.paste(sh, (x+6, y+12), sh); im.paste(st, (x, y), st)
    return P.finish(im, name, labels, "target")
