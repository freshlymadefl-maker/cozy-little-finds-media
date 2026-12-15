"""Dec 15 2026: one game trial reel a day Dec 16 - Jan 1 (owner). Stock party clips + real game cards.
Usage: python make_game_daily.py <stock dir> [names...]"""
import sys, html
import make_game_reels as g

RED, GOLD, GRN = "#A3302B", g.GOLD, "#2F5D46"
XFT, NFT, CFT = "christmas secret missions", "nye secret missions", "chaos cards"


def chaos(kind, title, txt, fs=74):
    return g.deck(CFT) + (f'<div class="card" style="left:170px;top:390px;width:740px;height:1060px;transform:rotate(-1deg)">'
                          f'<div class="lab" style="color:{GRN};font-weight:700;letter-spacing:3px">{kind}</div>'
                          f'<div class="t" style="font-size:96px;margin-bottom:40px">{html.escape(title)}</div>'
                          f'<div class="t" style="font-size:{fs}px;font-weight:400">{txt}</div><div class="ft">{CFT}</div></div>')


def end(kick, col, title, sub, minis, kw):
    e = g.endcard(kick, col, title, sub, minis).replace("top:1010px", "top:1060px")
    return e.replace("FreshlyMadeFL on Etsy", f"comment {kw} &amp; i'll send it")


def m3(lab, a, b, c, fs=(28, 30, 30)):
    return [(120, -5, lab, a, fs[0]), (400, 2, lab, b, fs[1]), (680, 6, lab, c, fs[2])]


SM = "your secret mission:"
XEND = lambda kick: end(kick, RED, "christmas<br>secret<br>missions.", "free printable. dinner, christmas<br>morning + kids. name tents too.",
                        m3(SM, "get someone to say \"i'm stuffed\" before dessert.", "hum a christmas song until someone joins in.",
                           "thank the cook. then again, slower.", (28, 30, 32)), "MISSIONS")
CEND = lambda kick: end(kick, GRN, "chaos<br>cards.", "34 twist cards for white elephant<br>or any gift exchange. print at home.",
                        [(120, -5, "STEAL", "the heist: steal any gift. even a frozen one.", 28),
                         (400, 2, "WILD", "plot twist: turn order reverses.", 32),
                         (680, 6, "SWAP", "blind date: trade gifts, eyes closed.", 30)], "CHAOS")
NEND = lambda kick: end(kick, GOLD, "nye<br>secret<br>missions.", "printable cards. print at home tonight.",
                        m3(SM, "high five someone for surviving the year.", "refer to midnight as \"the big moment\" all night.",
                           "get someone to make a toast.", (30, 28, 34)), "MISSIONS")
REND = lambda kick: end(kick, GOLD, "guess whose<br>resolution.", "printable. write it, guess it,<br>open it next year.",
                        [(120, -5, "my resolution:", "read 12 books. ok, 6.", 32), (400, 2, "my prediction:", "someone here gets a dog.", 32),
                         (680, 6, "my resolution:", "reply to texts. eventually.", 32)], "GUESSWHO")
ov = g.overlay

