# shots.py + script -> data.json (cuts, texts), sfx.json.  build.py
# No voice yet: every line gets a length from its letter count, at the speed of the Lovely Drink voice. With a voice, only tm() changes (align as in ../../loveza/full/build.py).
import json,re
from shots import SH,SECT
FPS=24;L=[l.strip() for l in open('../script_voice.txt') if l.strip()]
n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
A=[];t=.15
for i,l in enumerate(L):
    if i in SECT:t+=.55
    d=.18+len(n(l))*.0705+.3*l.count('...');A.append((t,d));t+=d+.3
D=round((t+1)*FPS)/FPS;fr=lambda v:round(v*FPS)/FPS
def tm(an):
    l,_,p=an.partition(':');l=int(l);s,d=A[l];q=n(L[l]).find(n(p)) if p else 0;assert q>=0,(an,L[l]);return s+d*q/max(len(n(L[l])),1)
WC={'a':('09_open_palm',.5,5.2),'b':('09_open_palm',5.2,9.3),'c':('02_hands_together',3.45,6.9),'d':('10_push_in_closeup',.9,6.2),'p':('08_point_at_you',.5,7.6),'n':('07_count_123',.5,9.3),'w':('01_wave',.5,8.8)}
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
for i,c in enumerate(cuts[1:],1):
    if c['s'] in push:E.append(('whoosh-short',c['s']-.05,-24,.6))
    elif c['s']-cuts[i-1]['s']>1:E.append(('click_user',c['s'],-20,.3))
json.dump(dict(cuts=cuts,T=T,push=push,D=D,guide=[[round(s,2),round(s+d+.25,2),l] for (s,d),l in zip(A,L)]),open('data.json','w'),ensure_ascii=False,separators=(',',':'));json.dump([[q[0],round(q[1],3),*q[2:]] for q in E],open('sfx.json','w'))
json.dump([],open('edl.json','w'))  # voice pieces: none yet
W=sum(c['e']-c['s'] for c in cuts if c['n']=='W');k={}
for c in cuts:q=c['n'];q='W' if q=='W' else q[:2] if q[0]=='3' else q[0];k[q]=k.get(q,0)+c['e']-c['s']
print('D',D,'= %d:%02d'%(D//60,D%60),'cuts',len(cuts),{a:'%.0f%%'%(b/D*100) for a,b in k.items()},'\nlongest',sorted([(round(c['e']-c['s'],1),c['n'],c['a']) for c in cuts])[-8:],'\nshort',[(c['n'],c['a'],round(c['e']-c['s'],2)) for c in cuts if c['e']-c['s']<1.2])
r=0;R=[]
for c in cuts:
    r=r+c['e']-c['s'] if c['n']=='W' else 0;R.append((round(r,1),c['a']))
print('longest wolf run',max(R))
