"""Metricool payloads for the Jan 4-10 2027 sets (specs/make_jan4_sets.py). Writes specs/sched_jan4.json."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SHA = "be717e9eb45b3e984d1285d8c6b5ab31e48f3808"
U = lambda f: f"https://raw.githubusercontent.com/freshlymadefl-maker/cozy-little-finds-media/{SHA}/posts/jan4/{f}"
AMZ = "#ad As an Amazon Associate I earn from qualifying purchases."
SMY = "#ad I may earn a commission from purchases."
WMT = "#WalmartPartner As a Walmart Creator I earn from qualifying purchases."
AUD = ["813709654702967", "575540251727821", "322565551554019", "205183150390475"]
SETS = [
 dict(k="jan04", d="2027-01-04", n=5, disc=SMY, link="https://shopmy.us/collections/9774343",
  ig_cta="#ad · Comment SPLURGE and I'll DM you every link",
  hook="Back-to-work desk gadgets for the first Monday back ☕\n\nThe Ember mug, a Theragun mini for the email shoulders, a YETI, an AirTag for the badge you will lose, and a Bose speaker loud enough to ignore everyone.",
  ig_end="Or tap \"✨ Shop my favorites\" in my bio.", tags="#officegifts #deskessentials #backtowork #mondaymood #giftsforher",
  fc="the theragun is doing the heavy lifting this week. so am I, emotionally.",
  reel="first monday back. bringing reinforcements ☕", alts=["Back to work. Bringing reinforcements.","Ember smart mug","Theragun mini","YETI Rambler","Apple AirTag","Bose SoundLink Flex","Shop the list: link in bio or comment SPLURGE"]),
 dict(k="jan05", d="2027-01-05", n=6, disc=AMZ, link="https://www.amazon.com/shop/partyvibesdiy",
  ig_cta="#ad · Tap \"📦 Shop my Amazon storefront\" in my bio for every link",
  hook="Cozy winter finds on Amazon for not leaving the house until March 🧦\n\nA plush robe, Barefoot Dreams socks and throw, a Voluspa candle, a satin pillowcase and a Jellycat bunny. For emotional support. Don't ask.",
  ig_end="Send this to your hibernation buddy.", tags="#cozyhome #winteressentials #amazonfinds #hygge #founditonamazon",
  fc="the socks are the sleeper hit. literally.",
  reel="my amazon list for not leaving the house until march 🧦", alts=["My Amazon list for not leaving the house until March","Plush robe","Barefoot Dreams socks","Barefoot Dreams throw","Voluspa candle","Satin pillowcase","Jellycat bunny","Want every link? Link in bio, Amazon storefront"]),
 dict(k="jan06", d="2027-01-06", n=4, disc=SMY, link="https://shopmy.us/shop/cozylittlefinds",
  ig_cta="#ad · Comment SPLURGE and I'll DM you every link",
  hook="Birthday gifts for the January girl 🎂\n\nShe's been getting \"combined\" Christmas-birthday gifts her whole life. Fix it: Caudalie Beauty Elixir, the Kendra Scott Elisa necklace, an Aura photo frame and a travel jewelry case.",
  ig_end="Or tap \"✨ Shop my favorites\" in my bio.", tags="#birthdaygifts #capricorn #giftsforher #januarybirthday #giftideas",
  fc="the aura frame is the one that makes moms cry. in a good way.",
  reel="birthday gifts for the january girl 🎂", alts=["Birthday gifts for the January girl","Caudalie Beauty Elixir","Kendra Scott Elisa necklace","Aura Carver photo frame","Wolf travel jewelry case","Shop the list: link in bio or comment SPLURGE"]),
 dict(k="jan07", d="2027-01-07", n=6, disc=AMZ, link="https://www.amazon.com/shop/partyvibesdiy",
  ig_cta="#ad · Tap \"📦 Shop my Amazon storefront\" in my bio for every link",
  hook="Everything he got for Christmas that I'm now using 🥃\n\nThe moccasins, the Carhartt beanie, the whiskey glass (iced coffee), his headphones, the Leatherman and the watch. He hasn't noticed. Yet.",
  ig_end="Send this to the person whose stuff you're also wearing.", tags="#giftsforhim #relatable #couplehumor #amazonfinds #founditonamazon",
  fc="buy two of everything. it saves the marriage.",
  reel="everything he got for christmas that i'm now using 🥃", alts=["Everything he got for Christmas that I'm now using","Moccasin slippers","Carhartt beanie","Whiskey glass","Headphones","Leatherman multitool","Watch","Want every link? Link in bio, Amazon storefront"]),
 dict(k="jan08", d="2027-01-08", n=6, disc=AMZ, link="https://www.amazon.com/shop/partyvibesdiy",
  ig_cta="#ad · Tap \"📦 Shop my Amazon storefront\" in my bio for every link",
  hook="Amazon finds for a girls' night in that feels like an event 📸\n\nAn Instax, Sol de Janeiro 62, Kitsch claw clips, a pearl headband, the pink Stanley and pearl drops. We said one episode. Adorable of us.",
  ig_end="Send this to the group chat.", tags="#girlsnightin #galentines #amazonfinds #selfcarenight #founditonamazon",
  fc="sweatpants and pearls is a look and I will not be taking questions.",
  reel="girls' night in, but make it an event 📸", alts=["The Amazon finds that make a girls' night in feel like an event","Instax camera","Sol de Janeiro 62 mist","Kitsch claw clips","Pearl headband","Pink Stanley tumbler","Pearl drop earrings","Want every link? Link in bio, Amazon storefront"]),
 dict(k="jan09", d="2027-01-09", n=6, disc=WMT, link="https://walmrt.us/3Xbf5Fe",
  ig_cta="#WalmartPartner · Comment WALMART and I'll DM you every link",
  hook="Walmart home finds for when the tree is down and the house feels sad 🕯️\n\nA Cashmere Teak candle, a textured pillow, an ivory vase, seagrass baskets for everything Santa brought, and the White Icing kettle and air fryer.",
  ig_end="Or tap the Walmart button in my bio.", tags="#walmartfinds #homedecor #januaryreset #cozyhome #walmarthome",
  fc="the candle is the one people ask about. smells like a hotel lobby.",
  reel="the tree is down. these walmart finds are doing the heavy lifting 🕯️", alts=["The tree is down. These Walmart finds are doing the heavy lifting.","Cashmere Teak candle","Textured pillow","Ivory ceramic vase","Seagrass baskets","White Icing kettle","Matching air fryer","Want every link? Comment WALMART"]),
 dict(k="jan10", d="2027-01-10", n=5, disc=AMZ, link="https://www.amazon.com/shop/partyvibesdiy",
  ig_cta="#ad · Tap \"📦 Shop my Amazon storefront\" in my bio for every link",
  hook="Sunday brunch at home finds on Amazon 🧇\n\nA Dash mini waffle maker, a gooseneck kettle, a Lodge skillet, a loose-leaf tea sampler and a candle so it smells like someone baked. Someone did not.",
  ig_end="Send this to your brunch person.", tags="#brunchathome #sundayvibes #kitchenfinds #amazonfinds #founditonamazon",
  fc="mimosas sold separately. obviously.",
  reel="brunch at home is cheaper than brunch out. that's my story 🧇", alts=["Brunch at home is cheaper than brunch out. That's my story.","Dash mini waffle maker","Gooseneck kettle","Lodge cast iron skillet","Loose-leaf tea sampler","Yankee candle","Want every link? Link in bio, Amazon storefront"]),
]
out = []
def add(label, date, info):
    info.update(autoPublish=True, draft=False, descendants=[], hasNotReadNotes=False, shortener=False,
                publicationDate={"dateTime": date, "timezone": "America/New_York"})
    out.append(dict(label=label, date=date + "-05:00", info=info))
for i, s in enumerate(SETS):
    k, d = s["k"], s["d"]
    slides = [U(f"{k}-00.png")] + [U(f"{k}-{n:02d}.png") for n in range(1, s["n"] + 1)] + [U(f"{k}-99.png")]
    assert len(slides) == len(s["alts"]), k
    tags = s["tags"]; disc = s["disc"]
    ig_text = f"{s['ig_cta']}\n\n{s['hook']}\n\n{s['ig_end']}\n\n{disc}\n{tags}"
    fb_text = f"{s['hook']}\n\nLink in the comments 👇\n\n{disc}"
    fc_link = f"Shop it here: {s['link']} #ad"
    add(f"{k} IG carousel", f"{d}T12:00:00", dict(providers=[{"network": "instagram"}], text=ig_text, firstCommentText=s["fc"],
        media=slides, mediaAltText=s["alts"], instagramData={"type": "POST", "isAiGenerated": False}))
    add(f"{k} FB carousel", f"{d}T12:00:00", dict(providers=[{"network": "facebook"}], text=fb_text, firstCommentText=fc_link,
        media=slides, mediaAltText=s["alts"], facebookData={"type": "POST"}))
    cta = s["ig_cta"].split("· ", 1)[1]
    reel_ig = f"{s['reel']}\n\n💬 {cta}\n\n{disc}\n{tags}"
    add(f"{k} IG reel", f"{d}T17:30:00", dict(providers=[{"network": "instagram"}], text=reel_ig, firstCommentText=s["fc"],
        media=[U(f"{k}-reel.mp4")], mediaAltText=[s["alts"][0]],
        instagramData={"type": "REEL", "showReelOnFeed": True, "isAiGenerated": False,
                       "audioConfiguration": {"audioId": AUD[i % 4], "videoVolume": 0}}))
    add(f"{k} FB reel", f"{d}T17:30:00", dict(providers=[{"network": "facebook"}], text=f"{s['reel']}\n\nLink in the comments 👇\n\n{disc}",
        firstCommentText=fc_link, media=[U(f"{k}-reel_ttm.mp4")], mediaAltText=[s["alts"][0]], facebookData={"type": "REEL"}))
    tt = f"{s['reel']} {' '.join(tags.split()[:3])} #fyp\n\n{disc}\nMusic: Kevin MacLeod (incompetech.com) CC BY 4.0"
    add(f"{k} TikTok", f"{d}T18:00:00", dict(providers=[{"network": "tiktok"}], text=tt, media=[U(f"{k}-reel_ttm.mp4")],
        mediaAltText=[s["alts"][0]], tiktokData={"title": tt, "privacyOption": "PUBLIC_TO_EVERYONE", "autoAddMusic": False}))
json.dump(out, open(ROOT / "specs" / "sched_jan4.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
