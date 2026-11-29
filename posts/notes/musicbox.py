"""Synthesize soft music-box versions of public-domain carols (no downloads, no licensing).
Writes carol_*.wav (8s, 44.1kHz stereo) and muxes them into nX_tt.mp4 for TikTok.
Usage: python musicbox.py n1 n2 ...   (rotates carols by note number)"""
import subprocess, sys, wave
import numpy as np

SR = 44100
N = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}


def hz(n):
    name, octv = n[:-1], int(n[-1])
    semi = N[name[0]] + (1 if "#" in name else 0) - (1 if name.endswith("b") else 0)
    return 440 * 2 ** ((semi + (octv - 4) * 12) / 12)


# (note, beats) melodies, all public domain
CAROLS = {
    "jingle": (150, [("E5",1),("E5",1),("E5",2),("E5",1),("E5",1),("E5",2),("E5",1),("G5",1),("C5",1.5),("D5",.5),("E5",4),
                     ("F5",1),("F5",1),("F5",1.5),("F5",.5),("F5",1),("E5",1),("E5",1),("E5",.5),("E5",.5),("E5",1),("D5",1),("D5",1),("E5",1),("D5",2),("G5",2)]),
    "deck": (132, [("G5",1.5),("F5",.5),("E5",1),("D5",1),("C5",1),("D5",1),("E5",1),("C5",1),("D5",.5),("E5",.5),("F5",.5),("D5",.5),("E5",1.5),("D5",.5),("C5",1),("B4",1),("C5",3)]),
    "wish": (138, [("D5",1),("G5",1),("G5",.5),("A5",.5),("G5",.5),("F#5",.5),("E5",1),("C5",1),("E5",1),("A5",1),("A5",.5),("B5",.5),("A5",.5),("G5",.5),("F#5",1),("D5",1),("D5",1),("B5",1),("B5",.5),("C6",.5),("B5",.5),("A5",.5),("G5",1),("E5",1)]),
    "silent": (84, [("G4",1.5),("A4",.5),("G4",1),("E4",3),("G4",1.5),("A4",.5),("G4",1),("E4",3),("D5",2),("D5",1),("B4",3)]),
}


def tone(f, dur, vel=0.5):
    t = np.arange(int(SR * (dur + 1.2))) / SR
    env = np.exp(-t * 3.2)
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)
         + 0.15 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9))
    att = np.minimum(1, t / 0.004)
    return s * env * att * vel


def render(name, length=8.0):
    bpm, mel = CAROLS[name]
    beat = 60 / bpm
    out = np.zeros(int(SR * (length + 2)))
    pos = 0.3
    while pos < length:
        for n, b in mel:
            if pos >= length:
                break
            x = tone(hz(n), b * beat)
            i = int(pos * SR)
            seg = x[: max(0, len(out) - i)]
            out[i:i + len(seg)] += seg
            # soft bass on downbeats
            pos += b * beat
        pos += beat
    out = out[: int(SR * length)]
    fade = np.minimum(1, (len(out) - np.arange(len(out))) / (SR * 0.8))
    out = out * fade
    out = out / (np.abs(out).max() + 1e-9) * 0.6
    # light stereo room: short delays
    l = out + 0.25 * np.roll(out, int(SR * 0.023))
    r = out + 0.25 * np.roll(out, int(SR * 0.031))
    st = np.stack([l, r], 1)
    st = (st / np.abs(st).max() * 0.7 * 32767).astype(np.int16)
    fn = f"carol_{name}.wav"
    with wave.open(fn, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
    return fn


if __name__ == "__main__":
    names = list(CAROLS)
    for n in names:
        render(n)
    for k in sys.argv[1:]:
        c = names[int(k[1:]) % len(names)]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{k}.mp4", "-i", f"carol_{c}.wav",
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                        f"{k}_tt.mp4"], check=True)
