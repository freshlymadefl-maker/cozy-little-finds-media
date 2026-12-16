"""Dec 15 2026 owner CapCut uploads: elf dance (explicit song OK'd for this one only) + 'I don't know how it's gonna go' (2027).
Reuses make_capcut_batch helpers. Template audio kept, NO IG music."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_capcut_batch as B

def elf_moved():
    key = "elf_moved"
    ins = [B.T("636ab6f0"), B.L(B.bg("room.jpg")), B.L(B.top(key, "me at 11:58pm when I<br>remember to move the elf", 54, 285, True))]
    # softer key (his coat is dark green), morphological opening on alpha removes the thin moving CapCut watermark text,
    # elf scaled to 88% and anchored at the bottom so his hat sits under our text
    fc = (f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{B.CROP},fps=30,format=rgba,chromakey=0x00FE42:0.16:0.06,despill=type=green,split[c][a];"
          f"[a]alphaextract,erosion,erosion,erosion,dilation,dilation,dilation[m];[c][m]alphamerge,scale=950:-2[k];"
          f"[b][k]overlay=(W-w)/2:H-h:shortest=1[v];[v][2:v]overlay=0:0")
    B.run(key, ins, fc, 12.2, 3.0)

def gonna_go():
    key = "gonna_go_2027"
    ins = [B.T("bc9cde74"), B.L(B.bg("b_presents.jpg")), B.L(B.top(key, "me walking into 2027 with zero plan and a full Amazon cart", 62, 290))]
    fc = (f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{B.CROP},fps=30,chromakey=0x00FC0D:0.28:0.08[k];"
          f"[b][k]overlay=0:0:shortest=1[v];[v][2:v]overlay=0:0")
    B.run(key, ins, fc, 7.4, 2.0)

if __name__ == "__main__":
    for n in (sys.argv[1:] or ["elf_moved", "gonna_go"]): globals()[n]()
