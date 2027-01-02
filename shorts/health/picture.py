"""Body picture: cut the EDL from the 1080p30 SDR proxies, match exposure/white balance per clip, gentle contrast.
  python3 shorts/health/picture.py -> out/body_video.mp4 (+ out/colour.json)"""
import json, os, subprocess, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); P=HERE+"/../../local_refs/health/proxy"; O=HERE+"/out"; S=O+"/seg"; os.makedirs(S,exist_ok=True)
edl=json.load(open(HERE+"/EDL.json"))["segments"]
def stats(clip,t0,t1):
    acc=[]
    for t in np.linspace(t0,max(t0,t1-0.05),4):
        raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",f"{P}/{clip}.mov","-frames:v","1","-vf","scale=320:180","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
        if len(raw)==320*180*3: acc.append(np.frombuffer(raw,np.uint8).reshape(-1,3).astype(np.float32)/255)
    a=np.concatenate(acc); a=a[(a.mean(1)>0.06)&(a.mean(1)<0.97)]
    return a.mean(0), np.percentile(a.mean(1),[5,50,95])
st={}
for s in edl:
    st[s["clip"]]=stats(s["clip"],s["src_in"],s["src_out"]) if s["clip"] not in st else st[s["clip"]]
TARGET=0.58
col={}
for c,(m,pc) in st.items():
    L=float(m@np.array([.2126,.7152,.0722]))
    gam=float(np.clip(np.log(TARGET)/np.log(max(L,0.05)),0.88,1.12))      # gamma < 1 brightens
    wb=np.clip((L/np.maximum(m,1e-3))**0.45,0.93,1.07)                      # partial grey-world white balance
    col[c]=dict(mean=[round(float(x),3) for x in m],luma=round(L,3),gamma=round(gam,3),wb=[round(float(x),3) for x in wb])
json.dump(col,open(O+"/colour.json","w"),indent=1)
lst=[]
for i,s in enumerate(edl):
    c=col[s["clip"]]; a=round(s["src_in"]*30); b=round(s["src_out"]*30)
    ex=lambda ch,g:f"{ch}='clip(pow(val/maxval,{c['gamma']})*maxval*{g},0,maxval)'"
    vf=(f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,lutrgb={ex('r',c['wb'][0])}:{ex('g',c['wb'][1])}:{ex('b',c['wb'][2])},"
        "curves=all='0/0 0.2/0.17 0.5/0.5 0.8/0.84 1/1',eq=saturation=1.04,format=yuv420p")
    f=f"{S}/s{i+1:02d}.mp4"
    if not os.path.exists(f):
        subprocess.run(["ffmpeg","-y","-v","error","-i",f"{P}/{s['clip']}.mov","-an","-vf",vf,"-r","30","-c:v","libx264","-preset","veryfast","-crf","14","-pix_fmt","yuv420p",f],check=True)
    lst.append(f"file '{f}'")
open(O+"/body.txt","w").write("\n".join(lst))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",O+"/body.txt","-c","copy",O+"/body_video.mp4"],check=True)
print(json.dumps(col,indent=0)[:600])
