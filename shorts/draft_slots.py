# Draft of a long film with no wolf: every wolf shot becomes a numbered slot where the channel owner's video goes,
# with the user's own sounds and calm music. The picture is the old film with the slot cards laid over it.
#   draft_slots.py <loveza|bigc|fastwork> <scratch>   (writes <scratch>/draft/<film>.mp4 and <film>_videos.txt)
import json,os,re,subprocess,sys,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont
from rapidfuzz.distance import Levenshtein
F,S=sys.argv[1],sys.argv[2];H=os.path.dirname(os.path.abspath(__file__));SR=48000
E,OLD,VOICE,AL,NAME={'loveza':('loveza/full','lovely_drink_full_v5','voice/voice.wav','','Lovely Drink'),
 'bigc':('bigc/edit','bigc_full_v4','bgv/v.wav','bgv/','Big C'),
 'fastwork':('fastwork/edit','fastwork_animation_draft_v2',None,None,'Fastwork')}[F]
d=json.load(open(f'{H}/{E}/data.json'));D=d['D'];C=d['cuts'];T=d['T']
L=[l.strip() for l in open(f'{H}/{E.split("/")[0]}/script_voice.txt') if l.strip()]
if VOICE: # when each script line is said, in film time
    edl=json.load(open(f'{H}/{E}/edl.json'));n=lambda s:re.sub(r'[^\wก-๙]|ๆ','',s.lower())
    a='';ai=[];b='';bt=[]
    for i,l in enumerate(L):
        for c in n(l):a+=c;ai.append(i)
    for j,s,e,t in sorted(json.loads(x) for k in range(3) for x in open(f'{S}/{AL}al{k}.txt')):
        t=n(t)
        for q,c in enumerate(t):b+=c;bt.append(s+(e-s)*q/max(len(t),1))
    X=[];Y=[]
    for o in Levenshtein.opcodes(a,b):
        if o.tag=='equal':
            for x in range(o.src_end-o.src_start):X.append(o.src_start+x);Y.append(bt[o.dest_start+x])
    src=[float(np.interp(ai.index(i),X,Y)) for i in range(len(L))]
    spans=[] # by voice time: the opening of a film may play lines out of order
    for a0,a1,o in edl:
        cut=[a0]+[q for q in src if a0<q<a1]+[a1]
        for p,q in zip(cut,cut[1:]):
            t=L[max(0,int(np.searchsorted(src,p+.02,'right'))-1)]
            if spans and spans[-1][2]==t:spans[-1][1]=o+q-a0
            else:spans.append([o+p-a0,o+q-a0,t])
    for i in range(len(spans)-1):spans[i][1]=spans[i+1][0]
    spans[-1][1]=D
else:spans=[(a[0],b[0],a[2]) for a,b in zip(d['guide'],d['guide'][1:]+[[D]])]
slots=[]
for c in C:
    if c['n']!='W':continue
    if slots and c['s']-slots[-1][1]<.05:slots[-1][1]=c['e']
    else:slots.append([c['s'],c['e']])
def lines(s,e):return [(max(a,s),min(b,e),t) for a,b,t in spans if min(b,e)-max(a,s)>.35] or [(s,e,'')]
# cards
O=f'{S}/draft';P=f'{O}/{F}_cards';os.makedirs(P,exist_ok=True)
font=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',z)
W,HH=1280,720;Image.new('RGBA',(W,HH),(0,0,0,0)).save(f'{P}/none.png')
def wrap(dr,t,f,w):
    out=['']
    for word in t.split(' '):
        q=(out[-1]+' '+word).strip()
        if dr.textlength(q,font=f)<=w:out[-1]=q;continue
        if out[-1]:out.append('')
        for ch in word:
            if dr.textlength(out[-1]+ch,font=f)>w and not re.match('[ะ-ฺ็-๎]',ch):out.append('')
            out[-1]+=ch
    return out
def card(name,no,need,text):
    im=Image.new('RGBA',(W,HH),(245,241,236,255));dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((70,56,W-70,HH-56),36,outline=(150,140,130),width=5)
    dr.text((W/2,150),f'ใส่วิดีโอ {no}',font=font(86),fill=(34,34,34),anchor='mm')
    dr.text((W/2,232),f'ต้องการวิดีโอยาว {need:.0f} วินาที',font=font(34),fill=(120,112,104),anchor='mm')
    f=font(52)
    for i,r in enumerate(wrap(dr,text,f,W-260)[:5]):dr.text((W/2,370+i*74),r,font=f,fill=(34,34,34),anchor='mm')
    im.save(name)
