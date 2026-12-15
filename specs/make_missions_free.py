"""Dec 14 2026: FREE 'Christmas Secret Missions' mini pack (MISSIONS comment-to-DM lead magnet).
27 original missions (dinner 18, morning 9... kids 9 -> 4 pages) + name tents + how-to/upsell page.
Upsells: Christmas Party Games Bundle (Etsy 4640068488, $7.99) and NYE Secret Missions (4639095909).
Output: posts/missions/Christmas-Secret-Missions-FREE.pdf"""
import pathlib, subprocess, html

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "posts" / "missions"; OUT.mkdir(parents=True, exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BUNDLE = "https://freshlymadefl.etsy.com/listing/4640068488"
NYE = "https://freshlymadefl.etsy.com/listing/4639095909"

DINNER = [
    "Get someone to say \"I'm stuffed\" before dessert.",
    "Compliment the gravy three separate times. Mean it every time.",
    "Get someone to tell the story about \"that one Christmas.\"",
    "Start a slow clap for whoever made the potatoes.",
    "Get someone to pass you something you're already holding.",
    "Call the turkey (or ham) by a first name all night.",
    "Say \"this is the best one yet\" about anything. Twice.",
    "Get the whole table to raise a glass. Any reason counts.",
    "Hum a Christmas song until someone joins in.",
    "Get someone to show you a photo on their phone.",
    "Ask someone to guess how long the meal took to make.",
    "Get someone to say \"I can't believe it's already Christmas.\"",
    "Casually mention Santa's \"schedule\" until someone asks.",
    "Get two people to agree on the best Christmas movie.",
    "Thank the cook. Then thank them again, slower.",
    "Get someone to say \"Merry Christmas\" to you first.",
    "Ask someone their New Year's resolution before dessert.",
    "Get someone to take seconds without you offering.",
]
MORNING = [
    "Get someone to say \"you shouldn't have.\"",
    "Guess what's in 3 gifts before they're opened. Out loud.",
    "Get someone to take a group photo in pajamas.",
    "Say \"I love it\" about a gift that isn't yours.",
    "Get someone to make you a coffee.",
    "Find the best bow and wear it until noon.",
    "Get someone to read a gift tag in a funny voice.",
    "Get someone to try on something they just opened.",
    "Say \"is that all?\" as a joke. Once. Then hug someone.",
]
KIDS = [
    "Tell a grown-up their outfit is very fancy.",
    "Help clear one plate without being asked.",
    "Get Grandma or Grandpa to tell a story from when they were little.",
    "Give 3 hugs before dessert.",
    "Say thank you to the cook in your best robot voice.",
    "Get someone to do your favorite dance with you.",
    "Make someone laugh without saying a word.",
    "Ask someone what their favorite Christmas was.",
    "Find something blue and show it to 2 people.",
]

FONT = ('<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Caveat:wght@600'
        '&display=swap" rel="stylesheet">')
RED, GREEN, INK = "#A3302B", "#2F5D46", "#1A1A1A"
CSS = f"""@page{{size:8.5in 11in;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;font-family:'Courier Prime',monospace;color:{INK}}}
.pg{{width:8.5in;height:11in;padding:0.5in 0.5in;position:relative;page-break-after:always;overflow:hidden}}
.hd{{font-size:13pt;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:#8A8178;margin-bottom:0.12in}}
.grid{{display:grid;grid-template-columns:repeat(3,2.5in);grid-auto-rows:3.05in;justify-content:center}}
.card{{border:1px dashed #C9C2B8;padding:0.22in 0.2in;position:relative}}
.lab{{font-size:10pt;color:#8A8178}} .t{{font-weight:700;font-size:15pt;line-height:1.22;margin-top:0.12in}}
.ft{{position:absolute;left:0.2in;bottom:0.16in;font-size:8pt;color:#B5AEA6}}
.bar{{width:0.5in;height:4px;margin-top:0.1in}}
.tents{{display:grid;grid-template-columns:repeat(2,3.6in);grid-auto-rows:3.2in;justify-content:center;gap:0}}
.tent{{border:1px dashed #C9C2B8;position:relative}}
.tent .top{{height:50%;border-bottom:1px dotted #D8D2CA;display:flex;align-items:center;justify-content:center;transform:rotate(180deg);font-size:11pt;color:#8A8178}}
.tent .bot{{height:50%;padding:0.18in 0.25in}}
.hw{{font-family:Caveat,cursive;font-size:20pt;border-bottom:2px solid #D8D2CA;height:0.55in;margin-top:0.1in}}
h1{{font-size:40pt;line-height:1;margin:0.3in 0 0.15in;letter-spacing:-1px}}
p,li{{font-size:12.5pt;line-height:1.45}} a{{color:{RED};font-weight:700}}
.box{{border:2px solid {INK};padding:0.25in;margin-top:0.3in}}"""


def cards(items, label, color):
    out = []
    for i in range(0, len(items), 9):
        cells = "".join(f'<div class="card"><div class="lab">your secret mission:</div><div class="bar" style="background:{color}"></div>'
                        f'<div class="t">{html.escape(t)}</div><div class="ft">christmas secret missions</div></div>'
                        for t in items[i:i + 9])
        out.append(f'<div class="pg"><div class="hd">{label}</div><div class="grid">{cells}</div></div>')
    return "".join(out)


intro = f"""<div class="pg"><div class="hd" style="color:{RED}">free printable &middot; cozy little finds</div>
<h1>christmas<br>secret missions.</h1>
<p style="font-size:15pt">Everyone gets a secret mission. Nobody knows who has what. Pull yours off without getting caught.</p>
<p><b>How to play</b></p><ol>
<li><b>Dinner:</b> print the name tents, tuck a folded mission inside each one. Announce: everyone has a mission to finish before dessert.</li>
<li><b>Christmas morning:</b> slip a mission into each stocking. Play through presents and breakfast.</li>
<li><b>Kids:</b> read the kindness missions to little ones. Cheer every time they finish one.</li>
<li><b>Want a winner?</b> Keep extra missions in a bowl. Finish one, grab another. Most missions by dessert wins.</li></ol>
<p>Print on cardstock at 100% / Actual size. Cut on the dashed lines.</p>
<div class="box"><p style="margin:0"><b>Want 60 more?</b> The full <a href="{BUNDLE}">Christmas Party Games Bundle</a> has 60 Secret Missions + Most Likely To + Would You Rather. $7.99, instant download.<br><br>
<b>Hosting New Year's?</b> <a href="{NYE}">NYE Secret Missions</a>: same game, midnight edition.</p></div>
<p style="position:absolute;bottom:0.5in;left:0.5in;font-size:9pt;color:#8A8178">Free for personal use. Please don't resell. &copy; FreshlyMadeFL / @cozylittlefindsdaily</p></div>"""

tent = (f'<div class="tent"><div class="top">secret mission inside. no peeking.</div><div class="bot"><div class="lab">this seat belongs to:</div>'
        f'<div class="hw"></div><div class="lab" style="margin-top:0.12in;color:{GREEN}">your mission is tucked inside &#127876;</div></div></div>')
tents = f'<div class="pg"><div class="hd">name tents &middot; fold on the dotted line</div><div class="tents">{tent * 6}</div></div>'

doc = (f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONT}<style>{CSS}</style></head><body>{intro}"
       f"{cards(DINNER, 'christmas dinner missions', RED)}{cards(MORNING, 'christmas morning missions', GREEN)}"
       f"{cards(KIDS, 'kids + kindness missions', '#C9962E')}{tents}</body></html>")
src = HERE / "tmp" / "missions_free.html"; src.parent.mkdir(exist_ok=True); src.write_text(doc, encoding="utf-8")
pdf = OUT / "Christmas-Secret-Missions-FREE.pdf"
subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                f"--print-to-pdf={pdf}", src.resolve().as_uri()], check=True, capture_output=True, timeout=120)
print(pdf, pdf.stat().st_size)
