# With no argument the line lengths are guessed from the letter count, for a draft before the voice exists.
# shots.py + script + aligned voice -> edl.json, data.json (cuts, texts), sfx.json, cut voice at 16 kHz.  build.py <scratch with al0-2.txt and asr/v16.wav>
import json,re,sys,wave,hashlib,numpy as np
from rapidfuzz.distance import Levenshtein
from shots import SH,SECT
V=len(sys.argv)>1;S=sys.argv[1]+'/' if V else '';FPS=24;SR=16000;L=[l.strip() for l in open('../script_voice.txt') if l.strip()];fr=lambda t:round(t*FPS)/FPS
n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
A=[];t=.15;guide=[];edl=[]
for i,l in enumerate(L):
    if i in SECT:t+=.55
    d=.18+len(n(l))*.0705+.3*l.count('...');A.append((t,d));t+=d+.3
D=fr(t+1)
def tm(an):
    l,_,p=an.partition(':');l=int(l);s,d=A[l];q=n(L[l]).find(n(p)) if p else 0;assert q>=0,(an,L[l]);return s+d*q/max(len(n(L[l])),1)
guide=[[round(s,2),round(s+d+.25,2),l] for (s,d),l in zip(A,L)]
if V:
    seg=sorted(json.loads(x) for k in range(3) for x in open(S+f'al{k}.txt'))
    a='';ai=[];b='';bt=[]
    for i,l in enumerate(L):
        for p,c in enumerate(n(l)):a+=c;ai.append((i,p))
    for j,s,e,t in seg:
        t=n(t)
        for q,c in enumerate(t):b+=c;bt.append(s+(e-s)*q/max(len(t),1))
    X=[];Y=[];idx={v:i for i,v in enumerate(ai)}
    for o in Levenshtein.opcodes(a,b):
        if o.tag=='equal':
            for x in range(o.src_end-o.src_start):X.append(o.src_start+x);Y.append(bt[o.dest_start+x])
    on=np.array([s for _,s,_,_ in seg])
    def src(an): # voice time of "line" or "line:phrase", moved to the nearest speech start
        l,_,p=an.partition(':');l=int(l);q=n(L[l]).find(n(p)) if p else 0;assert q>=0,(an,L[l]);t=float(np.interp(idx[(l,q)],X,Y));d=on-t;c=d[np.abs(d).argmin()];return t+c if abs(c)<(.22 if p else .45) else t
    w=wave.open(S+'asr/v16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768;h=SR//100
    db=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7);sp=np.convolve(db>-46,np.ones(9),'same')>0
    T0=max(0,np.flatnonzero(sp)[0]/100-.06);T1=min(len(x)/SR,np.flatnonzero(sp)[-1]/100+.15);sect=[src(str(i)) for i in SECT];line=[src(str(i)) for i in range(len(L))];gaps=[];s=None
    for i in range(int(T0*100),len(sp)):
        if not sp[i] and s is None:s=i
        if sp[i] and s is not None:
            if i-s>=26:gaps.append((s/100,i/100))
            s=None
    edl=[];cur=T0;out=.1;M=[(T0,out)]
    for g0,g1 in gaps: # short pauses stay, long ones are cut
        near=lambda A:min(abs(g1-v) for v in A)<.25
        keep=min(g1-g0,.55 if near(sect) else .27 if near(line) else .17);c0=g0+keep*.4;c1=g1-keep*.6
        if c0-cur>.05:edl.append([cur,c0,out]);out+=c0-cur;M+=[(c0,out),(c1,out)];cur=c1
    edl.append([cur,T1,out]);out+=T1-cur;M.append((T1,out));D=round((out+1.3)*FPS)/FPS
    mx,my=zip(*M);f=lambda t:float(np.interp(t,mx,my));tm=lambda an:f(src(an));
    json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
    guide=[]
