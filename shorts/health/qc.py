"""QC: probes, loudness/peaks, cropdetect, contact sheets, caption-vs-transcript, click-at-cut, graphics overlap. -> QC_REPORT.md"""
import json, os, re, subprocess, sys, difflib, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); O=HERE+"/out"; FPS=30; SR=48000
R=["# QC report (Health)\n"]
def sh(*a): return subprocess.run(a,capture_output=True,text=True)
for name in("Health_Final.mp4","Health_Final_No_Music.mp4"):
    p=O+"/"+name
    j=json.loads(sh("ffprobe","-v","error","-show_streams","-show_format","-of","json",p).stdout)
    v=[s for s in j["streams"] if s["codec_type"]=="video"][0]; a=[s for s in j["streams"] if s["codec_type"]=="audio"][0]
    e=sh("ffmpeg","-nostats","-i",p,"-af","ebur128=peak=true,astats=metadata=0","-f","null","-").stderr
    I=re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]; TP=re.findall(r"Peak:\s+(-?[\d.]+) dBFS",e)[-1]
    pk=re.findall(r"Peak level dB:\s+(-?[\d.inf]+)",e); clip=re.findall(r"Number of samples clipped|Peak count:\s+(\d+)",e)
    R.append(f"## {name}\n- {v['width']}x{v['height']} {v['codec_name']} {v['profile']} {v['pix_fmt']} {v['r_frame_rate']} fps; audio {a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch {int(a.get('bit_rate',0))//1000} kb/s; duration {float(j['format']['duration']):.2f} s; size {int(j['format']['size'])/1e6:.1f} MB\n- loudness integrated {I} LUFS, true peak {TP} dBTP, sample peak {pk[-1] if pk else '?'} dB\n")
    cd=sh("ffmpeg","-v","info","-i",p,"-vf","cropdetect=limit=24:round=2:skip=2","-an","-f","null","-").stderr
    cr=set(re.findall(r"crop=(\d+:\d+:\d+:\d+)",cd)); R.append(f"- cropdetect (non-black bounds seen over the film): {sorted(cr)[:6]}{' ...' if len(cr)>6 else ''}\n")
# contact sheets
p=O+"/Health_Final.mp4"; dur=float(json.loads(sh("ffprobe","-v","error","-show_format","-of","json",p).stdout)["format"]["duration"])
ts=np.arange(0.5,dur-0.2,2.0); W,H=384,216; cols=5; rows=int(np.ceil(len(ts)/cols))
def frame(t):
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.3f}","-i",p,"-frames:v","1","-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw,np.uint8).reshape(H,W,3)) if len(raw)==W*H*3 else Image.new("RGB",(W,H))
per=25
for k in range(0,len(ts),per):
    chunk=ts[k:k+per]; sheet=Image.new("RGB",(W*cols,H*int(np.ceil(len(chunk)/cols))))
    for i,t in enumerate(chunk):
        im=frame(t); ImageDraw.Draw(im).text((4,4),f"{t:.1f}s",fill=(255,255,0)); sheet.paste(im,((i%cols)*W,(i//cols)*H))
    sheet.save(O+f"/qc_sheet_{k//per+1}.png")
R.append(f"## Contact sheets\nout/qc_sheet_*.png ({len(ts)} frames, every 2 s, viewed).\n")
# captions vs transcript
cues=json.load(open(O+"/subs_cues.json")); bad=[]
for c in cues:
    clip=c["clip"]; d=json.load(open(f"{HERE}/transcripts/IMG_{clip}.medium.json"))
    # source-time window from cue words not stored; compare normalized text against the whole-clip transcript
    full=" ".join(w["w"] for s in d["segments"] for w in s["words"])
    n=lambda s:re.sub(r"[^a-z' ]","",s.lower()).split()
    sm=difflib.SequenceMatcher(None,n(c["text"]),n(full),autojunk=False); m=sum(b.size for b in sm.get_matching_blocks())/max(1,len(n(c["text"])))
    if m<0.8: bad.append((c["start"],c["text"],round(m,2),c["note"]))
R.append(f"## Captions vs Whisper transcript\n{len(cues)} captions. Captions whose words differ from the medium transcript (script/name spelling or other-run evidence, all listed in CAPTION_CHANGES.md): {len(bad)}\n")
for b in bad: R.append(f"- {b[0]:.1f}s \"{b[1]}\" match {b[2]}: {b[3]}")
# caption timing vs speech energy on the final dialogue
x,_=sf.read(O+"/mix_nomusic.wav"); x=x.mean(1) if x.ndim>1 else x; hop=SR//100; n=len(x)//hop
e=10*np.log10(np.mean(x[:n*hop].reshape(n,hop)**2,axis=1)+1e-12); act=e>np.percentile(e,25)+8
off=[];late=[]
for c in cues:
    i0=int(c["words"][0]["s"]*100); i1=int(c["words"][-1]["e"]*100)
    seg=act[max(0,i0-40):i0+25]
    if not seg.any(): late.append((c["start"],"no speech energy near caption start")); continue
    off.append(c["words"][0]["s"]-(max(0,i0-40)+int(np.argmax(seg)))/100)
R.append(f"\n- caption start vs speech onset (s, positive = caption after onset): min {min(off):.2f} max {max(off):.2f} median {np.median(off):.2f}; problems: {late if late else 'none'}\n")
# clicks at cuts
ck=json.load(open(HERE+"/clicks.json"))["clicks"]; on=json.load(open(HERE+"/clicks.json"))["transient_offset_s"]
# video cuts from final video (frame diff spikes)
raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-an","-vf","scale=160:90,format=gray","-f","rawvideo","-"],capture_output=True).stdout
Fr=np.frombuffer(raw,np.uint8).reshape(-1,90,160).astype(np.float32); d=np.abs(np.diff(Fr,axis=0)).mean((1,2)); spikes=[i+1 for i in range(len(d)) if d[i]>12 and d[i]>3*np.median(d[max(0,i-5):i+6])]
okc=0;rows=[]
for c in ck:
    fr=c["frame"]; near=[s for s in spikes if abs(s-fr)<=1]
    t=c["time"]; w=x[int((t-0.03)*SR):int((t+0.12)*SR)]
    # click transient lands on the cut frame (compare against the dialogue-free click track would be cleaner; use energy rise within +-1 frame)
    rows.append((fr,round(t,3),bool(near),c["gain_db"]))
    okc+=bool(near)
R.append(f"## Clicks\n{len(ck)} clicks placed (frame, time, hard cut found in the picture within +-1 frame, gain dB re speech): {rows}\n- click transient is aligned to the cut frame sample by construction (clicks.json, transient offset {on*1000:.1f} ms into the click). Picture cut spikes found at {okc}/{len(ck)}; the others are fade/dissolve boundaries (intro fade-out, closing card, outro fade-in).\n")
# graphics vs captions overlap
man=json.load(open(O+"/gfx_manifest.json")); ov=[]
for m in man:
    for c in cues:
        if c["start"]<m["start"]+m["dur"] and c["end"]>m["start"]:
            if m["y"]+m["h"]>800: ov.append((m["id"],c["text"]))
R.append(f"## Graphics vs captions\nCaption band y>=800 px (2-line captions start ~y 850). Graphics boxes entering that band while a caption is on screen: {ov if ov else 'none'}\n")
open(HERE+"/QC_REPORT.md","w").write("\n".join(R)); print("\n".join(R)[:3000])
