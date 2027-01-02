import numpy as np
F=np.load('work/small_frames.npy').astype(np.float32).mean(3)  # 90x160 gray
def shift_res(a,b):
    A=np.fft.fft2(a-a.mean()); B=np.fft.fft2(b-b.mean()); R=A*np.conj(B); R/=abs(R)+1e-6
    r=np.fft.ifft2(R).real; dy,dx=np.unravel_index(r.argmax(),r.shape)
    dy=dy-90 if dy>45 else dy; dx=dx-160 if dx>80 else dx
    bs=np.roll(np.roll(b,dy,0),dx,1); m=8
    return abs(a[m:-m,m:-m]-bs[m:-m,m:-m]).mean(),(dy,dx)
res=np.zeros(len(F)); sh=[(0,0)]
for i in range(1,len(F)):
    res[i],s=shift_res(F[i],F[i-1]); sh.append(s)
np.save('work/resid.npy',res)
from numpy.lib.stride_tricks import sliding_window_view
med=np.median(sliding_window_view(np.pad(res,5,mode='edge'),11),axis=1)
rr=res/(med+0.5)
for i in [239,300,328,360,438,643,911,1011,1053,1123,1195,1232,1271,1305,1623,1752,2107,2165,2693,2786,3220,3282,3605,3689,3809,4035,4138,4252,4384,4664]:
    print(i, f'res={res[i]:.2f} med={med[i]:.2f} rr={rr[i]:.2f} shift={sh[i]}')
print('other high rr:',[ (i,round(rr[i],1)) for i in np.argsort(-rr)[:45] if True])
