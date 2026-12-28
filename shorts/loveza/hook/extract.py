# cut 24 fps frames for every footage shot: extract.py <footage dir> <frames dir>
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
src,out=sys.argv[1:]
def go(c):
    n,i,a,b,sp=c
    if n[0]=='W' or n[0].isdigit() or n.startswith('PHOTO'):return
    d=(b-a+.1)*abs(sp);i=i-d if sp<0 else i;o=f'{out}/{n}';os.makedirs(o,exist_ok=True)
    vf=f"setpts=(PTS-STARTPTS)/{abs(sp)},{'reverse,setpts=PTS-STARTPTS,' if sp<0 else ''}fps=24,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
    f='line2' if n=='line2b' else n
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(i,0)),'-t',str(d),'-i',f"{src}/{f}.mp4",'-an','-vf',vf,'-q:v','2',f'{o}/%03d.jpg'],check=True)
    print(n,len(os.listdir(o)),round((b-a)*24))
list(ThreadPoolExecutor(4).map(go,json.load(open(os.path.dirname(os.path.abspath(__file__))+'/cuts.json'))))
