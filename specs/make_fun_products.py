"""Dec 28 2026: the ONE look for product reels (owner: old Target/Amazon ones are 'off', wants 'the fun style with the cohesive branding').
Full-screen pretty clip + small Playfair line over big Montserrat caps (their favorite covers) + product as a tilted cutout/sticker + one tilted
color label with the joke + wiggling doodles. No red+yellow, no Christmas, no people. Target reels: 10s+, tag on every scene, no alcohol in frame.
Use: python specs/make_fun_products.py key [key...]   -> posts/fun/<key>.mp4 (silent), <key>-fb.mp4 (music), <key>_cover.jpg"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
from PIL import Image
ROOT = G.C.ROOT; ST = ROOT.parent/"amzvid"/"stock"; OUT = ROOT/"posts"/"fun"; OUT.mkdir(parents=True, exist_ok=True)
T, C = ROOT/"src/target", ROOT/"src/col"
F = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600&family=Lora:wght@500;600&family=Montserrat:wght@600;800&display=block" rel="stylesheet">')
BOX = {"cherry": ("#6E1423", "#FBF6EE"), "pink": ("#F3C3CB", "#6E1423"), "butter": ("#F4EDB4", "#2A1F1B"), "blue": ("#B4C9D3", "#2A1F1B"), "cream": ("#FBF6EE", "#2A1F1B")}
# scene = (background clip or photo, small line, big caps lines, caps px, product image or None, label text, label color, seconds)
R = {
 "dollar": dict(tag="#TargetPartner #ClubTarget #TargetBullseyesPlayground", song="lobby_time", mark="pink", sc=[
   ("gal/34485264", "why is the Target", ["DOLLAR SPOT","THIS CUTE"], 118, None, "I went in for milk", "pink", 2.6),
   ("gal/15283209", "tiny calendar,", ["TINY FRAME"], 126, T/"dec27/mini2.jpg", "$3. three. dollars.", "cream", 2.8),
   ("fondue/15462802", "desk calendar,", ["WITH STICKIES"], 112, T/"dec27/desk2.jpg", "$5 and I feel organized", "butter", 2.8),
   ("val/15484550", "this is", ["NOT A BOOK"], 126, T/"dec27/stat1.jpg", "suspicious", "cream", 1.9),
   ("gal/15283131", "it&rsquo;s a whole", ["STATIONERY SET"], 104, T/"dec27/stat3.jpg", "$5. I gasped in aisle one", "pink", 2.8),
   ("gal/9991554", "came for milk. left with", ["A DESK","MAKEOVER"], 138, None, "I did not get the milk", "pink", 2.4)]),
 "reset": dict(tag="#TargetPartner #ClubTarget #TargetFreshStart", song="easy_lemon", mark="lemon", sc=[
   ("lw/19798257", "my whole 2027 reset", ["COST $12.99"], 126, None, "my therapist would be proud", "butter", 2.8),
   ("calm/8604914", "a pretty", ["PLANNER"], 150, T/"dec27/plan1.jpg", "$7.99. my brain can clock out", "blue", 3),
   ("ny/40817852", "drawer trays,", ["THREE FOR $3"], 122, T/"dec27/tray1.jpg", "the junk now has rooms", "butter", 2.8),
   ("val/5874142", "and the long ones,", ["$2"], 210, T/"dec27/long1.jpg", "for the 41 pens", "blue", 2.6),
   ("calm/6959286", "one drawer", ["AT A TIME"], 140, None, "that&rsquo;s the resolution", "butter", 2.6)]),
 "nye": dict(tag="#TargetPartner #ClubTarget #TargetNewYearsEve", song="funkorama", mark="pink", sc=[
   ("gal/5751103", "NYE plans:", ["$16.25","AND THE COUCH"], 112, None, "zero parking involved", "pink", 2.8),
   (T/"dec20/backdrop.jpg:.78", "foil fringe backdrop,", ["$6"], 210, None, "instant party. minimal effort", "cream", 2.6),
   (T/"dec20/garland.jpg", "gold tinsel garland,", ["$6"], 210, None, "it hides the laundry", "pink", 2.6),
   (T/"dec20/glow.jpg", "glow necklaces,", ["$4.25"], 180, None, "bedtime is now a rave", "cream", 2.6),
   ("gal/5750866", "pajamas on by", ["10PM"], 230, None, "ball drop from the couch", "pink", 2.4)]),
 "beanie": dict(tag="#TargetPartner #ClubTarget #TargetColdWeatherFinds", song="lobby_time", mark="blue", sc=[
   ("lw/30133842", "20,000 people bought", ["THIS BEANIE"], 126, T/"dec20/beanie.jpg", "last month. same, honestly", "pink", 3),
   ("calm/9969031", "the beanie,", ["$7.50"], 190, T/"dec20/beanie.jpg", "hides day-three hair", "blue", 2.6),
   ("calm/6959286", "the balaclava,", ["$10"], 210, T/"dec20/balaclava.jpg", "very ski trip. I do not ski", "pink", 2.8),
   ("gal/35729239", "the scarf,", ["$9"], 230, T/"dec20/scarf.jpg", "school pickup, but chic", "butter", 2.6),
   ("calm/13944289", "the whole cozy set", ["UNDER $30"], 136, None, "I feel very put together", "pink", 2.4)]),
 "well": dict(tag="#TargetPartner #ClubTarget #TargetWellnessReset", song="funkorama", mark="lemon", sc=[
   (T/"dec27/mat1.jpg", "my wellness plan", ["HAS THREE","STEPS"], 140, None, "standing on the mat counts", "butter", 2.8),
   ("lw/12742709", "step one:", ["DRINK WATER"], 122, T/"dec27/owala.jpg", "from a cute bottle, or no deal", "blue", 2.8),
   ("calm/16565432", "step two:", ["GRANOLA"], 150, T/"dec27/gran1.jpg", "$4.99 and it has protein", "pink", 2.8),
   ("val/5874142", "step three:", ["UNROLL MAT"], 126, T/"dec27/mat3.jpg", "unrolling it is the warm-up", "butter", 2.8),
   ("calm/38772410", "small habits.", ["VERY SMALL"], 126, None, "see you on the mat (napping)", "blue", 2.6)]),
 "march": dict(tag="#ad", song="easy_lemon", mark="lemon", sc=[
   ("calm/13944289", "my Amazon list for", ["NOT LEAVING","THE HOUSE"], 124, None, "until March", "butter", 2.8),
   ("lw/34208854", "a plush robe.", ["GETTING DRESSED","IS OPTIONAL"], 92, C/"robe_c.png", "business casual", "pink", 2.6),
   ("gal/7303029", "fuzzy socks.", ["COLD FLOORS?"], 118, C/"BDWCC27064_STONE_MULTI_FRONT.png", "not my problem", "butter", 2.5),
   ("calm/6959286", "the throw that", ["NEVER LEAVES"], 118, C/"B503_Java_1_HR.png", "the couch. neither do I", "blue", 2.5),
   ("gal/35729239", "the good candle,", ["SO IT SMELLS"], 118, C/"candle_c.png", "like I have it together", "pink", 2.5),
   ("ny/20393311", "see you", ["IN SPRING"], 150, None, "it&rsquo;s all linked in my bio", "butter", 2.2)]),
 "his": dict(tag="#ad", song="lobby_time", mark="blue", sc=[
   ("drinks/35074710", "things of his", ["THAT ARE","NOW MINE"], 146, None, "he hasn&rsquo;t noticed yet", "blue", 2.6),
   ("lw/10758625", "his slippers.", ["MINE NOW"], 146, C/"moccasins.png", "possession is nine tenths", "butter", 2.5),
   ("ny/6263194", "his headphones.", ["MY PODCAST"], 126, C/"lux_sage.png", "sorry, can&rsquo;t hear you", "blue", 2.5),
   ("drinks/30243488", "his whiskey glass.", ["MY ICED COFFEE"], 102, C/"glass.png", "same energy", "cream", 2.5),
   ("lw/6391707", "his beanie.", ["LOOKS BETTER","ON ME"], 118, C/"beanie_c.png", "he agrees. (he doesn&rsquo;t.)", "blue", 2.5),
   ("drinks/7270490", "buy two.", ["SAVE THE","MARRIAGE"], 146, None, "it&rsquo;s all linked in my bio", "butter", 2.2)]),
 "girls": dict(tag="#ad", song="funkorama", mark="pink", sc=[
   ("gal/34317039", "girls&rsquo; night in,", ["BUT MAKE IT","AN EVENT"], 128, None, "we said one episode", "pink", 2.6),
   ("gal/5935126", "an instant camera.", ["PROOF WE","HAD FUN"], 128, C/"instax_pink.png", "blurry proof", "cream", 2.5),
   ("gal/4523967", "a pearl headband.", ["FORMAL","PAJAMAS"], 136, C/"headband.png", "black tie optional", "pink", 2.5),
   ("gal/15283234", "the pink tumbler.", ["HYDRATING"], 136, C/"stanley.png", "between snacks", "butter", 2.5),
   ("gal/8765266", "pearl drops.", ["WITH","SWEATPANTS"], 126, C/"earrings.png", "it&rsquo;s a look", "pink", 2.5),
   ("drinks/6624849", "send this to", ["THE GROUP","CHAT"], 140, None, "it&rsquo;s all linked in my bio", "pink", 2.2)]),
 "brunch": dict(tag="#ad", song="easy_lemon", mark="pink", sc=[
   ("gal/8481420", "brunch at home:", ["CHEAPER THAN","BRUNCH OUT"], 108, None, "that&rsquo;s my story", "pink", 2.6),
   ("gal/6314294", "mini waffle maker.", ["ONE WAFFLE","AT A TIME"], 122, C/"dash.png", "like a lady", "pink", 2.5),
   ("calm/16565432", "the fancy kettle.", ["BASICALLY","A BARISTA"], 126, C/"cosori.png", "no tip jar", "blue", 2.5),
   ("calm/8604914", "a cast iron skillet.", ["FOR THE EGGS"], 116, C/"lodge.png", "mostly the bacon", "pink", 2.5),
   ("fondue/39725217", "a bakery candle.", ["SMELLS LIKE","I BAKED"], 122, C/"yankee.png", "I did not", "cream", 2.5),
   ("drinks/4482127", "bring your robe.", ["BRUNCH IS","AT 11"], 146, None, "it&rsquo;s all linked in my bio", "pink", 2.2)]),
}
TM = "zscale=m=gbr:r=pc,format=gbrp10le,lut3d=file=specs/iphone_hlg.cube:interp=tetrahedral,zscale=p=709:t=709:m=709:r=tv:pin=709:tin=709:min=gbr:rin=pc,format=yuv420p,"   # approved iPhone color; run from the repo root
R["books"] = dict(tag="#TargetPartner #ClubTarget #TargetFave", song="easy_lemon", mark="pink", sc=[   # product "raw:IMG@start" = frame of the owner's clip, right colors
   ("calm/13944289", "books every kid", ["SHOULD OWN"], 126, None, "fight me", "pink", 2.4),
   ("val/5874142", "the one with", ["NO PICTURES"], 122, "raw:IMG_0118@5.9", "it makes me say &lsquo;blork&rsquo;", "cream", 2.8),
   ("fondue/15462802", "the one about", ["TOAST"], 180, "raw:IMG_0119@0.4", "he is trying his best", "blue", 2.7),
   ("gal/15283209", "the one I read", ["AS A KID"], 150, "raw:IMG_0123@1.2", "he just wanted a button", "cream", 2.7),
   ("lw/12742709", "the one that", ["MAKES ME CRY"], 116, "raw:IMG_0122@1", "it&rsquo;s about crocodiles", "pink", 2.7),
   ("gal/7303029", "bedtime:", ["SORTED"], 170, "raw:IMG_0124@0.8", "five more minutes, they said", "blue", 2.7)])
# TRIED Dec 28, NOT USED: the haul was filmed in dim light, true colors look dark and orange. Kept the older makeup reels.
R["elf"] = dict(tag="#TargetPartner #ClubTarget", song="lobby_time", mark="pink", top=300, sc=[
   ("raw:haul2/IMG_0083@75.8x1", "pores?", ["NEVER MET HER"], 116, None, "she sounds stressed", "pink", 3),
   ("val/5874142", "e.l.f. putty primer,", ["$11"], 210, "raw:haul2/IMG_0083@76.8", "I checked twice", "cream", 2.8),
   ("gal/7303029", "survives school pickup and", ["ONE EMOTIONAL","EMAIL"], 116, None, "possibly two", "pink", 2.6)])
R["nyx"] = dict(tag="#TargetPartner #ClubTarget", song="funkorama", mark="pink", top=300, sc=[
   ("raw:haul2/IMG_0083@54.6x1", "NYE lips. the tingling", ["IS NORMAL"], 150, None, "that&rsquo;s how you know it&rsquo;s working", "pink", 3),
   ("gal/15283209", "NYX Duck Plump,", ["$12.99"], 180, "raw:haul2/IMG_0083@55.6", "cheaper than therapy", "cream", 2.8),
   ("gal/34485264", "midnight kiss", ["SOLD","SEPARATELY"], 126, None, "the couch is a great date", "pink", 2.6)])
R["sleep"] = dict(tag="#ad", song="lobby_time", mark="blue", sc=[   # Dec 28: owner's "Sleep, But Make It a Hobby" list, amzn.to/4uhn8Nc
   ("lw/17041569", "my new hobby", ["IS SLEEP"], 160, None, "I take it very seriously", "blue", 2.6),
   ("calm/9969031", "the equipment:", ["WEIGHTED","EYE MASK"], 132, None, "a do not disturb sign for my face", "pink", 2.7),
   ("lw/34208854", "the home field:", ["SILK","PILLOWCASE"], 122, None, "my hair has standards now", "cherry", 2.6),
   ("lw/17713400", "the coach:", ["WHITE NOISE","MACHINE"], 112, None, "drowns out &lsquo;mom?&rsquo;", "butter", 2.7),
   ("calm/10758621", "the uniform:", ["FUZZY","SLIPPERS"], 136, None, "worn to exactly nowhere", "pink", 2.6),
   ("calm/38772410", "bedtime:", ["8:45 PM"], 170, None, "undefeated since Tuesday", "blue", 2.4)])
def rawp(f): return ROOT.parent/"amzvid/raw"/(f if "/" in f else "dec13/"+f)
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*map(str,a)], check=True)
def product(path, out, two=False):
    """cutouts float with a shadow; plain-white or gray studio photos become a tilted white-framed sticker"""
    if str(path).startswith("raw:"):
        f, ss = path[4:].split("@"); run("-ss",ss,"-i",str(rawp(f))+".MOV","-frames:v","1","-vf","scale=1080:1920,"+TM+"crop=1080:1260:0:250",out)
        Image.open(out).convert("RGB").resize((626, 730), Image.LANCZOS).save(out)
        return f'<img src="{out.as_uri()}" style="border:18px solid #fff;border-radius:30px;box-shadow:0 24px 54px rgba(0,0,0,.45)">'
    im = Image.open(path).convert("RGBA")
    if path.suffix == ".png":
        im = im.crop(im.getbbox()); k = min((620 if two else 740)/im.height, 720/im.width); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS); im.save(out)
        return f'<img src="{out.as_uri()}" style="filter:drop-shadow(0 0 5px #fff) drop-shadow(0 0 5px #fff) drop-shadow(0 22px 26px rgba(0,0,0,.45))">'
    im.convert("RGB").resize((660, 660), Image.LANCZOS).save(out)
    return f'<img src="{out.as_uri()}" style="border:20px solid #fff;border-radius:34px;box-shadow:0 24px 54px rgba(0,0,0,.45)">'
def layer(key, i, s, tag):
    bg, small, big, px, prod, lab, col, d = s; b, f = BOX[col]; tilt = [-4, 3, -3, 4][i % 4]
    p = OUT/f"_{key}p{i}.png"; img = product(prod, p, len(big) > 1) if prod else ""
    top = 320 if prod else R[key].get('top', 560)
    h = (F + '<div style="position:absolute;inset:0;height:1920px;background:' + ('linear-gradient(rgba(24,14,12,.56),rgba(24,14,12,.18) 45%,rgba(24,14,12,.16))' if prod else ('linear-gradient(rgba(24,14,12,.62),rgba(24,14,12,.45) 34%,rgba(24,14,12,0) 48%)' if R[key].get('top') else 'rgba(24,14,12,.34)')) + '"></div>'
      f'<div style="position:absolute;top:{top}px;left:60px;right:60px;text-align:center;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.5)"><div style="font:italic 600 {64 if prod else 84}px/1.1 \'Playfair Display\';letter-spacing:-1px;margin-bottom:12px">{small}</div>'
      f'<div class="fit" style="display:inline-block;font:800 {px}px/1.0 Montserrat;letter-spacing:-4px;white-space:nowrap">{"<br>".join(big)}</div></div>')
    if prod: h += f'<div style="position:absolute;top:{730 if len(big)>1 else 610}px;height:{650 if len(big)>1 else 760}px;left:0;right:0;display:flex;align-items:center;justify-content:center"><div style="transform:rotate({tilt}deg)">{img}</div></div>'
    ly = 1400 if prod else top + 92 + 24 + len(big)*px + 90
    h += f'<div style="position:absolute;left:0;right:0;top:{ly}px;text-align:center"><span style="display:inline-block;background:{b};color:{f};font:500 54px/1.15 Lora;letter-spacing:-.5px;padding:14px 30px 18px;transform:rotate({-tilt*.6}deg);white-space:nowrap">{lab}</span></div>'
    h += f'<div style="position:absolute;left:0;right:0;top:1532px;text-align:center"><span style="background:rgba(20,14,12,.55);color:#fff;font:600 {25 if "Target" in tag else 26}px Montserrat;padding:7px 18px 9px;border-radius:30px;display:inline-block">{tag}</span></div>'
    h += '<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll(".fit")){let z=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>830&&z>40){z-=2;e.style.fontSize=z+"px"}}})</script>'
    o = G.png(f"fun_{key}{i}", h); p.unlink(missing_ok=True); return o
def bgclip(key, i, bg, d):
    if str(bg).startswith("raw:"):          # raw:IMG_0119@0.2x0.7 = start 0.2s, speed 0.7, right iPhone colors
        import re; m = re.match(r"raw:([\w/]+)@([\d.]+)x([\d.]+)", bg); f, ss, sp = m[1], float(m[2]), float(m[3]); s = OUT/f"_{key}b{i}.mp4"
        run("-threads","2","-ss",ss,"-i",str(rawp(f))+".MOV","-an","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"+TM+f"setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=2,setsar=1","-t",d,"-c:v","libx264","-preset","veryfast","-crf","16",s); return s
    s = OUT/f"_{key}b{i}.mp4"; n = round(d*30); bg = str(bg); dx = .5
    if bg[-4:-2] == ":." or ":." in bg[3:]: bg, dx = bg.rsplit(":", 1); dx = float(dx)
    if bg.endswith(".jpg"):
        run("-loop","1","-t",d,"-i",bg,"-vf",f"scale=-2:2400,crop=1350:2400:(iw-1350)*{dx}:0,zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p","-t",d,"-c:v","libx264","-preset","veryfast","-crf","16",s)
    else:
        run("-threads","2","-ss",1,"-t",d+.3,"-i",ST/f"{bg}.mp4","-an","-vf",f"fps=30,scale=1120:1992:force_original_aspect_ratio=increase,crop=1120:1992,setsar=1,tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setpts=PTS-STARTPTS,"
            f"scale=w='trunc(1120*(1+0.05*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","16",s)
    return s
def build(key):
    j = R[key]; sc = j["sc"]; segs = []
    dood = M.doodle(OUT/f"_{key}d.png", j["mark"], 4, thick=.13, seed=7)
    for i, s in enumerate(sc):
        d = s[7]; b = bgclip(key, i, s[0], d); o = layer(key, i, s, j["tag"]); v = OUT/f"_{key}{i}.mp4"
        spots = [(170, 930, 740 if len(s[2]) > 1 else 650), (110, 150, 1330)] if s[4] else [(170, 930, 690), (110, 150, 1420)] if j.get('top') else [(210, 890, 470), (120, 190, 1370)]
        if i % 2: spots = [(z, 1080-x, y) for z, x, y in spots]
        fc = "[0:v][1:v]overlay=0:0[m0];[2:v]split=2[s0][s1]"
        for q, (z, x, y) in enumerate(spots): fc += f";[s{q}]scale={z}:{z},format=rgba,rotate='0.16*(mod(floor(t*3)+{q},3)-1)':c=none[r{q}];[m{q}][r{q}]overlay={x-z//2}:{y-z//2}[m{q+1}]"
        run("-i",b,"-loop","1","-framerate","30","-t",d,"-i",o,"-loop","1","-framerate","30","-t",d,"-i",dood,"-filter_complex",fc+";[m2]format=yuv420p[v]","-map","[v]","-t",d,"-r","30","-c:v","libx264","-preset","veryfast","-crf","17",v)
        segs.append(v); b.unlink(); pathlib.Path(o).unlink()
    TT = sum(s[7] for s in sc); l = OUT/f"_{key}.txt"; l.write_text("".join(f"file '{v.as_posix()}'\n" for v in segs)); out = OUT/f"{key}.mp4"
    run("-f","concat","-safe","0","-i",l,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-map","0:v","-map","1:a","-t",TT,"-c:v","libx264","-preset","fast","-crf","20","-c:a","aac","-movflags","+faststart",out)
    run("-i",out,"-ss","2","-i",ROOT.parent/f"music-incompetech/{j['song']}.mp3","-map","0:v","-map","1:a","-c:v","copy","-af",f"atrim=0:{TT},afade=t=in:d=0.3,afade=t=out:st={TT-1}:d=1,loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-t",TT,"-movflags","+faststart",OUT/f"{key}-fb.mp4")
    run("-ss","1","-i",out,"-frames:v","1","-q:v","3",OUT/f"{key}_cover.jpg")
    for x in [*segs, l, dood]: pathlib.Path(x).unlink()
    st = []; t = 0
    for s in sc: st.append(t + s[7]/2); t += s[7]
    ims = []
    for q, a in enumerate(st):
        f = OUT/f"_{key}s{q}.png"; run("-ss",a,"-i",out,"-frames:v","1","-vf","scale=250:-2",f); ims.append(Image.open(f).convert("RGB")); f.unlink()
    sh = Image.new("RGB", (250*len(ims)+6*len(ims), ims[0].height), "white")
    for q, im in enumerate(ims): sh.paste(im, (q*256, 0))
    sh.save(OUT/f"_{key}_sheet.jpg", quality=88); print("ok", key, round(TT, 1), flush=True)
if __name__ == "__main__":
    for k in sys.argv[1:] or R: build(k)
