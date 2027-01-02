"""HEALTH closing text card: "Listen to understand, not just to reply." (2.4 s) on the last shot, same engine as the intro.
  python3 shorts/health/close.py [--stills 10,40] -> out/close.mp4 (silent; audio from the mix)"""
import math, os, sys, subprocess
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,HERE+"/../gatsby")
import title2d as T2
T2.SRC=HERE+"/../../local_refs/health/proxy/IMG_8395.mov"
TOP=np.array([0.97,0.99,1.0],np.float32); BOT=np.array([0.62,0.86,0.95],np.float32)
N=72
LINES=[("LISTEN TO UNDERSTAND,",600,76,0.16,-52,0),("NOT JUST TO REPLY.",600,76,0.16,52,0)]
def main():
    stills=[int(s) for s in sys.argv[sys.argv.index("--stills")+1].split(",")] if "--stills" in sys.argv else None
    out=HERE+"/out"; bg=T2.read_bg(8.70,N/30/4+0.3,N,slow=4.0); lock=T2.Lockup(LINES,levels=(1.25,2.0)); dust=T2.Dust(120,seed=4)
    enc=None
    if not stills:
        enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-an","-c:v","libx264","-preset","medium","-crf","13","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out+"/close.mp4"],stdin=subprocess.PIPE)
    for f in (stills or range(1,N+1)):
        k=(f-1)/(N-1)
        dim=0.62+(1-0.62)*0   # picture dims quickly under the text
        d=float(T2.sm(f/8.0)); x=bg[f-1].astype(np.float32)/255
        from PIL import Image as I
        sm=I.fromarray(bg[f-1]).resize((T2.W//16,T2.H//16),I.BILINEAR); bl=np.asarray(sm.resize((T2.W,T2.H),I.BICUBIC)).astype(np.float32)/255
        x=(x*(1-d)+bl*d)*(1-0.5*d)*T2.VIG*(1-0.25*d)+x*0*0
        x=x+T2.shafts_layer(f,color=(0.8,0.95,1.0))*0.07*d+dust.layer(f)*0.05*d
        s=0.94+0.06*float(T2.sm(f/20.0))+0.03*k
        a=lock.render(s)*float(T2.sm((f-3)/10.0))
        cy=T2.H/2; g=np.clip((T2._yy[:,:1]-(cy-110*s))/(220*s),0,1)[...,None]
        col=np.broadcast_to(TOP*(1-g)+BOT*g,(T2.H,T2.W,3))
        x=x*(1-a[...,None])+col*a[...,None]+T2.glow(a,0.25,(0.6,0.85,1.0))
        gain=1.0-float(T2.sm((f-(N-12))/12.0))
        rgb=T2.finish(x,max(gain,0.0))
        if stills:
            os.makedirs(out+"/stills",exist_ok=True); Image.fromarray(rgb).save(out+f"/stills/close_f{f:04d}.png")
        else: enc.stdin.write(rgb.tobytes())
    if enc: enc.stdin.close(); enc.wait(); print("wrote close.mp4",enc.returncode)
if __name__=="__main__": main()
