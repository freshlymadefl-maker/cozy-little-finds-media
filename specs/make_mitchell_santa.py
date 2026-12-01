"""Modern Family template: replace the flying placeholder portrait with a Santa photo (owner Dec 1).
SIFT-match the placeholder in every frame -> homography -> warp Santa into its spot. Then crop watermark + top text."""
import cv2, numpy as np, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = r"C:\Users\18134\.claude\uploads\78d6c385-dc0e-4620-b74d-8e3ffd40b3b3\e2b03a07-watermark.mov"
OUT = ROOT / "posts" / "capcut-memes"
cap = cv2.VideoCapture(SRC); fps = cap.get(5)
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
ref = frames[int(5.27 * fps)][488:1086, 0:488].copy()          # the placeholder photo, full view
h0, w0 = ref.shape[:2]
santa = cv2.imread(str(ROOT / "src/capcut/santa.jpg"))
sh, sw = santa.shape[:2]; t = w0 / h0                            # cover-crop santa to placeholder aspect
if sw / sh > t: nw = int(sh * t); santa = santa[:, (sw - nw) // 2:(sw - nw) // 2 + nw]
else: nh = int(sw / t); santa = santa[(sh - nh) // 3:(sh - nh) // 3 + nh]
santa = cv2.resize(santa, (w0, h0))
sift = cv2.SIFT_create(); kr, dr = sift.detectAndCompute(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), None)
bf = cv2.BFMatcher()
corners = np.float32([[0, 0], [w0, 0], [w0, h0], [0, h0]]).reshape(-1, 1, 2)
H_prev, miss, hits = None, 0, 0
vw = cv2.VideoWriter(str(OUT / "_mf.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), fps, (frames[0].shape[1], frames[0].shape[0]))
for i, f in enumerate(frames):
    kf, df = sift.detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), None)
    H = None
    if df is not None and len(kf) > 10:
        good = [m for m, n in bf.knnMatch(dr, df, k=2) if m.distance < 0.72 * n.distance]
        if len(good) >= 10:
            src = np.float32([kr[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
            dst = np.float32([kf[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
            H, inl = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
            if H is None or inl.sum() < 8: H = None
    if H is None and H_prev is not None and miss < 3:  # brief motion-blur gaps: reuse last placement
        H = H_prev; miss += 1
    elif H is not None: miss = 0; hits += 1
    if H is not None:
        warped = cv2.warpPerspective(santa, H, (f.shape[1], f.shape[0]))
        mask = cv2.warpPerspective(np.full((h0, w0), 255, np.uint8), H, (f.shape[1], f.shape[0]))
        mask = cv2.erode(mask, np.ones((3, 3), np.uint8))
        f = np.where(mask[..., None] > 0, warped, f)
    H_prev = H if H is not None else None if miss >= 3 else H_prev
    vw.write(f)
vw.release(); print("frames", len(frames), "tracked", hits)
