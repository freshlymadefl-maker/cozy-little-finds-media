"""Preview of the upcoming Instagram grid (regular posts only, newest first), from Metricool results in the session log."""
import json, sys, re, subprocess, urllib.request, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
S=Path(sys.argv[1]); base=Path(r"C:/Users/18134/.claude/projects/C--Users-18134-OneDrive-Desktop-Claude-Cozy-Little-Finds")
sid="78d6c385-dc0e-4620-b74d-8e3ffd40b3b3"
calls={}; res=[]
for line in open(base/f"{sid}.jsonl",encoding="utf-8"):
    if "ScheduledPosts" not in line and "tool_result" not in line: continue
    try: j=json.loads(line)
    except Exception: continue
    c=(j.get("message") or {}).get("content")
    if not isinstance(c,list): continue
    for b in c:
        if b.get("type")=="tool_use" and b["name"].endswith("getScheduledPosts"):
            calls[b["id"]]=b["input"]
        if b.get("type")=="tool_result" and b.get("tool_use_id") in calls:
            t=b.get("content"); t=t if isinstance(t,str) else "".join(x.get("text","") for x in t or [])
            m=re.search(r"saved to: (\S+\.(?:txt|json))",t)
            if j.get("timestamp","")<"2026-12-28T20:15": continue
            if m: t=Path(m.group(1)).read_text(encoding="utf-8")
            i=t.find('{"data"')
            if i<0: continue
            try: d=json.JSONDecoder().raw_decode(t[i:])[0]["data"]
            except Exception: continue
            inp=calls[b["tool_use_id"]]
            if str(inp.get("brandId"))=="8310781": res.append((j.get("timestamp",""),inp["fromDate"][:19],inp["toDate"][:19],d))
posts={}
for ts,a,z,d in res:                       # later fetch of a window replaces the earlier one
    posts={k:p for k,p in posts.items() if not a<=p["publicationDate"]["dateTime"]<=z}
    posts.update({p["id"]:p for p in d})
now="2026-12-28T16:15:00"; out=[]
for p in posts.values():
    ig=p.get("instagramData") or {}; w=p["publicationDate"]["dateTime"]
    if p["draft"] or not now<w<"2027-01-15" or "instagram" not in [x["network"] for x in p["providers"]]: continue
    if ig.get("type") not in ("REEL","POST"): continue
    out.append(p)
out.sort(key=lambda p:p["publicationDate"]["dateTime"],reverse=True)
W,H=360,480; cols=3; rows=-(-len(out)//cols); lab=34
sh=Image.new("RGB",(cols*(W+6)-6,rows*(H+lab+6)),"white"); dr=ImageDraw.Draw(sh)
f=ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf",19)
for n,p in enumerate(out):
    u=p.get("videoThumbnailUrl") or p["media"][0]; loc=S/(str(p["id"])+Path(u).suffix)
    if not loc.exists():
        loc.write_bytes(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})).read())
    if loc.suffix==".mp4":
        png=loc.with_suffix(".png"); subprocess.run(["ffmpeg","-v","error","-y","-ss",str((p.get("videoCoverMilliseconds") or 0)/1000),"-i",str(loc),"-frames:v","1",str(png)],check=True); loc=png
    im=ImageOps.fit(Image.open(loc).convert("RGB"),(W,H))
    x,y=(n%cols)*(W+6),(n//cols)*(H+lab+6); sh.paste(im,(x,y))
    d=datetime.datetime.fromisoformat(p["publicationDate"]["dateTime"]); t="Reel" if p["instagramData"]["type"]=="REEL" else ("Carousel" if len(p["media"])>1 else "Photo")
    dr.text((x+6,y+H+4),f"{d:%a %b} {d.day}  {d.strftime('%I:%M%p').lstrip('0').lower()}  {t}",fill="#2A1F1B",font=f)
    print(n+1,p["publicationDate"]["dateTime"][5:16],t,bool(p.get("videoThumbnailUrl")),p["id"],p["text"].replace("\n"," ")[:70].encode("ascii","ignore").decode())
sh.save("posts/grid/upcoming-grid.jpg",quality=88); print(sh.size)
half=(rows+1)//2*(H+lab+6)
sh.crop((0,0,sh.width,half)).save(S/"a.jpg",quality=85); sh.crop((0,half,sh.width,sh.height)).save(S/"b.jpg",quality=85)
