# shots.py + aligned script -> edl.json, data.json (cuts, texts), sfx.json, final voice at 16 kHz.  build.py <scratch>
import json,re,sys,wave,bisect,numpy as np,ast,hashlib,os
from rapidfuzz.distance import Levenshtein
from shots import SH,SECT
S=sys.argv[1]+'/';H='../hook/';FPS=24
L=[l.strip() for l in open('../script_voice.txt') if l.strip()];seg=sorted(json.loads(x) for k in range(3) for x in open(S+f'al{k}.txt'))
n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
a='';ai=[]
for i,l in enumerate(L):
    for p,c in enumerate(n(l)):a+=c;ai.append((i,p))
b='';bt=[]
for j,s,e,t in seg:
    t=n(t)
    for q,c in enumerate(t):b+=c;bt.append(s+(e-s)*q/max(len(t),1))
X=[];Y=[];k=0;idx={v:i for i,v in enumerate(ai)}
for o in Levenshtein.opcodes(a,b):
    if o.tag=='equal':
        for x in range(o.src_end-o.src_start):X.append(o.src_start+x);Y.append(bt[o.dest_start+x])
on=np.array([s for _,s,_,_ in seg])
def src(an): # voice time of "line" or "line:phrase"
    l,_,p=an.partition(':');l=int(l);q=n(L[l]).find(n(p)) if p else 0;assert q>=0,(an,L[l]);i=idx[(l,q)]
    t=float(np.interp(i,X,Y));d=on-t;c=d[np.abs(d).argmin()];return t+c if abs(c)<(.45 if not p else .22) else t
