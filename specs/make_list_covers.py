"""Dec 28 2026 (owner: list reels look too alike side by side on the grid): title-only covers in three rotating looks. python specs/make_list_covers.py [key...] -> posts/covers/<key>.jpg"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_giftcard as G
import brand_marks as M
from PIL import Image
ROOT=G.C.ROOT; ST=ROOT.parent/"amzvid/stock"; O=ROOT/"posts/covers"; O.mkdir(parents=True,exist_ok=True)
F='<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600&family=Lora:wght@500;600&family=Montserrat:wght@600;800&display=block" rel="stylesheet">'
CH,PK,BU,BL,CR,ES="#6E1423","#F3C3CB","#F4EDB4","#B4C9D3","#FBF6EE","#2A1F1B"
# look, clip, second, small line, big line, background, text color, doodle
K={
 "datenight":("label","gal/20382698",11,"","date night at home,<br>hour by hour",CH,CR,"pink"),
 "longjan":("frame","ny/20393311",1,"signs you&rsquo;re in the","long part of January",BU,ES,"pink"),
 "school":("caps","gift/27938665",1,"a school morning,","WORD<br>FOR WORD","","","lemon"),
 "game":("label","fball/36695819",1,"","Valentine&rsquo;s Day and<br>the big game.<br>same day. help.",PK,CH,"pink"),
 "weekend":("frame","fondue/6618573",1,"how to survive a","3-day weekend",BL,ES,"lemon"),
 "dayoff":("caps","gift/5607537",1,"what I actually want on","MY DAY<br>OFF","","","blue"),
 "texts":("label","gal/7575691",1,"","texts every<br>mom friend has sent",BU,ES,"lemon"),
 "cart":("frame","calm/10374888",1,"what&rsquo;s in my cart","at 11pm",PK,CH,"blue"),
}
def build(k):
    look,clip,ss,small,big,bg,fg,mk=K[k]; ph=O/f"_{k}.png"; dd=M.doodle(O/f"_{k}d.png",mk,4,thick=.13,seed=7)
    subprocess.run(["ffmpeg","-v","error","-y","-threads","2","-ss",str(ss),"-i",str(ST/f"{clip}.mp4"),"-frames:v","1","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",str(ph)],check=True)
    im=f'<img src="{ph.as_uri()}" style="position:absolute;inset:0;width:1080px;height:1920px">'
    if look=="caps":
        h=im+f'<div style="position:absolute;inset:0;height:1920px;background:rgba(24,14,12,.3)"></div><div style="position:absolute;top:700px;left:80px;right:80px;text-align:center;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.5)"><div style="font:italic 600 78px Playfair Display;margin-bottom:14px">{small}</div><div style="font:800 168px/1 Montserrat;letter-spacing:-6px">{big}</div></div>'; spot=[(190,880,560),(120,200,1420)]
    elif look=="label":
        h=im+f'<div style="position:absolute;top:360px;left:0;right:0;text-align:center"><div style="display:inline-block;background:{bg};color:{fg};font:500 82px/1.18 Lora;letter-spacing:-1px;padding:34px 48px 42px">{big}</div></div>'; spot=[(210,900,1430)]
    else:
        h=f'<div style="position:absolute;inset:0;height:1920px;background:{bg}"></div><div style="position:absolute;top:350px;left:190px;width:660px;height:760px;border:22px solid #fff;border-radius:30px;overflow:hidden;transform:rotate(-3deg);box-shadow:0 20px 44px rgba(42,31,27,.25)"><img src="{ph.as_uri()}" style="width:700px;margin-top:-250px"></div><div style="position:absolute;top:1235px;left:70px;right:70px;text-align:center;color:{fg}"><div style="font:italic 600 74px Playfair Display">{small}</div><div style="font:800 92px/1.1 Montserrat;letter-spacing:-4px;margin-top:8px">{big}</div></div>'; spot=[(230,890,370)]
    for z,x,y in spot: h+=f'<img src="{pathlib.Path(dd).as_uri()}" style="position:absolute;width:{z}px;left:{x-z//2}px;top:{y-z//2}px;transform:rotate(9deg)">'
    p=G.png("cov_"+k,F+h); Image.open(p).convert("RGB").save(O/f"{k}.jpg",quality=92)
    for x in (p,ph,dd): pathlib.Path(x).unlink(missing_ok=True)
    print("ok",k)
if __name__=="__main__":
    for k in sys.argv[1:] or K: build(k)
