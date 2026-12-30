# music.py out.wav loops_dir : two whole tunes by Kevin MacLeod (CC BY 4.0). Serious strings rise softly under the hook, then a sneaky one until the lid lifts.
import json,sys,subprocess,wave,numpy as np
o,d=sys.argv[1:];D=json.load(open('data.json'));SR=48000;P=[(0,'rynos'),(D['at']['problem'],'thief'),(D['D'],0)];m=np.zeros((int(D['D']*SR)+SR,2),'f4')
for (a,n),(b,_) in zip(P,P[1:]):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/{n}.mp3','-t','70','-af','bass=g=-8:f=220:w=.7','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2);l=np.abs(z).max(1);z=z[np.nonzero(l>l.max()*.02)[0][0]:][:int((b-a+.35)*SR)].copy()
    e=np.convolve(z.mean(1)**2,np.ones(1),'same')[::480];k=np.hanning(300);k/=k.sum();u=(.03/(np.sqrt(np.convolve(np.pad(e,150,'edge'),k,'same')[150:-150])+2e-3))**.8;z*=np.interp(np.arange(len(z)),np.arange(len(u))*480,u)[:,None]
    if a==0:z*=10**(np.interp(np.arange(len(z))/SR,[0,5,9],[-5,-1,0])/20)[:,None]
    f=int(.35*SR);z[-f:]*=np.linspace(1,0,f)[:,None];i=int(a*SR);m[i:i+len(z)]+=z
m=m[:int(D['D']*SR)];m*=.8/np.abs(m).max();w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());print(o,len(m)/SR)
