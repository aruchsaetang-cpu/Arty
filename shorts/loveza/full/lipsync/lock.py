# the source takes have a slow camera push-in baked in.  Measure it on the wall behind the wolf and save, per frame, the warp that holds
# the picture at one fixed framing (the tightest one inside the window that is used, so no edge is ever missing).
# run inside the scratch dir:  lock.py [take ...]   (default: every take in wide.py)
import cv2,numpy as np,json,os,sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..'))
from wide import W
def feat(z):
    cv2.setNumThreads(1);n,i=z;f=cv2.resize(cv2.imread(f'wolf/{n}/{i+1:03d}.jpg',0),(960,720),interpolation=cv2.INTER_AREA);m=np.zeros_like(f);m[:350,:270]=255;m[:500,650:]=255
    k,d=cv2.SIFT_create(2000).detectAndCompute(f,m);return np.float32([p.pt for p in k])*2+.5,d
def fit(z):
    cv2.setNumThreads(1);(p0,d0),(p,d)=z;M=[u for u,v in cv2.BFMatcher().knnMatch(d0,d,k=2) if u.distance<.7*v.distance]
    A,h=cv2.estimateAffinePartial2D(p0[[u.queryIdx for u in M]],p[[u.trainIdx for u in M]],ransacReprojThreshold=2,maxIters=5000);return A.ravel(),int(h.sum())
if __name__=='__main__':
    f=HERE+'/lock.json';o=json.load(open(f)) if len(sys.argv)>1 else {}
    with Pool(4) as pool:
        for n in sys.argv[1:] or W:
            a,b=round(W[n][0]*24),min(239,round(W[n][1]*24)+1);F=pool.map(feat,[(n,i) for i in range(a,b+1)],4);R=F[len(F)//2]
            P,q=zip(*pool.map(fit,[(R,x) for x in F],4));P=np.array(P)
            g=np.exp(-.5*(np.arange(-9,10)/2.5)**2);g/=g.sum();med=lambda v:np.array([np.median(v[max(0,i-2):i+3]) for i in range(len(v))])
            P=np.stack([np.convolve(np.pad(med(P[:,j]),9,mode='reflect',reflect_type='odd'),g,'valid') for j in range(6)],1) # follow the camera, not the noise
            H=[np.vstack([p.reshape(2,3),[0,0,1]]) for p in P];sc=[np.hypot(h[0,0],h[1,0]) for h in H];E=H[int(np.argmax(sc))]
            o[n]=dict(a=a,m=[(E@np.linalg.inv(h))[:2].round(6).ravel().tolist() for h in H]);print(n,'inliers',min(q),'zoom removed',round(max(sc)/min(sc),3),flush=True)
    json.dump({k:o[k] for k in W},open(f,'w'),separators=(',',':'))
