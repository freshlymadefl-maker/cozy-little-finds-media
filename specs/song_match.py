import glob,subprocess,itertools,numpy as np
def feat(f):
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","11025","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)/32768
    n,h=2048,512; w=np.hanning(n); X=np.abs(np.array([np.fft.rfft(a[i:i+n]*w) for i in range(0,len(a)-n,h)]))
    b=np.unique(np.geomspace(20,900,49).astype(int)); M=np.log(1e-3+np.array([X[:,b[i]:b[i+1]].mean(1) for i in range(len(b)-1)]).T)
    M=np.diff(M,axis=0); return len(a)/11025,M-M.mean(0)
F={f:feat(f) for f in glob.glob("*.m4a")}
def best(A,B):
    r=0
    if len(A)>len(B): A,B=B,A
    L=min(len(A),int(6*11025/512))
    for s0 in range(0,len(A)-L+1,max(1,L//2)):
        a=A[s0:s0+L]; na=np.linalg.norm(a)
        for o in range(0,len(B)-L+1):
            b=B[o:o+L]; r=max(r,(a*b).sum()/(na*np.linalg.norm(b)+1e-9))
    return r
for f in sorted(F): print(f,round(F[f][0],1),end="; ")
print()
for x,y in itertools.combinations(sorted(F),2):
    if x.split("_")[0].split(".")[0]==y.split("_")[0].split(".")[0]: print("SAME?",x,y,round(best(F[x][1],F[y][1]),2))
print("baseline different songs:",round(best(F["golden.m4a"][1],F["bitter.m4a"][1]),2),round(best(F["oui.m4a"][1],F["nushooz.m4a"][1]),2))
