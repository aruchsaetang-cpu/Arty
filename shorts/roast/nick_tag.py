"""Roast: Health-style name card (shorts/health/gfx.py, same spec as Health names) for NICK on his 5 shots of the user's final cut."""
import sys, json, subprocess
sys.path.insert(0,'/home/user/Arty/shorts/health'); import gfx
D='/home/user/Arty/local_refs/roast/user_final'
shots=[(8.333,12.5),(22.533,25.4),(34.267,37.267),(44.067,47.367),(62.867,65.8)]
man=[]
for k,(a,b) in enumerate(shots):
    it=dict(id=f"nick{k}",start=a+0.1,dur=round(b-a-0.2,2),x=60,y=70,spec=dict(title="NICK",color="blue",w=330,h=84,tsize=44,ty=16,anim="slide"))
    man.append(gfx.render_item(it,D+"/gfx",seed=k+1)); print("rendered",k,flush=True)
S=2/3; ins=["-i",D+"/src.mp4"]; fc=[]; last="0:v"
for k,m in enumerate(man):
    ins+=["-framerate","30","-i",f"{m['dir']}/%04d.png"]
    fc.append(f"[{k+1}:v]scale=iw*{S}:ih*{S},setpts=PTS+{m['start']}/TB[g{k}]")
    fc.append(f"[{last}][g{k}]overlay=x={int(m['x']*S)}:y={int(m['y']*S)}:eof_action=pass:format=auto[o{k}]"); last=f"o{k}"
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(fc),"-map",f"[{last}]","-map","0:a","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",D+"/Roast_final_nick.mp4"],check=True)
print("done")
