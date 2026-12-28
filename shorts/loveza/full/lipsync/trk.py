# track head: affine canonical(ref)->frame from SIFT on the upper face; canonical = frame R of each clip
import cv2,numpy as np,sys,pickle
from concurrent.futures import ProcessPoolExecutor as X
C={'01_wave':(548,342),'02_hands_together':(528,372),'06_arms_wide':(516,300),'07_count_123':(540,312),'08_point_at_you':(544,312),'09_open_palm':(500,312),'10_push_in_closeup':(516,280)}
def go(n):
    cv2.setNumThreads(1);F=[cv2.resize(cv2.imread(f'wolf/{n}/{i:03d}.jpg'),(960,720),interpolation=cv2.INTER_AREA) for i in range(1,241)]
    G=[cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)) for f in F]
    def blob(i,p,rad):
        b=(cv2.GaussianBlur(cv2.cvtColor(F[i],cv2.COLOR_BGR2GRAY),(5,5),0)<30).astype('u1')
        k,l,s,c=cv2.connectedComponentsWithStats(b);o=[(np.hypot(*(c[q]-p)),q) for q in range(1,k) if 150<s[q][4]<12000]
        o=[z for z in o if z[0]<rad];return c[min(o)[1]] if o else None
    p=np.array(C[n],float);q=blob(11,p,70);p=q if q is not None else p;P0=p.copy()
    # consecutive KLT affine on the face, nose point carried along
    R=11;A={R:np.eye(3)}
    for rng in (range(R+1,240),range(R-1,3,-1)):
        cur=np.eye(3)
        for i in rng:
            a=i-1 if i>R else i+1;np0=(cur@[*P0,1])[:2];s=np.hypot(cur[0,0],cur[1,0])
            m=np.zeros_like(G[0]);cv2.ellipse(m,(int(np0[0]-25*s),int(np0[1]-60*s)),(int(120*s),int(85*s)),0,0,360,255,-1)
            pt=cv2.goodFeaturesToTrack(G[a],250,.005,5,mask=m)
            if pt is None:break
            nx,st,_=cv2.calcOpticalFlowPyrLK(G[a],G[i],pt,None,winSize=(21,21),maxLevel=4);bk,st2,_=cv2.calcOpticalFlowPyrLK(G[i],G[a],nx,None,winSize=(21,21),maxLevel=4)
            ok=(st.ravel()==1)&(np.linalg.norm((bk-pt).reshape(-1,2),axis=1)<1)
            if ok.sum()<8:break
            M,_=cv2.estimateAffinePartial2D(pt[ok],nx[ok],ransacReprojThreshold=2)
            if M is None:break
            cur=np.vstack([M,[0,0,1]])@cur;A[i]=cur.copy()
    row=[]
    for i in range(6,240,6):
        if i not in A:row.append(np.zeros((120,120,3),'u1'));continue
        M=A[i].copy();T=np.array([[1.,0,-(P0[0]-85)],[0,1,-(P0[1]-55)],[0,0,1]]);c=cv2.warpAffine(F[i],(T@np.linalg.inv(M))[:2],(170,170));c=cv2.convertScaleAbs(cv2.resize(c,(120,120)),alpha=1.6,beta=12);cv2.putText(c,f'{i/24:.1f}',(2,14),0,.45,(0,255,255),1);row.append(c)
    row.append(np.zeros((120,120,3),'u1'));cv2.imwrite(f'mouth/y_{n}.jpg',np.vstack([np.hstack(row[:20]),np.hstack(row[20:])]))
    return n,P0,A
if __name__=='__main__':
    with X(4) as e:r=list(e.map(go,C))
    pickle.dump({n:(p,a) for n,p,a in r},open('trk.pkl','wb'))
    for n,p,a in r:print(n,p.round(),min(a),max(a))
