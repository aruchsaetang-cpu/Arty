"""2D motion graphics for HEALTH (numpy + Pillow; alpha PNG sequences, composited with ffmpeg).
Glass cards / lower-thirds with vector icons, easing, glow, particles and sub-frame motion blur.
Frame size = card bounding box (+margin); overlay x,y given in the manifest."""
import math, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=HERE+"/../gatsby/fonts/InterDisplay-Black.otf"
SS=2
def F(sz): return ImageFont.truetype(FONT,int(sz*SS))
NAVY=(11,22,46); ICE=(238,247,255)
COL=dict(coral=(255,112,92),teal=(54,208,184),blue=(128,164,255),gold=(255,206,96),sky=(120,205,255))
def eo_back(x,s=1.7):
    x=min(1,max(0,x)); c=s+1; return 1+c*(x-1)**3+s*(x-1)**2
def eo_cubic(x): x=min(1,max(0,x)); return 1-(1-x)**3
def ei_cubic(x): x=min(1,max(0,x)); return x**3

# ---------------- icons (drawn in a 100x100 box, cx,cy centre, returns on ImageDraw d at supersampled coords)
def icon(d,kind,cx,cy,r,col,lw):
    k=r/50.0*SS; cx*=SS; cy*=SS; w=int(lw*SS); C=col+(255,)
    def P(x,y): return (cx+x*k,cy+y*k)
    if kind in("bubble","bubble_dots","bubble_bang"):
        d.rounded_rectangle([P(-46,-36),P(46,22)],radius=22*k,outline=C,width=w)
        d.polygon([P(-20,20),P(-30,44),P(2,20)],fill=C)
        if kind=="bubble_dots":
            for i in(-22,0,22): d.ellipse([P(i-6,-14),P(i+6,-2)],fill=C)
        if kind=="bubble_bang":
            d.rounded_rectangle([P(-4,-26),P(4,2)],radius=3*k,fill=C); d.ellipse([P(-5,8),P(5,18)],fill=C)
    elif kind=="heart":
        pts=[]
        for i in range(120):
            t=i/120*2*math.pi; x=16*math.sin(t)**3; y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
            pts.append(P(x*2.6,y*2.6+2))
        d.polygon(pts,outline=C,fill=None,width=w) if False else d.line(pts+[pts[0]],fill=C,width=w,joint="curve")
    elif kind=="ear":
        d.arc([P(-30,-46),P(34,18)],start=150,end=395,fill=C,width=w)
        d.arc([P(-16,-30),P(20,6)],start=170,end=380,fill=C,width=w)
        d.arc([P(-4,-14),P(10,0)],start=150,end=330,fill=C,width=w)
        d.line([P(10,-2),P(10,18)],fill=C,width=w); d.arc([P(-22,2),P(10,34)],start=-10,end=140,fill=C,width=w)
        d.arc([P(-18,-14),P(2,30)],start=100,end=200,fill=C,width=w)
        for i,a in enumerate((0.0,1.0)):   # sound waves
            d.arc([P(34+i*10,-14-i*8),P(54+i*10,6+i*8)],start=-50,end=50,fill=C,width=max(1,w-1))
    elif kind=="scales":
        d.line([P(0,-40),P(0,34)],fill=C,width=w); d.line([P(-22,38),P(22,38)],fill=C,width=w)
        d.line([P(-40,-26),P(40,-26)],fill=C,width=w)
        for s in(-1,1):
            d.line([P(s*40,-26),P(s*52,6)],fill=C,width=max(1,w-1)); d.line([P(s*40,-26),P(s*28,6)],fill=C,width=max(1,w-1))
            d.arc([P(s*40-14*1.0-2,-4),P(s*40+14+2,16)],start=0,end=180,fill=C,width=w)
        d.ellipse([P(-5,-45),P(5,-35)],fill=C)
    elif kind=="check":
        d.line([P(-26,2),P(-8,22),P(28,-22)],fill=C,width=w+1,joint="curve")

def rrect_mask(w,h,r):
    m=Image.new("L",(w*SS,h*SS),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*SS-1,h*SS-1],radius=r*SS,fill=255); return m

