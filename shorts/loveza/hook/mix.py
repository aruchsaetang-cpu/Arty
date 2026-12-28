# voice + sound effects: mix.py voice.wav sfx_dir out.wav; edl.json = [voice in, voice out, new start]
import json,os,sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=70.5
def rd(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy();return a
m=np.zeros(int(SR*(D+8)),'f4')
# (file, time, peak dB, max seconds)
E=[('thud', 0.12, -12, 1), ('thud', 3.2, -7, 1), ('swipe', 5.5, -23, 1), ('pop', 10.6, -21, 1), ('pop', 17, -22, 1), ('kaching', 19.9, -21, 1.6), ('crowd', 21.8, -24, 3.8), ('swipe', 25.7, -23, 1), ('marker', 27.7, -14, 0.5), ('swipe', 29.1, -25, 0.8), ('page', 29.45, -20, 0.45), ('page', 29.9, -20, 0.45), ('page', 30.35, -20, 0.45), ('thud', 30.85, -13, 1), ('thud', 32.7, -7, 1), ('pop', 34, -19, 1), ('pop', 37, -17, 1), ('shutter', 38.9, -16, 1), ('marker', 40.4, -14, 0.5), ('pop', 42.55, -18, 1), ('pop', 47.75, -18, 1), ('pop', 50, -18, 1), ('swipe', 54.05, -25, 0.8), ('marker', 54.72, -13, 0.5), ('swipe', 55.55, -25, 0.8), ('page', 55.87, -22, 0.6), ('marker', 56.27, -13, 0.4), ('swipe', 61.7, -22, 1), ('marker', 62.72, -13, 0.55), ('boom', 64.95, -17, 1.6), ('thud', 68.0, -8, 1)]
for f,t,db,mx in E:
    a=rd(f'{d}/{f}.wav')[:int(mx*SR)];a*=10**(db/20)/max(abs(a).max(),1e-6);n=min(len(a),int(.15*SR));a[-n:]*=np.linspace(1,0,n);i=int(t*SR);m[i:i+len(a)]+=a
x=rd(v);v=np.zeros(len(m),'f4')
for a,b,t in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/edl.json')):
    s=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);i=int(t*SR);v[i:i+len(s)]+=s
m+=v*(10**(-1/20)/abs(v).max());m=m[:int(D*SR)];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));m=np.clip(m,-.89,.89)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',o],input=m.astype('<f4').tobytes(),check=True)
