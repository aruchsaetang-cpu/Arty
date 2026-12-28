# voice + sound effects: mix.py voice.wav sfx_dir out.wav
import sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=55
def rd(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','56','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy();return a
m=np.zeros(SR*(D+8),'f4')
# (file, time, peak dB, max seconds)
E=[('click',2.6,-20,1),('coins',4.35,-21,1.6),('swipe',7.65,-21,1),('swipe',7.83,-23,1),('swipe',8.01,-23,1),('kaching',14.3,-21,1.6),('crowd',16.2,-24,3.8),('swipe',20.1,-21,1),('swipe',20.28,-23,1),('marker',22.1,-14,.5),('shutter',23.5,-15,1),('shutter',24.35,-15,1),('shutter',25.2,-15,1),('thud',27.05,-9,1),
('shutter',30.45,-16,1),('pop',33.62,-16,1),('page',35.65,-18,1.6),('boom',36.45,-19,2.2),('marker',37.6,-14,.5),('marker',41.22,-13,.5),('marker',42.72,-13,.5),('swipe',49.2,-22,1),('marker',50.22,-13,.55)]
for f,t,db,mx in E:
    a=rd(f'{d}/{f}.wav')[:int(mx*SR)];a*=10**(db/20)/max(abs(a).max(),1e-6);n=min(len(a),int(.15*SR));a[-n:]*=np.linspace(1,0,n);i=int(t*SR);m[i:i+len(a)]+=a
x=rd(v);x*=10**(-1/20)/abs(x[:D*SR]).max();n=min(len(x),D*SR);m[:n]+=x[:n];m=m[:D*SR];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));m=np.clip(m,-.89,.89)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',o],input=m.astype('<f4').tobytes(),check=True)
