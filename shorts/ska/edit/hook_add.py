# the owner's impact sound hits at 0 s TOGETHER with the voice and the first text: no pause, no cover (the owner adds it).
# hook_add.py <film.mp4> <mix.wav> <sfx dir> <out.mp4> [seconds, for a preview]
import sys,subprocess,numpy as np
film,mix,d,out=sys.argv[1:5];end=sys.argv[5:6];SR=48000
ff=lambda *a,**k:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True,**k)
rd=lambda f,c:np.frombuffer(ff('-i',f,'-ac',str(c),'-ar',str(SR),'-f','f32le','-',capture_output=True).stdout,'<f4').reshape(-1,c).copy()
# the sound exactly as recorded, only its volume changes: full for the hit, then its own tail rings lower under the voice
a=rd(f'{d}/hook_d.wav',1)[:,0];a*=.8/abs(a).max();t=np.arange(len(a))/SR;a*=np.interp(t,[0,.002,.25,.5,len(a)/SR],[0,1,1,.25,.25])
x=rd(mix,2);x[:len(a)]+=a[:,None]
ff('-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.9:level=0:attack=2:release=80',out+'.wav',input=x.astype('<f4').tobytes())
# the film's frame 0 was the cover: the next frame stands in for it
ff('-i',film,'-i',out+'.wav','-filter_complex','[0:v]trim=start_frame=1,setpts=PTS-STARTPTS,tpad=start=1:start_mode=clone[v]',
   '-map','[v]','-map','1:a',*(['-t',end[0]] if end else []),'-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
