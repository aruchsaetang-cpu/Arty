import numpy as np, soundfile as sf
res=np.load('work/resid.npy')
x,sr=sf.read('work/src_audio.wav'); x=x.mean(1)
def flux(t):
    # spectral change between 40 ms windows just before and after t, compared to typical nearby
    def spec(t0): 
        a=int(t0*sr); seg=x[a:a+1764]*np.hanning(1764); return np.log(np.abs(np.fft.rfft(seg))+1e-4)
    d=lambda t0: np.mean(np.abs(spec(t0)-spec(t0-0.04)))
    here=max(d(t+k*0.005) for k in range(-3,4)); base=np.median([d(t+o) for o in np.linspace(-0.6,0.6,25) if abs(o)>0.12])
    return here/base
for i in [239,300,328,360,438,643,911,1011,1053,1123,1195,1232,1271,1305,1623,1752,2107,2165,2693,2786,3220,3282,3605,3689,3809,4035,4138,4252,4384,4664]:
    print(i, ' '.join(f'{res[j]:5.1f}' for j in range(i-3,i+4)), f' audflux={flux(i/30):.2f}')
