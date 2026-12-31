# the first 3 seconds as one sound: meat hits the grill at frame 0, tension rises under the voice, a drum hit lands on the CLOSED sign.  hook_sfx.py <dir with siz1 rise1 rev .wav, 48 kHz mono> <out.wav> <time of the sign>
import sys,wave,numpy as np
d,o,T=sys.argv[1],sys.argv[2],float(sys.argv[3]);SR=48000;y=np.zeros(int(SR*(T+1)),'f4')
def rd(n):w=wave.open(f'{d}/{n}.wav');return np.frombuffer(w.readframes(9**9),'<i2').astype('f4')/32768
def lv(a):F=np.fft.rfft(a);f=np.fft.rfftfreq(len(a),1/SR);b=np.fft.irfft(F*np.where(f<350,.35,1),len(a));return np.sqrt(np.convolve(b*b,np.ones(4800)/4800,'same')).max()
def put(a,t,db):i=int(t*SR);a=a*10**(db/20)/lv(a);j=max(0,-i);a=a[j:];i=max(0,i);a=a[:len(y)-i];y[i:i+len(a)]+=a
def fade(a,s):n=int(s*SR);a=a.copy();a[-n:]*=np.linspace(1,0,n);return a
pk=lambda a:int(np.abs(a).argmax())/SR
s=rd('siz1');put(fade(s[:int(T*SR)],.12),0,-3.5)
r=rd('rise1');k=1.85;put(fade(r[:int(k*SR)],.06),T-k,-2.5) # its loudest moment is just before the sign
h=rd('rev');put(h,T-pk(h),0)
y*=.8/abs(y).max();w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes())
print('hit at',T,'len',len(y)/SR,[int(round(20*np.log10(np.sqrt((y[i:i+4800]**2).mean())+1e-5))) for i in range(0,len(y)-4799,4800)])
