import sys,glob,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("base",device="cpu",compute_type="int8")
sys.stdout.reconfigure(encoding="utf-8")
for f in sorted(glob.glob("*.m4a")):
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    s,i=m.transcribe(a); r=[np.sqrt((a[k*16000:(k+1)*16000]**2).mean()) for k in range(len(a)//16000)]
    sp=np.abs(np.fft.rfft(a[:16000*20]))**2; fr=np.fft.rfftfreq(len(a[:16000*20]),1/16000)
    print(f, round(len(a)/16000,1),"s lang",i.language,"| loudness/s min %.3f max %.3f"%(min(r),max(r)),"| bass share %.2f"%(sp[(fr>30)&(fr<200)].sum()/sp.sum()),"|"," / ".join(f"[{x.start:.0f}] {x.text.strip()}" for x in s)[:450])
