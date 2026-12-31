# the clip opens with the owner's impact sound ALONE (the first picture punching in; no cover, the owner adds it), then the voice starts.
# hook_add.py <film.mp4> <mix.wav> <sfx dir> <out.mp4> [seconds, for a preview]
import sys,subprocess,numpy as np
film,mix,d,out=sys.argv[1:5];end=sys.argv[5:6];SR=48000;LEAD=18/24
ff=lambda *a,**k:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True,**k)
def rd(f,c,af='anull'):return np.frombuffer(ff('-i',f,'-af',af,'-ac',str(c),'-ar',str(SR),'-f','f32le','-',capture_output=True).stdout,'<f4').reshape(-1,c).copy()
# the sound exactly as the owner recorded it: only its volume changes (no extra layers, no pitching), and its own long tail rings under the voice
a=rd(f'{d}/hook_d.wav',1)[:,0];n=len(a);h=a*(.9/abs(a).max())
t=np.arange(n)/SR;h*=np.interp(t,[0,.002,LEAD,LEAD+.3,n/SR],[0,1,1,.4,.4])
x=np.concatenate([np.zeros((int(LEAD*SR),2),'f4'),rd(mix,2)]);x[:n]+=h[:,None]
ff('-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.9:level=0:attack=2:release=80',out+'.wav',input=x.astype('<f4').tobytes())
# the first picture of the film punches in while the impact rings, then the film goes on from it
ff('-i',film,'-vf','select=eq(n\\,1)','-frames:v','1',out+'.png')
z=f"scale=w='2*trunc(960*(1+.22*pow(max(0,1-t/.3),3)+.05*t))':h=-2:eval=frame,crop=1920:1080:(iw-1920)/2:ih-1080,setsar=1"
ff('-loop','1','-framerate','24','-t',str(LEAD+1/24),'-i',out+'.png','-i',film,'-i',out+'.wav','-filter_complex',
   f'[0:v]{z}[a];[1:v]trim=start_frame=1,setpts=PTS-STARTPTS,setsar=1[b];[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]','-map','[v]','-map','2:a',*(['-t',end[0]] if end else []),
   '-c:v','libx264','-preset','fast','-crf','20','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
y=rd(out,1)[:,0]
def lv(a,b):
    q=y[int(a*SR):int(b*SR)];F=np.fft.rfft(q);F[np.fft.rfftfreq(len(q),1/SR)<300]=0;return round(20*np.log10(np.sqrt((np.fft.irfft(F,len(q))**2).mean())+1e-9))
print('above 300 Hz (what a tablet plays): impact',lv(0,.6),'dB, voice after it',lv(1,2.5),'dB, peak',round(float(20*np.log10(abs(y).max())),1))
