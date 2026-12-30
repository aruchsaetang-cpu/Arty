# Background music: real recorded loops (Epidemic Sound, licensed through the sound library for this video; the files stay outside git).
# music.py out.wav loops_dir [end]   one tune per part; a tune that comes back goes on where it stopped, so nothing repeats soon.
# Music stops just before a punch line and comes back after it (HOLE).
import json,sys,subprocess,wave,numpy as np
o,d=sys.argv[1:3];D=json.load(open('data.json'));END=float(sys.argv[3]) if len(sys.argv)>3 else D['D'];SR=48000
C=D['cuts'];at=lambda a:next(c['s'] for c in C if c['a']==a);en=lambda a:next(c['e'] for c in C if c['a']==a)
PLAN=[(None,'bossa'),('19','jazz'),('31','happycalm'),('69','cooltrumpet'),('102','bossa'),('122','happycalm'),('151','jazz'),('178','bossa'),('204','cooltrumpet'),('228','happycalm'),('246','bossa')]
# Calm: only soft jazz and bossa, played a little slower and with the sharp highs taken off, like lo-fi. LOOP = seconds of whole bars, so a tune comes back on the beat.
SLOW=.92;LOOP={'simplebeat':12,'celestbeat':12,'bossa':45.98,'happycalm':64,'cooltrumpet':68.57};SET={'jazz':['simplebeat','celestbeat']}
HOLE=[('1','1'),('7','7'),('30','30')] # music stops for these shots (first, last)
def load(n):
    P=[]
    for k in SET.get(n,[n]):
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/{k}.mp3','-af',f'aresample={SR},atrim=0:{LOOP[k]},asetrate={int(SR*SLOW)},aresample={SR},lowpass=f=5500:p=1,highpass=f=70','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2);P.append(a/np.sqrt((a**2).mean())*.1)
    return np.concatenate(P)
L={n:load(n) for n in {n for _,n in PLAN}};pos=dict.fromkeys(L,0);X=int(.02*SR);f=int(.35*SR)
def take(n,k):
    a=L[n];out=[];w=np.linspace(0,1,X)[:,None]
    while k>0:
        i=pos[n]%len(a);p=a[i:i+k].copy();p[:X]*=w[:len(p)];p[-X:]*=w[::-1][-len(p):];out.append(p);pos[n]=i+len(p);k-=len(p)
    return np.concatenate(out)
m=np.zeros((int(END*SR)+SR,2),'f4');P=[(0 if a is None else at(a),n) for a,n in PLAN];P=[p for p in P if p[0]<END]
for i,(s,n) in enumerate(P):
    e=P[i+1][0] if i+1<len(P) else END;a=take(n,int((e-s)*SR)+f);a[-f:]*=np.linspace(1,0,f)[:,None];j=int(s*SR);k=min(len(a),len(m)-j);m[j:j+k]+=a[:k]
g=np.ones(len(m),'f4')
for a,b in HOLE:
    s,e=at(a),en(b)
    if s<END:i,j=int(s*SR),int(e*SR);h=int(.08*SR);g[max(0,i-h):i]*=np.linspace(1,0,h)[-min(h,i):];g[i:j]=0;g[j:j+960]=np.linspace(0,1,len(g[j:j+960]))
m=(m*g[:,None])[:int(END*SR)];m*=min(1,.9/np.abs(m).max());w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());print(o,[(round(a,1),n) for a,n in P],'peak %.2f'%abs(m).max())
