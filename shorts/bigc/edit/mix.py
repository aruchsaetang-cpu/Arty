# voice (edl.json) + sounds (sfx.json) -> stereo wav. Sounds play 10 dB over sfx.json (asked for louder), limiter on top.  mix.py voice.wav sfx_dir out.wav
import json,os,sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=json.load(open('data.json'))['D'];R='../../../';A=R+'.claude/skills/media-use/audio/assets/sfx/'
LIB={'click_user':R+'shorts/aura/audio/sfx/click_user.wav',**{k:A+k+'.mp3' for k in('whoosh-short','click-soft','error','notification')}}
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
LIB.update({k:f'{d}/{v}_user.wav' for k,v in dict([('whoosh-short','whoosh'),('shutter','shutter')]).items() if os.path.exists(f'{d}/{v}_user.wav')})
m=np.zeros(int(SR*(D+6)),'f4');C={}
for f,t,db,mx in json.load(open('sfx.json')):
    if f not in C:C[f]=rd(LIB.get(f) or f'{d}/{f}.wav')
    a=C[f];p=abs(a);k=int(np.argmax(p>p.max()*.05));a=a[k:k+int(mx*SR)].copy();a*=10**((db if db>0 else min(db+10,-3))/20)/max(abs(a).max(),1e-6);n=min(len(a),int(.15*SR));a[-n:]*=np.linspace(1,0,n);i=max(0,int(t*SR));m[i:i+len(a)]+=a
x=rd(v);b=np.zeros(len(m),'f4');h=int(.012*SR)
for a,e,t in json.load(open('edl.json')):s=x[int(a*SR):int(e*SR)].copy();s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h);i=int(t*SR);b[i:i+len(s)]+=s
m+=b*(10**(-1/20)/max(abs(b).max(),1e-6));m=m[:int(D*SR)];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','volume=4.5dB,aresample=192000,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000','-ac','2',o],input=m.astype('<f4').tobytes(),check=True);print(o,D,'peak',20*np.log10(abs(m).max()))
