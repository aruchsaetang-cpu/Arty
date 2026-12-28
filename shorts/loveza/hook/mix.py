# voice + sound effects: mix.py voice.wav sfx_dir out.wav; edl.json = [voice in, voice out, new start]
import json,os,sys,subprocess,numpy as np
v,d,o=sys.argv[1:];SR=48000;D=67
def rd(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy();return a
m=np.zeros(SR*(D+8),'f4')
# (file, time, peak dB, max seconds)
E=[('thud', 0.1, -12, 1), ('swipe', 2.3, -22, 1), ('thud', 3.5, -9, 1), ('click', 6.65, -20, 1), ('swipe', 8, -25, 0.8), ('coins', 9.75, -19, 1.6), ('pop', 10.2, -17, 1), ('marker', 11.0, -14, 0.5), ('swipe', 11.7, -21, 1), ('swipe', 11.88, -23, 1), ('swipe', 12.06, -23, 1), ('swipe', 15.2, -25, 0.8), ('kaching', 18.35, -21, 1.6), ('crowd', 20.25, -24, 3.8), ('swipe', 20.25, -25, 0.8), ('swipe', 24.15, -21, 1), ('swipe', 24.33, -23, 1), ('marker', 26.15, -14, 0.5), ('shutter', 27.55, -15, 1), ('swipe', 27.55, -25, 0.8), ('shutter', 28.4, -15, 1), ('shutter', 29.25, -15, 1), ('thud', 31.3, -7, 1), ('shutter', 32.2, -16, 1), ('swipe', 33.95, -25, 0.8), ('pop', 35.37, -16, 1), ('page', 37.4, -18, 1.6), ('boom', 37.8, -19, 1.6), ('swipe', 38.85, -25, 0.8), ('marker', 39.35, -14, 0.5), ('swipe', 40.75, -25, 0.8), ('pop', 42.6, -18, 1), ('page', 44.95, -20, 1.2), ('swipe', 46.15, -23, 1), ('swipe', 48.3, -23, 1), ('swipe', 50.95, -25, 0.8), ('marker', 53.17, -13, 0.5), ('swipe', 54, -25, 0.8), ('marker', 54.72, -13, 0.4), ('page', 54.32, -22, 0.6), ('swipe', 55.4, -25, 0.8), ('swipe', 57.6, -25, 0.8), ('swipe', 59.35, -25, 0.8), ('swipe', 61.15, -22, 1), ('marker', 62.17, -13, 0.55), ('thud', 63.75, -13, 1)]
for f,t,db,mx in E:
    a=rd(f'{d}/{f}.wav')[:int(mx*SR)];a*=10**(db/20)/max(abs(a).max(),1e-6);n=min(len(a),int(.15*SR));a[-n:]*=np.linspace(1,0,n);i=int(t*SR);m[i:i+len(a)]+=a
x=rd(v);v=np.zeros(len(m),'f4')
for a,b,t in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/edl.json')):
    s=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);i=int(t*SR);v[i:i+len(s)]+=s
m+=v*(10**(-1/20)/abs(v).max());m=m[:D*SR];m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR));m=np.clip(m,-.89,.89)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',o],input=m.astype('<f4').tobytes(),check=True)
