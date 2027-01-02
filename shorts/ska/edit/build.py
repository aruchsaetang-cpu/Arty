# shots.py + script + aligned voice -> edl.json, data.json (cuts, texts), sfx.json, cut voice at 16 kHz.  WOLF=media build.py <scratch with al0-2.txt and asr/v16.wav>
import json,re,sys,os,wave,hashlib,subprocess,numpy as np
from rapidfuzz.distance import Levenshtein
_m=__import__(os.environ.get('SHOTS','shots'));SH,SECT,BREATH=_m.SH,_m.SECT,getattr(_m,'BREATH',0)
S=sys.argv[1]+'/';MED=os.environ['WOLF'];FPS=24;SR=16000;L=[l.strip() for l in open(os.environ.get('SCRIPT','../script_voice.txt')) if l.strip()];seg=sorted(json.loads(x) for k in range(3) for x in open(S+f'al{k}.txt'))
n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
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
db=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7);sp=np.convolve(db>-39,np.ones(5),'same')>0
r=np.flatnonzero(np.diff(np.r_[0,sp.astype(int),0]))
for p,q in zip(r[::2],r[1::2]):
    if db[p:q].max()<-30:sp[p:q]=False # a breath standing alone is a gap too
T0=max(0,np.flatnonzero(sp)[0]/100-.06);T1=min(len(x)/SR,np.flatnonzero(sp)[-1]/100+.15);sect=[src(str(i)) for i in SECT];line=[src(str(i)) for i in range(len(L))];gaps=[];s=None
for i in range(int(T0*100),len(sp)):
    if not sp[i] and s is None:s=i
    if sp[i] and s is not None:
        if i-s>=(22 if s<200 else 11):gaps.append((s/100,i/100)) # a shorter stop belongs to the word: cut it and "บอก" sounds unfinished
        s=None
edl=[];cur=T0;out=.1;M=[(T0,out)]
for g0,g1 in gaps: # no silent parts: only a breath stays
    near=lambda A:min(abs(g1-v) for v in A)<.25
    BR=BREATH;calm=BR and g1<line[BR]+.25;keep=min(g1-g0,(.5 if near(line[1:2]) else .36 if near([v for v,l in zip(line,L) if l.strip()]) else .22) if calm else .10 if near(sect) else .08 if near(line) else .05);c0=g0+keep*.7;c1=g1-keep*.3 # most of what stays is the tail of the word
    if c0-cur>.05:edl.append([cur,c0,out]);out+=c0-cur;M+=[(c0,out),(c1,out)];cur=c1
edl.append([cur,T1,out]);out+=T1-cur;M.append((T1,out));D=round((out+getattr(_m,'TAIL',.6))*FPS)/FPS # TAIL: a part that another part follows has no room at its end
mx,my=zip(*M);f=lambda t:float(np.interp(t,mx,my));tm=lambda an:f(src(an));fr=lambda t:round(t*FPS)/FPS
json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'d':('09_open_palm',.9,6.2),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
st=[fr(tm(a)-.04) for a,_,_ in SH]+[D];st[0]=0
for i,(an,k,o) in enumerate(SH[:-1]): # a very short shot with words holds a little into the next line
    q=st[i+1]-st[i];m=1.7 if k=='Ftitle' else 1.35 if o.get('t') else 1.1
    if q<m and st[i+2]-st[i+1]>2.1:st[i+1]=fr(st[i+1]+min(m-q,.7))
READ=1.9
def early(z,end,lo): # a text comes a little earlier so that it can be read
    z=list(z);m=min(READ,(end-lo)/max(len(z),1))
    for j in range(len(z)-1,-1,-1):z[j]=min(z[j],(z[j+1] if j+1<len(z) else end)-m)
    return [max(v,lo) for v in z]
