"""Shared on-screen hashtag style for Club Target graphics (owner Dec 2 2026: old bold boxes 'just don't look good').
Montserrat 600, ~34px, white text on a soft dark pill (~55% opacity), centered near the bottom, above IG's caption/reply area.
Usage: from target_tags import draw_tags; draw_tags(rgba_image, "#TargetPartner #ClubTarget", y=1560)"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
FONT = pathlib.Path(__file__).resolve().parent.parent / "fonts" / "Montserrat-VF.ttf"


def font(size=34, weight=600):
    f = ImageFont.truetype(str(FONT), size); f.set_variation_by_axes([weight]); return f


def draw_tags(im, text, y=1560, size=34):
    """Draw on a 1080-wide RGBA (or RGB) image in place; returns the image."""
    f = font(size); w = f.getlength(text); pad_x, pad_y = 26, 14
    x0 = (im.width - w) / 2 - pad_x; x1 = (im.width + w) / 2 + pad_x; h = size + 2 * pad_y
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x0, y, x1, y + h], radius=h / 2, fill=(20, 20, 20, 140))
    d.text(((im.width - w) / 2, y + pad_y - 4), text, font=f, fill=(255, 255, 255, 255))
    if im.mode == "RGBA":
        im.alpha_composite(layer)
    else:
        im.paste(Image.alpha_composite(im.convert("RGBA"), layer).convert(im.mode))
    return im
