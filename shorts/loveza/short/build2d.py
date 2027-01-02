# python3 build2d.py voice.wav sfx_dir song.mp3 out_mix.wav : trims long pauses, times short2d.html to the voice, mixes sound
import sys,subprocess,re,json,unicodedata,numpy as np
voice,X,song,out=sys.argv[1:5];SR=48000
def load(p,ch=2):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,ch).copy()
# voice = first take up to 3.96 s + the re-recorded second line (3.76 s) + first take from 8.08 s
# phrase start/end in that joined voice (seconds), from the speech recogniser, and the words of each
PH=[(0.0, 1.79, ['ทำไม', 'น้ำที่ขายดี']),
 (1.93, 3.8, ['ถึงตาย', 'ในสี่เดือน']),
 (3.98, 5.06, ['น้ำ', 'Lovely Drink']),
 (5.2, 7.69, ['สามเดือนแรก', 'ขายจน', 'แทบไม่ทัน']),
 (7.82, 9.2, ['แล้วอยู่ดี ๆ', 'ก็หยุดผลิต']),
 (9.69, 11.16, ['เงินหายไป', 'หลักสิบล้านบาท']),
 (11.97, 13.82, ['ขายไม่ดี', 'แล้วเจ๊ง', 'อันนี้เข้าใจได้']),
 (14.1, 15.71, ['แต่ขายดี', 'แล้วเจ๊ง']),
 (16.06, 17.04, ['มันต้องมี', 'คนร้าย']),
 (17.88, 19.59, ['ผู้ต้องสงสัย', 'มีห้าราย']),
 (19.96, 21.4, ['ไม่มีรายไหน', 'เป็นคนเลยนะ']),
 (21.95, 23.23, ['แล้วรายที่', 'ทุกคนชี้...']),
 (23.76, 24.45, ['ไม่ใช่ตัวจริง']),
 (25.2, 26.7, ['ใครฆ่า', 'น้ำขวดนี้']),
 (26.87, 28.05, ['ติดตามต่อ', 'คลิปเต็ม'])]
v=load(voice,1)[:,0];parts=[];T=[];t=0.0
for i,(a,b,_) in enumerate(PH):
    s=max(0,a-.05);e=min(len(v)/SR,b+.11)
    if i+1<len(PH):e=min(e,PH[i+1][0]-.05)
    p=v[int(s*SR):int(e*SR)].copy();f=int(.012*SR);p[:f]*=np.linspace(0,1,f);p[-f:]*=np.linspace(1,0,f);parts.append(p);T.append((t+a-s,t+b-s,t));t+=len(p)/SR
END=round(t+.9,2);vo=np.concatenate(parts+[np.zeros(int(.9*SR),'f4')])
seen=lambda w:sum(1 for c in w if unicodedata.category(c)!='Mn' and c not in ' .ๆ')
W=[];at={}
for i,((a,b,words),(s,e,_)) in enumerate(zip(PH,T)):
    n=sum(map(seen,words));k=0
    for w in words:W.append([round(s+(e-s)*k/n,2),w]);at[(i,w)]=W[-1][0];k+=seen(w)
P=[x[2] for x in T] # start of each phrase, in the trimmed voice
# [start, kind, card, time offset inside the scene, length the scene was drawn for]
S=[[0,'five5'],[at[(0,'น้ำที่ขายดี')]+.25,'graph',None,0,1.3],[P[1],'fall',['อยู่ได้ไม่ถึง','4','เดือน'],0,1.4],[P[2],'owners',None,0,1.1],
 [P[3],'four'],[at[(3,'ขายจน')],'shelf',None,0,1.7],[P[4],'sign'],[at[(4,'ก็หยุดผลิต')],'stop',None,0,.8],[P[5],'coins',['เงินหายไป','35','ล้าน'],0,2.1],
 [P[6],'scale',None,0,2.1],[P[7],'two'],[P[8],'shadow',None,0,1.2],[P[9],'suspects',None,0,1.6],[P[10],'suspects',None,2.0,1],
 [P[11],'wrong',None,0,1],[P[12],'wrong',None,1.3,1],[P[13],'end',None,0,2]]
for i,s in enumerate(S):
    s+=[None,0,1][len(s)-2:] if len(s)<5 else []
    n=S[i+1][0] if i+1<len(S) else END
for i,s in enumerate(S):
    n=S[i+1][0] if i+1<len(S) else END;off,want=s[3],s[4];s[0]=round(s[0],2)
    s[4]=1 if s[1] in('wrong','suspects') and off else round(max(1,want/max(.3,n-s[0])),2)
h=open('short2d.html').read()
h=re.sub(r'const SHOTS=\[.*?\],END=[\d.]+;',lambda m:'const SHOTS='+json.dumps(S,ensure_ascii=False)+f',END={END};',h,flags=re.S)
h=re.sub(r'const W=\[\[.*?\]\];\n',lambda m:'const W='+json.dumps(W,ensure_ascii=False)+';\n',h,flags=re.S)
h=re.sub(r'const\[a,k,c,off=0\]=SHOTS\[i\],b=SHOTS\[i\+1\]\?\.\[0\]\?\?END,u=[^;]*;',"const[a,k,c,off=0,sp=1]=SHOTS[i],b=SHOTS[i+1]?.[0]??END,u=(t-a)*sp+off;",h)
open('short2d.html','w').write(h)
# sound: voice on top, one quiet song, small effects
N=len(vo);g=.11/np.sqrt((vo[np.abs(vo)>.02]**2).mean());vo=np.clip(vo*g,-.9,.9)
m=load(song)[:N];m=np.pad(m,((0,N-len(m)),(0,0)));m*=.022/np.sqrt((m**2).mean());m[:SR//2]*=np.linspace(0,1,SR//2)[:,None];m[-SR:]*=np.linspace(1,0,SR)[:,None];m+=vo[:,None]
def put(n,t,vol):
    a=load(f'{X}/{n}.wav');i=np.nonzero(np.abs(a).max(1)>np.abs(a).max()*.05)[0][0];a=a[i:i+SR];a*=vol/np.abs(a).max();k=int(t*SR);a=a[:N-k];m[k:k+len(a)]+=a
for s in S:
    t,k,off=s[0],s[1],s[3]
    if k in('five5','four','sign','two'):put('shutter_user',t+.01,.16)
    elif k in('fall','owners','shelf','stop','coins','shadow'):put('whoosh_user',t,.16)
    elif not off:put('click',t,.2)
put('boom',P[1]+.25,.22);put('coins',P[5]+.15,.14);put('boom',P[12],.22)
for i in range(5):put('pop',P[9]+.1+i*.22,.12)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',out],input=np.clip(m,-.95,.95).astype('<f4').tobytes(),check=True)
print(END,len(W),len(S))
