"""v2: warmer arrangement of public-domain carols (celesta melody + soft piano chords + bass + reverb).
No downloads/licensing. Writes carol_*.wav and muxes into nX_tt.mp4 for TikTok.
Usage: python musicbox.py n1 n2 ...   (carol rotates by note number)"""
import subprocess, sys, wave
import numpy as np

SR = 44100
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CHORDS = {"C": ["C3", "E3", "G3"], "F": ["F2", "A2", "C3"], "G": ["G2", "B2", "D3", "F3"], "Am": ["A2", "C3", "E3"],
          "D": ["D3", "F#3", "A3"], "A": ["A2", "C#3", "E3", "G3"], "B": ["B2", "D#3", "F#3", "A3"], "Em": ["E3", "G3", "B3"],
          "Gm": ["G2", "B2", "D3"], "Dm": ["D3", "F3", "A3"]}


def hz(n):
    name, octv = n[:-1], int(n[-1])
    s = SEMI[name[0]] + name.count("#") - name[1:].count("b")
    return 261.6256 * 2 ** ((s + (octv - 4) * 12) / 12)


# bpm, pickup beats before first chord, melody [(note|None, beats)], chords [(name, beats)]
CAROLS = {
    "jingle": (112, 0, [("E5",1),("E5",1),("E5",2),("E5",1),("E5",1),("E5",2),("E5",1),("G5",1),("C5",1.5),("D5",.5),("E5",4),
                        ("F5",1),("F5",1),("F5",1.5),("F5",.5),("F5",1),("E5",1),("E5",1),("E5",.5),("E5",.5),("E5",1),("D5",1),("D5",1),("E5",1),("D5",2),("G5",2)],
               [("C",4),("C",4),("C",4),("C",4),("F",4),("C",4),("G",4),("G",4)]),
    "deck": (104, 0, [("G5",1.5),("F5",.5),("E5",1),("D5",1),("C5",1),("D5",1),("E5",1),("C5",1),("D5",.5),("E5",.5),("F5",.5),("D5",.5),("E5",1.5),("D5",.5),("C5",1),("B4",1),("C5",4)],
             [("C",4),("F",2),("C",2),("G",2),("C",2),("G",2),("C",4)]),
    "wish": (100, 1, [("D5",1),("G5",1),("G5",.5),("A5",.5),("G5",.5),("F#5",.5),("E5",1),("C5",1),("E5",1),("A5",1),("A5",.5),("B5",.5),("A5",.5),("G5",.5),("F#5",1),("D5",1),("D5",1),("B5",1),("B5",.5),("C6",.5),("B5",.5),("A5",.5),("G5",1),("E5",1),(None,1)],
             [("G",3),("Em",3),("A",3),("D",3),("B",3),("Em",3)]),
    "silent": (76, 0, [("G4",1.5),("A4",.5),("G4",1),("E4",3),("G4",1.5),("A4",.5),("G4",1),("E4",3),("D5",2),("D5",1),("B4",3),("C5",2),("C5",1),("G4",3)],
               [("C",6),("C",6),("G",6),("C",6)]),
}


def env_ad(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)


def celesta(f, dur):
    n = int(SR * (dur + 1.6)); t = np.arange(n) / SR
    s = (np.sin(2*np.pi*f*t) + 0.28*np.sin(2*np.pi*2*f*t)*np.exp(-t*5) + 0.12*np.sin(2*np.pi*4.0*f*t)*np.exp(-t*9)
         + 0.05*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*14))
    return s * env_ad(n, 0.003, 2.6) * 0.55


def piano(f, dur):
    n = int(SR * (dur + 1.0)); t = np.arange(n) / SR
    s = sum((0.6 ** (k - 1)) * np.sin(2*np.pi*k*f*t*(1 + 0.0004*k)) * np.exp(-t*(1.2 + 0.8*k)) for k in range(1, 6))
    rel = np.clip((dur + 0.25 - t) / 0.25, 0, 1)
    return s * env_ad(n, 0.008, 0.9) * rel * 0.18


def add(buf, x, at):
    i = int(at * SR)
    if i >= len(buf): return
    seg = x[: len(buf) - i]
    buf[i:i + len(seg)] += seg


def reverb(x, secs=1.9, mix=0.28, seed=3):
    rng = np.random.default_rng(seed)
    n = int(SR * secs); t = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-t * 3.4)
    ir[: int(SR * 0.012)] = 0
    ir /= np.sqrt((ir ** 2).sum())
    wet = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[: len(x)]
    return x * (1 - mix) + wet * mix * 3


def render(name, length=8.0):
    bpm, pickup, mel, chords = CAROLS[name]
    b = 60 / bpm
    buf = np.zeros(int(SR * (length + 3)))
    start = 0.25
    pos = start
    while pos < length:  # melody
        for nt, beats in mel:
            if nt: add(buf, celesta(hz(nt), beats * b), pos)
            pos += beats * b
    pos = start + pickup * b
    while pos < length:  # chords + bass
        for ch, beats in chords:
            notes = CHORDS[ch]
            add(buf, piano(hz(notes[0]) / 2, beats * b) * 1.4, pos)          # bass
            for j, nn in enumerate(notes):                                   # gentle roll
                add(buf, piano(hz(nn), beats * b), pos + 0.02 * j)
            if beats >= 3:                                                   # soft re-strike mid bar
                for nn in notes[1:]:
                    add(buf, piano(hz(nn), beats * b / 2) * 0.6, pos + beats * b / 2)
            pos += beats * b
    buf = reverb(buf)[: int(SR * length)]
    fade = np.clip((len(buf) - np.arange(len(buf))) / (SR * 1.0), 0, 1)
    buf = buf * fade
    buf = buf / (np.abs(buf).max() + 1e-9)
    l = buf + 0.18 * np.roll(buf, int(SR * 0.017)); r = buf + 0.18 * np.roll(buf, int(SR * 0.029))
    st = np.stack([l, r], 1); st = st / np.abs(st).max() * 0.85
    fn = f"carol_{name}.wav"
    with wave.open(fn, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    return fn


if __name__ == "__main__":
    names = list(CAROLS)
    for n in names:
        render(n)
    for k in sys.argv[1:]:
        c = names[int(k[1:]) % len(names)]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{k}.mp4", "-i", f"carol_{c}.wav",
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", f"{k}_tt.mp4"], check=True)