cuts=[];T=[];E=[];push=[];SP=[];used={}
VN={d[2:]:len(os.listdir(f'{MED}/ska/{d}')) for d in os.listdir(MED+'/ska') if d[:2]=='v_'}
for i,(an,k,o) in enumerate(SH):
    s,e=st[i],st[i+1];assert e-s>.6,(an,k,s,e)
    c=dict(n='W' if k[0]=='W' else k,s=s,e=e,a=an)
    if k[0]=='W':c['clip'],c['lo'],c['hi']=WC[k[1]];c['box']=0
    if k[0] in'VRG':assert k not in used,('used twice',k,an,used[k]);used[k]=an
    if k[0]=='V':
        c['o']=o.get('at',0);need=c['o']+(e-s);have=VN[k[1:]]/24;assert have-need>-1.2,('clip too short',k,an,need,have)
        c['sp']=round(min(o.get('sp',1),(have-.05-c['o'])/(e-s)),3)
    for q in('p','src','up','tag'):
        if q in o:c[q]=o[q]
    lo=s+.05
    if 'ev' in o:c['ev']=[round(max(tm(v)-s-.03,.04),3) for v in o['ev']]
    if 'ring' in o:c['ring']=o['ring']
    if 'bw' in o:c['bw']=1 # the key question: the picture goes black and white
    if 'black' in o:c['black']=round(tm(o['black'])-s,3)
    if 'b' in o:c['b']=[[round(max(tm(v[0])-s-.03,.04),3),*v[1:]] for v in o['b']]
    if 'card' in o:c['card']=[[round(max(tm(v[0])-.03,lo),3),*v[1:]] for v in o['card']]
    t=o.get('t',[]);z=early([max(lo,tm(v[0])-.03) for v in t],e,lo)
    for j,v in enumerate(t):
        en=z[j+1] if j+1<len(t) else e;assert z[j]<e,(an,v);T.append([round(z[j],3),round(en-.004,3),'l',*v[1:]])
    # one sound for each thing that appears; a shot where nothing appears gets one on the cut
    A=[z[j] for j in range(len(t))]+[s+v for v in c.get('ev',[])]+[s+v[0] for v in c.get('b',[])]+[v[0] for v in c.get('card',[])]+([s+.05] if k=='Ftitle' else [])
    if not A or (k[0]!='W' and min(A)-s>.5):A.append(s)
    A.sort();q=[]
    for v in A:
        if not q or v-q[-1]>.34:q.append(v)
    sp={round(tm(v[0]),2):v[1] for v in o.get('snd',[])};dr=[s+c['ev'][j] for j in o.get('door',[])]
    for v in q:
        nm='st_gate' if any(abs(v-d)<.3 for d in dr) else next((sp[d] for d in sp if abs(v-d)<.3),None)
        SP.append([nm or k,v,c])
    cuts.append(c)
    if i and k[0]!='W' and cuts[-2]['n']!='W' and k!='Ftitle' and e-s>1.2 and (not push or s-push[-1]>12):push.append(s)
if T and T[0][0]<.4:T[0][0]=-.3
# The owner's own four sounds carry the clip: shutter on real pictures, bloop on numbers and drawn scenes, click and swoosh by turns on the rest. Never the same one three times in a row.
E=[];alt=0;last=['','']
for nm,v,c in sorted(SP,key=lambda q:q[1]):
    if nm in('kaching','st_gate'):f=nm
    else:
        alt+=1;f='shutter_user' if nm[0]=='R' or nm[:6]=='Vphoto' else 'bloop_user' if nm[0]=='3' or nm[0]=='X' and alt%3 else ('whoosh-short','click_user')[alt%2]
        if last[0]==last[1]==f:f=('whoosh-short','click_user','bloop_user')[(alt+1)%3];f='click_user' if f==last[0] else f
    last=[last[1],f];E.append([f,round(max(v,0),3),{'kaching':-.5,'st_gate':-5}.get(f,-3.5),1.5])
for q,p in zip(E,E[1:]):q[3]=round(min(q[3],max(.15,p[1]-q[1]+.03)),3)
if getattr(_m,'HOOK',0):E=[q for q in E if q[1]>.5] # the clip opens with the owner's impact sound alone (hook_add.py)
y=np.zeros(int(D*SR)+SR,'f4')
for p,q,o in edl:v=x[int(p*SR):int(q*SR)];i=int(o*SR);y[i:i+len(v)]+=v
w=wave.open(S+'voice_cut16.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y[:int(D*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
for c in cuts:
    if c['n']=='W':c['d']='x'
json.dump(dict(cuts=cuts,T=T,push=push,D=D,VN=VN),open('data.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(E,open('sfx.json','w'))
from collections import Counter
W=sum(c['e']-c['s'] for c in cuts if c['n']=='W');k={}
for c in cuts:q=c['n'][:1];k[q]=k.get(q,0)+c['e']-c['s']
print('D',D,'= %d:%02d'%(D//60,D%60),'cuts',len(cuts),{a:'%.0f%%'%(b/D*100) for a,b in k.items()},'\nlongest',sorted([(round(c['e']-c['s'],1),c['n'],c['a']) for c in cuts])[-12:],'\nshort',[(c['n'],c['a'],round(c['e']-c['s'],2)) for c in cuts if c['e']-c['s']<1.2])
print('sounds',len(E),Counter(q[0] for q in E),'slow clips',[(c['n'],c['sp']) for c in cuts if c.get('sp',1)<.85])
A=sorted([c['s'] for c in cuts]+[t[0] for t in T]+[c['s']+v for c in cuts for v in c.get('ev',[])]+[c['s']+v[0] for c in cuts for v in c.get('b',[])]+[D]);print('nothing new for more than 3.3 s',[(round(p,1),round(q-p,1)) for p,q in zip(A,A[1:]) if q-p>3.3])
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../loveza/full/wide.py'),'data.json',S+'voice_cut16.wav'],check=True) # wolf footage: forward only, wide shots only
