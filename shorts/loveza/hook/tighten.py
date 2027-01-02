# Cut silence out of the hook: shortens every quiet gap in the voice and moves cuts, text, sounds with it.
# tighten.py voice.wav   (rewrites edl.json, cuts.json, main.js, mix.py, render.js in place; run once per new edit)
import json,re,subprocess,sys,ast,numpy as np
SR=16000;KEEP=.16;MIN=.28;CARD=1.6
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
E=json.load(open('edl.json'));end=max(t+b-a for a,b,t in E);v=np.zeros(int((end+.5)*SR),'f4')
for a,b,t in E:s=x[int(a*SR):int(b*SR)];i=int(t*SR);v[i:i+len(s)]+=s
n=SR//100;db=20*np.log10(np.sqrt((v[:len(v)//n*n].reshape(-1,n)**2).mean(1))+1e-7);on=db>-46
on=np.convolve(on,np.ones(9),'same')>0          # 40 ms of air each side of speech
g=[];s=None
for i,o in enumerate(list(on)+[1]):
    if not o and s is None:s=i
    if o and s is not None:
        if (i-s)/100>=MIN:g.append((s/100,i/100))
        s=None
last=g.pop() if g and g[-1][1]>=len(on)/100-.02 else (end,end)
f=lambda t:t-sum(min(max(t-a,0)*(b-a-KEEP)/(b-a),b-a-KEEP) for a,b in g)
new=[]
for a,b,t in E:
    p=t
    for q,r in g+[(1e9,1e9)]:
        if r<=t or q>=t+b-a:continue
        if q-p>.03:new.append([a+p-t,a+q+KEEP/2-t if q+KEEP/2<t+b-a else b,f(p)])
        p=max(r-KEEP/2,p)
    if t+b-a-p>.03:new.append([a+p-t,b,f(p)])
json.dump([[round(i,3) for i in e] for e in new],open('edl.json','w'))
R=lambda t:round(f(t),3);D=round(f(last[0])+.12+CARD,2)
c=json.load(open('cuts.json'));card=round(D-CARD,3)
for i in c:i[2]=R(i[2]);i[3]=R(i[3])
c[-2][3]=c[-1][2]=card;c[-1][3]=D+2;json.dump(c,open('cuts.json','w'),ensure_ascii=False)
m=open('main.js').read();a=m.index('const T=')+8;b=m.index('];',a)+1;T=json.loads(m[a:b])
for i in T:i[0]=R(i[0]);i[1]=R(i[1])
m=m[:a]+json.dumps(T,ensure_ascii=False)+m[b:]
m=re.sub(r"const PUSH=\[(.*?)\]",lambda k:'const PUSH=['+','.join(str(R(float(i))) for i in k[1].split(','))+']',m)
m=re.sub(r"'Rfridge'\?([\d.]+)",lambda k:f"'Rfridge'?{R(float(k[1]))}",m);open('main.js','w').write(m)
s=open('mix.py').read();a=s.index('\nE=[')+3;b=s.index('\n',a);L=ast.literal_eval(s[a:b])
L=[(q,card if q=='thud' and t>67 else R(t),d,l) for q,t,d,l in L]
s=s[:a]+repr(L)+s[b:];s=re.sub(r"D=[\d.]+",f"D={D}",s,1);open('mix.py','w').write(s)
r=open('render.js').read();open('render.js','w').write(re.sub(r"DUR=[\d.]+",f"DUR={D}",r))
print('gaps cut',len(g),'seconds removed',round(sum(b-a-KEEP for a,b in g),2),'new length',D)
for i in c:print(i[0],i[2],i[3],round(min(i[3],D)-i[2],2))
