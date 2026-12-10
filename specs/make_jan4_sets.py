"""Jan 4-10 2027 product sets (weekly task, Dec 9 2026). One set a day: carousel + slideshow reel (+ _ttm TikTok music).
ShopMy (make_smy_sets2 look): jan04 back-to-work (Gadgets 9774343), jan06 january birthday girl (shop).
Bloom-and-Babe format (make_husband_list look): jan05 hibernation (Amazon), jan07 his gifts I now use (Amazon),
jan08 girls' night in (Amazon), jan09 tree-is-down house reset (Walmart wmhome), jan10 sunday brunch at home (Amazon).
Photos already on disk (src/col, src/smy, src/smy3, src/dec*, src/wmhome). No prices. Output posts/jan4/."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "specs"))
import make_smy_sets2 as m
import make_husband_list as h

OUT = ROOT / "posts" / "jan4"; OUT.mkdir(parents=True, exist_ok=True)
m.OUT = OUT; h.OUT = OUT
m.CSS = m.CSS.replace("bottom:115px", "top:1195px")  # item slides overflow 1350 and cut the disclosure
m.img = lambda k: (ROOT / "src" / k).as_uri()
# a running desktop Edge swallows plain --headless calls; use a throwaway profile
import subprocess as _sp, tempfile as _tf
_run, _prof = _sp.run, _tf.mkdtemp(prefix="edgeprof")
def _run_iso(cmd, *a, **k):
    if isinstance(cmd, list) and cmd and str(cmd[0]).lower().endswith("msedge.exe"):
        cmd = [cmd[0], f"--user-data-dir={_prof}"] + cmd[1:]
        shot = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--screenshot=")), None)
        if shot: pathlib.Path(shot).unlink(missing_ok=True)
        r = _run(cmd, *a, **k)
        import time  # the launcher can return before the screenshot is written
        for _ in range(120):
            if not shot or (pathlib.Path(shot).exists() and pathlib.Path(shot).stat().st_size > 0): break
            time.sleep(0.5)
        time.sleep(0.3)
        return r
    return _run(cmd, *a, **k)
_sp.run = _run_iso

SMY = {
 "jan04": dict(bg="#3b4a55", kicker="first monday back",
   title="Back to work. <i>Bringing reinforcements.</i>", end="The inbox can wait. <i>The coffee can't.</i>",
   items=[("col/ember_c.png", "Ember smart mug", "Coffee stays hot through the meeting <i>that should've been an email.</i>"),
          ("col/thera_c.png", "Theragun mini", "For the shoulders that <i>remember every email.</i>"),
          ("col/yeti_c.png", "YETI Rambler", "Hydration is a <i>personality now.</i>"),
          ("col/airtag_c.png", "Apple AirTag", "Keys, badge, sanity. <i>Two out of three.</i>"),
          ("col/bose_flex.png", "Bose SoundLink Flex", "Desk playlist, <i>loud enough to ignore everyone.</i>")]),
 "jan06": dict(bg="#6a4b5a", kicker="capricorn season",
   title="Birthday gifts for the <i>January</i> girl.", end="Her birthday is <i>not a Christmas extra.</i>",
   items=[("smy3/caudalie.jpg", "Caudalie Beauty Elixir", "The spritz that makes January <i>look rested.</i>"),
          ("smy/lux4.jpg", "Kendra Scott Elisa necklace", "She'll wear it <i>every single day.</i>"),
          ("smy/mom1.jpg", "Aura Carver photo frame", "Every photo from the group chat. <i>Finally somewhere.</i>"),
          ("smy/mom5.jpg", "Wolf travel jewelry case", "For the trip she's <i>already planning.</i>")]),
}

BLOOM = {
 "jan05": dict(bg="dec2/cocoa.jpg", pos="center 50%", size=124, top=150,
   lines=["My", "Amazon List", "For Not", "Leaving", "The House", "Until", "March"], tag="6 things, zero plans →",
   items=[("col/robe_c.png", "A plush <i>robe</i>. Getting dressed is optional now."),
          ("col/BDWCC27064_STONE_MULTI_FRONT.png", "<i>Barefoot Dreams</i> socks. Cold floors are not my problem."),
          ("col/B503_Java_1_HR.png", "The <i>throw</i> that never leaves the couch. Neither do I."),
          ("col/candle_c.png", "A <i>Voluspa</i> candle, so it smells like I have it together."),
          ("col/pillow_c.png", "A satin pillowcase. <i>Beauty sleep</i>, technically."),
          ("col/jellycat.png", "And a <i>Jellycat</i> bunny. Emotional support. Don't ask.")],
   a="Want every link?", b="Hibernation starts tonight.", pill="Link in bio → Amazon storefront"),
 "jan07": dict(bg="dec2/him.jpg", pos="center 50%", size=124, top=140,
   lines=["Everything", "He Got", "For", "Christmas", "That I'm", "Now", "Using"], tag="he hasn't noticed yet →",
   items=[("col/moccasins.png", "His <i>moccasins</i>. Mine now. Possession is nine tenths."),
          ("col/beanie_c.png", "The <i>Carhartt</i> beanie. It looks better on me. He agrees. (He doesn't.)"),
          ("col/glass.png", "His <i>whiskey glass</i>. My iced coffee. Same energy."),
          ("col/lux_sage.png", "His <i>headphones</i>. My podcast. He can hear me through the wall."),
          ("col/leatherman.png", "The <i>Leatherman</i>. I open every package with it now."),
          ("col/watch.png", "His <i>watch</i>. Oversized is a style. Look it up.")],
   a="Want every link?", b="Buy two. Save the marriage.", pill="Link in bio → Amazon storefront"),
 "jan08": dict(bg="dec2/pjs.jpg", pos="center 40%", size=120, top=130,
   lines=["The Amazon", "Finds That", "Make A Girls'", "Night In", "Feel Like", "An Event"], tag="we said one episode →",
   items=[("col/instax_pink.png", "An <i>Instax</i>. Proof we had fun. Blurry proof."),
          ("col/sdj_c.png", "<i>Sol de Janeiro 62</i>. Everyone leaves smelling like vacation."),
          ("col/claw_c.png", "<i>Kitsch</i> claw clips. Face masks go better with good hair."),
          ("col/headband.png", "A <i>pearl headband</i>, because pajamas can be formal."),
          ("col/stanley.png", "The pink <i>Stanley</i>. Hydrating between snacks."),
          ("col/earrings.png", "Pearl drops. <i>Sweatpants and pearls</i> is a look.")],
   a="Want every link?", b="Send this to the group chat.", pill="Link in bio → Amazon storefront"),
 "jan09": dict(bg="dec2/teacher.jpg", pos="center 50%", size=118, top=140,
   lines=["The Tree", "Is Down.", "These", "Walmart Finds", "Are Doing", "The Heavy", "Lifting."], tag="the house felt sad →",
   items=[("wmhome/6.jpg", "A <i>Cashmere Teak</i> candle. The house smells expensive again."),
          ("wmhome/7.jpg", "A textured pillow, so the couch looks <i>styled</i>, not abandoned."),
          ("wmhome/8.jpg", "An ivory vase. Grocery store stems. <i>Instant January.</i>"),
          ("wmhome/1.jpg", "Seagrass baskets for <i>all</i> the stuff Santa brought."),
          ("wmhome/5.jpg", "The <i>White Icing</i> kettle. Tea is a personality in January."),
          ("wmhome/2.jpg", "And the matching <i>air fryer</i>. Resolution: cook at home. Ish.")],
   a="Want every link?", b="No one has to know it's Walmart.", pill="Comment WALMART for the links", wm=True),
 "jan10": dict(bg="dec/mom.jpg", pos="center 50%", size=122, top=150,
   lines=["Brunch", "At Home", "Is Cheaper", "Than Brunch", "Out.", "That's My", "Story."], tag="sunday plans →",
   items=[("col/dash.png", "A <i>Dash</i> mini waffle maker. One waffle at a time, like a lady."),
          ("col/cosori.png", "A gooseneck <i>kettle</i>. Pour-over makes me feel like a barista."),
          ("col/lodge.png", "A <i>Lodge</i> skillet for the eggs. And the bacon. Mostly the bacon."),
          ("dec3/tiesta.png", "A <i>loose-leaf tea</i> sampler, for the hour after the coffee."),
          ("col/yankee.png", "A <i>Yankee</i> candle, so it smells like someone baked. Someone did not.")],
   a="Want every link?", b="Mimosas sold separately.", pill="Link in bio → Amazon storefront"),
}

OLD = "".join(f"<div>{l}</div>" for l in ["The", "Amazon", "List I Sent", "My", "Husband", "So He", "Stops", "Asking", "What I", "Want"])
BASE0, BG0 = h.BASE, h.BG


def bloom(key, s, idx):
    bg = (ROOT / "src" / s["bg"]).as_uri()
    h.BASE = BASE0.replace(BG0, bg).replace("center 35%", s["pos"]); h.BG = bg
    cov = (h.cover().replace(OLD, "".join(f"<div>{l}</div>" for l in s["lines"]))
           .replace("top:95px", f"top:{s['top']}px").replace("font-size:116px", f"font-size:{s['size']}px")
           .replace("swipe for the list →", s["tag"]).replace("bottom:28px", "bottom:120px"))
    last = (h.last().replace("Want the whole list?", s["a"]).replace("Send this to him (or just screenshot it).", s["b"])
            .replace("Comment SPOIL for the links", s["pill"]))
    pages = [("00", cov)] + [(f"{i:02d}", h.item(img, line)) for i, (img, line) in enumerate(s["items"], 1)] + [("99", last)]
    files = []
    for n, html in pages:
        html = html.replace("<html><head>", '<html><head><meta charset="utf-8">')
        if s.get("wm"):
            html = html.replace(".card img{max-width:86%;max-height:86%;object-fit:contain}",
                                ".card img{width:86%;height:86%;object-fit:contain;mix-blend-mode:multiply}")
        files.append(m.render(f"{key}-{n}", html))
    m.reel(key, files, (28, 24, 20), idx)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "posts" / "notes"))
    only = sys.argv[1:]
    for i, (key, s) in enumerate(SMY.items()):
        if only and key not in only: continue
        files = [m.render(f"{key}-00", m.cover(s))]
        files += [m.render(f"{key}-{n:02d}", m.item(s, *it)) for n, it in enumerate(s["items"], 1)]
        files.append(m.render(f"{key}-99", m.end(s)))
        m.reel(key, files, tuple(int(s["bg"][j:j + 2], 16) for j in (1, 3, 5)), i + 3)
    for i, (key, s) in enumerate(BLOOM.items()):
        if only and key not in only: continue
        bloom(key, s, i + 5)
    print("ok")
