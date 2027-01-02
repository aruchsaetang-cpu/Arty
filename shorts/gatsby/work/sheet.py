import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
cands=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[1]
W,H=256,144
fr=sorted({j for i in cands for j in (i-2,i-1,i,i+1) if 0<=j<4721})
expr='+'.join(f'eq(n\\,{j})' for j in fr)
raw=subprocess.run(['ffmpeg','-v','error','-threads','2','-i','../../local_refs/gatsby/gatsby_src.mov','-an','-vf',f"select='{expr}',scale={W}:{H}",'-vsync','0','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); M=dict(zip(fr,A))
S=Image.new('RGB',(4*W+30,len(cands)*(H+4)),(30,30,30)); d=ImageDraw.Draw(S)
for r,i in enumerate(cands):
    for c,j in enumerate((i-2,i-1,i,i+1)):
        if j in M: S.paste(Image.fromarray(M[j]),(30+c*W,r*(H+4)))
        d.text((32+c*W,r*(H+4)+2),f'{j} {j/30:.2f}',fill=(255,255,0) if j==i else (255,255,255))
    d.text((2,r*(H+4)+60),str(r),fill=(255,255,255))
S.save(out)
