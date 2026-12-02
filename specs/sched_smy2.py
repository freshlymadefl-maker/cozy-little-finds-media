"""Builds specs/sched_smy2.json: every Metricool post for the smy2 sets + tw-dec28 posts (weekly task Dec 2 2026)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = "https://raw.githubusercontent.com/freshlymadefl-maker/cozy-little-finds-media/27ca2f4750ddf6d96a9cf2dafd86f088ea22413b/"
TZ = "America/New_York"
SM = "https://shopmy.us/"
DISC = "#ad I may earn a commission from purchases."
MUSIC = "Music: Kevin MacLeod (incompetech.com) CC BY 4.0"
SONGS = ["205183150390475", "813709654702967", "575540251727821", "322565551554019"]
HIM = ("Gifts for the man who says he doesn't need anything, then orders it himself at 11pm. The Ember mug, a Theragun mini, "
       "Le Labo, a YETI and the UGGs he'll pretend he didn't want.")
# key, date, carousel time, reel time, tiktok time, link, body, short hook, hashtags, carousel first comment, reel first comment
SETS = [
 ("him", "2026-12-06", "14:00", "18:00", "18:30", SM + "collections/9694033", HIM,
  "gifts for the man who just buys it himself 🎁", "#giftsforhim #giftsforhusband #christmasgifts #giftideas",
  None, "save this for when he says \"I don't need anything\" 🙃"),
 ("lux", "2026-12-07", "14:00", "18:00", "18:30", SM + "collections/9613594",
  "Little luxuries she'd never buy herself 🎀\n\nThe Barefoot Dreams throw everyone steals, the Laneige lip mask, Sol de Janeiro 62, a Kendra Scott necklace, Slip silk and the UGGs she won't take off. She'll say \"you shouldn't have.\" You should have.",
  "little luxuries she'd never buy herself 🎀", "#giftsforher #christmasgifts #giftideas #luxurygifts #cozygifts",
  "the Laneige lip mask is the one she'll text you about in a week", "the throw is the one that disappears into her car 🤍"),
 ("giftcard", "2026-12-28", "12:00", "17:30", "18:00", SM + "shop/cozylittlefinds",
  "What I'm buying with my Christmas money 💸\n\nTatcha, the Rare Beauty blush, Sol de Janeiro 62, Eberjey pajamas and the Airwrap the gift card did not quite cover. Details.",
  "what i'm buying with my christmas money 💸", "#giftcard #aftergiftsale #beautyfinds #treatyourself #selfcare",
  "the Eberjey pajamas are the ones I'd buy first. not getting dressed until the 2nd.", "financially? unclear. emotionally? thriving."),
 ("nightstand", "2026-12-29", "12:00", "17:30", "18:00", SM + "collections/9614786",
  "The nightstand reset I'm calling self-care 🌙\n\nA Kindle (in a cute case, so I actually use it), a silk sleep mask, a Slip pillowcase and the Laneige lip mask. Reading in bed instead of scrolling in bed. Allegedly.",
  "the nightstand reset i'm calling self-care 🌙", "#selfcare #nightroutine #newyearreset #kindle #cozynight",
  "the Rifle Paper Kindle case is the sleeper hit. if it's cute, I'll use it.", "asleep by 10. allegedly."),
 ("nye", "2026-12-30", "12:00", "17:30", "18:00", SM + "collections/9614675",
  "New Year's Eve at home, but make it expensive 🥂\n\nPretty wine glasses, a marble cheese board, the good olive oil (for the bread, obviously), cute napkins and the throw we watch the countdown from.",
  "new year's eve at home, but make it expensive 🥂", "#newyearseve #nyeathome #hostingideas #cheeseboard #cozynight",
  "the Estelle glasses make cheap champagne look like a choice", "midnight is a suggestion. pajamas by 9."),
 ("robe", "2026-12-31", "12:00", "17:30", "18:00", SM + "shop/cozylittlefinds",
  "The robe-and-slippers era starts tomorrow 🛁\n\nThe Parachute waffle robe, the Barefoot Dreams robe (yes, two), UGG Tasmans, the cozy socks and an Ember mug so the coffee finally waits for me.",
  "the robe-and-slippers era starts tomorrow 🛁", "#newyear #cozyathome #loungewear #barefootdreams #slowliving",
  "if you only get one: the Parachute robe. hotel robe, home address.", "resolution: never get dressed."),
 ("candles", "2027-01-01", "12:00", "17:30", "18:00", SM + "shop/cozylittlefinds",
  "This year I'm lighting the good candles 🕯️\n\nDiptyque Baies and Feu de Bois, Boy Smells Woodphoria, Nest Bamboo and Voluspa Baltic Amber. No more \"too nice to burn.\" This is the special occasion.",
  "this year i'm lighting the good candles 🕯️", "#candles #newyearresolution #diptyque #cozyhome #homefragrance",
  "Feu de Bois if you want the fireplace smell without the fireplace", "lit on a tuesday. for no reason."),
 ("kitchen", "2027-01-02", "12:00", "17:30", "18:00", SM + "collections/9614315",
  "Cooking at home this year. Starting with the shopping 🍝\n\nA Le Creuset dutch oven, the Always Pan Pro, the Smeg kettle and Le Labo hand soap for the kitchen sink. Dinner is pasta. The pan is the point.",
  "cooking at home this year. starting with the shopping 🍝", "#kitchenfinds #lecreuset #homecooking #newyear #kitchendecor",
  "the Smeg kettle is counter jewelry. it also boils water.", "one pot of soup and I'm a chef now."),
 ("beauty", "2027-01-03", "12:00", "17:30", "18:00", SM + "collections/9614861",
  "The beauty drawer clean-out (and refill) 💄\n\nGlow Recipe Dew Drops, Charlotte Tilbury Pillow Talk, Olaplex No. 3 for hair that survived party season, and a Summer Fridays balm for every bag.",
  "the beauty drawer clean-out (and refill) 💄", "#beautyfinds #newyearreset #skincare #makeupfinds #beautydrawer",
  "Olaplex No. 3 first. my hair has been through some things this month.", "out with the old. in with the cute."),
]
FUN = [("2026-12-28", "19:30", "t01", "Day three of not knowing what day it is. 🧀\n\nSend this to the person on cheese duty this week.\n\n#holidayhumor #relatable #cozyseason #girldinner"),
       ("2026-12-29", "19:30", "t02", "January me is going to be so mad. 🛒\n\nSend this to your no-spend-January accountability buddy (good luck to them).\n\n#nospendjanuary #relatable #shoppinghumor #newyear"),
       ("2026-12-30", "19:30", "t03", "Party animal behavior. 🥂\n\nSend this to the friend who's also \"going out.\"\n\n#newyearseve #nyeathome #relatable #homebody"),
       ("2026-12-31", "19:30", "t04", "Resolutions are more of a vibe. 🕯️ Happy New Year's Eve.\n\nSend this to whoever has more candles than you.\n\n#newyearseve #resolutions #relatable #candlelover"),
       ("2027-01-01", "19:30", "t05", "Happy New Year from the couch. 🤍\n\nSend this to your pajama-day buddy.\n\n#happynewyear #newyear #cozyseason #pajamaday"),
       ("2027-01-02", "10:00", "t06", "Retail therapy, but technically a return. 🛍️\n\nSend this to whoever is at the return counter today.\n\n#shoppinghumor #relatable #aftergiftsale #treatyourself"),
       ("2027-01-03", "10:00", "t07", "Not taking questions at this time. 🎄\n\nSend this to the friend whose tree is still up too.\n\n#christmastree #relatable #holidayhumor #cozyseason")]
ALT = {"t01": "dec 28. i've had cheese for breakfast, lunch and a little snack. no further questions.",
       "t02": "me: i'm doing a no-spend january. also me, dec 29: adding things to my cart for january me",
       "t03": "new year's eve plans: face mask, good champagne, asleep by 10:47. wild.",
       "t04": "stranger: any resolutions? me: buy fewer candles. also me, holding three candles: starting tomorrow",
       "t05": "new year, same me. better pajamas though.",
       "t06": "went to return one sweater. came home with two. that's called balance.",
       "t07": "the tree comes down when i'm emotionally ready. current estimate: february."}


def pd(d, t):
    return {"dateTime": f"{d}T{t}:00", "timezone": TZ}


def cap(s):
    return s[0].upper() + s[1:]


base = {"autoPublish": True, "draft": False, "descendants": [], "hasNotReadNotes": False, "shortener": False, "smartLinkData": {"ids": []}}
posts = []
from make_smy_sets2 import SETS as S2
for i, (k, d, tc, tr, tt, link, body, hook, tags, fc, rfc) in enumerate(SETS):
    s = S2[k]; n = len(s["items"])
    slides = [f"{k}-00"] + [f"{k}-{j:02d}" for j in range(1, n + 1)] + [f"{k}-99"]
    media = [B + f"posts/smy2/{x}.png" for x in slides]
    alt = [cap(hook)] + [it[1] for it in s["items"]] + ["Shop the list: link in bio or comment SPLURGE"]
    reel, ttm = B + f"posts/smy2/{k}-reel.mp4", B + f"posts/smy2/{k}-reel_ttm.mp4"
    if k != "him":  # him IG carousel already scheduled (id 451161789)
        posts.append({"label": f"{k} IG carousel", "info": {**base, "publicationDate": pd(d, tc), "providers": [{"network": "instagram"}],
            "text": f"#ad · Comment SPLURGE and I'll DM you every link\n\n{body}\n\nOr tap \"✨ Shop my favorites\" in my bio.\n\n{DISC}\n{tags}",
            "firstCommentText": fc, "media": media, "mediaAltText": alt, "instagramData": {"type": "POST", "isAiGenerated": False}}})
    posts.append({"label": f"{k} FB carousel", "info": {**base, "publicationDate": pd(d, tc), "providers": [{"network": "facebook"}],
        "text": f"{body}\n\nLink in the comments 👇\n\n{DISC}", "firstCommentText": f"Shop the list here: {link} #ad",
        "media": media, "mediaAltText": alt, "facebookData": {"type": "POST"}}})
    posts.append({"label": f"{k} IG reel", "info": {**base, "publicationDate": pd(d, tr), "providers": [{"network": "instagram"}],
        "text": f"{cap(hook)}\n\n💬 Comment SPLURGE and I'll DM you the links\n🔗 or tap \"✨ Shop my favorites\" in my bio\n\n{DISC}\n{tags}",
        "firstCommentText": rfc, "media": [reel], "mediaAltText": [cap(hook)],
        "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": False, "audioConfiguration": {"audioId": SONGS[i % 4], "videoVolume": 0}}}})
    posts.append({"label": f"{k} FB reel", "info": {**base, "publicationDate": pd(d, tr), "providers": [{"network": "facebook"}],
        "text": f"{cap(hook)}\n\nLink in the comments 👇\n\n{DISC}", "firstCommentText": f"Shop the list here: {link} #ad",
        "media": [ttm], "mediaAltText": [cap(hook)], "facebookData": {"type": "REEL"}}})
    t2 = tags.split()
    ttxt = f"{hook} {t2[0]} {t2[1]} #fyp\n\n{DISC}\n{MUSIC}"
    posts.append({"label": f"{k} TikTok", "info": {**base, "publicationDate": pd(d, tt), "providers": [{"network": "tiktok"}],
        "text": ttxt, "media": [ttm], "mediaAltText": [cap(hook)], "tiktokData": {"title": ttxt, "privacyOption": "PUBLIC_TO_EVERYONE", "autoAddMusic": False}}})
for d, t, f, c in FUN:
    posts.append({"label": f"fun {f}", "info": {**base, "publicationDate": pd(d, t), "providers": [{"network": "instagram"}, {"network": "facebook"}],
        "text": c, "firstCommentText": "", "media": [B + f"posts/tw-dec28/{f}.png"], "mediaAltText": [ALT[f]],
        "instagramData": {"type": "POST", "isAiGenerated": False}, "facebookData": {"type": "POST"}}})
for p in posts:
    p["date"] = p["info"]["publicationDate"]["dateTime"] + ("-05:00")
(ROOT / "specs" / "sched_smy2.json").write_text(json.dumps(posts, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(posts))
