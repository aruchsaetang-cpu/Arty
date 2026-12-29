# every wolf cut in ../data.json -> $WOLF/LS/<cut>/%04d.jpg with the mouth driven by the voice.  run inside the scratch dir that holds trk.pkl, mouth/, wolf/
import json,os,sys,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lips import frame,env,model
from multiprocessing import Pool
FPS=24
LOCK=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lock.json')))
def wide(f,clip,i): # the real frame at full width, camera held still, no invented edge: only the top and the desk are trimmed
    L=LOCK[clip];M=np.vstack([np.reshape(L['m'][min(max(i-L['a'],0),len(L['m'])-1)],(2,3)),[0,0,1]]);k=1920/1910
    return cv2.warpAffine(f,(np.array([[k,0,-4*k],[0,k,-56],[0,0,1]])@M)[:2],(1920,1080),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def one(a):
    c,e=a;d='wolf/LS/'+c['d'];n=round((c['e']-c['s'])*FPS)
    if os.path.exists(d+'/ok'):return 0
    cv2.setNumThreads(1);os.makedirs(d,exist_ok=True);i0=round(c['lo']*FPS);assert i0+n<=240,c
    for i in range(n):
        cv2.imwrite(f'{d}/{i+1:04d}.jpg',wide(frame(c['clip'],i0+i,2.5+e[i]*15),c['clip'],i0+i),[1,93])
    open(d+'/ok','w').close();return n
if __name__=='__main__':
    D=json.load(open(sys.argv[1]));e=env('voice_cut16.wav');e=np.pad(e,(0,200));C=[c for c in D['cuts'] if c['n']=='W']
    with Pool(4) as p:print(sum(p.imap_unordered(one,[(c,e[round(c['s']*FPS):round(c['e']*FPS)+2]) for c in C])))
