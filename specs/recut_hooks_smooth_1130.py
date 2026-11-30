"""Smooth re-cut of scheduled reels (Nov 30 2026, v2).
Sub-pixel zoom with PIL affine (bicubic) instead of ffmpeg zoompan (which rounds
crop to whole pixels -> stair-step jitter). Punch 1.0 -> 1.12 over 0.6s with a
smoothstep ease, then static hold. Muted output, 1080x1920 H.264 yuv420p.
usage: python recut_smooth.py KEY [KEY...]   (reads dl/KEY.mp4, writes out2/KEY.mp4)
"""
import subprocess, sys, os
from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
PUNCH = 0.6

CFG = {
 'A1': dict(mode='still', fy=1440, z=1.12),
 'A3': dict(mode='list', hook=0.0, cut=2.3, fy=360, z=1.05),
 'A4': dict(mode='list', hook=0.0, cut=2.6, fy=840, z=1.12),
 'B1': dict(mode='list', hook=0.6, cut=2.5, fy=720, z=1.10),
 'B2': dict(mode='still', fy=180, z=1.12),
 'B3': dict(mode='list', hook=0.0, cut=2.4, fy=540, z=1.10),
 'B4': dict(mode='list', hook=0.0, cut=2.5, fy=900, z=1.12),
 'C1': dict(mode='list', hook=0.6, cut=2.5, fy=660, z=1.10),
 'C2': dict(mode='still', fy=180, z=1.12),
 'C3': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'C4': dict(mode='list', hook=0.0, cut=2.75, fy=900, z=1.12),
 'D1': dict(mode='list', hook=0.0, cut=2.4, fy=480, z=1.12),
 'D2': dict(mode='still', fy=180, z=1.12),
 'D3': dict(mode='list', hook=0.0, cut=2.4, fy=480, z=1.10),
 'D4': dict(mode='list', hook=0.0, cut=2.5, fy=900, z=1.12),
 'D5': dict(mode='clip', speed=1.6, fy=300, z=1.12),
 'E1': dict(mode='still', fy=340, z=1.12),
 'E2': dict(mode='list', hook=0.0, cut=2.5, fy=900, z=1.12),
 'F1': dict(mode='clip', speed=1.3, fy=330, z=1.12),
 'F2': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'G1': dict(mode='list', hook=0.0, cut=2.4, fy=520, z=1.10),
 'H1': dict(mode='clip', speed=1.6, fy=400, z=1.12),
}

def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)

def punch_z(t, t0, z):
    return 1 + (z - 1) * smooth((t - t0) / PUNCH)

def zoom(img, z, fx, fy):
    if abs(z - 1) < 1e-6:
        return img
    a = 1.0 / z
    return img.transform((W, H), Image.AFFINE, (a, 0, fx - fx * a, 0, a, fy - fy * a),
                         resample=Image.BICUBIC)

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', f]).decode().strip())

def reader(src, vf, nf=None):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, *(['-frames:v', str(nf)] if nf else []), '-vf', vf + f',scale={W}:{H}:flags=lanczos,format=rgb24',
                          '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield Image.frombytes('RGB', (W, H), b)
    p.wait()

def still_frame(src, t):
    return next(reader(src, f'trim=start={t},setpts=PTS-STARTPTS,fps={FPS}', 1))

def build(k):
    c = CFG[k]; src = os.path.join(D, 'dl', k + '.mp4'); out = os.path.join(D, 'out2', k + '.mp4')
    L = dur(src); fx, fy, z = 540, c['fy'], c['z']
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19',
                            '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    put = lambda im: enc.stdin.write(im.tobytes())
    if c['mode'] == 'still':
        img = still_frame(src, 0)
        T = min(L, 9.5)
        for i in range(round(T * FPS)):
            t = i / FPS
            if t < 2.3:
                zz = punch_z(t, 0, z)                      # punch in, then static hold
            elif t < 4.6:
                zz = 1 + 0.02 * smooth((t - 2.3) / 2.3)    # cut wide, very slow smooth drift
            else:
                zz = punch_z(t, 4.6, z)                    # punch again, static hold
            put(zoom(img, zz, fx, fy))
    elif c['mode'] == 'list':
        HD = 1.3
        img = still_frame(src, c['hook'])
        for i in range(round(HD * FPS)):
            put(zoom(img, punch_z(i / FPS, 0, z), fx, fy))
        sp = max(1.0, (L - c['cut']) / (9.6 - HD))
        for im in reader(src, f"trim=start={c['cut']},setpts=(PTS-STARTPTS)/{sp},fps={FPS}"):
            put(im)
    else:  # clip: real footage, sped up, punch on the first 0.6s then static
        sp = c['speed']
        for i, im in enumerate(reader(src, f'setpts=PTS/{sp},fps={FPS}')):
            put(zoom(im, punch_z(i / FPS, 0, z), fx, fy) if i < FPS * 3 else zoom(im, z, fx, fy))
    enc.stdin.close(); enc.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-frames:v', '1', '-q:v', '2', out[:-4] + '_cover.jpg'], check=True)
    print(k, 'old', round(L, 1), 'new', round(dur(out), 1), 'MB', round(os.path.getsize(out) / 1e6, 2), flush=True)

if __name__ == '__main__':
    os.makedirs(os.path.join(D, 'out2'), exist_ok=True)
    for k in sys.argv[1:]:
        build(k)
