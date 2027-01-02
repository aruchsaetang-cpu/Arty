# Roast full cut (all 13 clips). Direction 1 "Trial of Nick Carraway". python build_full.py
import subprocess, os, json, re
R='/home/user/Arty/local_refs/roast'
G=R+'/graded/IMG_%d_graded.mp4'; OUT=R+'/cut'; os.makedirs(OUT,exist_ok=True)
def dur(c): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',G%c]).decode())
KEY=re.compile(r"judg|gossip|book|observing|gatsby|biased|innocent|honest|better|york|finance|open-minded|understand|everyone\b",re.I)
def auto(c):
    ws=[(w['word'].strip(),w['start'],w['end']) for s in json.load(open(f'{R}/tr/IMG_{c}.json'))['segments'] for w in s['words']]
    out=[];cur=[]
    for i,w in enumerate(ws):
        cur.append(w)
        gap=(ws[i+1][1]-w[2]) if i+1<len(ws) else 9
        if len(cur)>=4 or w[0][-1] in ',.?!' or gap>0.45:
            out.append((cur[0][1],cur[-1][2],cur));cur=[]
    caps=[]
    for a,b,ws_ in out:
        t=' '.join(("^%s^"%x if KEY.search(x) else x) for x,_,_ in ws_)
        t=t.replace('^ ^',' ')
        caps.append((t,a,b))
    return caps
M={3438:[("I was just trying to be a good ^FRIEND!^",0.0,3.4)],
3439:[("A good friend?",0,1.2),("You criticize Tom for ^CHEATING,^",1.4,2.9),("but you help Gatsby have an ^AFFAIR^",3.4,5.5),("with ^DAISY.^",5.5,6.2),("Apparently, your morals",6.4,7.5),("depend on who you like.",7.5,8.9)],
3440:[("He was a ^GREAT MAN!^",2.1,3.2)],
3442:[("A great man?",0,1.0),("Even the title of your book",1.3,2.9),("sounds like a ^LOVE LETTER^ to Gatsby.",2.9,4.4),("Are you his ^NARRATOR^",5.1,6.2),("or his ^BIGGEST FAN?^",6.5,7.5)],
3445:[("You know everyone's ^SECRETS,^",0,1.8),("getting involved in everyone's ^DRAMA,^",2.1,3.6),("and somehow act like",4.4,5.8),("none of it is wrong.",5.8,7.0)],
3446:[("At least I'm not as ^BAD^",0.7,3.0)],
3447:[("Congratulations, Nick.",0,1.9),("That's a very ^LOW STANDARD,^",1.9,3.4),("and that's exactly",3.7,4.6),("^YOUR PROBLEM,^",4.6,5.4),("^NICK.^",5.5,6.0)]}
ORDER=[3432,3434,3435,3437,3438,3439,3440,3442,3443,3444,3445,3446,3447]
TITLE=1.3
TAIL={3447:None}; MAN={3440:[(0.5,3.5)]}
def keeps(c):
    if c in MAN: return MAN[c]
    ws=[(w['start'],w['end']) for sg in json.load(open(f'{R}/tr/IMG_{c}.json'))['segments'] for w in sg['words']]
    d=dur(c); K=[]; a=max(0,ws[0][0]-0.2)
    for (s0,e0),(s1,e1) in zip(ws,ws[1:]):
        if s1-e0>0.8: K.append((a,e0+0.3)); a=s1-0.3
    end=d if (c in TAIL) else min(d,ws[-1][1]+0.35)
    K.append((a,end)); return K