def card_layer(spec,lt):
    """Static render of the card body at progress states. spec: dict(title,sub,icon,color,w,h,bullets=[(text,t_on)],style)."""
    w,h=spec["w"],spec["h"]; col=COL[spec["color"]]
    im=Image.new("RGBA",(w*SS,h*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    body=Image.new("RGBA",(w*SS,h*SS),NAVY+(0,)); 
    m=rrect_mask(w,h,spec.get("r",20)); body.putalpha(m.point(lambda v:int(v*0.80)))
    im=Image.alpha_composite(im,body); d=ImageDraw.Draw(im)
    d.rounded_rectangle([1,1,w*SS-2,h*SS-2],radius=spec.get("r",20)*SS,outline=ICE+(70,),width=2*SS)
    # accent bar
    d.rounded_rectangle([0,0,9*SS,h*SS],radius=4*SS,fill=col+(255,))
    ix=22+36 if spec.get("icon") else 26
    if spec.get("icon"): icon(d,spec["icon"],22+38,h/2 if not spec.get("bullets") else 48,34,col,4.0)
    tx=ix+52 if spec.get("icon") else 30
    ty=spec.get("ty",18)
    d.text((tx*SS,ty*SS),spec["title"],font=F(spec.get("tsize",40)),fill=ICE+(255,))
    if spec.get("sub"): d.text((tx*SS,(ty+spec.get("tsize",40)+8)*SS),spec["sub"],font=F(spec.get("ssize",24)),fill=col+(255,))
    return im

def bullet_layer(spec,t):
    w,h=spec["w"],spec["h"]; col=COL[spec["color"]]
    im=Image.new("RGBA",(w*SS,h*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    y0=spec.get("by",100)
    for i,(txt,ton) in enumerate(spec.get("bullets",[])):
        p=eo_back((t-ton)/0.28,1.4)
        if t<ton: continue
        y=y0+i*46; off=(1-p)*30
        a=int(255*min(1,(t-ton)/0.15))
        d.ellipse([(40-off)*SS,(y+6)*SS,(66-off)*SS,(y+32)*SS],fill=col+(a,)); icon(d,"check",53-off,y+19,9,NAVY,3.2) if False else None
        d.line([((46-off)*SS,(y+19)*SS),((51-off)*SS,(y+25)*SS),((60-off)*SS,(y+13)*SS)],fill=NAVY+(a,),width=3*SS)
        d.text(((80-off)*SS,y*SS),txt,font=F(30),fill=ICE+(a,))
    return im

def render_item(item,outdir,fps=30,seed=1):
    """item: dict(id,start,dur,x,y,spec,anim='slide_left'|'pop'|'rise'). Writes outdir/id/%04d.png, returns manifest entry."""
    spec=item["spec"]; w,h=spec["w"],spec["h"]; M=70                      # margin for glow/particles
    n=int(round(item["dur"]*fps)); od=os.path.join(outdir,item["id"]); os.makedirs(od,exist_ok=True)
    base=card_layer(spec,0); rng=np.random.default_rng(seed); col=COL[spec["color"]]
    IN,OUT=0.38,0.28; tin=0.0
    parts=[(rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(0.4,1.0),rng.uniform(2,5)) for _ in range(14)]
    W,H=w+2*M,h+2*M; sx=spec.get("side","left")
    for f in range(n):
        acc=np.zeros((H,W,4),np.float32); nsub=6
        for s in range(nsub):
            t=(f+s/nsub*0.5)/fps
            pin=eo_back(t/IN,1.6) if spec.get("anim","slide")!="rise" else eo_cubic(t/IN)
            pout=ei_cubic((t-(item["dur"]-OUT))/OUT)
            op=min(1,t/0.12)*(1-pout)
            kx=(1-pin)*(-1 if sx=="left" else 1)*160 - pout*(-1 if sx=="left" else 1)*70
            ky=(1-eo_cubic(t/IN))*30 if spec.get("anim")=="rise" else 0
            sc=1.0 if spec.get("anim","slide")=="slide" else 0.82+0.18*pin
            layer=Image.new("RGBA",(W*SS,H*SS),(0,0,0,0))
            c=base.copy()
            if spec.get("bullets"): c=Image.alpha_composite(c,bullet_layer(spec,t))
            if sc!=1.0: c=c.resize((int(c.width*sc),int(c.height*sc)),Image.BICUBIC)
            px=int((M+kx)*SS+(w*SS-c.width)/2); py=int((M+ky)*SS+(h*SS-c.height)/2)
            # glow
            g=Image.new("RGBA",(W*SS,H*SS),(0,0,0,0)); gd=ImageDraw.Draw(g)
            ga=int(110*op*(0.55+0.45*math.exp(-t*3)))
            gd.rounded_rectangle([px,py,px+c.width,py+c.height],radius=22*SS,fill=col+(ga,))
            g=g.filter(ImageFilter.GaussianBlur(16*SS)); layer=Image.alpha_composite(layer,g)
            layer.alpha_composite(c,(px,py))
            # particles burst at entrance
            if t<0.6:
                pd=ImageDraw.Draw(layer)
                for (dx,dy,sp,rad) in parts:
                    tt=t; dist=eo_cubic(tt/0.6)*60*sp; a=int(220*(1-tt/0.6)*op)
                    cx=px+(c.width/2+dx*(w/2+dist))*1.0; cy=py+(c.height/2+dy*(h/2+dist))
                    pd.ellipse([cx-rad*SS,cy-rad*SS,cx+rad*SS,cy+rad*SS],fill=col+(max(0,a),))
            lay=np.asarray(layer.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
            lay[...,:3]*=lay[...,3:4]; acc+=lay*op if False else lay*(op if True else 1)
        acc/=nsub
        a=acc[...,3:4]; rgb=np.where(a>1e-4,acc[...,:3]/np.maximum(a,1e-4),0)
        out=np.concatenate([rgb,a],-1); Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8),"RGBA").save(f"{od}/{f+1:04d}.png",compress_level=1)
    return dict(id=item["id"],start=item["start"],dur=n/fps,x=int(item["x"]-M),y=int(item["y"]-M),dir=od,w=W,h=H,n=n)
