import re, subprocess, numpy as np
L=open('work/scdet.txt').read().split('frame:')[1:]
sc=np.array([float(re.search(r'lavfi.scd.score=([\d.]+)',b).group(1)) for b in L])
W,H=160,90
raw=subprocess.run(['ffmpeg','-v','error','-threads','2','-i','../../local_refs/gatsby/gatsby_src.mov','-an','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)
np.save('work/small_frames.npy',F.astype(np.uint8))
n=len(F); print(n, len(sc))
def hist(f):
    h=[np.histogram(f[...,c],bins=16,range=(0,256))[0] for c in range(3)]; h=np.concatenate(h).astype(np.float32); return h/h.sum()
Hs=np.array([hist(f) for f in F])
hd=np.r_[0,0.5*np.abs(np.diff(Hs,axis=0)).sum(1)]
pd=np.r_[0,np.abs(np.diff(F,axis=0)).mean((1,2,3))]
np.save('work/cutfeat.npy',np.stack([sc,hd,pd]))
# ratio to local median of pixel diff
from numpy.lib.stride_tricks import sliding_window_view
pad=np.pad(pd,5,mode='edge'); med=np.median(sliding_window_view(pad,11),axis=1)
rat=pd/(med+1)
order=np.argsort(-sc)[:40]
for i in sorted(order): print(f'{i:5d} t={i/30:7.3f} sc={sc[i]:6.2f} hd={hd[i]:.3f} pd={pd[i]:6.2f} rat={rat[i]:5.2f}')
print('--- by hist diff top')
for i in sorted(np.argsort(-hd)[:30]): print(f'{i:5d} t={i/30:7.3f} sc={sc[i]:6.2f} hd={hd[i]:.3f} pd={pd[i]:6.2f} rat={rat[i]:5.2f}')
