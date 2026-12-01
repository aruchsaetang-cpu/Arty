"""HEALTH outro: THE END, warm hopeful palette, same engine as shorts/gatsby/outro.py (title2d reused).
  python3 shorts/health/outro.py [--stills 30,60] -> out/outro.mp4 (needs out/outro.wav from sfx_h.py)"""
import math, os, sys, time
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,HERE+"/../gatsby")
import title2d as T2
from timing_h import OUTRO as T
T2.SRC=HERE+"/../../local_refs/health/proxy/IMG_8395.mov"
T2.CHAMP_TOP=np.array([1.0,0.97,0.88],np.float32); T2.CHAMP_BOT=np.array([1.0,0.72,0.40],np.float32)
BG_START,SLOW=6.3,2.0
LINE=[("THE END",300,92,0.62,0,0)]
def gain(f):
    if f>=T["FADE1"]: return 0.0
    return float(T2.sm(f/30.0))*(1-float(T2.sm((f-T["FADE0"])/(T["FADE1"]-T["FADE0"]))))
def main():
    stills=[int(s) for s in sys.argv[sys.argv.index("--stills")+1].split(",")] if "--stills" in sys.argv else None
    out=HERE+"/out"; os.makedirs(out,exist_ok=True); t0=time.time()
    bg=T2.read_bg(BG_START,T["N"]/30/SLOW+0.2,T["N"],slow=SLOW); lock=T2.Lockup(LINE,levels=(1.25,2.0)); dust=T2.Dust(140,seed=9)
    enc=None if stills else T2.encoder(out+"/outro.mp4",out+"/outro.wav")
    for f in (stills or range(1,T["N"]+1)):
        g=gain(f)
        if g<=0 and not stills: enc.stdin.write(np.zeros((T2.H,T2.W,3),np.uint8).tobytes()); continue
        k=(f-1)/(T["N"]-1)
        x=T2.grade_black(bg[f-1],1.04+0.08*k,level=0.42,desat=0.55)
        dof=float(T2.sm((f-T["HIT"])/(T["FOCUS1"]-T["HIT"])))*1.0
        if dof>0:
            sm=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).resize((T2.W//16,T2.H//16),Image.BILINEAR)
            bl=np.asarray(sm.resize((T2.W,T2.H),Image.BICUBIC)).astype(np.float32)/255
            x=(x*(1-dof)+bl*dof)*(1-0.25*dof)
        flash=math.exp(-(f-T["HIT"])/9.0) if f>=T["HIT"] else 0.0
        pre=float(T2.sm((f-T["REVEAL0"])/(T["HIT"]-T["REVEAL0"]))) if f<T["HIT"] else 1.0
        x=x+T2.shafts_layer(f,src=(0.3,-0.3),color=(1.0,0.88,0.65))*(0.09+0.22*flash+0.12*pre*(f<T["HIT"]))
        x=x+dust.layer(f,zoom_px=0.04*k)*0.06
        if f>=T["REVEAL0"]:
            s=0.955+0.075*T2.sm(k*1.1); a=lock.render(s)
            rf=1-float(T2.sm((f-T["HIT"]+3)/(T["FOCUS1"]-T["HIT"]+3)))
            if rf>0.01:
                a=gaussian_filter(a[::2,::2],1+14*rf); a=np.kron(a,np.ones((2,2),np.float32))[:T2.H,:T2.W]
            a=a*float(T2.sm((f-T["REVEAL0"])/(T["HIT"]+12-T["REVEAL0"])))
            sheen=None
            if T["FOCUS1"]<=f<=T["FOCUS1"]+45:
                pos=-500+(T2.W+1000)*(f-T["FOCUS1"])/45; sheen=np.exp(-((T2._xx+T2._yy*0.45-pos)/80)**2)*1.0
            col=T2.gold(a,T2.H/2,92*s,sheen)
            x=x*(1-a[...,None])+col*a[...,None]
            x=x+T2.glow(a,0.3+1.0*flash+0.5*pre*(f<T["HIT"]))
        rgb=T2.finish(x,g)
        if stills:
            os.makedirs(out+"/stills",exist_ok=True); Image.fromarray(rgb).save(out+f"/stills/outro_f{f:04d}.png")
        else: enc.stdin.write(rgb.tobytes())
        print("frame",f,flush=True)
    if enc: enc.stdin.close(); enc.wait(); print("wrote outro.mp4",enc.returncode,f"{time.time()-t0:.0f}s")
if __name__=="__main__": main()
