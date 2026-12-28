# every wolf cut in ../data.json -> $WOLF/LS/<cut>/%04d.jpg with the mouth driven by the voice.  run inside the scratch dir that holds trk.pkl, mouth/, wolf/
import json,os,sys,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lips import frame,env,model
from multiprocessing import Pool
FPS=24
def one(a):
    c,e=a;d='wolf/LS/'+c['d'];n=round((c['e']-c['s'])*FPS)
    if os.path.exists(d+'/ok'):return 0
    cv2.setNumThreads(1);os.makedirs(d,exist_ok=True);i0,i1=round(c['lo']*FPS),round(c['hi']*FPS);N=i1-i0
    for i in range(n):
        q=i%(2*N);q=q if q<=N else 2*N-q
        cv2.imwrite(f'{d}/{i+1:04d}.jpg',frame(c['clip'],i0+q,2.5+e[i]*15)[101:1181],[1,90])
    open(d+'/ok','w').close();return n
if __name__=='__main__':
    D=json.load(open(sys.argv[1]));e=env('voice_cut16.wav');e=np.pad(e,(0,200));C=[c for c in D['cuts'] if c['n']=='W']
    with Pool(4) as p:print(sum(p.imap_unordered(one,[(c,e[round(c['s']*FPS):round(c['e']*FPS)+2]) for c in C])))
