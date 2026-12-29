# voice (edl.json) + sounds (sfx.json) -> stereo wav, limiter on top.  mix.py voice.wav sfx_dir out.wav
# Every sound is made equally loud: its loudest 0.1 s sits 3.5 dB under the voice, highs count double and are softened, so nothing hurts the ears.
import json,os,sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=json.load(open('data.json'))['D'];R='../../../';A=R+'.claude/skills/media-use/audio/assets/sfx/'
LIB={'click_user':R+'shorts/aura/audio/sfx/click_user.wav',**{k:A+k+'.mp3' for k in('whoosh-short','click-soft','error','notification')}}
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
LIB.update({k:f'{d}/{v}_user.wav' for k,v in dict([('whoosh-short','whoosh'),('shutter','shutter')]).items() if os.path.exists(f'{d}/{v}_user.wav')})
m=np.zeros(int(SR*(D+6)),'f4');C={};rms=lambda a:np.sqrt(np.convolve(a*a,np.ones(4800)/4800,'same')[::480]);x=rd(v);x*=10**(-1/20)/abs(x).max()
def soft(a):
    F=np.fft.rfft(a,len(a)+4800);w=np.fft.rfftfreq(len(a)+4800,1/SR);return np.fft.irfft(F*10**(-7/20*np.clip(np.log2(np.maximum(w,1)/2200),0,1.6))*(w>60),len(a)+4800)[:len(a)].astype('f4')
def loud(a):
    F=np.fft.rfft(a,len(a)+4800);w=np.fft.rfftfreq(len(a)+4800,1/SR);return rms(np.fft.irfft(F*np.where(w>2000,2,np.where(w<150,.5,1)),len(a)+4800)[:len(a)]).max()
r=rms(x);VO=np.sqrt((r[r>.02]**2).mean());BED={'st_murmur','st_aircon','st_cafe','cricket','snore','choir','st_tick','typing_user','st_water','st_heart'}
for f,t,db,mx in json.load(open('sfx.json')):
    if f not in C:C[f]=soft(rd(LIB.get(f) or f'{d}/{f}.wav'))
    a=C[f];p=abs(a);k=int(np.argmax(p>p.max()*.05));h=min(int(np.argmax(p>p.max()*.5))-k,int(.2*SR));t-=h/SR;a=a[k:k+int(mx*SR)+h].copy() # the hit itself lands on the cut
    a*=VO*10**((db-(4 if f in BED else 0))/20)/max(loud(a),1e-6);a*=min(1,.75/abs(a).max());n=min(len(a)//2,int(.2*SR));a[-n:]*=np.linspace(1,0,n);a[:96]*=np.linspace(0,1,96);i=max(0,int(t*SR));m[i:i+len(a)]+=a
b=np.zeros(len(m),'f4');h=int(.012*SR)
for a,e,t in json.load(open('edl.json')):s=x[int(a*SR):int(e*SR)].copy();s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h);i=int(t*SR);b[i:i+len(s)]+=s
m+=b*(10**(-1/20)/max(abs(b).max(),1e-6));m=m[:int(D*SR)];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','volume=4.5dB,aresample=192000,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000','-ac','2',o],input=m.astype('<f4').tobytes(),check=True);print(o,D,'peak',20*np.log10(abs(m).max()))