seq=[];t=0;txt=[f'{NAME}: วิดีโอที่ต้องส่ง {len(slots)} ช่วง','']
for i,(s,e) in enumerate(slots,1):
    if s-t>.01:seq.append(('none.png',s-t))
    ls=lines(s,e);txt.append(f'วิดีโอ {i}  ({int(s//60)}:{int(s%60):02d}, ยาว {e-s:.0f} วินาที)');txt+=['   '+x[2] for x in ls if x[2]];txt.append('')
    cur=s
    for j,(a,b,l) in enumerate(ls):
        b=e if j+1==len(ls) else b;name=f'{i}_{j}.png';card(f'{P}/{name}',i,e-s,l);seq.append((name,b-cur));cur=b
    t=e
if D-t>.01:seq.append(('none.png',D-t))
open(f'{P}/list.txt','w').write(''.join(f"file '{n}'\nduration {max(x,.001):.4f}\n" for n,x in seq)+f"file '{seq[-1][0]}'\n")
open(f'{O}/{F}_videos.txt','w').write('\n'.join(txt))
# sound: voice, one sound per picture or text change (at least 1.1 s apart), calm music
rd=lambda f,ch=1:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,ch).copy()
N=int(D*SR);m=np.zeros((N,2),'f4')
if VOICE:
    x=rd(f'{S}/{VOICE}')[:,0];v=np.zeros(N+SR,'f4');h=int(.012*SR)
    for a0,a1,o in edl:
        p=x[int(a0*SR):int(a1*SR)].copy();p[:h]*=np.linspace(0,1,len(p[:h]));p[-h:]*=np.linspace(1,0,len(p[-h:]));i=int(o*SR);p=p[:len(v)-i];v[i:i+len(p)]+=p
    m+=(v[:N]*10**(-1.5/20)/np.abs(v).max())[:,None]
ev=[(c['s'],'whoosh_user') for c in C[1:]]
for i,v in enumerate(T):
    money=re.search(r'บาท|ล้าน',str(v[3])+str(v[4]));ev.append((v[0],'kaching' if money else ('click_user','bloop_user')[i%2]))
ev.sort(key=lambda q:(q[0],q[1]=='whoosh_user'));last={'kaching':-99};prev=-9;k=0;K={}
gain={'whoosh_user':-17,'click_user':-13,'bloop_user':-17,'kaching':-19,'shutter_user':-16}
for t,n in ev:
    if t-prev<1.1:continue
    if n=='kaching' and t-last['kaching']<45:n='click_user'
    if n=='whoosh_user':
        k+=1
        if k%5==0:n='shutter_user'
    last[n]=t;prev=t
    if n not in K:
        f=f'{H}/aura/audio/sfx/click_user.wav' if n=='click_user' else f'{S}/sfx/{n}.wav';a=rd(f)[:,0];p=np.abs(a);a=a[int(np.argmax(p>p.max()*.05)):][:int(1.0*SR)];a[-4800:]*=np.linspace(1,0,len(a[-4800:]));K[n]=a*10**(gain[n]/20)/np.abs(a).max()
    i=max(0,int(t*SR));a=K[n][:N-i];m[i:i+len(a)]+=a[:,None]
songs=['rynos','dr_bittersweet','smooth','walking','fretless','coolvibes','george','poppers','dr_allthis','dr_morning']
i=0;j=0;f3=3*SR
while i<N:
    a=rd(f'{S}/mus3/{songs[j%len(songs)]}.mp3',2);j+=1;nz=np.nonzero(np.abs(a).max(1)>np.abs(a).max()*.02)[0];a=a[nz[0]:nz[-1]]
    a*=10**(-31/20)/np.sqrt((a**2).mean());a=a[:N-i]
    w=min(f3,len(a)//2);a[:w]*=np.linspace(0,1,w)[:,None];a[-w:]*=np.linspace(1,0,w)[:,None];m[i:i+len(a)]+=a;i+=len(a)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',('volume=3.5dB,' if VOICE else 'volume=9dB,')+'aresample=192000,alimiter=limit=0.75:level=0:attack=3:release=60,aresample=48000',f'{O}/{F}.wav'],input=m.astype('<f4').tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{S}/{OLD}.mp4','-f','concat','-safe','0','-i',f'{P}/list.txt','-i',f'{O}/{F}.wav','-filter_complex',
 '[0:v]scale=1280:720[b];[1:v]fps=24,format=rgba[c];[b][c]overlay=eof_action=pass,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','veryfast','-crf','27','-c:a','aac','-b:a','128k','-t',str(D),'-movflags','+faststart',f'{O}/{F}.mp4'],check=True)
print(F,'slots',len(slots),'seconds to fill',round(sum(e-s for s,e in slots)),'size MB',os.path.getsize(f'{O}/{F}.mp4')//1000000)