R = {
 "d16-chaos": [("stock", 6518050, 1.0, 2.6, ov("white elephant this week?", "add chaos cards. trust me.", GRN)),
               ("card", chaos("STEAL", "the heist.", "steal any gift in the room. even a frozen one.<br><br>act natural."), 3.4),
               ("stock", 6519535, 2.0, 1.8, ov("", "every open or steal = draw a card.", GRN)),
               ("card", chaos("WILD", "plot twist.", "turn order reverses. whoever thought they were going last is now <i>very</i> nervous.", 64), 3.6),
               ("card", CEND("the gift exchange upgrade"), 3.4)],
 "d17-office": [("stock", 6396070, 2.0, 2.6, ov("office party, but", "everyone gets a secret mission.", RED)),
                ("card", g.mission("get someone to show you a photo on their phone.", XFT, 80), 3.2),
                ("stock", 6519523, 3.0, 1.8, ov("", "nobody knows who has what.", RED)),
                ("card", g.mission("hum a christmas song until someone joins in.", XFT, 84), 3.2),
                ("card", XEND("free printable"), 3.4)],
 "d18-chaos": [("stock", 6518091, 1.0, 2.6, ov("family gift exchange:", "nobody's gift is safe this year.", GRN)),
               ("card", chaos("SWAP", "left, right, chaos.", "everyone passes their gift one seat to the left.<br><br>yes, even the person who just opened the good one.", 50), 3.8),
               ("stock", 6136808, 2.0, 1.8, ov("", "it gets competitive fast.", GRN)),
               ("card", chaos("WILD", "the ice queen.", "freeze any gift for the rest of the game.<br><br>especially yours."), 3.4),
               ("card", CEND("print, cut, shuffle"), 3.4)],
 "d19-morning": [("stock", 6274629, 2.0, 2.6, ov("christmas morning, but", "there's a secret mission in every stocking.", RED)),
                 ("card", g.mission("get someone to say \"you shouldn't have.\"", XFT, 90), 3.2),
                 ("stock", 5814330, 3.0, 1.8, ov("", "play all the way through breakfast.", RED)),
                 ("card", g.mission("find the best bow and wear it until noon.", XFT, 86), 3.2),
                 ("card", XEND("free printable"), 3.4)],
 "d20-chaos": [("stock", 6265884, 1.0, 2.6, ov("the white elephant card", "that ends friendships:", GRN)),
               ("card", chaos("SWAP", "blind date.", "pick someone. close your eyes, trade gifts, no peeking.<br><br>no take-backs."), 3.6),
               ("stock", 6518087, 2.0, 1.8, ov("", "34 cards like this.", GRN)),
               ("card", chaos("SAVE IT", "the bodyguard.", "keep this card. play it to block <i>one</i> steal aimed at you."), 3.4),
               ("card", CEND("gift exchange game"), 3.4)],
 "d21-kids": [("stock", 5814330, 1.0, 2.6, ov("give the kids", "a secret kindness mission.", RED)),
              ("card", g.mission("give 3 hugs before dessert.", XFT, 100), 3.0),
              ("stock", 6136808, 4.0, 1.8, ov("", "cheer every time they finish one.", RED)),
              ("card", g.mission("say thank you to the cook in your best robot voice.", XFT, 80), 3.2),
              ("card", XEND("free printable"), 3.4)],
 "d22-chaos": [("stock", 6519523, 1.0, 2.6, ov("gift exchange this weekend?", "print these tonight.", GRN)),
               ("card", chaos("WILD", "the hostess.", "the host moves any one gift to anyone they want."), 3.4),
               ("stock", 6518050, 4.0, 1.8, ov("", "power. finally.", GRN)),
               ("card", chaos("SAVE IT", "not on my watch.", "keep this card. cancel any chaos card someone else just played."), 3.4),
               ("card", CEND("instant download"), 3.4)],
 "d23-dinner": [("stock", 6173548, 0.5, 2.6, ov("hosting christmas dinner?", "print these tonight.", RED)),
                ("card", g.mission("get the whole table to raise a glass. any reason counts.", XFT, 80), 3.2),
                ("stock", 6518082, 3.0, 1.8, ov("", "he's definitely on a mission.", RED)),
                ("card", g.mission("ask someone to guess how long the meal took to make.", XFT, 78), 3.2),
                ("card", XEND("free printable"), 3.4)],
 "d24-tomorrow": [("stock", 29070308, 1.0, 2.6, ov("tomorrow at dinner:", "everyone gets a secret mission.", RED)),
                  ("card", g.mission("call the turkey (or ham) by a first name all night.", XFT, 80), 3.2),
                  ("stock", 6518049, 2.0, 1.8, ov("", "nobody knows who has what.", RED)),
                  ("card", g.mission("get someone to tell the story about \"that one christmas.\"", XFT, 78), 3.2),
                  ("card", XEND("free. print it tonight."), 3.4)],
 "d25-xmas": [("stock", 6210387, 3.0, 2.6, ov("before dinner today:", "hand everyone a secret mission.", RED)),
              ("card", g.mission("start a slow clap for whoever made the potatoes.", XFT, 80), 3.2),
              ("stock", 5814216, 6.0, 1.8, ov("", "most missions before dessert wins.", RED)),
              ("card", g.mission("get someone to pass you something you're already holding.", XFT, 74), 3.2),
              ("card", XEND("free printable"), 3.4)],
 "d26-nye": [("stock", 6396130, 2.0, 2.6, ov("new year's eve party game:", "everyone gets a secret mission.", GOLD)),
             ("card", g.mission("start the countdown 10 seconds early. commit.", NFT, 86), 3.2),
             ("stock", 6396121, 3.0, 1.8, ov("", "most missions by midnight wins.", GOLD)),
             ("card", g.mission("get someone to say the year wrong. then correct them, kindly.", NFT, 76), 3.4),
             ("card", NEND("new year's eve party game"), 3.4)],
 "d27-res": [("stock", 6396008, 2.0, 2.6, ov("nye game idea:", "guess whose resolution.", GOLD)),
             ("card", g.resolution("stop buying candles. i have 41.", "i finally learn to cook."), 3.4),
             ("stock", 6395999, 2.0, 1.8, ov("", "everyone writes one. you guess who.", GOLD)),
             ("card", g.resolution("go to bed before 11. sometimes.", "we're all back here next year."), 3.4),
             ("card", REND("nye game + time capsule"), 3.2)],
 "d28-nye": [("stock", 3188892, 1.0, 2.6, ov("nye with friends?", "give everyone a secret mission.", GOLD)),
             ("card", g.mission("high five someone for surviving the year.", NFT, 88), 3.2),
             ("stock", 6396120, 3.0, 1.8, ov("", "nobody knows who has what.", GOLD)),
             ("card", g.mission("refer to midnight as \"the big moment\" all night.", NFT, 82), 3.2),
             ("card", NEND("new year's eve party game"), 3.4)],
 "d29-res": [("stock", 6396113, 3.0, 2.6, ov("do this at midnight:", "guess whose resolution.", GOLD)),
             ("card", g.resolution("drink more water. for real this time.", "someone here gets engaged."), 3.4),
             ("stock", 6396115, 3.0, 1.8, ov("", "then seal them. open next year.", GOLD)),
             ("card", g.resolution("stop checking my phone at dinner.", "someone runs a marathon. not me."), 3.4),
             ("card", REND("nye game + time capsule"), 3.2)],
 "d30-nye": [("stock", 6396070, 4.0, 2.6, ov("hosting tomorrow night?", "print these tonight.", GOLD)),
             ("card", g.mission("get someone to make a toast.", NFT, 100), 3.0),
             ("stock", 6396130, 6.0, 1.8, ov("", "everyone gets a secret mission.", GOLD)),
             ("card", g.mission("get someone to say their resolution out loud before midnight.", NFT, 76), 3.4),
             ("card", NEND("instant download"), 3.4)],
 "d31-nye": [("stock", 6395999, 4.0, 2.6, ov("tonight:", "everyone gets a secret mission.", GOLD)),
             ("card", g.mission("start the countdown 10 seconds early. commit.", NFT, 86), 3.2),
             ("stock", 6396121, 8.0, 1.8, ov("", "most missions by midnight wins.", GOLD)),
             ("card", g.mission("high five someone for surviving the year.", NFT, 88), 3.2),
             ("card", NEND("still time to print"), 3.4)],
 "j01-res": [("stock", 6396008, 8.0, 2.6, ov("new year's day brunch game:", "guess whose resolution.", GOLD)),
             ("card", g.resolution("actually use my gym membership.", "someone here moves cities."), 3.4),
             ("stock", 6396113, 8.0, 1.8, ov("", "open them next january.", GOLD)),
             ("card", g.resolution("read 12 books. ok, 6.", "someone here gets a dog."), 3.4),
             ("card", REND("new year's game + time capsule"), 3.2)],
}
if __name__ == "__main__":
    for k in (sys.argv[2:] or R):
        g.build(k, R[k])
