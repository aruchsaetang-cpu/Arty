# build.py <film.mp4> <sfx dir> <out.wav> : cuts the film's own sound into the Short, writes seg.json [film start, film end, short start]
import json,sys,subprocess as sp,numpy as np
film,sd,o=sys.argv[1:];SR=48000
SEG=[(0,9.66),(21.78,24.96),(31.76,38.84),(290.3,293.9),(294,299.62),(308.22,312.94),(322.42,331.3),(331.35,344.08),(670.1,678.75),(696.17,698.8)]
FPS=24;t=0;S=[]
for a,b in SEG:n=round((b-a)*FPS);S.append([a,a+n/FPS,t/FPS]);t+=n
json.dump(S,open('seg.json','w'));N=int(t/FPS*SR)
rd=lambda f,c:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vn','-ac',str(c),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,c)
x=rd(film,2);y=np.zeros((N+SR,2),'f4');h=int(.012*SR);r=np.linspace(0,1,h)[:,None]
for a,b,s in S:
    v=x[int(a*SR):int(b*SR)].copy();v[:h]*=r if s else 1;v[-h:]*=r[::-1];i=int(s*SR);y[i:i+len(v)]+=v
st=lambda f:next(s+f-a for a,b,s in S if a-.01<=f<=b) # film time -> short time
def add(n,t,db,mx=1.2):
    v=rd(f'{sd}/{n}.wav',1);p=abs(v);k=int(np.argmax(p>p.max()*.05));v=v[k:k+int(mx*SR)]*10**(db/20)/p.max();m=min(len(v),2400);v[-m:]*=np.linspace(1,0,m)[:,None];i=int(t*SR);e=min(len(y),i+len(v));y[i:e]+=v[:e-i]
for a,b,s in S[1:]:add('mouse_user',s,-10,.3)
for f,n,d in[(23.36,'thud',-6),(308.27,'swipe',-12),(309.2,'ding_user',-10),(327.55,'error' if 0 else 'hit_user',-7),(332.5,'thud',-8),(335.33,'thud',-8),(337.44,'thud',-8)]:add(n,st(f),d)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','aresample=192000,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000',o],input=y[:N].astype('<f4').tobytes(),check=True);print('D',t/FPS,'frames',t)