w=wave.open(S+'asr/v16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768;SR=16000
h=SR//100;db=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7);sp=np.convolve(db>-46,np.ones(9),'same')>0
T0=src('15')-.12;T1=len(x)/SR;hook=json.load(open(H+'cuts.json'));HD=round(58.88*FPS)/FPS
sect=[src(str(i)) for i in SECT];line=[src(str(i)) for i in range(15,len(L))]
gaps=[];s=None
for i in range(int(T0*100),len(sp)+1):
    o=sp[i] if i<len(sp) else True
    if not o and s is None:s=i
    if o and s is not None:
        if i-s>=26:gaps.append((s/100,i/100))
        s=None
edl=json.load(open(H+'edl.json'));cur=T0;out=HD+.05;M=[(T0,out)]
for g0,g1 in gaps:
    near=lambda A:min(abs(g1-v) for v in A)<.25
    keep=min(g1-g0,.55 if near(sect) else .27 if near(line) else .17);c0=g0+keep*.4;c1=g1-keep*.6
    if c0-cur>.05:edl.append([cur,c0,out]);out+=c0-cur;M+=[(c0,out),(c1,out)];cur=c1
edl.append([cur,T1,out]);out+=T1-cur;M.append((T1,out));D=round((out+1.3)*FPS)/FPS
mx,my=zip(*M);f=lambda t:float(np.interp(t,mx,my));tm=lambda an:f(src(an));fr=lambda t:round(t*FPS)/FPS
json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
# --- hook: same edit, closed-mouth clips replaced, names get pictures
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'d':('10_push_in_closeup',.9,6.2),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
cuts=[];T=ast.literal_eval(re.search(r'const T=(\[.*\]);',open(H+'main.js').read())[1]);E=ast.literal_eval(re.search(r'\nE=(\[.*\])',open(H+'mix.py').read())[1])
E=[e for e in E if e[0]!='swipe' and e[1]<HD]
def wolf(c,s,e,**o):n_,i,j=WC[c];return dict(n='W',clip=n_,lo=i,hi=j,s=s,e=e,**o)
swap={'W05_thinking':'d','W03_shush':'a'}
for n_,i,s,e,_ in hook:
    s=fr(s);e=fr(min(e,HD));o={}
    if n_ in swap:c=wolf(swap[n_],s,e)
    elif n_[0]=='W':
        k={'09':'a' if i<5 else 'b','02':'c','10':'d'}[n_[1:3]];c=wolf(k,s,e)
        if n_[1:3]=='09' and i>6:c['black']=.75
        if n_[1:3]=='10' and i>5:c['gray']=1
    else:
        c=dict(n=n_,s=s,e=e)
        if n_=='Rkhao':c['black']=2.95
        if n_=='Rprice':c['ring']=.35
        if n_=='Rpost':c['ring']=1.5
        if n_=='Rfridge':c['x']=.7
    cuts.append(c)
P_=lambda i:f'<img class="p" src="/wolf/real/p_{i}.jpg">'
for q in T:
    if q[3]=='เจ้าของเรื่องนี้':q[3]=P_('sung')
push=[24.42,44.94,46.052];push=[fr(p) for p in push]
# --- body
st=[fr(tm(a_)-.04) for a_,_,_ in SH]+[D];st[0]=HD
for i,(an,n_,o) in enumerate(SH):
    s,e=st[i],st[i+1];assert e-s>.5,(an,n_,s,e)
    if n_[0]=='W':c=wolf(n_[1],s,e)
    else:c=dict(n=n_,s=s,e=e)
    if 'p' in o:c['p']=o['p']
    if 'ev' in o:c['ev']=[round(tm(v)-s,3) for v in o['ev']]
    if 'ring' in o:c['ring']=.6
    if 'black' in o:c['black']=round(tm(o['black'])-s,3)
    t=o.get('t',[]);z=[max(s+.08,tm(v[0])-.03) for v in t]
    for j,v in enumerate(t):
        en=e if v[1]=='b' or j+1==len(t) else z[j+1];T.append([round(z[j],3),round(en,3),*v[1:]])
        if v[1]=='b' and z[j]>s+.35:E.append(('pop',z[j],-21,1))
    E+=[(v[1],tm(v[0]),v[2],1.4) for v in o.get('s',[])];cuts.append(c)
    # slide between two flat/3D/picture shots, never into or out of the wolf
    if i and n_[0]!='W' and cuts[-2]['n'][0] not in 'W' and n_ not in('Ftitle','Rkhao') and e-s>1.2:push.append(s)
for i,c in enumerate(cuts[1:],1): # the user's own click on hard cuts, a soft whoosh on slides
    if c['s'] in push:E.append(('whoosh-short',c['s']-.05,-24,.6))
    elif c['s']-cuts[i-1]['s']>1:E.append(('click_user',c['s'],-20,.3))
y=np.zeros(int(D*SR)+SR,'f4')
for a_,b_,t in edl:q=x[int(a_*SR):int(b_*SR)];i=int(t*SR);y[i:i+len(q)]+=q
w=wave.open(S+'voice_cut16.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y[:int(D*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
W=0
for i,c in enumerate(cuts):
    if c['n']=='W':
        q=y[int(c['s']*SR):int(c['e']*SR)];c['d']=c['clip'][:2]+'_'+hashlib.md5(q.tobytes()+json.dumps([c['lo'],c['hi'],c['s']]).encode()).hexdigest()[:10];W+=c['e']-c['s'];c['box']=int(any(t[2]=='b' and c['s']<=t[0]<c['e'] for t in T));c['z']=[1,1.07,1.16][i%3]
json.dump(dict(cuts=cuts,T=T,push=sorted(push),D=D),open('data.json','w'),ensure_ascii=False,separators=(',',':'));json.dump([[q[0],round(q[1],3),*q[2:]] for q in E],open('sfx.json','w'))
print('D',D,'cuts',len(cuts),'wolf %.0f%%'%(W/D*100),'longest wolf',sorted(round(c['e']-c['s'],1) for c in cuts if c['n']=='W')[-6:],'short',[(c['n'],round(c['e']-c['s'],2)) for c in cuts if c['e']-c['s']<1.1])
k={}
for c in cuts:t='W' if c['n']=='W' else 'F' if c['n'][0]=='F' else c['n'][:2] if c['n'][0]=='3' else 'R';k[t]=k.get(t,0)+c['e']-c['s']
print({a:round(b) for a,b in k.items()})
import os,subprocess;subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'wide.py'),'data.json',S+'voice_cut16.wav'],check=True) # wolf footage: forward only, wide shots only