json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
st=[fr(tm(a)-.04) for a,_,_ in SH]+[D];st[0]=0;cuts=[];T=[];E=[];push=[]
for i,(an,k,o) in enumerate(SH):
    s,e=st[i],st[i+1];assert e-s>.6,(an,k,s,e)
    c=dict(n='W' if k[0]=='W' else k,s=s,e=e,a=an)
    if k[0]=='W':c['clip'],c['lo'],c['hi']=WC[k[1]];c['box']=int(any(v[1]=='b' for v in o.get('t',[])));c['z']=[1,1.07,1.16][i%3]
    if 'p' in o:c['p']=o['p']
    if 'ev' in o:c['ev']=[round(tm(v)-s,3) for v in o['ev']]
    if 'ring' in o:c['ring']=.6
    if 'black' in o:c['black']=round(tm(o['black'])-s,3)
    t=o.get('t',[]);z=[max(s+.08,tm(v[0])-.03) for v in t]
    for j,v in enumerate(t):
        en=e if v[1]=='b' or j+1==len(t) else z[j+1];assert z[j]<e,(an,v);T.append([round(z[j],3),round(en,3),*v[1:]])
        if v[1]=='b' and z[j]>s+.35:E.append(('pop',z[j],-21,1))
    E+=[(v[1],tm(v[0]),v[2],1.4) for v in o.get('s',[])];cuts.append(c)
    if i and k[0]!='W' and cuts[-2]['n']!='W' and k!='Ftitle' and e-s>1.2:push.append(s)
JOKE=[]
# sound plan taken from the shop owner's own videos: plain cuts and captions are silent; bass on big numbers, boing on jokes, ding on highlights, whoosh only when the picture slides
Q=[q for q in E if q[0]!='pop'];big=0
for v in T:
    if re.search(r'\d.*(บาท|กล่อง)|ล้าน',v[3]+v[4]) and not any(abs(q[1]-v[0])<2.5 for q in Q):Q.append((('impact-bass-1','ding_user')[big%2],v[0],(-17,-23)[big%2],1.2));big+=1
free=lambda t,g:all(abs(q[1]-t)>=g for q in Q)
for a in JOKE:Q.append(('boing',tm(a),-14,.75))
for i,c in enumerate(cuts):
    if c['n']=='Ftitle':Q+=[('riser',c['s']-1.4,-24,1.45),('impact-bass-1',c['s']+.02,-16,1.4)]
for i,c in enumerate(cuts):
    if c['s'] in push and free(c['s'],3):Q.append(('whoosh-short',c['s']-.05,-20,.6))
    elif i and c['n'][0] in 'RV' and free(c['s'],4):Q.append((('mouse_user','shutter')[c['n'][0]=='R'],c['s']+.02,-17,.6))
E=Q
if V:
  y=np.zeros(int(D*SR)+SR,'f4')
  for p,q,o in edl:v=x[int(p*SR):int(q*SR)];i=int(o*SR);y[i:i+len(v)]+=v
  w=wave.open(S+'voice_cut16.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y[:int(D*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
  for c in cuts:
      if c['n']=='W':c['d']=c['clip'][:2]+'_'+hashlib.md5(y[int(c['s']*SR):int(c['e']*SR)].tobytes()+json.dumps([c['lo'],c['hi'],c['s']]).encode()).hexdigest()[:10]
json.dump(dict(cuts=cuts,T=T,push=push,D=D,guide=guide),open('data.json','w'),ensure_ascii=False,separators=(',',':'));json.dump([[q[0],round(q[1],3),*q[2:]] for q in E],open('sfx.json','w'))
W=sum(c['e']-c['s'] for c in cuts if c['n']=='W');k={}
for c in cuts:q=c['n'];q='W' if q=='W' else q[:2] if q[0]=='3' else q[0];k[q]=k.get(q,0)+c['e']-c['s']
print('D',D,'= %d:%02d'%(D//60,D%60),'cuts',len(cuts),{a:'%.0f%%'%(b/D*100) for a,b in k.items()},'\nlongest',sorted([(round(c['e']-c['s'],1),c['n'],c['a']) for c in cuts])[-8:],'\nshort',[(c['n'],c['a'],round(c['e']-c['s'],2)) for c in cuts if c['e']-c['s']<1.2])
r=0;R=[]
for c in cuts:
    r=r+c['e']-c['s'] if c['n']=='W' else 0;R.append((round(r,1),c['a']))
print('longest wolf run',max(R))
import os,subprocess
if not V: # draft: silent track, so the wolf footage rule still holds
    S='/tmp/fw_draft_';w=wave.open(S+'voice_cut16.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(bytes(int(D*SR)*2));w.close()
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../loveza/full/wide.py'),'data.json',S+'voice_cut16.wav'],check=True) # wolf footage: forward only, wide shots only
