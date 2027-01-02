# With no argument the line lengths are guessed from the letter count, for a draft before the voice exists.
# shots.py + script + aligned voice -> edl.json, data.json (cuts, texts), sfx.json, cut voice at 16 kHz.  build.py <scratch with al0-2.txt and asr/v16.wav>
import json,re,sys,wave,hashlib,numpy as np
from rapidfuzz.distance import Levenshtein
from shots import SH,SECT,STORY,FX
PAD=0.036;V=len(sys.argv)>1;S=sys.argv[1]+'/' if V else '';FPS=24;SR=16000;L=[l.strip() for l in open('../script_voice.txt') if l.strip()];fr=lambda t:round(t*FPS)/FPS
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
    # voice left out: the recording says 'with the words...' and never says which words. Third value: pause that keeps all later cuts on whole frames
    DROP=(358.55,360.0,PAD)
    for i,l in enumerate(L):
        for p,c in enumerate(n(l)):a+=c;ai.append((i,p))
    for j,s,e,t in seg:
        t=n(t)
        for q,c in enumerate(t):
            v=s+(e-s)*q/max(len(t),1)
            if not DROP[0]-.2<v<DROP[1]:b+=c;bt.append(v)
    X=[];Y=[];idx={v:i for i,v in enumerate(ai)}
    for o in Levenshtein.opcodes(a,b):
        if o.tag=='equal':
            for x in range(o.src_end-o.src_start):X.append(o.src_start+x);Y.append(bt[o.dest_start+x])
    on=np.array([s for _,s,_,_ in seg])
    def src(an): # voice time of "line" or "line:phrase", moved to the nearest speech start
        l,_,p=an.partition(':');l=int(l);q=n(L[l]).find(n(p)) if p else 0;assert q>=0,(an,L[l]);t=float(np.interp(idx[(l,q)],X,Y));d=on-t;c=d[np.abs(d).argmin()];return t+c if abs(c)<(.22 if p else .45) else t
    w=wave.open(S+'asr/v16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768;h=SR//100;x[int(DROP[0]*SR):int(DROP[1]*SR)]=0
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
        keep=min(g1-g0,.16 if near(sect) else .07 if near(line) else .05)+(DROP[2] if g0<DROP[0]<g1 else 0);c0=g0+keep*.4;c1=g1-keep*.6
        if c0-cur>.05:edl.append([cur,c0,out]);out+=c0-cur;M+=[(c0,out),(c1,out)];cur=c1
    edl.append([cur,T1,out]);out+=T1-cur;M.append((T1,out));D=round((out+.5)*FPS)/FPS
    mx,my=zip(*M);f=lambda t:float(np.interp(t,mx,my));tm=lambda an:f(src(an));
    json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
    guide=[]
json.dump([[round(i,3) for i in e] for e in edl],open('edl.json','w'))
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'d':('10_push_in_closeup',.9,6.2),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
st=[fr(tm(a)-.04) for a,_,_ in SH]+[D];st[0]=0
for i,(an,k,o) in enumerate(SH[:-1]): # a very short shot with words holds a little into the next line
    q=st[i+1]-st[i];w=1.5 if k=='Ftitle' or o.get('t') else 0
    if q<w and st[i+2]-st[i+1]>2.2:st[i+1]=fr(st[i+1]+min(w-q,.8))
READ=1.9 # seconds a text or a 3D sign should stay
def early(z,end,lo): # move starts earlier so each one can be read; share the time when the shot is short
    z=list(z);m=min(READ,(end-lo)/max(len(z),1))
    for j in range(len(z)-1,-1,-1):z[j]=min(z[j],(z[j+1] if j+1<len(z) else end)-m)
    return [max(v,lo) for v in z]
cuts=[];T=[];E=[];push=[]
for i,(an,k,o) in enumerate(SH):
    s,e=st[i],st[i+1];assert e-s>.6,(an,k,s,e)
    c=dict(n='W' if k[0]=='W' else k,s=s,e=e,a=an)
    if k[0]=='W':c['clip'],c['lo'],c['hi']=WC[k[1]];c['box']=int(any(v[1]=='b' for v in o.get('t',[])));c['z']=[1,1.07,1.16][i%3]
    if 'p' in o:c['p']=o['p']
    if 'v' in o:c['v']=o['v']
    if 'asm' in o:c['asm']=1
    if 'note' in o:c['note']=o['note']
    if 'i' in o:c['i']=o['i'].split()
    if 'ev' in o:c['ev']=[round(max(tm(v)-s,.02),3) for v in o['ev']]
    if 'ev' in o and k[:3]=='3Dx':c['ev'][-1]=round(max(min(c['ev'][-1],e-s-o.get('h',1.6)),c['ev'][-2]+.45 if len(c['ev'])>1 else .05),3)
    if 'black' in o:c['black']=round(tm(o['black'])-s,3)
    t=o.get('t',[]);z=early([max(s+.08,tm(v[0])-.03) for v in t],e,s+.08)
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
# Sound plan: STORY in shots.py says shot, moment and sound. Each starts exactly on that change in the picture and stops with its shot.
Q=[];KEEP={'sob':1.3,'aww':2.4,'gasp':1.2,'choir':3,'snore':2.6,'cricket':3,'sneaky':1.6,'clap1':1.8,'st_murmur':3,'st_aircon':3,'st_cafe':3.4,'typing_user':1.6,'st_tick':2.4,'st_heart':2.4,'st_trombone':2.6,'st_water':2.2,'run':1.6,'cow':1.6,'st_cheer':2,'st_drum':1.8}
ST=dict((v.split('|')[0],v.split('|')[1]) for v in STORY.strip().split('\n'));assert set(ST)<={c['a'] for c in cuts},set(ST)-{c['a'] for c in cuts}
FXS=dict(v.split('|') for v in FX.strip().split('\n'));fx=[]
for c in cuts:
    tx=[v[0] for v in T if c['s']<=v[0]<c['e']]
    if c['a'] in FXS:k,q=FXS[c['a']].split();t=c['s'] if k=='s' else tx[0] if k[0]=='t' else c['s']+c['ev'][int(k[1])];fx.append([round(t,3),c['e'],q])
    for q in ST.get(c['a'],'').split(', '):
        if not q:continue
        k,snd=q.split();P={'e':[c['s']+u for u in c.get('ev',[])],'t':tx,'c':[c['s']+u for u in c.get('cut',[])]}.get(k[0],[]);t=c['s'] if k=='s' else c['s']+float(k[1:]) if k[0]=='@' else P[int(k[1:])] if int(k[1:])<len(P) else None
        if t is None:print('no such moment',c['a'],c['n'],q,{a:len(b) for a,b in dict(t=tx,e=c.get('ev',[]),c=c.get('cut',[])).items()});continue
        Q.append((snd,t,.5 if snd=='kaching' else -3.5,min(KEEP.get(snd,1.5),c['e']-t+.12)))
# One text or sign = one sound. A sound that lands on no text, sign or chapter title goes out; of two on the same text the later one stays. Only the doors and moments written with @ (drawn labels) may stand alone.
AT={q.split()[0]+q.split()[1]+k for k,v in ST.items() for q in v.split(', ') if q[:1]=='@'};out=[]
for c in cuts:
    M=sorted([v[0] for v in T if c['s']<=v[0]<c['e']]+[c['s']+u for u in c.get('ev',[])]+([c['s']] if c['n']=='Ftitle' else []));got={}
    for q in sorted([q for q in Q if c['s']-.001<=q[1]<c['e']-.001],key=lambda q:q[1]):
        if q[0]=='st_gate' or any(abs(c['s']+float(a[1:5])-q[1])<.002 and a.endswith(q[0]+c['a']) for a in AT):out.append(q);continue
        j=min(range(len(M)),key=lambda j:abs(M[j]-q[1]),default=None)
        if j is not None and abs(M[j]-q[1])<=.2:got[j]=q
        else:print('sound without a text, left out',round(q[1],2),q[0],c['a'])
    out+=got.values()
Q=out
# The user's own four sounds carry the whole clip: bloop on number and drawing scenes, swoosh, click and camera shutter by turns on everything else. Only the cash register (key money moments) and the doors are kept besides.
Q.sort(key=lambda q:q[1]);tn=0
WORDS={'still','want','choice','full','drawer','kick','much','lift','why','buyon','invest','cam','lost','dunno','twoshops','watch','studio','wait','stop','wall','fans','night','plan','member0','have','pockets','fake','ask','other','copy','notsame','three','you','follow'} # scenes with words, not numbers: the other three take turns, so the bloop does not get boring
for i,(f,t,g,mx) in enumerate(Q):
    if f in('kaching','st_gate'):continue
    c=next(c for c in cuts if c['s']-.001<=t<c['e'])
    if c['n'].startswith('3D') and c['n'][3:] not in WORDS:f='bloop_user'
    else:f=('whoosh-short','click_user','shutter_user')[tn%3];tn+=1
    Q[i]=(f,t,-3.5,min(1.5,c['e']-t+.12))
E=sorted(Q,key=lambda q:q[1])
BED={'st_murmur','st_aircon','st_cafe','cricket','snore','choir','st_tick','typing_user','st_water','st_heart','impact-bass-1','st_gate'} # one sound at a time: a sound stops when the next one starts
E=[q if q[0] in BED else (*q[:3],min([q[3]]+[p[1]-q[1]+.03 for p in E if p[1]-q[1]>.12])) for q in E]
for q,p in zip(E,E[1:]):
    if p[1]-q[1]<.6 and not {q[0],p[0]}&BED and any(c['s']-.03<=q[1] and p[1]<c['e'] for c in cuts):print('two sounds close together',round(q[1],2),q[0],p[0])
for t,w in [(v[0],v[4]) for v in T]+[(c['s']+u,c['a']+c['n']+' sign') for c in cuts for u in c.get('ev',[])]: # every text and sign that appears must be heard
    if min(abs(q[1]-t) for q in E)>.2:print('no sound for',round(t,2),w)
assert {q[0] for q in E}<={'bloop_user','whoosh-short','click_user','shutter_user','kaching','st_gate'}
assert not {q[0] for q in E}&{'deflate','st_trombone','st_groan','bitfall','bitjump','boing','cow','sneaky','snore','pop','st_boxdrop','thud','st_clink'}
if V:
  y=np.zeros(int(D*SR)+SR,'f4')
  for p,q,o in edl:v=x[int(p*SR):int(q*SR)];i=int(o*SR);y[i:i+len(v)]+=v
  w=wave.open(S+'voice_cut16.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y[:int(D*SR)],-1,1)*32767).astype('<i2').tobytes());w.close()
  for c in cuts:
      if c['n']=='W':c['d']=c['clip'][:2]+'_'+hashlib.md5(y[int(c['s']*SR):int(c['e']*SR)].tobytes()+json.dumps([c['lo'],c['hi'],c['s']]).encode()).hexdigest()[:10]
T=[[t[0],round(min(t[1],next(c['e'] for c in cuts if c['s']-1e-3<=t[0]<c['e'])-.004),3),*t[2:]] for t in T] # gone before the next shot's first frame
json.dump(dict(fx=fx,cuts=cuts,T=T,push=push,D=D,guide=guide),open('data.json','w'),ensure_ascii=False,separators=(',',':'));json.dump([[q[0],round(q[1],3),*q[2:]] for q in E],open('sfx.json','w'))
W=sum(c['e']-c['s'] for c in cuts if c['n']=='W');k={}
for c in cuts:q=c['n'];q='W' if q=='W' else q[:2] if q[0]=='3' else q[0];k[q]=k.get(q,0)+c['e']-c['s']
print('D',D,'= %d:%02d'%(D//60,D%60),'cuts',len(cuts),{a:'%.0f%%'%(b/D*100) for a,b in k.items()},'\nlongest',sorted([(round(c['e']-c['s'],1),c['n'],c['a']) for c in cuts])[-8:],'\nshort',[(c['n'],c['a'],round(c['e']-c['s'],2)) for c in cuts if c['e']-c['s']<1.2])
r=0;R=[]
for c in cuts:
    r=r+c['e']-c['s'] if c['n']=='W' else 0;R.append((round(r,1),c['a']))
print('longest wolf run',max(R))
