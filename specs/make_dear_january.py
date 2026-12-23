"""Dec 23 2026: 'dear january,' humor carousel for Jan 14 (real photo + typewriter boxes, 1080x1350)."""
import pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parent.parent; ST = ROOT.parent/"amzvid"/"stock"; OUT = ROOT/"posts"/"jan11"
S = [["dear january,"], ["you've had", "enough days."], ["please return", "my energy.", "last seen: october."], ["the sun goes down", "at 5:30. be serious."],
     ["i ate a salad.", "i'd like that", "on the record."], ["we both know", "february", "is prettier."], ["warmly", "(barely),", "me"]]
f = ROOT/"_dj.png"
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", s)
for i, ls in enumerate(S):
    # one continuous mug shot, a new moment per slide
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(0.5+i*0.6),"-i",str(ST/"lw/20736942.mp4"),"-frames:v","1",str(f)], check=True)
    im = Image.open(f).convert("RGB"); k = 1080/im.width; im = im.resize((1080, round(im.height*k)), Image.LANCZOS)
    y0 = min(im.height-1350, round(im.height*.28)); im = im.crop((0, y0, 1080, y0+1350)); d = ImageDraw.Draw(im)
    size = 92 if i == 0 else 72
    while max(d.textlength(l, font=F(size)) for l in ls) > 780: size -= 2
    ft = F(size); y = 150
    for l in ls:
        w = d.textlength(l, font=ft); x = (1080-w)/2
        d.rectangle([x-22, y, x+w+22, y+size+34], fill="white"); d.text((x, y+12), l, font=ft, fill=(28,24,22)); y += size+44
    im.save(OUT/f"dearjan-{i+1}.jpg", quality=92)
f.unlink()
