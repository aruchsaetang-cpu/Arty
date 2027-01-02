import cv2,numpy as np,pickle
D=pickle.load(open('trk.pkl','rb'))
O={'01_wave':(24,-11),'02_hands_together':(-32,-25),'06_arms_wide':(21,-14),'07_count_123':(26,-18),'08_point_at_you':(21,81),'09_open_palm':(26,-14),'10_push_in_closeup':(-48,81)}
def can(n,i,k=2.0,sz=(260,240)): # canonical crop: nose at (130,60)
    p,A=D[n];q=p+np.array(O[n]);f=cv2.imread(f'wolf/{n}/{i+1:03d}.jpg');s=np.diag([2.,2,1])
    T=np.array([[1,0,130-q[0]],[0,1,60-q[1]],[0,0,1.]]);K=np.diag([k,k,1.]);M=K@T@np.linalg.inv(A[i])@np.linalg.inv(s)
    return cv2.warpAffine(f,M[:2],(int(sz[0]*k),int(sz[1]*k)),flags=cv2.INTER_AREA)
if __name__=='__main__':
    R=[]
    for n,ts in {'02_hands_together':(.4,1.2,2.5,4.5,6,8.5),'09_open_palm':(.4,.8,2.5,3.2,5.5,8.5),'10_push_in_closeup':(.6,2,3,4.5,6,8),'08_point_at_you':(.6,1.5,2.2,4,6,7),'07_count_123':(.6,2,3,4.8,7,8.5),'01_wave':(.4,1.5,3,4.5,6,8.2),'06_arms_wide':(.3,.5,1,1.5,2,2.4)}.items():
        r=[]
        for t in ts:
            c=cv2.convertScaleAbs(can(n,int(t*24),1.4),alpha=1.6,beta=10)
            for g in range(0,240,20):cv2.line(c,(0,int(g*1.4)),(6 if g%60 else 14,int(g*1.4)),(0,255,255),1)
            for g in range(0,260,20):cv2.line(c,(int(g*1.4),0),(int(g*1.4),6 if g%60 else 14),(0,255,255),1)
            cv2.putText(c,f'{n[:2]} {t}',(20,30),0,.6,(0,255,255),2);r.append(c)
        R.append(np.hstack(r))
    cv2.imwrite('mouth/C.jpg',np.vstack(R))
