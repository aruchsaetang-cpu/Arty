import numpy as np
from PIL import Image, ImageFilter
im=Image.open('orig.jpg').convert('RGB'); W,H=im.size
a=np.asarray(im).astype(np.float32)/255
# exposure + gamma lift (bright, airy)
a=np.clip(a*1.12,0,1)**0.90
# neutral/cool-clean white balance (remove yellow cast)
a*=np.array([0.98,1.0,1.06],np.float32)
# soft top-light, very light vignette
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); xx/=W; yy/=H
key=np.exp(-(((xx-0.4)/0.8)**2+((yy-0.2)/0.8)**2)); a*=(0.94+0.14*key)[...,None]
r=np.sqrt(((xx-0.5)/0.8)**2+((yy-0.5)/0.8)**2); a*=(1-0.12*np.clip(r-0.45,0,1))[...,None]
# gentle contrast, keep highlights
a=np.clip(a,0,1); a=a*0.65+(a*a*(3-2*a))*0.35
# fresh vibrance
g=a.mean(2,keepdims=True); sat=np.abs(a-g).max(2,keepdims=True); a=g+(a-g)*(1+0.30*(1-sat*2).clip(0,1))
# soft glow
hi=np.clip((a.mean(2)-0.7)/0.3,0,1)
b=np.asarray(Image.fromarray((hi*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30))).astype(np.float32)/255
a=1-(1-a)*(1-0.18*b[...,None])
out=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=2,percent=45,threshold=2))
out.save('pokemon_fresh2.jpg',quality=95)
