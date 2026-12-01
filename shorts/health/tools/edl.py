"""Build EDL.json + EDIT_DECISIONS.md. Nominal word bounds (from Whisper) are refined with 10 ms RMS energy:
in = speech onset - HEAD, out = speech offset + TAIL, snapped to the 30 fps grid, never inside a word."""
import json, numpy as np, soundfile as sf
W="/home/user/Arty/local_refs/health/work"; FPS=30
HEAD, TAIL = 0.20, 0.28
# scene, clip, nominal first-word start, nominal last-word end, speaker, line (what is said), why, alternates
S=[
(1,"8372",0.0,5.56,"Arty/Poom/Arty","Why can't you do anything right? / Because I was trying to help. / Nobody asked you.","only take of the hook; one continuous shot keeps Poom's reaction pause","none"),
(1,"8375",5.44,9.02,"Cel","Can one person's ego destroy an entire friendship?","close framing, Cel walks in and faces camera; same words as 8374","8374 (wide, Cel small in frame)"),
(2,"8377",0.0,9.28,"Poom/Arty","Hey Arty, I have an idea... / No, my idea was better. / ... / Stop talking. Just listen to me.","only take of the argument; actor wording differs from script in places (see CAPTION_CHANGES)","none"),
(2,"8379",0.0,10.54,"Cel","Arty's ego makes him believe that he's always right. He uses aggressive communication while Poom responds passively by hiding his feelings.","only take; full narration, no stumbles","none"),
(3,"8380",2.30,5.72,"Zen","Arty, do you even know why Poom wanted to change?","exact script words; wide shot shows Zen standing over the seated pair","8383 (CU, says 'wants to change')"),
(3,"8388",0.86,2.08,"Arty","No, and I don't care.","clean CU of Arty; the '3' count-in before it is cut","8380 (same line inside wide take, 6.2-8.2s)"),
(3,"8386",0.64,4.80,"Zen","That's the problem. You're so focused on being right, but you forgot to listen.","cleanest delivery of this line; 8380 garbles it ('percussive')","8381 (clean but wide)"),
(3,"8387",0.0,2.32,"Zen","What if his idea('s) actually better?","CU of Zen, heard identically by 2 runs; the wide take 8380 (14.4-16.0) reads 'the idea is' in one run only (unverifiable); script has 'his idea is'","8380 wide, 8381"),
(4,"8391",0.0,14.72,"Zen/Poom/Zen/Poom/Arty","Poom, explain your idea. We're listening. / I think we should make the presentation shorter so everyone can understand. / So you want ... easier to understand, right? / Exactly! / Wait... that idea is actually good.","only take of scene 4; gaps between speakers are 0.3-0.6 s so it runs as one natural block (reactions kept)","none"),
(4,"8391",15.40,20.54,"Zen","See? That's active listening. You pay attention, don't interrupt, and check that you understand.","same take","none"),
(4,"8391",22.46,25.28,"Arty","I'm sorry, Poom. I didn't consider ...","same take; pause before it (20.5-22.4s) shortened, kept as Arty's reaction beat","none"),
(4,"8392",0.78,7.84,"Poom/Arty","Poom: I feel ... Please listen to me. / Arty: You're right. Let's use your idea.","only take; reaction pause between the two lines kept","none"),
(5,"8401",0.0,3.54,"Cel","Ego makes us care more about winning than understanding.","only take","none"),
(5,"8397",0.0,3.86,"Zen","Empathy means trying to understand how someone feels.","only take","none"),
(5,"8399",0.0,4.24,"Poom","Assertive communication means you are expressing your feelings ... and respectfully.","only take","none"),
(5,"8396",0.0,4.36,"Arty","And active listening is giving other chances to speak.","only take","none"),
(6,"8395",0.0,8.40,"All four","Healthy relationships aren't about being right, they're about respect, understanding and empathy. Choose empathy over ego.","only take; all four face camera","none"),
]
out=[];t=0
for i,(sc,c,a,b,sp,line,why,alt) in enumerate(S):
    x,sr=sf.read(f"{W}/IMG_{c}_48k.wav");x=x.mean(1) if x.ndim>1 else x
    n=int(.01*sr);r=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))[::n]   # 10 ms rms
    dur=len(x)/sr; fl=np.percentile(r,10); thr=max(fl*4,0.004)
    def onset(a0):
        lo=max(0,int((a0-.5)*100));hi=int((a0+.6)*100)
        for k in range(lo,min(hi,len(r))):
            if r[k]>thr:return k/100
        return a0
    def offset(b0):
        lo=int((b0-.5)*100);hi=min(len(r),int((b0+.7)*100))
        last=b0
        for k in range(lo,hi):
            if r[k]>thr:last=k/100
        return last
    on=onset(a);of=offset(b)
    tin=max(0,round((on-HEAD)*FPS)/FPS); tout=min(dur-0.03,round((of+TAIL)*FPS)/FPS)
    if i>0 and S[i-1][1]==c and out[-1]["src_out"]>tin: tin=out[-1]["src_out"]
    L=tout-tin
    out.append(dict(id=i+1,scene=sc,clip=f"IMG_{c}",src_in=tin,src_out=tout,tl_in=round(t,3),dur=round(L,3),speaker=sp,line=line,why=why,alternates=alt,onset=on,offset=of))
    t+=L
json.dump(dict(fps=FPS,body_duration=round(t,3),segments=out),open("EDL.json","w"),indent=1)
with open("EDIT_DECISIONS.md","w") as f:
    f.write("# Edit decisions (body only; intro ~4 s and THE END ~4 s added around it)\n\nTimes are seconds in the raw clip. Cuts snapped to 30 fps. Head pad %.2f s, tail pad %.2f s from RMS speech onset/offset.\n\n"%(HEAD,TAIL))
    f.write("| # | sc | source | in-out | tl | speaker: line | why | alternates |\n|--|--|--|--|--|--|--|--|\n")
    for s in out:f.write(f"| {s['id']} | {s['scene']} | {s['clip']} | {s['src_in']:.2f}-{s['src_out']:.2f} | {s['tl_in']:.1f} | {s['speaker']}: {s['line']} | {s['why']} | {s['alternates']} |\n")
    f.write(f"\nBody length {t:.1f} s.\n\n## Script lines NOT filmed / differing\n- Every script line has a take. Missing clip numbers (8373, 8376, 8378, 8382, 8384, 8385, 8389, 8390, 8393, 8394, 8398, 8400, 8402) are not in Drive; their content may be the missing coverage.\n- Actors' wording differs from script in places (Scene 2 Poom lines, Poom 'I felt disrespected...', Arty 'I didn't consider your feelings', Zen 'So you want our project...'). Audio is used as filmed, not faked; see CAPTION_CHANGES.md.\n- Scene 6 is one shared take (all four speak in sequence); scene 1 hook slam is inside 8372.\n- 8403 (laptop close-up, no dialogue) unused in body; used as dark background for the title card. 8374, 8381, 8383, 8387 are alternates (unused).\n")
print(t)
for s in out:print(s['id'],s['clip'],round(s['src_in'],2),round(s['src_out'],2),round(s['dur'],2),round(s['onset'],2),round(s['offset'],2))
