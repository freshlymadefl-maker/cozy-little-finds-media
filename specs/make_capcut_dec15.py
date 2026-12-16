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
    ST = r"C:\Users\18134\OneDrive\Desktop\Claude\Cozy Little Finds\amzvid\stock\xmas\8114934.mp4"
    ins = [B.T("bc9cde74"), ["-stream_loop", "-1", "-ss", "0", "-i", ST], B.L(B.top(key, "me reading my 2027<br>resolutions out loud", 58, 285, True))]
    # 720x1178 source: scale to width, pad the green to 9:16, clean key + alpha opening for the watermark text
    fc = (f"[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=-0.04[b];[0:v]scale=1080:-2,crop=1080:ih-230:0:45,pad=1080:1920:0:oh-ih:color=0x00FC0D,fps=30,format=rgba,"
          f"chromakey=0x00FC0D:0.20:0.06,despill=type=green,split[c][a];[a]alphaextract,erosion,erosion,erosion,dilation,dilation,dilation[m];"
          f"[c][m]alphamerge[k];[b][k]overlay=0:0:shortest=1[v];[v][2:v]overlay=0:0")
    B.run(key, ins, fc, 7.4, 2.0)

def elf_wrapped():
    key = "elf_wrapped"
    ins = [B.T("c2e185e7"), B.L(B.bg("b_presents2.jpg")), B.L(B.top(key, "me when the last present<br>is finally wrapped", 58, 285, True))]
    fc = (f"[1:v]scale=1080:1920,setsar=1[b];[0:v]{B.CROP},fps=30,format=rgba,chromakey=0x00FE42:0.13:0.05,split[c][a];"
          f"[a]alphaextract,erosion,erosion,erosion,dilation,dilation,dilation[m];[c][m]alphamerge[k];"
          f"[b][k]overlay=0:0:shortest=1[v];[v][2:v]overlay=0:0")
    B.run(key, ins, fc, 15.6, 3.5)

if __name__ == "__main__":
    for n in (sys.argv[1:] or ["elf_moved", "gonna_go"]): globals()[n]()
