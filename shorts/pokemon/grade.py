import numpy as np
from PIL import Image, ImageFilter
im=Image.open('orig.jpg').convert('RGB'); W,H=im.size
a=np.asarray(im).astype(np.float32)/255
# recover: gentle shadow lift / highlight compress
l=a.mean(2,keepdims=True)
a=a+0.10*(1-l)**2*(1-a)-0.06*np.clip(l-0.75,0,1)*4*a
# directional key light from top-left (soft), falloff to bottom-right
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); xx/=W; yy/=H
key=np.exp(-(((xx-0.30)/0.55)**2+((yy-0.15)/0.60)**2))
a*= (0.78+0.38*key)[...,None]*np.array([1.04,1.0,0.94],np.float32)  # warm key
# vignette
r=np.sqrt(((xx-0.5)/0.75)**2+((yy-0.48)/0.75)**2); a*=(1-0.40*np.clip(r-0.35,0,1)**1.6)[...,None]
# filmic S-curve
a=np.clip(a,0,1); a=a*a*(3-2*a)*0.55+a*0.45
a=np.clip((a-0.03)/0.95,0,1)
# teal shadows / warm highlights split-tone
l=a.mean(2,keepdims=True)
a+= (1-l)**2*np.array([-0.03,0.01,0.05],np.float32)*1.2 + l**2*np.array([0.04,0.015,-0.03],np.float32)
# vibrance (protect already saturated)
g=a.mean(2,keepdims=True); sat=np.abs(a-g).max(2,keepdims=True); a=g+(a-g)*(1+0.28*(1-sat*2).clip(0,1))
a=np.clip(a,0,1)
# highlight bloom
hi=np.clip((a.mean(2)-0.62)/0.38,0,1)
b=np.asarray(Image.fromarray((hi*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(np.float32)/255
a=1-(1-a)*(1-0.20*b[...,None]*np.array([1.0,0.92,0.8],np.float32))
# table: slight darken + soften depth (product pops); mask = products are saturated/bright -> keep; wood = low sat warm
out=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
out=out.filter(ImageFilter.UnsharpMask(radius=2,percent=45,threshold=2))
out.save('pokemon_cinematic.jpg',quality=95)
# before/after
s=Image.new('RGB',(2000,1000)); s.paste(im.resize((1000,750)).crop((0,0,1000,750)),(0,0)); s.paste(out.resize((1000,750)),(1000,0)); s.crop((0,0,2000,750)).save('before_after.jpg',quality=88)
