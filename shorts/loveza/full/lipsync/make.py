# every wolf cut in ../data.json -> $WOLF/LS/<cut>/%04d.jpg with the mouth driven by the voice.  run inside the scratch dir that holds trk.pkl, mouth/, wolf/
import json,os,sys,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lips import frame,env,model
from multiprocessing import Pool
FPS=24
def wide(f,box,k=.88): # whole frame, pulled back; the window on the right is continued by its own reflection
    f=f[:,4:1914];o=cv2.warpAffine(f,np.array([[k,0,-30 if box else 0],[0,k,-(f.shape[0]*k-1080)*.3]],np.float32),(1920,1080),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101);return o
def one(a):
    c,e=a;d='wolf/LS/'+c['d'];n=round((c['e']-c['s'])*FPS)
    if os.path.exists(d+'/ok'):return 0
    cv2.setNumThreads(1);os.makedirs(d,exist_ok=True);i0=round(c['lo']*FPS);assert i0+n<=240,c
    for i in range(n):
        cv2.imwrite(f'{d}/{i+1:04d}.jpg',wide(frame(c['clip'],i0+i,2.5+e[i]*15),c['box']),[1,90])
    open(d+'/ok','w').close();return n
if __name__=='__main__':
    D=json.load(open(sys.argv[1]));e=env('voice_cut16.wav');e=np.pad(e,(0,200));C=[c for c in D['cuts'] if c['n']=='W']
    with Pool(4) as p:print(sum(p.imap_unordered(one,[(c,e[round(c['s']*FPS):round(c['e']*FPS)+2]) for c in C])))
