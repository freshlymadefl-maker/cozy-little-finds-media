"""Dec 30 2026 weekly run: class party (Jan 28) + Feb 2-8 list reels. Same looks as make_feb_week1 (cream card / one step per clip).
Use: python specs/make_feb_week2.py [key ...]  -> posts/feb-week2/<key>.mp4 (silent, IG) + -fb.mp4 (CC BY music) + _cover.jpg
Music on IG = audioConfiguration. Class parties are likely Fri Feb 12 (the 14th is a Sunday). No people's faces."""
import sys, pathlib, inspect
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_feb_week1 as W
C = W.C; OUT = W.OUT = W.ROOT/"posts"/"feb-week2"; OUT.mkdir(parents=True, exist_ok=True)
CH, PK, BU, BL, CR, ES = "#6E1423", "#F3C3CB", "#F4EDB4", "#B4C9D3", "#FBF6EE", "#2A1F1B"
def card(title, sub, tips):
    items = "".join(f'<div style="display:flex;margin:0 0 24px"><span style="color:{CH};font-weight:800;width:56px;flex:none">{i+1}.</span><span>{t}</span></div>' for i,t in enumerate(tips))
    return f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;padding:44px 40px 22px;box-sizing:border-box;border-radius:30px;background:rgba(251,246,238,.93);color:{ES}">
      <div style="font:600 66px 'Playfair Display';line-height:1.04;letter-spacing:-2px;text-align:center;color:{CH};margin-bottom:14px">{title}</div>
      <div style="font:italic 500 40px 'Playfair Display';text-align:center;margin-bottom:38px">{sub}</div><div style="font:600 43px Montserrat;line-height:1.22">{items}</div></div>'''
def endcard(head, line, cta, small, bg=PK):
    return f'''{C.FONT}<div style="position:absolute;top:560px;left:130px;right:130px;text-align:center">
      <div style="display:inline-block;background:{CR};color:{CH};padding:26px 40px 34px;font:600 72px/1.08 'Playfair Display';letter-spacing:-2px;border-radius:16px">{head}</div><br>
      <div style="display:inline-block;margin-top:26px;background:{bg};color:{ES};padding:18px 32px;border-radius:14px;font:700 44px/1.25 Montserrat">{line}</div><br>
      <div style="display:inline-block;margin-top:26px;background:{CH};color:{CR};padding:22px 38px;border-radius:14px;font:700 54px Montserrat">{cta}</div><br>
      <div style="display:inline-block;margin-top:26px;background:{CR};color:{ES};padding:12px 26px;border-radius:12px;font:600 38px Montserrat">{small}</div></div>'''
def listreel(name, color, c1, clips, end, t1):
    return dict(name=name, music="lobby_time.mp3", color=color, clips=clips, cards=[(c1,0,t1),(end,t1,99)],
                marks=[(190,945,300,0,t1),(110,150,1330,0,t1),(170,880,540,t1,99),(110,190,1190,t1,99)])
def steps(name, color, title, st, clips, end, endclip, label):
    n = [c[2] for c in clips]; cards = []; t = 0
    for (w,x),d in zip(st,n):
        cards.append((f'''{C.FONT}<div style="position:absolute;top:300px;left:130px;right:130px;text-align:center"><div style="display:inline-block;background:{CR};color:{CH};padding:18px 36px 26px;border-radius:16px;font:600 66px/1.04 'Playfair Display';letter-spacing:-2px">{title}</div></div>
          <div style="position:absolute;top:1080px;left:130px;right:130px;text-align:center"><div style="display:inline-block;transform:rotate(-2deg);background:{label};color:{ES};padding:14px 30px;border-radius:10px;font:700 46px Montserrat">{w}</div><br>
          <div style="display:inline-block;margin-top:16px;background:{CR};color:{ES};padding:26px 38px 30px;border-radius:18px;font:700 52px/1.2 Montserrat">{x}</div></div>''',round(t,2),round(t+d,2))); t += d
    t = round(t,2); cards.append((end,t,99))
    return dict(name=name, music="lobby_time.mp3", color=color, clips=clips+[endclip], cards=cards, marks=[(170,925,300,0,t),(120,165,560,0,t),(170,880,540,t,99),(110,190,1190,t,99)])
SETS = {
 "classmoms": lambda: listreel("classmoms","pink",
    card("class valentine hacks<br>for the tired mom","the 14th is a sunday. plan accordingly.",
      ["the class party is probably friday the 12th. check now","leave the “to” line blank. sign your kid’s name. done","sign up for napkins. always napkins",
       "ask about allergies before you buy one single thing","pack them the night before. mornings are for finding shoes"]),
    [("val/5873996",1,4.3),("val/6800130",1,4.3),("val/6761654",1,4.3),("feb/5874368",1,3.2)],
    endcard("the not-candy ones<br>are in one list","on Amazon #ad","comment CLASSPARTY","24 kids. one list."),12.9),
 "sickday": lambda: listreel("sickday","blue",
    card("sick day hacks<br>moms swear by","save this before you need it.",
      ["towel over the pillow. swap the towel, not the whole bed","write down every medicine time. 3am you won’t know","snacks in a muffin tin. suddenly toast is exciting",
       "one couch blanket for the sick kid. wash it tonight","screen time rules are closed today. try again tomorrow"]),
    [("calm/6959286",1,4.5),("lw/12742709",1,4.5),("lw/37876542",1,4.5),("calm/8604914",3,3.0)],
    endcard("follow for a<br>new list every week","mostly tips. some complaining.","save this one","you know it’s coming",BL),13.5),
 "porch": lambda: steps("porch","pink","tiny galentine’s gifts<br>to leave on her porch",
    [("no. 1","heart ice molds.<br>for the iced coffee habit"),("no. 2","a heart mug.<br>she has 40. get the mug"),("no. 3","strawberries.<br>wash them so it’s fancy"),
     ("no. 4","a tiny heart waffle maker.<br>for the big feelings friend"),("then","ring the bell and run.<br>you’re both in pajamas")],
    [("gal2/38502130",1,3.0),("gal/8085048",1,3.0),("fondue/8803783",1,3.0),("fondue/6618573",1,3.0),("fondue/6763539",1,2.8)],
    endcard("the whole list<br>is on Amazon","as low effort as it looks #ad","comment GALPALS","I’ll send it to you"),("fondue/5873487",0.5,3.2),PK),
 "gamesnacks": lambda: listreel("gamesnacks","blue",
    card("game day hosting hacks<br>from a commercials girl","I don’t know who’s playing either.",
      ["everything in a muffin tin. no plates, no problem","chili in the slow cooker by noon. it hosts for you","label the dips. nobody asks you 14 questions",
       "put the good snacks out at halftime, not before","trash bag on a doorknob. they’ll figure it out"]),
    [("fball/36126541",1,4.4),("fball/8479669",1,4.4),("fball/4482122",1,4.4),("fball/36695819",2,3.2)],
    endcard("I planned the<br>whole party","games, menu, timeline","comment GAMEDATE","from my Etsy shop",BL),13.2),
 "heartmorning": lambda: steps("heartmorning","lemon","valentine’s morning<br>for kids. no crafts.",
    [("the night before","one note on the mirror.<br>one sentence counts"),("breakfast","cut the strawberries in a V.<br>they’re hearts now"),("the drink","pink milk. strawberries<br>and a blender"),
     ("the table","dump the chocolate hearts<br>in a jar. centerpiece"),("total time","ten minutes.<br>nobody touched glitter")],
    [("gal/7303029",0.5,3.0),("fondue/7033625",0.5,3.0),("gal2/7930816",0.5,3.0),("val/6761619",0.5,3.0),("val/6761631",0.3,3.0)],
    endcard("follow for a<br>new list every week","the effort stays this low","save it for the 14th","it’s a sunday. sleep in",BU),("val/6761626",1,3.0),BU),
}
src = inspect.getsource(W.build).replace('{"dates":dates,"party":party,"joke":joke}[k]()','SETS[k]()')
assert "SETS[k]()" in src
ns = dict(vars(W)); ns.update(SETS=SETS, OUT=OUT); exec(src, ns); build = ns["build"]
def balance():
    import make_house_clips as H
    H.OUT = OUT; H.V["balancefeb"] = (H.V["balance"][0], [(a,b,t,x.replace("january","february")) for a,b,t,x in H.V["balance"][1]], "easy_lemon"); H.build("balancefeb")
    W.subprocess.run(["ffmpeg","-v","error","-y","-ss","1","-i",str(OUT/"balancefeb.mp4"),"-frames:v","1","-q:v","3",str(OUT/"balancefeb_cover.jpg")],check=True)
def joke():
    J = ["ordered my own flowers this year.","practiced my surprised face.","honestly? i was very convincing."]
    f = OUT/"_f.png"; W.subprocess.run(["ffmpeg","-v","error","-y","-ss","2","-i",str(W.ST/"gal/7303029.mp4"),"-frames:v","1","-vf","scale=1080:1350:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1350:0:(ih-oh)*0.45",str(f)],check=True)
    im = W.Image.open(f).convert("RGB")
    h = W.INTER+'<div style="position:absolute;left:0;right:0;top:960px;text-align:center"><div style="display:inline-block;background:#fff;color:#141414;font:600 48px/1.32 Inter;letter-spacing:-1.2px;padding:34px 40px 38px">'+"<br>".join(J)+'</div></div>'
    p = W.G.png("f2_joke",h); ov = W.Image.open(p).convert("RGBA").crop((0,0,1080,1350)); im.paste(ov,(0,0),ov); ov.close(); p.unlink(); f.unlink(); im.save(OUT/"flowers-joke.jpg",quality=93)
def porchcover():
    import make_list_covers as L
    L.O = OUT; L.K["porch_cover"] = ("frame","fondue/8803783",1,"tiny galentine’s gifts to","leave on her porch",PK,CH,"blue"); L.build("porch_cover")
EXTRA = dict(balance=balance, joke=joke, porchcover=porchcover)
if __name__ == "__main__":
    for k in sys.argv[1:] or [*SETS, *EXTRA]: EXTRA[k]() if k in EXTRA else build(k)
