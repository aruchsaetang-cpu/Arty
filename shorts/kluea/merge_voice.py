# Two recordings -> one voice in the order of script_voice.txt.  merge_voice.py <scratch>
# klv = first recording (text klv/v2.txt), klv2 = new lines (text KlueaTCG_only_new_lines.txt). Writes klm/v.wav, klm/al0-2.txt; then resample to klm/asr/v16.wav
# Neighbouring lines of one recording stay one piece; cuts are made only in the quiet spot before a line.
import json,re,sys,wave,os,numpy as np
from rapidfuzz.distance import Levenshtein
S=sys.argv[1]+'/';n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
rd=lambda f:[l.strip() for l in open(f) if l.strip()]
class Rec:
    def __init__(o,d,txt):
        o.d=d;o.L=rd(txt);o.seg=sorted(json.loads(x) for k in range(3) for x in open(S+d+f'/al{k}.txt'));a='';st=[];b='';bt=[]
        for l in o.L:st.append(len(a));a+=n(l)
        for j,s,e,t in o.seg:
            t=n(t);b+=t;bt+=[s+(e-s)*q/max(len(t),1) for q in range(len(t))]
        X=[];Y=[]
        for p in Levenshtein.opcodes(a,b):
            if p.tag=='equal':X+=range(p.src_start,p.src_end);Y+=bt[p.dest_start:p.dest_end]
        w=wave.open(S+d+'/v.wav');o.sr=w.getframerate();o.x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768;h=o.sr//100
        db=20*np.log10(np.sqrt((o.x[:len(o.x)//h*h].reshape(-1,h)**2).mean(1))+1e-7);q=db<-42;G=[];s=None
        for i,v in enumerate(q):
            if v and s is None:s=i
            if not v and s is not None:
                if i-s>=7:G.append((s/100,i/100))
                s=None
        G.append((s/100 if s else len(q)/100,len(q)/100));o.G=G;o.st=[];o.weak=[]
        for i,l in enumerate(o.L):
            t=float(np.interp(st[i],X,Y));c=[g for g in G if abs(g[1]-t)<.6] # the pause that ends where the line starts; longer pauses win
            g=min(c,key=lambda g:abs(g[1]-t)-min(g[1]-g[0],.6)*.8) if c else (t,t)
            if not c or (g[1]-g[0]<.12 and i):o.weak.append((l,round(t,2),g))
            o.st.append(g)
        o.end=G[-1][0];o.rms=float(np.sqrt((o.x[np.abs(o.x)>.01]**2).mean()))
A=Rec('klv',S+'klv/v2.txt');B=Rec('klv2',S+'KlueaTCG_only_new_lines.txt');print('level',round(20*np.log10(B.rms/A.rms),2),'dB; short pauses',A.weak,B.weak)
raw=open('script_voice.txt').read().split('\n');runs=[];sec=True
for l in raw:
    l=l.strip()
    if not l:sec=True;continue
    R=B if l in B.L else A;i=R.L.index(l)
    if runs and runs[-1][0] is R and runs[-1][2]==i-1:runs[-1][2]=i
    else:runs.append([R,i,i,sec])
    sec=False
sr=A.sr;out=[np.zeros(sr//5,'f4')];t=.2;al=[]
for R,i,j,sec in runs:
    g=.5 if sec else .3;out.append(np.zeros(int(g*sr),'f4'));t+=int(g*sr)/sr
    s0=max(R.st[i][1]-.07,R.st[i][0]);s1=min((R.st[j+1][0] if j+1<len(R.L) else R.end)+.1,(R.st[j+1][1] if j+1<len(R.L) else 1e9))
    v=R.x[int(s0*sr):int(s1*sr)]*(A.rms/R.rms);m=int(.02*sr);v[:m]*=np.linspace(0,1,m);v[-m:]*=np.linspace(1,0,m)
    for _,s,e,x in R.seg: # recogniser text that falls inside this piece
        a,b=max(s,s0),min(e,s1)
        if b-a>.08:x=n(x);al.append([len(al),round(t+a-s0,2),round(t+b-s0,2),x[round((a-s)/(e-s)*len(x)):round((b-s)/(e-s)*len(x))]])
    print(f'{R.d:5}{s0:7.2f}-{s1:7.2f} -> {t:7.2f}  {R.L[i][:34]} ... {R.L[j][-26:]}');out.append(v);t+=len(v)/sr
y=np.clip(np.concatenate(out+[np.zeros(sr//2,'f4')]),-1,1);os.makedirs(S+'klm/asr',exist_ok=True)
w=wave.open(S+'klm/v.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
for q in range(3):open(S+f'klm/al{q}.txt','w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in al[q::3]))
print(len(runs),'pieces',round(len(y)/sr,1),'s')
