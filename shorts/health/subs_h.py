"""Health subtitles: Aura/Gatsby caption style (libass, Inter Display Black, word glow pop, key words bigger) at 1920x1080.
Timing = Whisper word timestamps (medium, prompted with names) snapped to an energy VAD; wording only where the audio supports it.
  python3 shorts/health/subs_h.py -> out/subs.ass, out/subs_cues.json, transcript_final.md"""
import json, os, re, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
from scipy.ndimage import median_filter, maximum_filter1d
HERE=os.path.dirname(os.path.abspath(__file__)); G=HERE+"/../gatsby"; O=HERE+"/out"
W16=HERE+"/../../local_refs/health/work"
BODY0=4.2
edl=json.load(open(HERE+"/EDL.json"))["segments"]
FS,KS,BORD=72,86,5; MAXC=38; TAIL=0.22; MIN_ON=0.8; GAP=0.04
KEY={"arty","poom","zen","cel","ego","empathy","respect","understanding","listening","active","assertive","aggressive","aggressive","passively","right","friendship","idea","listen","sorry"}
# (clip, a, b, text, note) source-time window of Whisper words that carry this text.  text = what is shown.
C=[
("8372",0.00,2.20,"Why can't you do anything right?",""),
("8372",2.40,4.20,"Because I was trying to help.","small.en heard 'they were'; medium/third pass 'I was': see CAPTION_CHANGES"),
("8372",4.50,5.70,"Nobody asked you.",""),
("8375",5.40,9.10,"Can one person's ego destroy an entire friendship?",""),
("8377",0.00,1.85,"Hey Arty, I have an idea.","'Arty' spelled from script (runs heard 'Arty'/'RT')"),
("8377",3.00,4.90,"No, my idea was better.",""),
("8377",6.80,9.40,"Stop talking. Just listen to me.",""),
("8379",0.00,3.90,"Arty's ego makes him believe that he's always right.",""),
("8379",4.40,6.60,"He uses aggressive communication",""),
("8379",6.60,10.70,"while Poom responds passively by hiding his feelings.","'Poom' spelled from script"),
("8380",2.30,5.80,"Arty, do you even know why Poom wanted to change?",""),
("8388",0.80,2.20,"No, and I don't care.",""),
("8386",0.60,1.70,"That's the problem.",""),
("8386",1.80,4.90,"You're so focused on being right, but you forgot to listen.",""),
("8387",0.00,2.45,"What if his idea is actually better?","audio: 'his idea(s) actually better' (both runs); 'is' from script/small.en: contraction idea's"),
("8391",0.00,3.00,"Poom, explain your idea. We're listening.",""),
("8391",3.30,6.00,"I think we should make the presentation shorter",""),
("8391",6.00,7.90,"so everyone could understand.","as spoken ('could'); script 'can'"),
("8391",9.60,11.20,"It would be easier to understand, right?","first half ('So you want ...') unclear in all runs: not shown"),
("8391",11.30,11.90,"Exactly!",""),
("8391",12.40,14.80,"Wait, that idea is actually good.",""),
("8391",15.30,16.90,"See, that's active listening.",""),
("8391",17.30,20.60,"You pay attention, don't interrupt, and check that you understand.",""),
("8391",22.40,23.55,"I'm sorry, Poom.","'Poom' (heard 'Boom') from script"),
("8391",23.55,24.70,"I didn't consider...","rest of the sentence unclear ('you feel that'): not shown"),
("8392",0.70,2.95,"I feel disrespected when you shout at me.","third pass + script; medium 'the respect you've been charging at me', small.en 'when you shouted at me'"),
("8392",3.60,4.50,"Please listen to me.",""),
("8392",5.20,8.00,"You're right. Let's use your idea.",""),
("8401",0.00,3.70,"Ego makes us care more about winning than understanding.",""),
("8397",0.00,3.95,"Empathy means trying to understand how someone feels.",""),
("8399",0.00,1.70,"Assertive communication means",""),
("8399",1.70,4.40,"you are expressing your feelings normally and respectfully.","as spoken ('normally'); script 'honestly'"),
("8396",0.00,4.50,"And active listening is giving other chances to speak.","small.en heard 'giving others a chance'"),
("8395",0.00,3.00,"Healthy relationships aren't about being right,",""),
("8395",3.10,6.10,"they're about respect, understanding, and empathy.",""),
("8395",6.40,8.60,"Choose empathy over ego!",""),
]
DROP=set(os.environ.get("DROPCAP","").split(",")) if os.environ.get("DROPCAP") else set()
norm=lambda w:re.sub(r"[^a-z']","",w.lower())
def vad(clip):
    x,sr=sf.read(f"{W16}/IMG_{clip}_16k.wav"); x=x if x.ndim==1 else x.mean(1)
    y=sosfiltfilt(butter(4,[150,4000],"band",fs=sr,output="sos"),x); hop=sr//100; n=len(y)//hop
    e=10*np.log10(np.mean(y[:n*hop].reshape(n,hop)**2,axis=1)+1e-12); e=median_filter(e,5); fl=np.percentile(e,20)
    return maximum_filter1d((e>fl+6).astype(int),9)>0
def words(clip):
    d=json.load(open(f"{HERE}/transcripts/IMG_{clip}.medium.json")); return [w for s in d["segments"] for w in s["words"] if w["w"]]
