"""iPhone HLG (BT.2020) -> regular video (BT.709) as a 3D LUT. Not a grade: a proper HDR conversion.
Owner Dec 28 2026: picked the rich look (hable, option 2) but white clothes looked dirty, so near-neutral highlights roll to clean white."""
import numpy as np, sys
def hable(x):
    f=lambda v:((v*(.15*v+.05)+.004)/(v*(.15*v+.5)+.06))-.02/.3
    return f(x)/f(4.9)
def make(path, white=1.0, clean=1.0, chan=0.35, n=33):
    g=np.linspace(0,1,n); b,gr,r=np.meshgrid(g,g,g,indexing="ij"); e=np.stack([r,gr,b],-1).reshape(-1,3)
    a,bb,c=.17883277,.28466892,.55991073
    s=np.where(e<=.5,e*e/3,(np.exp((e-c)/a)+bb)/12)
    Y=(s@[.2627,.678,.0593])[:,None]; lin=1000*s*np.maximum(Y,1e-6)**.2/203
    M=np.array([[1.6605,-.5876,-.0728],[-.1246,1.1329,-.0083],[-.0182,-.1006,1.1187]]); x=np.maximum(lin@M.T,0)
    m=x.max(1,keepdims=True); hue=x*(hable(m)/np.maximum(m,1e-6))      # keeps color (option 2)
    y=(1-chan)*hue+chan*hable(x)                                       # softens the orange skin
    L=(y@[.2126,.7152,.0722])[:,None]; mx=y.max(1,keepdims=True); sat=(mx-y.min(1,keepdims=True))/np.maximum(mx,1e-6)
    ss=lambda v,p,q:(lambda t:t*t*(3-2*t))(np.clip((v-p)/(q-p),0,1))
    w=ss(L,.38,.72)*(1-ss(sat,.22,.5))*clean                           # only bright AND nearly white
    y=y+(L-y)*w*.85; y=y*(1+(white-1)*ss(L,.3,.8))
    y=np.clip(y,0,1); o=np.where(y<.018,4.5*y,1.099*y**.45-.099)
    with open(path,"w") as f:
        f.write(f"LUT_3D_SIZE {n}\n"); f.writelines("%.6f %.6f %.6f\n"%tuple(v) for v in o)
if __name__=="__main__":
    make(sys.argv[1]+"/l1.cube",1.0,1.0); make(sys.argv[1]+"/l2.cube",1.25,1.0); make(sys.argv[1]+"/l3.cube",1.45,1.0,.5)