def mk(K):
    def f(t):
        o=0
        for a,b in K:
            if t<a: return o
            if t<=b: return o+t-a
            o+=b-a
        return o
    return f
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
def sts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000)):03d}"
hdr=open('build_prev.py').read().split('hdr="""')[1].split('"""')[0]
ev=[];srt=[];parts=[];t=TITLE;cuts=[]
ev.append(f"Dialogue: 0,{ts(.15)},{ts(TITLE)},Ttl,,0,0,60,,{{\\fad(250,200)}}THE TRIAL OF\\NNICK CARRAWAY")
ev.append(f"Dialogue: 0,{ts(.5)},{ts(TITLE)},Sub,,0,0,0,,{{\\pos(960,820)\\fad(300,200)}}EXHIBIT A")
stamp=None
def enc(c,i,K):
    p=f"{OUT}/seg{i}.mp4"
    n=len(K); v="".join(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,scale=1920:1080,format=yuv420p[v{k}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{k}];" for k,(a,b) in enumerate(K))
    fc=v+"".join(f"[v{k}][a{k}]" for k in range(n))+f"concat=n={n}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg","-y","-v","error","-i",G%c,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000",p],check=True)
    return p
def add(c,caps,off,mp):
    caps=[(tx,mp(a),mp(b)) for tx,a,b in caps]
    for k,(tx,a,b) in enumerate(caps):
        if k+1<len(caps): b=min(b+0.1,caps[k+1][1])-0.1
        segs=tx.replace("^","\x01").split("\x01")
        o="".join((f"{{\\c&H0000D7FF&}}{s}{{\\c&HFFFFFF&}}" if k%2 else s) for k,s in enumerate(segs))
        ev.append(f"Dialogue: 0,{ts(off+a)},{ts(off+b+0.1)},Cap,,0,0,0,,{{\\fad(60,60)}}{o}")
        srt.append((off+a,off+b+0.1,tx.replace("^","")))
for i,c in enumerate(ORDER):
    K=keeps(c); mp=mk(K); parts.append(enc(c,i,K)); caps=M.get(c) or auto(c); add(c,caps,t,mp)
    if c==3447: stamp=t+mp(5.5)
    cuts.append(t)
    for a,b in K[:-1]: pass
    o=0
    for a,b in K[:-1]: o+=b-a; cuts.append(t+o)
    t+=sum(b-a for a,b in K)
total=t
ev.append(f"Dialogue: 1,{ts(stamp)},{ts(stamp+1.5)},Stamp,,0,0,0,,{{\\fad(80,0)\\frz-6\\fscx140\\fscy140\\t(0,150,\\fscx100\\fscy100)}}GUILTY")
open(f"{OUT}/cap.ass","w").write(hdr_full:="[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\n"+hdr.split("[V4+ Styles]\n")[1]+"\n".join(ev)+"\n")
with open(f"/home/user/Arty/shorts/roast/prev/Roast_cut.srt","w") as f:
    for k,(a,b,x) in enumerate(srt,1): f.write(f"{k}\n{sts(a)} --> {sts(b)}\n{x}\n\n")
def blank(n,d):
    subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i",f"color=c=0x0b0b0d:s=1920x1080:r=30:d={d}","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(d),"-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac",f"{OUT}/{n}.mp4"],check=True)
blank("title",TITLE)
lst=[f"{OUT}/title.mp4"]+parts
open(f"{OUT}/list.txt","w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{OUT}/list.txt","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000",f"{OUT}/cat.mp4"],check=True)
ss=int(stamp*1000)
import soundfile as sf, numpy as np
from scipy.signal import resample_poly
ck,sr=sf.read('/home/user/Arty/shorts/aura/audio/sfx/click_user.wav',dtype='float32')
if ck.ndim>1: ck=ck.mean(1)
if sr!=48000: ck=resample_poly(ck,48000,sr)
ck=resample_poly(ck,2,1); ck=ck/np.abs(ck).max()*0.30   # 0.5x speed: twice as long, octave lower
n=int(total*48000)+48000; trk=np.zeros(n,np.float32)
for ct in cuts:
    i=int(ct*48000); trk[i:i+len(ck)]+=ck[:max(0,n-i)][:len(ck)]
sf.write(f"{OUT}/clicks.wav",np.stack([trk,trk],1),48000,subtype='FLOAT')
af=(f"aevalsrc='0.5*sin(2*PI*55*t)+0.35*sin(2*PI*82.4*t)+0.2*sin(2*PI*110.5*t)':s=48000:d={total},lowpass=f=300,tremolo=f=0.15:d=0.4,aformat=channel_layouts=stereo,volume=0.05,afade=t=in:d=2,afade=t=out:st={total-2}:d=2[bed];"
 f"aevalsrc='0.9*sin(2*PI*45*t)*exp(-5*t)':s=48000:d=1.2,aformat=channel_layouts=stereo,volume=0.55,adelay=100|100[h1];"
 f"aevalsrc='0.9*sin(2*PI*38*t)*exp(-4*t)+0.3*sin(2*PI*90*t)*exp(-9*t)':s=48000:d=1.3,aformat=channel_layouts=stereo,volume=0.6,adelay={ss}|{ss}[h3];"
 f"[0:a][bed]amix=inputs=2:duration=first:normalize=0[a1];[a1][h1]amix=inputs=2:duration=first:normalize=0[a2];[a2][h3]amix=inputs=2:duration=first:normalize=0[a4];[a4][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8[aout]")
subprocess.run(["ffmpeg","-y","-v","error","-i",f"{OUT}/cat.mp4","-i",f"{OUT}/clicks.wav","-filter_complex",af,"-vf",f"ass={OUT}/cap.ass:fontsdir=/home/user/Arty/shorts/gatsby/fonts","-map","0:v","-map","[aout]","-c:v","libx264","-crf","19","-preset","veryfast","-c:a","aac","-b:a","192k","-t",str(total),f"{OUT}/Roast_cut.mp4"],check=True)
print(total)
