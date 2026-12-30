# Background music: whole songs by Kevin MacLeod (incompetech.com, CC BY 4.0, credit in description.txt; the files stay outside git). Untouched sound: no short loops, no slowing.
# music.py out.wav loops_dir [end]   one tune per part; a tune that comes back goes on where it stopped, so nothing repeats soon.
# Music stops just before a punch line and comes back after it (HOLE).
import json,sys,subprocess,wave,numpy as np
o,d=sys.argv[1:3];D=json.load(open('data.json'));END=float(sys.argv[3]) if len(sys.argv)>3 else D['D'];SR=48000
C=D['cuts'];at=lambda a:next(c['s'] for c in C if c['a']==a);en=lambda a:next(c['e'] for c in C if c['a']==a)
# The song follows the story: what happens, then which song.
PLAN=[(None,'division'), # the whole intro: dark, serious piano and strings (owner: like the ref, drama)
 ('19','hepcats'), # the game, easy money
 ('31','thief'), # costs pile up
 ('46','funkorama'), # the big first day
 ('52','ddgroove'), # sales are not profit
 ('64','mirror'), # why not just raise the price
 ('69','forecast'), # boxes asleep on the shelf
 ('82','guy'), # nothing stolen, value gone
 ('87','koolkats'), # who gets the good boxes
 ('102','hepcats'),('110','ddgroove'),('122','poppers'),('141','guy'),('151','roulette'),
 ('160','bliss'), # why the owner opened anyway
 ('173','funkorama'), # the camera
 ('196','thief'),('204','ddgroove'),('209','forecast'),('216','fretless'),('238','roulette'),('246','mirror'),('249','bliss')]
FROM={'funkorama':10,'division':7.6} # start this far in (seconds): division's first big hit (11.85) then lands on the owner reveal (4.25)
LIFT={'division':(4.1,2)} # a quiet beginning made louder: until (seconds), times
HOLE=[('7','7',0),('30','30',0),('50','50',2.9)] # music stops for these shots (first, last, seconds after the first starts)
def load(n):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/{n}.mp3','-af','bass=g=-8:f=220:w=.7','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2).copy()
    l=np.abs(a).max(1);a=a[np.nonzero(l>l.max()*.02)[0][0]+int(FROM.get(n,0)*SR):]
    if n in LIFT:e,v=LIFT[n];a[:int(e*SR)]*=v
    b=a[:60*SR].mean(1);F=np.fft.rfft(b);w=np.fft.rfftfreq(len(b),1/SR);return a/np.sqrt((np.fft.irfft(F*(w>350),len(b))**2).mean())*.03 # equally loud on a phone or tablet, which hardly play bass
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
for a,b,q in HOLE:
    s,e=at(a)+q,en(b)
    if s<END:i,j=int(s*SR),int(e*SR);h=int(.08*SR);g[max(0,i-h):i]*=np.linspace(1,0,h)[-min(h,i):];g[i:j]=0;g[j:j+960]=np.linspace(0,1,len(g[j:j+960]))
m=(m*g[:,None])[:int(END*SR)];m*=min(1,.9/np.abs(m).max());w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());print(o,[(round(a,1),n) for a,n in P],'peak %.2f'%abs(m).max())
