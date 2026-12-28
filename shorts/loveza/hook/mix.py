# voice + sound effects: mix.py voice.wav sfx_dir out.wav; edl.json = [voice in, voice out, new start]
import json,os,sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=58.88
def rd(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy();return a
m=np.zeros(int(SR*(D+8)),'f4')
# (file, time, peak dB, max seconds)
E=[('thud', 0.12, -12, 1), ('thud', 3.2, -7, 1), ('swipe', 5.15, -23, 1), ('pop', 9.64, -21, 1), ('pop', 14.57, -22, 1), ('kaching', 17.1, -21, 1.6), ('pop', 18.63, -19, 1), ('crowd', 18.51, -26, 3.8), ('pop', 21.72, -19, 1), ('pop', 23.27, -19, 1), ('swipe', 24.42, -25, 0.8), ('thud', 27.37, -7, 1), ('pop', 28.27, -19, 1), ('pop', 30.74, -17, 1), ('shutter', 31.84, -16, 1), ('marker', 33.28, -14, 0.5), ('pop', 34.87, -18, 1), ('pop', 39.18, -18, 1), ('pop', 41.23, -18, 1), ('swipe', 44.94, -25, 0.8), ('marker', 45.61, -13, 0.5), ('swipe', 46.05, -25, 0.8), ('page', 46.35, -22, 0.6), ('marker', 46.75, -13, 0.4), ('swipe', 51.95, -22, 1), ('marker', 52.43, -13, 0.55), ('boom', 54.39, -17, 1.6), ('thud', 57.28, -8, 1), ('page', 24.5, -20, 0.36), ('page', 24.86, -20, 0.36), ('page', 25.22, -20, 0.36), ('thud', 25.6, -13, 1)]
for f,t,db,mx in E:
    a=rd(f'{d}/{f}.wav')[:int(mx*SR)];a*=10**(db/20)/max(abs(a).max(),1e-6);n=min(len(a),int(.15*SR));a[-n:]*=np.linspace(1,0,n);i=int(t*SR);m[i:i+len(a)]+=a
x=rd(v);v=np.zeros(len(m),'f4')
for a,b,t in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/edl.json')):
    s=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);i=int(t*SR);v[i:i+len(s)]+=s
m+=v*(10**(-1/20)/abs(v).max());m=m[:int(D*SR)];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));m=np.clip(m,-.89,.89)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',o],input=m.astype('<f4').tobytes(),check=True)
