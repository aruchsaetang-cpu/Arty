"""Final audio: dialogue + intro/outro synth + click SFX at every cut (0.5x speed click) + 2 subtle extras + ducked music.
  python3 shorts/health/mix.py -> out/mix_music.wav, out/mix_nomusic.wav, clicks.json"""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,HERE+"/../gatsby")
O=HERE+"/out"; SR=48000; FPS=30
from sfx_intro import whoosh, shimmer
edl=json.load(open(HERE+"/EDL.json")); segs=edl["segments"]
INTRO_F,CLOSE_F,OUTRO_F=126,72,126
body_f=round(edl["body_duration"]*FPS); TOTAL_F=INTRO_F+body_f+CLOSE_F+OUTRO_F; T=TOTAL_F/FPS
buf=np.zeros((int(T*SR)+SR,2))
def put(x,t,g=1.0):
    i=int(round(t*SR)); x=x if x.ndim==2 else np.stack([x,x],1); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]*g
def rd(p): x,_=sf.read(p,dtype="float64"); return x if x.ndim==2 else np.stack([x,x],1)
t_body=INTRO_F/FPS; t_close=t_body+body_f/FPS; t_outro=t_close+CLOSE_F/FPS
dial=rd(O+"/dialog_body.wav"); put(dial,t_body)
put(rd(O+"/intro_user.wav"),0.0,0.8); put(rd(O+"/outro.wav"),t_outro,0.5)
# extras (subtle): soft whoosh when the ACTIVE LISTENING card flies in, soft shimmer on the closing text
man={m["id"]:m for m in json.load(open(O+"/gfx_manifest.json"))}
extras=[]
if "c_active" in man:
    t=man["c_active"]["start"]; put(whoosh(0.45,0.2,6000,500,0.5),t-0.05,0.10); extras.append(("soft whoosh","ACTIVE LISTENING card in",t))
put(shimmer(2.0,0.5,659.25),t_close+0.15,0.14); extras.append(("soft shimmer","closing text",t_close+0.15))
# clicks
u,_=sf.read(HERE+"/../gatsby/audio/click_half.wav",dtype="float64"); on=int(np.argmax(np.abs(u)>=0.3*np.abs(u).max()))
mono=dial.mean(1); hop=int(0.05*SR); pw=np.array([np.mean(mono[i:i+hop]**2) for i in range(0,len(mono)-hop,hop)])+1e-12
glob=10*np.log10(pw[pw>np.percentile(pw,60)].mean()); click_rms=10*np.log10(np.mean(u[on:on+int(.06*SR)]**2))
cuts=[INTRO_F]+[INTRO_F+round(s["tl_in"]*FPS) for s in segs[1:]]+[INTRO_F+body_f,INTRO_F+body_f+CLOSE_F]
clicks=[]
for fr in cuts:
    t=fr/FPS; k=int(max(0,(t-t_body))/0.05); win=pw[max(0,k-20):k+40]; sp=10*np.log10(np.sort(win)[-max(1,len(win)//4):].mean()) if len(win) else glob
    sp=max(sp,glob-6); g_db=sp-22-click_rms; g=10**(g_db/20); i0=int(round(t*SR))-on
    st=max(i0,0); a=max(0,-i0); L=min(len(u)-a,len(buf)-st); buf[st:st+L]+=(u[a:a+L]*g)[:,None]
    clicks.append(dict(frame=fr,time=round(t,4),sample=int(round(t*SR)),gain_db=round(g_db,1)))
json.dump(dict(transient_offset_s=on/SR,clicks=clicks,extras=[dict(sfx=a,where=b,time=round(c,2)) for a,b,c in extras]),open(HERE+"/clicks.json","w"),indent=1)
buf=buf[:int(T*SR)]
nm=buf.copy()
# music: -20 LUFS base, ducked ~4 dB under dialogue -> about -24 LUFS under speech
subprocess.run(["ffmpeg","-y","-v","error","-i",HERE+"/audio/music_hope.wav","-ar","48000","-ac","2","-c:a","pcm_f32le",O+"/music48.wav"],check=True)
m=rd(O+"/music48.wav")
def lufs(x):
    sf.write(O+"/_t.wav",x.astype(np.float32),SR,subtype="FLOAT")
    r=subprocess.run(["ffmpeg","-nostats","-i",O+"/_t.wav","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1])
n=int(T*SR); t0=2.8; mm=np.zeros((n,2)); seg=m[:n-int(t0*SR)]; mm[int(t0*SR):int(t0*SR)+len(seg)]=seg
tt=np.arange(n)/SR
fade=np.clip((tt-t0)/3.0,0,1)**1.5*np.clip((T-0.4-tt)/5.0,0,1)**1.5
mm*=fade[:,None]; ml=lufs(mm[int(t0*SR+4*SR):int((T-8)*SR)]); mm*=10**((-26-ml)/20)
env=uniform_filter1d(np.sqrt(np.mean(buf[:,:]**2,1)),int(0.05*SR)); envdb=20*np.log10(env+1e-9)
spk=envdb>(glob/2-17)          # dialogue-active (glob is power dB of speech)
spk=uniform_filter1d(spk.astype(float),int(0.25*SR))>0.2
duck=np.where(spk,10**(-4.0/20),1.0)
a=1-np.exp(-1/(0.08*SR)); r=1-np.exp(-1/(0.6*SR)); g=np.ones(n); cur=1.0
for i in range(n):
    d=duck[i]; cur+=((a if d<cur else r))*(d-cur); g[i]=cur
mm*=g[:,None]
mus=buf+mm
def finish(x,name):
    sf.write(O+f"/_{name}.wav",x.astype(np.float32),SR,subtype="FLOAT")
    subprocess.run(["ffmpeg","-y","-v","error","-i",O+f"/_{name}.wav","-af","volume=-4dB,alimiter=limit=0.80:attack=3:release=60:level=disabled","-c:a","pcm_s24le",O+f"/{name}.wav"],check=True)
finish(mus,"mix_music"); finish(nm,"mix_nomusic")
for nme in("mix_music","mix_nomusic"):
    r=subprocess.run(["ffmpeg","-nostats","-i",O+f"/{nme}.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    print(nme,re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1],"LUFS; TP",re.findall(r"Peak:\s+(-?[\d.]+) dBFS",r)[-1])
print("music ducked-speech loudness approx:",round(lufs((mm*spk[:,None])[int(10*SR):int(100*SR)][spk[int(10*SR):int(100*SR)]]),1),"LUFS (speech-active samples only)")
