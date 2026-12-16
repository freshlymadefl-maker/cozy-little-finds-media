"""Dec 16 2026: owner's 60 CapCut meme templates (2 uploads). Template audio kept, NO IG music.
cover(): template already has bg + text -> blur their caption band, put our white caption box (y>=285).
green(): green/magenta screen -> our no-people background (owner rule) + our caption."""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_capcut_batch as B
OUT = B.OUT

BOX = ("background:#fff;color:#111;font-family:Montserrat;font-weight:800;padding:14px 26px;border-radius:18px;"
       "-webkit-box-decoration-break:clone;box-decoration-break:clone;line-height:1.5")

def cap(key, txt, y, size=54, labels=()):
    body = (f'<div style="position:absolute;top:{y}px;left:110px;right:110px;text-align:center;font-size:{size}px">'
            f'<span style="{BOX}">{txt}</span></div>')
    for (x, ly, w, h, t, fs) in labels:  # small label boxes that replace the template's own labels
        body += (f'<div style="position:absolute;left:{x}px;top:{ly}px;width:{w}px;height:{h}px;background:#fff;border-radius:12px;'
                 f'display:flex;align-items:center;justify-content:center;text-align:center;font:800 {fs}px Montserrat;color:#111;line-height:1.1">{t}</div>')
    return B.png(key, body)

def dur(tid):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(B.U / f"{tid}-watermark.mov")], capture_output=True, text=True).stdout.strip())

def cover(key, tid, txt, band=None, y=None, size=54, labels=(), cover_t=None):
    d = dur(tid); y = y if y is not None else max(285, band[0] if band else 285)
    ins = [B.T(tid), B.L(cap(key, txt, y, size, labels))]
    fc = f"[0:v]{B.CROP},fps=30"
    if band:
        y0, y1 = band
        fc += f",split[m][s];[s]crop=1080:{y1-y0}:0:{y0},boxblur=40:3[bl];[m][bl]overlay=0:{y0}"
    fc += "[v];[v][1:v]overlay=0:0"
    B.run(key, ins, fc, round(d - 0.05, 2), cover_t or min(2.0, d / 2))

def green(key, tid, txt, bg, color, sim=0.16, scale=None, size=54):
    d = dur(tid)
    ins = [B.T(tid), B.L(B.bg(bg)), B.L(cap(key, txt, 285, size))]
    key_f = ("geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='clip(255-(g(X,Y)-max(r(X,Y),b(X,Y))-14)*12,0,255)',despill=type=green"
             if color == "GRAD" else f"chromakey=0x{color}:{sim}:0.06")
    k = f"[0:v]{B.CROP},fps=30,format=rgba,{key_f},split[c][a];[a]alphaextract,erosion,erosion,erosion,dilation,dilation,dilation[m];[c][m]alphamerge"
    k += f",scale={scale}:-2[k];[b][k]overlay=(W-w)/2:H-h:shortest=1" if scale else "[k];[b][k]overlay=0:0:shortest=1"
    B.run(key, ins, f"[1:v]scale=1080:1920,setsar=1[b];{k}[v];[v][2:v]overlay=0:0", round(d - 0.05, 2), min(2.0, d / 2))