def seg_of(clip,t):
    for s in edl:
        if s["clip"]=="IMG_"+clip and s["src_in"]-0.25<=t<=s["src_out"]+0.05: return s
    return None
out=[]; vc={}
for k,(clip,a,b,text,note) in enumerate(C):
    if str(k) in DROP: continue
    ws=[w for w in words(clip) if a<=w["s"]<b]
    if not ws: print("NO WORDS",clip,a,text); continue
    act=vc.setdefault(clip,vad(clip))
    s0,s1=ws[0]["s"],ws[-1]["e"]
    # snap to speech activity
    i0,i1=int(s0*100),int(s1*100); seg=act[i0:i1+1]
    if seg.any(): s0=max(s0,(i0+int(np.argmax(seg)))/100); s1=min(s1,(i0+len(seg)-int(np.argmax(seg[::-1])))/100+0.05)
    toks=text.split()
    if [norm(t) for t in toks]==[norm(w["w"]) for w in ws]:
        tw=[dict(w=t,s=max(w["s"],s0) if i==0 else w["s"],e=min(w["e"],s1) if i==len(ws)-1 else w["e"]) for i,(t,w) in enumerate(zip(toks,ws))]
    else:
        L=[len(t)+1 for t in toks]; tt=s0; tw=[]
        for t,l in zip(toks,L): d=(s1-s0)*l/sum(L); tw.append(dict(w=t,s=tt,e=tt+d)); tt+=d
    sg=seg_of(clip,s0)
    if sg is None: print("not in EDL",clip,s0,text); continue
    off=BODY0+sg["tl_in"]-sg["src_in"]
    for w in tw: w["s"]+=off; w["e"]+=off
    out.append(dict(idx=k,clip=clip,text=text,note=note,words=tw,start=tw[0]["s"],end=tw[-1]["e"],seg=sg["id"],seg_end=BODY0+sg["tl_in"]+sg["dur"]))
def ts(t): t=max(0.0,t); h,r=divmod(t,3600); m,s=divmod(r,60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"
def wrap(ws):
    txt=" ".join(ws)
    if len(txt)<=MAXC: return [ws]
    fits=[k for k in range(1,len(ws)) if len(" ".join(ws[:k]))<=MAXC and len(" ".join(ws[k:]))<=MAXC]
    if not fits: fits=[min(range(1,len(ws)),key=lambda k:abs(len(" ".join(ws[:k]))-len(" ".join(ws[k:]))))]
    punct=[k for k in fits if re.search(r"[.?!,]$",ws[k-1])]
    best=min(punct or fits,key=lambda k:(0 if re.search(r"[.?!]$",ws[k-1]) else 1,abs(len(" ".join(ws[:k]))-len(" ".join(ws[k:])))))
    return [ws[:best],ws[best:]]
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display Black,{FS},&H00FFFFFF,&H00FFFFFF,&H00140D0A,&H00000000,0,0,0,0,100,100,0,0,1,{BORD},0,2,120,120,60,1
Style: Glow,Inter Display Black,{FS},&HFFFFFFFF,&HFFFFFFFF,&H00FFFFFF,&HFF000000,0,0,0,0,100,100,0,0,1,8,0,2,120,120,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]; cues=[]
for k,c in enumerate(out):
    s=max(0.0,c["start"]-0.03); e=c["end"]+TAIL
    nxt=out[k+1]["start"]-0.03 if k+1<len(out) else 1e9
    if e-s<MIN_ON: e=s+MIN_ON
    e=min(e,nxt-GAP,c["seg_end"]-0.02)       # never carry over a cut
    c["s"],c["e"]=s,e
    lines=wrap([w["w"] for w in c["words"]]); it=iter(c["words"]); main=[];glow=[]
    for line in lines:
        mp,gp=[],[]
        for t in line:
            w=next(it); t0=max(0,int((w["s"]-s)*1000)); te=max(int((w["e"]-s)*1000),t0+120)
            key=norm(t) in KEY; size=KS if key else FS
            mp.append(f"{{\\fs{size}\\alpha&HFF&\\t({t0},{t0+100},\\alpha&H00&)}}{t}")
            gp.append(f"{{\\fs{size}\\alpha&HFF&\\t({t0},{t0+80},\\3a{'&H30&' if key else '&H70&'})\\t({te},{te+200},\\3a{'&HA0&' if key else '&HFF&'})}}{t}")
        main.append(" ".join(mp)); glow.append(" ".join(gp))
    fade="{\\fad(0,60)}"
    ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Glow,,0,0,0,,{fade}{{\\blur9}}"+"\\N".join(glow))
    ev.append(f"Dialogue: 2,{ts(s)},{ts(e)},Cap,,0,0,0,,{fade}"+"\\N".join(main))
    cues.append(dict(start=round(s,3),end=round(e,3),text=" / ".join(" ".join(l) for l in lines),clip=c["clip"],seg=c["seg"],note=c["note"],
                     words=[dict(w=w["w"],s=round(w["s"],3),e=round(w["e"],3)) for w in c["words"]]))
open(O+"/subs.ass","w").write(hdr+"\n".join(ev)+"\n"); json.dump(cues,open(O+"/subs_cues.json","w"),indent=1)
open(HERE+"/transcript_final.md","w").write("# Final captions (timeline seconds, intro 4.2 s included)\n\n"+"\n".join(f"- `{c['start']:6.2f}-{c['end']:6.2f}` {c['text']}" for c in cues)+"\n")
print(len(cues),"captions")
