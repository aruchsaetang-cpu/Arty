# Background music: real recorded loops (Epidemic Sound, licensed through the sound library for this video; the files stay outside git).
# music.py out.wav loops_dir [end]   one tune per part; a tune that comes back goes on where it stopped, so nothing repeats soon.
# Music stops just before a punch line and comes back after it (HOLE).
import json,sys,subprocess,wave,numpy as np
o,d=sys.argv[1:3];D=json.load(open('data.json'));END=float(sys.argv[3]) if len(sys.argv)>3 else D['D'];SR=48000
C=D['cuts'];at=lambda a:next(c['s'] for c in C if c['a']==a);en=lambda a:next(c['e'] for c in C if c['a']==a)
PLAN=[(None,'funkjazz'),('19','retrobass'),('31','funkrock'),('52','funkjazz'),('69','cooltrumpet'),('102','retrobass'),('114','jazzbeat'),('122','bossa'),('151','curiousorch'),('160','funkrock'),('178','retrobass'),('190','funkjazz'),('204','cooltrumpet'),('214','jazzbeat'),('228','funkrock'),('246','bossa')]
HOLE=[('1','1'),('7','7'),('30','30')] # music stops for these shots (first, last)
def load(n):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/{n}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2).copy()
    l=np.abs(a).max(1);i=np.nonzero(l>l.max()*.02)[0];a=a[i[0]:i[-1]+1];return a/np.sqrt((a**2).mean())*.1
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