C = {  # key: (template, caption, blur band, extra)
 "dinner_scream":   ("aec8b7e8", "when the kids ask &ldquo;what&rsquo;s for dinner?&rdquo; while I&rsquo;m still cleaning up lunch", (250, 545)),
 "kids_asleep":     ("b1d42508", "me and my husband when the kids finally fall asleep on Christmas Eve", (60, 530)),
 "wrap_1am":        ("00062f94", "me wrapping presents at 1am: &ldquo;I&rsquo;ll be fine in the morning&rdquo;", (300, 580)),
 "toy_instructions":("861faec3", "me reading the toy assembly instructions at 11pm on Christmas Eve", (200, 600)),
 "target_14":       ("96218508", "me leaving Target with 14 things that weren&rsquo;t on the list", (0, 420)),
 "yap_husband":     ("18094fd5", "me the second my husband walks in because I haven&rsquo;t talked to an adult all day", (240, 620)),
 "cookies_fun":     ("20309707", "me after saying &ldquo;let&rsquo;s bake cookies with the kids, it&rsquo;ll be fun&rdquo;", None),
 "amazon_again":    ("51082724", "me opening the Amazon app 10 minutes after saying I&rsquo;m done shopping", None),
 "hosted_dinner":   ("4ae2b301", "me after hosting Christmas dinner", (140, 400)),
 "just_milk":       ("39f46be3", "POV: I said I was &ldquo;just grabbing milk&rdquo; at Target", (80, 540)),
 "santa_amazon":    ("c9518fe1", "me after saying &ldquo;Santa&rdquo; and &ldquo;Amazon&rdquo; in the same sentence in front of the kids", (120, 560)),
 "ups_guy":         ("207e6ee8", "me and the UPS guy in December", (130, 540)),
 "year_over":       ("dc3a395b", "2026 is almost over.<br>How&rsquo;s it going?", (120, 400)),
 "xmas_music":      ("81e47f53", "POV: someone says Christmas music before Thanksgiving is &ldquo;too early&rdquo;", (320, 800)),
 "from_the_kids":   ("762719b4", "me showing my husband the gift I bought myself &ldquo;from the kids&rdquo;", (800, 1120)),
 "ham_mom":         ("218fe011", "me calling my mom to ask how long the ham goes in for. again.", (40, 540)),
 "lights_drive":    ("493c74a1", "me driving 3 mph past every house with Christmas lights", (240, 540)),
 "doing_it_wrong":  ("61318387", "me when someone says I&rsquo;m &ldquo;doing Christmas wrong&rdquo;", (80, 420)),
 "wine_cookies":    ("cca2b17a", "me and the moms after one glass of wine at the cookie exchange", (220, 480)),
 "balance_it":      ("555bb21f", "when someone asks how I do Christmas, work AND the kids", (80, 380)),
 "one_more_cookie": ("8af1b259", "me saying &ldquo;just one more cookie&rdquo; for the 9th time", (200, 600)),
 "mil_tree":        ("6480fe0f", "trying to keep a straight face when my mother-in-law &ldquo;fixes&rdquo; my tree", (460, 860), {"y": 480}),
 "cookie_liar":     ("a694967e", "when my kid says &ldquo;I didn&rsquo;t eat any cookies&rdquo; with chocolate all over their face", (100, 540)),
 "tree_down":       ("7308b547", "me taking the Christmas tree down", (80, 440)),
 "xmas_eve_list":   ("0721d34a", "me on Christmas Eve with 47 things left to do", (320, 740)),
 "no_instructions": ("e3a220df", "me building the kids&rsquo; Christmas gift without the instructions", (220, 620)),
 "eat_healthy":     ("2b7f2bc2", "me trying to eat healthy in December", (220, 460), {"labels": [(580, 790, 470, 130, "the cookie tray", 44)]}),
 "im_fine":         ("6fa89c1a", "when someone asks if I&rsquo;m done Christmas shopping", (100, 440)),
 "hid_presents":    ("025a95ae", "POV: I hid the presents where the kids will NEVER find them", (40, 380)),
 "thank_me":        ("101618d9", "me after pulling off Christmas morning", (280, 720)),
 "bed_early":       ("500b530e", "Me: I&rsquo;m going to bed early tonight", (300, 620), {"labels": [(20, 1040, 560, 140, "the presents I still<br>have to wrap:", 40)]}),
 "easier_older":    ("91ea30e0", "when someone says &ldquo;it gets easier when they&rsquo;re older&rdquo;", (320, 700)),
 "cheer_used":      ("ab62b8e8", "POV: it&rsquo;s only the 16th and I&rsquo;ve already used up all my Christmas cheer", (220, 760)),
 "target_forgot":   ("0fc3b21e", "me in the middle of Target trying to remember what I came in for", (180, 800)),
 "husband_help":    ("c3e8e508", "when he asks &ldquo;what can I do to help?&rdquo; on Christmas Eve at 11pm", (80, 540)),
 "next_week":       ("0467ae3d", "POV: realizing Christmas is NEXT WEEK", (120, 400)),
 "elf_scared":      ("0f4fa7a8", "me when the elf is somewhere I definitely didn&rsquo;t put him", None),
}
G = {
 "wrap_paper":   ("0e9933b2", "me buying more wrapping paper when I have 11 rolls at home", "b_presents.jpg", "02F303", 0.18),
 "music_up":     ("309f50a3", "me turning the Christmas music back up after someone turned it down", "room.jpg", "FD00FD", 0.18),
 "amazon_truck": ("051b463d", "me running to the door when I hear the Amazon truck", "boxes.jpg", "06DD04", 0.20),
 "hint_list":    ("da4dea60", "me sending my husband &ldquo;just a few ideas&rdquo; for my gift", "presents.jpg", "22B820", 0.11),
 "white_elephant":("f38fa441", "me to whoever suggested a white elephant this year", "b_presents.jpg", "00FC0D", 0.18),
 "mils_gift":    ("2cdaf756", "me when he says &ldquo;I thought YOU got your mom&rsquo;s gift&rdquo;", "room.jpg", "00F100", 0.18),
 "neighbor_cookies":("d1b9025a", "me eating the cookies I baked &ldquo;for the neighbors&rdquo;", "cookies.jpg", "GRAD", 0),
}
if __name__ == "__main__":
    names = sys.argv[1:] or list(C) + list(G)
    for n in names:
        try:
            if n in C:
                t, txt, band, *ex = C[n]; cover(n, t, txt, band, **(ex[0] if ex else {}))
            else:
                t, txt, bg, col, sim = G[n]; green(n, t, txt, bg, col, sim)
            print("ok", n, flush=True)
        except Exception as e:
            print("FAIL", n, e, flush=True)
