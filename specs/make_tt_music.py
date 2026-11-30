"""Re-mux TikTok videos with real royalty-free music (Kevin MacLeod, incompetech.com, CC BY 4.0) instead of the musicbox carols.
Owner Nov 30: musicbox audio is "BAD"; TikTok photo posts land in her inbox (not auto), so TikToks go back to auto-posting videos.
Caption credit line: 'Music: Kevin MacLeod (incompetech.com) CC BY 4.0'. Output: <name>_ttm.mp4 next to the source."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MUS = ROOT.parent / "music-incompetech"
TRACKS = [("jingle_bells.mp3", 3), ("we_wish_you.mp3", 2), ("holiday_weasel.mp3", 1), ("jingle_bells_calm.mp3", 2), ("deck_the_halls_b.mp3", 4)]

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)

def mux(video, i):
    v = pathlib.Path(video); out = v.with_name(v.stem.replace("_tt", "") + "_ttm.mp4")
    track, start = TRACKS[i % len(TRACKS)]
    d = dur(v)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-ss", str(start), "-i", str(MUS / track), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", f"atrim=0:{d},afade=t=in:d=0.3,afade=t=out:st={max(0, d-1)}:d=1,loudnorm=I=-14:TP=-1.5",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    return out

if __name__ == "__main__":
    vids = []
    vids += [ROOT / f"posts/notes/n{k}.mp4" for k in range(1, 30)]
    vids += [ROOT / p for p in ["posts/cm-now/amz-reel.mp4", "posts/cm-now/sm-reel.mp4", "posts/feed47/feed47.mp4", "posts/fidget/fidget-reel.mp4",
                                "posts/target-athena/athena-reel.mp4"] + [f"posts/smy/{s}-reel.mp4" for s in ["mom", "hostess", "home", "nightin", "beauty"]]]
    for i, v in enumerate(vids):
        if v.exists(): print(mux(v, i).name)
        else: print("MISSING", v)
