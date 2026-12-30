# Background music: whole songs by Kevin MacLeod (incompetech.com, CC BY 4.0, credit in description.txt; the files stay outside git). Untouched sound: no short loops, no slowing.
# music.py out.wav loops_dir [end]   one tune per part; a tune that comes back goes on where it stopped, so nothing repeats soon.
# Music stops just before a punch line and comes back after it (HOLE).
import json,sys,subprocess,wave,numpy as np
o,d=sys.argv[1:3];D=json.load(open('data.json'));END=float(sys.argv[3]) if len(sys.argv)>3 else D['D'];SR=48000
C=D['cuts'];at=lambda a:next(c['s'] for c in C if c['a']==a);en=lambda a:next(c['e'] for c in C if c['a']==a)
# The song follows the story: what happens, then which song.
PLAN=[(None,'rynos'), # the hook: serious strings that start small and slowly grow
 ('12','bittersweet'), # plain facts: calm cello and piano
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
FROM={'funkorama':10,'bittersweet':5} # start this far in (seconds)
# Intro: one smooth rise, nothing jumps out (owner: a loud hit together with the camera sound was too hard). (seconds, dB)
RISE=[(0,-6),(at('7'),-2),(at('12')-1,0),(at('12')+1.5,-4),(at('19'),-3)]
HOLE=[('30','30',0),('50','50',2.9)] # music stops for these shots (first, last, seconds after the first starts)
def load(n):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{d}/{n}.mp3','-af','bass=g=-8:f=220:w=.7','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2).copy()
    l=np.abs(a).max(1);a=a[np.nonzero(l>l.max()*.02)[0][0]+int(FROM.get(n,0)*SR):]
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
h=480;K=int(at('19')*SR)//h;z=m[:K*h].mean(1);F=np.fft.rfft(z);z=np.fft.irfft(F*(np.fft.rfftfreq(len(z),1/SR)>350),len(z))
def lev(z,w):e=(z.reshape(K,h)**2).mean(1);k=np.hanning(w+2)[1:-1];return np.sqrt(np.convolve(np.pad(e,w,'edge'),k/k.sum(),'same')[w:-w])+3e-4
u=(.03/lev(z,300))**.85;z=z*np.repeat(u,h);q=lev(z,15);u*=np.minimum(1,(.03/q))**.7 # first the slow swells, then single loud notes
k=np.hanning(9);u=np.convolve(np.pad(u,4,'edge'),k/k.sum(),'valid')*10**(np.interp(np.arange(K)*h/SR,*zip(*RISE))/20);u[-30:]=u[-31]+(1-u[-31])*np.linspace(0,1,30)
m[:K*h]*=np.interp(np.arange(K*h),np.arange(K)*h+h/2,u)[:,None]
if END>at('76')+20: # after the first three minutes (signed off as they are): thin beginnings of songs are lifted, thick parts held back
    i0=int(at('76')*SR)//h;K=len(m)//h-i0;z=m[i0*h:(i0+K)*h].mean(1);N=1<<int(np.ceil(np.log2(len(z))));z=np.fft.irfft(np.fft.rfft(z,N)*(np.fft.rfftfreq(N,1/SR)>350),N)[:len(z)]
    u=np.clip((.03/lev(z,300))**.6,.6,2.5);u[:100]=1+(u[100]-1)*np.linspace(0,1,100);m[i0*h:(i0+K)*h]*=np.interp(np.arange(K*h),np.arange(K)*h+h/2,u)[:,None]
g=np.ones(len(m),'f4')
for a,b,q in HOLE:
    s,e=at(a)+q,en(b)
    if s<END:i,j=int(s*SR),int(e*SR);h=int(.08*SR);g[max(0,i-h):i]*=np.linspace(1,0,h)[-min(h,i):];g[i:j]=0;g[j:j+960]=np.linspace(0,1,len(g[j:j+960]))
m=(m*g[:,None])[:int(END*SR)];m*=min(1,.9/np.abs(m).max());w=wave.open(o,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());print(o,[(round(a,1),n) for a,n in P],'peak %.2f'%abs(m).max())
