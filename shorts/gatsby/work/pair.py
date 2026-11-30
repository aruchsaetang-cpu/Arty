import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
cands=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[1]; W,H=400,225
fr=sorted({j for i in cands for j in (i-2,i-1,i)})
expr='+'.join(f'eq(n\\,{j})' for j in fr)
raw=subprocess.run(['ffmpeg','-v','error','-threads','2','-i','../../local_refs/gatsby/gatsby_src.mov','-an','-vf',f"select='{expr}',scale={W}:{H}",'-vsync','0','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); M=dict(zip(fr,A))
S=Image.new('RGB',(4*W,len(cands)*H)); d=ImageDraw.Draw(S)
for r,i in enumerate(cands):
    a,b,c=M[i-2].astype(int),M[i-1].astype(int),M[i].astype(int)
    S.paste(Image.fromarray(M[i-1]),(0,r*H)); S.paste(Image.fromarray(M[i]),(W,r*H))
    S.paste(Image.fromarray(np.clip(abs(b-a)*4,0,255).astype(np.uint8)),(2*W,r*H))
    S.paste(Image.fromarray(np.clip(abs(c-b)*4,0,255).astype(np.uint8)),(3*W,r*H))
    d.text((4,r*H+4),f'{i-1}|{i}  diff(prev) | diff(cut)',fill=(255,255,0))
S.save(out)
