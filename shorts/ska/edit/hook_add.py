# the owner's impact sound opens the clip: full for the first moment, then it steps back under the voice.  hook_add.py <mix.wav> <sfx dir> <out.wav>
import sys,subprocess,numpy as np
m,d,o=sys.argv[1:];SR=48000
rd=lambda f,c:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(c),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,c).copy()
x=rd(m,2);a=rd(f'{d}/hook_c.wav',1)[:,0];a/=abs(a).max()
F=np.fft.rfft(np.tanh(5*a));f=np.fft.rfftfreq(len(a),1/SR);a=a+.25*np.fft.irfft(F*((f>150)&(f<2500)),len(a)).astype('f4');a/=abs(a).max() # overtones: small speakers play the deep boom too
t=np.arange(len(a))/SR;a*=.62*np.interp(t,[0,.001,.3,.8,1.2,len(a)/SR],[0,1,1,.38,.3,0])
x[:len(a)]+=a[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.7:level=0:attack=2:release=80',o],input=x.astype('<f4').tobytes(),check=True);print(o)
