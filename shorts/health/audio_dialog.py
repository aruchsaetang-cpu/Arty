"""Dialogue track: per-EDL-segment denoise/EQ/compression, per-segment loudness match (-16 LUFS), 15 ms fades.
  python3 shorts/health/audio_dialog.py -> out/dialog_body.wav (48 kHz stereo float32, body length)"""
import json, os, re, subprocess, numpy as np, soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__)); W=HERE+"/../../local_refs/health/work"; O=HERE+"/out"; SR=48000
edl=json.load(open(HERE+"/EDL.json"))
CHAIN="highpass=f=80,afftdn=nr=9:nf=-38,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-21dB:ratio=3:attack=8:release=120:makeup=2"
def lufs(path):
    r=subprocess.run(["ffmpeg","-nostats","-i",path,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    m=re.findall(r"I:\s+(-?[\d.]+) LUFS",r); return float(m[-1]) if m else -40.0
total=round(edl["body_duration"]*SR)+SR
buf=np.zeros((total,2),np.float32); info=[]
for s in edl["segments"]:
    tmp=f"{O}/seg/a{s['id']:02d}.wav"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{s['src_in']:.4f}","-t",f"{s['dur']:.4f}","-i",f"{W}/{s['clip']}_48k.wav","-af",CHAIN,"-ar","48000","-ac","2",tmp],check=True)
    L=lufs(tmp); g=float(np.clip(-16-L,-20,20))
    x,_=sf.read(tmp,dtype="float32"); n=round(s["dur"]*SR); x=x[:n]
    x=x*10**(g/20)
    fd=int(0.015*SR); ramp=np.sin(np.linspace(0,np.pi/2,fd))**2
    x[:fd]*=ramp[:,None]; x[-fd:]*=ramp[::-1][:,None]
    i0=round(s["tl_in"]*SR); buf[i0:i0+len(x)]+=x
    info.append(dict(id=s["id"],clip=s["clip"],lufs_in=L,gain=g))
# true-peak safe limiting (identical for both exports)
sf.write(O+"/dialog_pre.wav",buf,SR,subtype="FLOAT")
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/dialog_pre.wav","-af","alimiter=limit=0.84:attack=3:release=60:level=disabled","-c:a","pcm_f32le",O+"/dialog_body.wav"],check=True)
json.dump(info,open(O+"/dialog_info.json","w"),indent=1)
print(json.dumps(info))
