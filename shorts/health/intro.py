"""HEALTH intro: same 2D engine/technique as shorts/gatsby/intro.py (title2d.py reused, palette overridden):
dark-graded footage shot -> title cut in huge -> fast zoom-out with sub-frame motion blur -> glow/sheen -> dip to black.
  python3 shorts/health/intro.py [--stills 30,50]  -> out/intro.mp4 (needs out/intro.wav from sfx_h.py)"""
import math, os, sys, time
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,HERE+"/../gatsby")
import title2d as T2
from timing_h import INTRO as T
T2.SRC=HERE+"/../../local_refs/health/proxy/IMG_8403.mov"
T2.CHAMP_TOP=np.array([0.97,0.99,1.0],np.float32); T2.CHAMP_BOT=np.array([0.62,0.86,0.95],np.float32)   # ice white -> sky
COR_TOP=np.array([1.0,0.62,0.50],np.float32); COR_BOT=np.array([0.30,0.82,0.78],np.float32)           # ego coral -> empathy teal
BG_START=1.5
L1=[("BEING RIGHT",600,150,0.28,-80,0),("DOESN'T MEAN YOU'RE RIGHT",400,64,0.2,38,0)]
L2=[("EGO  vs  EMPATHY",600,40,0.5,150,120)]
def scale(f):
    s_hit,s_z0,s_over=4.6,4.0,0.955
    if f<=T["ZOOM0"]: return s_hit+(s_z0-s_hit)*(f-T["HIT"])/(T["ZOOM0"]-T["HIT"])
    if f<=T["LAND"]:
        x=(f-T["ZOOM0"])/(T["LAND"]-T["ZOOM0"]); e=1-(1-x)**4
        return math.exp(math.log(s_z0)+(math.log(s_over)-math.log(s_z0))*e)
    if f<=T["SETTLE"]:
        x=(f-T["LAND"])/(T["SETTLE"]-T["LAND"]); x=x*x*x*(x*(6*x-15)+10); return s_over+(1-s_over)*x
    return 1+0.04*((f-T["SETTLE"])/(T["N"]-T["SETTLE"]))
def offset(f):
    if f<=T["ZOOM0"]: return (-120.0-20*(f-T["HIT"])/(T["ZOOM0"]-T["HIT"]),14.0)
    x=min(1,(f-T["ZOOM0"])/(T["LAND"]-T["ZOOM0"]+3)); e=1-(1-x)**3
    return (-140.0*(1-e),14.0*(1-e))
def gain(f):
    if f<T["BG_IN"] or f>=T["FADE1"]: return 0.0
    up=float(T2.sm((f-T["BG_IN"]+1)/(T["BG_FULL"]-T["BG_IN"]+1))); dn=1-float(T2.sm((f-T["FADE0"])/(T["FADE1"]-T["FADE0"])))
    return up*dn
def gradient(a,top,bot,cy,cap):
    g=np.clip((T2._yy[:,:1]-(cy-cap))/(2*cap),0,1)[...,None]
    return np.broadcast_to(top*(1-g)+bot*g,(T2.H,T2.W,3))
def main():
    stills=[int(s) for s in sys.argv[sys.argv.index("--stills")+1].split(",")] if "--stills" in sys.argv else None
    out=HERE+"/out"; os.makedirs(out,exist_ok=True); t0=time.time()
    bg=T2.read_bg(BG_START,T["N"]/30+0.2,T["N"]); l1,l2=T2.Lockup(L1),T2.Lockup(L2); dust=T2.Dust(150)
    enc=None if stills else T2.encoder(out+"/intro.mp4",out+"/intro.wav")
    for f in (stills or range(1,T["N"]+1)):
        g=gain(f)
        if g<=0 and not stills: enc.stdin.write(np.zeros((T2.H,T2.W,3),np.uint8).tobytes()); continue
        k=(f-1)/(T["N"]-1)
        x=T2.grade_black(bg[f-1],1.0+0.06*k,level=0.55,desat=0.6)
        on=f>=T["HIT"]
        if on:
            dof=min(1.0,(f-T["HIT"])/6)*0.7
            sm=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).resize((T2.W//6,T2.H//6),Image.BILINEAR)
            bl=np.asarray(sm.resize((T2.W,T2.H),Image.BICUBIC)).astype(np.float32)/255
            x=(x*(1-dof)+bl*dof)*0.8
        flash=math.exp(-(f-T["HIT"])/3.5) if on else 0.0
        x=x+T2.shafts_layer(f,color=(0.8,0.95,1.0))*(0.08+0.10*flash)*min(1,g*1.4)
        x=x+dust.layer(f,zoom_px=0.05*((scale(f) if on else 4.0)-1))*0.05
        if on:
            nsub=24 if T["ZOOM0"]-1<=f<=T["LAND"]+1 else (4 if f<T["SETTLE"] else 1)
            a1=T2.blur_alpha(l1,scale,f,nsub,offset)
            s2=lambda ff:1+(scale(ff)-1)*1.25
            a2=T2.blur_alpha(l2,s2,f,nsub,offset)
            s=scale(f); cy=T2.H/2+(offset(f)[1]-80)*s
            sheen=None
            if f>=T["SETTLE"]-2:
                pos=-600+(T2.W+1200)*(f-T["SETTLE"]+2)/34
                sheen=np.exp(-((T2._xx+T2._yy*0.45-pos)/70)**2)
            a1=np.clip(a1,0,1); a2=np.clip(a2,0,1)
            c1=gradient(a1,T2.CHAMP_TOP,T2.CHAMP_BOT,cy,150*s)
            if sheen is not None: c1=c1*(1+sheen[...,None]*np.array([0.3,0.3,0.3],np.float32))
            x=x*(1-a1[...,None])+c1*a1[...,None]
            c2=np.broadcast_to(COR_TOP*0+np.where(T2._xx[...,None]<T2.W/2,COR_TOP,COR_BOT),(T2.H,T2.W,3))
            x=x*(1-a2[...,None])+c2*a2[...,None]
            x=x+T2.glow(a1,0.22+0.3*flash,(0.6,0.85,1.0))+T2.glow(a2,0.25,(1.0,0.75,0.6))
        rgb=T2.finish(x,g)
        if stills:
            os.makedirs(out+"/stills",exist_ok=True); Image.fromarray(rgb).save(out+f"/stills/intro_f{f:04d}.png")
        else: enc.stdin.write(rgb.tobytes())
        print("frame",f,flush=True)
    if enc: enc.stdin.close(); enc.wait(); print("wrote intro.mp4",enc.returncode,f"{time.time()-t0:.0f}s")
if __name__=="__main__": main()
