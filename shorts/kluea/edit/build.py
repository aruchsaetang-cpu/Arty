# With no argument the line lengths are guessed from the letter count, for a draft before the voice exists.
# shots.py + script + aligned voice -> edl.json, data.json (cuts, texts), sfx.json, cut voice at 16 kHz.  build.py <scratch with al0-2.txt and asr/v16.wav>
import json,re,sys,wave,hashlib,numpy as np
from rapidfuzz.distance import Levenshtein
from shots import SH,SECT,STORY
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
    db=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7);sp=np.convolve(db>-40,np.ones(7),'same')>0
    T0=max(0,np.flatnonzero(sp)[0]/100-.06);T1=min(len(x)/SR,np.flatnonzero(sp)[-1]/100+.15);sect=[src(str(i)) for i in SECT];line=[src(str(i)) for i in range(len(L))];gaps=[];s=None
    for i in range(int(T0*100),len(sp)):
        if not sp[i] and s is None:s=i
        if sp[i] and s is not None:
            if i-s>=9:gaps.append((s/100,i/100))
            s=None
    edl=[];cur=T0;out=.1;M=[(T0,out)]
    for g0,g1 in gaps: # short pauses stay, long ones are cut
        near=lambda A:min(abs(g1-v) for v in A)<.25
        keep=min(g1-g0,.16 if near(sect) else .07 if near(line) else .05);c0=g0+keep*.4;c1=g1-keep*.6
        if c0-cur>.05:edl.append([cur,c0,out]);out+=c0-cur;M+=[(c0,out),(c1,out)];cur=c1
    edl.append([cur,T1,out]);out+=T1-cur;M.append((T1,out));D=round((out+.5)*FPS)/FPS
    mx,my=zip(*M);f=lambda t:float(np.interp(t,mx,my));tm=lambda an:f(src(an));
    json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
    guide=[]
json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'d':('10_push_in_closeup',.9,6.2),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
st=[fr(tm(a)-.04) for a,_,_ in SH]+[D];st[0]=0;cuts=[];T=[];E=[];push=[]
for i,(an,k,o) in enumerate(SH):
    s,e=st[i],st[i+1];assert e-s>.6,(an,k,s,e)
    c=dict(n='W' if k[0]=='W' else k,s=s,e=e,a=an)
    if k[0]=='W':c['clip'],c['lo'],c['hi']=WC[k[1]];c['box']=int(any(v[1]=='b' for v in o.get('t',[])));c['z']=[1,1.07,1.16][i%3]
    if 'p' in o:c['p']=o['p']
    if 'v' in o:c['v']=o['v']
    if 'asm' in o:c['asm']=1
    if 'i' in o:c['i']=o['i'].split()
    if 'ev' in o:c['ev']=[round(tm(v)-s,3) for v in o['ev']]
    if 'black' in o:c['black']=round(tm(o['black'])-s,3)
    t=o.get('t',[]);z=[max(s+.08,tm(v[0])-.03) for v in t]
    if k=='K':c['t']=[round(v-s,3) for v in z]
    for j,v in enumerate(t):
        en=e if j+1==len(t) else z[j+1];assert z[j]<e,(an,v);T.append([round(z[j],3),round(en,3),'k' if k=='K' else 'l' if k[0] in 'RV' and v[1]=='b' else v[1],*v[2:]])
    E+=[(v[1],tm(v[0]),v[2],1.4) for v in o.get('s',[])];cuts.append(c)
    if i and k[0]!='W' and cuts[-2]['n']!='W' and k!='Ftitle' and e-s>1.2 and (not push or s-push[-1]>12):push.append(s)
# Fast cutting: no picture stays longer than about 3 s. Long drawn, 3D and real shots get inner cuts (c['cut'], seconds from the shot start) and main.js reframes at each one.
MAX=3.2;ln=[tm(str(i)) for i in range(len(L))]
def video(c): # real clips: the pieces one after the other, a closer view when one piece runs long, slowed a little when short
    n=c['e']-c['s'];av=sum(b-a for _,a,b in c['v'])/24;c['sp']=round(min(1,(av-.05)/n),3);assert c['sp']>.7,(c['a'],n,av)
    use=[(b-a)/24/c['sp'] for _,a,b in c['v']];r=n/sum(use);t=0;g=[];z=0
    for (f,a,b),u in zip(c['v'],use):
        u*=r;m=max(1,int(np.ceil(u/3.0)))
        for j in range(m):g.append([round(round(t*24)/24,4),f,a+round(j*u/m*24*c['sp']),(z+j)%2]);t+=u/m
        z+=m
    c['seg']=g;c['cut']=[q[0] for q in g[1:]];del c['v']
for c in cuts:
    if c['n']=='W' or c['n']=='Ftitle':continue
    if c['n'].startswith('3Dx'):c['cut']=[];continue
    if 'v' in c:video(c);continue
    X0=c['e']-c['s'];K=sorted({round(v,2) for v in c.get('ev',[])}|{round(v[0]-c['s'],2) for v in T}|{round(v-c['s'],2) for v in ln});p=0;c['cut']=[]
    if c['n']=='K':c['cut']=[round(v*24)/24 for v in c['t'][1:]];p=(c['cut'] or [0])[-1]
    if c['n']=='K' and c['cut'] and c['cut'][0]>MAX+.6:c['cut'].insert(0,round(c['cut'][0]*12)/24)
    while X0-p>MAX+.3:
        o=[k for k in K if p+1.5<=k<=p+MAX and X0-k>=1.1];p=o[-1] if o else p+min(2.8,(X0-p)/2);c['cut'].append(round(p*24)/24)
# Sound plan: STORY acts out the words; then text and cuts that are still silent get a light sound. No pop sound at all.
Q=[(f,tm(a),d,m) for a,f,d,m in STORY];free=lambda t,g:all(abs(q[1]-t)>=g for q in Q)
for q in E:
    if q[0]!='pop' and free(q[1],.9):Q.append(q)
for c in cuts:
    if c['n']=='Ftitle':Q+=[('riser',c['s']-1.4,-22,1.45),('impact-bass-1',c['s']+.02,-14,1.4)]
j=0
for c in cuts:
    if c['s'] in push and free(c['s'],.7):Q.append(('whoosh-short',c['s']-.05,-18,.6))
    elif c['n'][0] in 'RV' and free(c['s'],.7):Q.append(('shutter',c['s']+.02,-17,.6))
    for u in c.get('cut',[]):
        if free(c['s']+u,.7):Q.append((('swipe','mouse_user','whoosh-short')[j%3],c['s']+u-.02,-19,.6));j+=1
for v in T:
    if free(v[0],1.3):Q.append((('key-press','click-soft','ding_user')[j%3],v[0],(-16,-15,-23)[j%3],1.2));j+=1
E=sorted(Q,key=lambda q:q[1]);assert not any(q[0]=='pop' for q in E)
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
