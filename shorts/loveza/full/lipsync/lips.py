# lip sync: open/close the wolf's jaw from the voice. Everything measured in head-stabilised units (nose ~ (130,60)).
import cv2,numpy as np,pickle,wave,os
from can import D,O
def Mx(n,i): # frame px (1920x1440) <- canonical unit
    p,A=D[n];q=p+np.array(O[n]);return np.diag([2.,2,1])@A[i]@np.array([[1,0,q[0]-130],[0,1,q[1]-60],[0,0,1.]])
XS=np.arange(-50,26)
U0=33-(XS+15.)**2*.012
def seam(C,sm=.35,mx=2): # C[y,x] cost -> path y(x)
    h,w=C.shape;D_=C.copy();B=np.zeros((h,w),int)
    for x in range(1,w):
        best=np.full(h,1e9);bi=np.zeros(h,int)
        for d in range(-mx,mx+1):
            p=np.full(h,1e9);yy=np.arange(h)+d;ok=(yy>=0)&(yy<h);p[ok]=D_[yy[ok],x-1]+sm*abs(d);m=p<best;best[m]=p[m];bi[m]=yy[m]
        D_[:,x]+=best;B[:,x]=bi
    y=[int(D_[:,-1].argmin())]
    for x in range(w-1,0,-1):y.append(B[y[-1],x])
    return np.array(y[::-1])
def meas(n):
    if os.path.exists(f'mouth/{n}.npy'):return np.load(f'mouth/{n}.npy')
    G=[];N=np.full((240,2),np.nan)
    for i in range(240):
        if i not in D[n][1]:G.append(None);continue
        c=cv2.warpAffine(cv2.imread(f'wolf/{n}/{i+1:03d}.jpg'),np.linalg.inv(Mx(n,i))[:2],(260,190),flags=cv2.INTER_AREA);g=cv2.GaussianBlur(cv2.cvtColor(c,cv2.COLOR_BGR2GRAY),(3,3),0).astype(float);ref=np.percentile(g[40:110,60:170],75);g=np.clip(g/ref,0,1);G.append(g)
        b=(g<.27).astype('u1');k,l,s,cc=cv2.connectedComponentsWithStats(b);z=[(np.hypot(cc[q][0]-130,cc[q][1]-58),q) for q in range(1,k) if 350<s[q][4]<2600]
        if z and min(z)[0]<34:N[i]=cc[min(z)[1]]
    f=np.arange(240);ok=~np.isnan(N[:,0]);N=np.stack([np.interp(f,f[ok],N[ok,j]) for j in(0,1)],1);N=np.array([np.median(N[max(0,i-3):i+4],0) for i in range(240)])
    out=np.full((240,3,len(XS)),np.nan);S1=[]
    for i in range(240):
        if G[i] is None:S1.append(None);continue
        g=G[i];xx=(N[i,0]+XS).astype(np.float32);rows=np.arange(-14,48);yy=(N[i,1]+U0[None]+rows[:,None]).astype(np.float32);S1.append(cv2.remap(g.astype(np.float32),np.broadcast_to(xx,yy.shape).copy(),yy,cv2.INTER_LINEAR))
    for i in range(240): # light temporal averaging steadies the path
        q=[S1[j] for j in range(max(0,i-1),min(240,i+2)) if S1[j] is not None]
        if not q:continue
        P=np.mean(q,0);cs=np.vstack([np.zeros((1,P.shape[1])),np.cumsum(P,0)]);mean=lambda a,b:(cs[np.clip(b,0,62)]-cs[np.clip(a,0,62)])/np.maximum(np.clip(b,0,62)-np.clip(a,0,62),1)[:,None]
        y=np.arange(62);u=mean(y-7,y)-mean(y,y+3)*1.4;Cu=-u+np.where(y<14,.004,.013)[:,None]*(y[:,None]-14)**2;Cu[24:]=9;Cu[:5]=9;pu=seam(Cu,.5,1)
        v=np.minimum(mean(y,y+5),mean(y+4,y+10)*1.1)-mean(y-3,y)*1.4;Cv=-v+.004*np.maximum(0,y[:,None]-(pu[None]+14));Cv[y[:,None]<pu[None]+2]=9;Cv[y[:,None]>pu[None]+26]=9;pv=seam(Cv,.5,1)
        k=np.hanning(11);k/=k.sum();sm=lambda p:np.convolve(np.pad(p.astype(float),5,'edge'),k,'valid');out[i]=[sm(pu)-14+U0,sm(pv)-14+U0,np.pad(N[i],(0,len(XS)-2))]
    np.save(f'mouth/{n}.npy',out);return out
def model(n):
    a=meas(n);import warnings;warnings.simplefilter('ignore')
    U=np.array([np.nanmedian(a[max(0,i-2):i+3,0],0) for i in range(240)]);V=np.array([np.nanmedian(a[max(0,i-1):i+2,1],0) for i in range(240)]);return a[:,2,:2],U,V
_m={}
def frame(n,i,G):
    if n not in _m:_m[n]=model(n)
    N,Uu,Vv=_m[n];f=cv2.imread(f'wolf/{n}/{i+1:03d}.jpg')
    if np.isnan(Uu[i]).any() or np.isnan(Vv[i]).any():return f
    M=Mx(n,i);nx,ny=N[i];gp=Vv[i]-Uu[i];mid=abs(XS+20)<11;gg0=np.median(gp[mid]);mc=np.array([nx-20,ny+36])
    q=np.array([[mc[0]+a,mc[1]+b,1] for a in(-75,75) for b in(-40,110)])@M.T;x0,y0=np.maximum(q[:,:2].min(0),0).astype(int);x1,y1=np.minimum(q[:,:2].max(0),[1920,1440]).astype(int)
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);I=np.linalg.inv(M);X=I[0,0]*xx+I[0,1]*yy+I[0,2];Y=I[1,0]*xx+I[1,1]*yy+I[1,2]
    dx=X-nx;U=ny+np.interp(dx,XS,Uu[i]);w=np.exp(-((dx+20)/22)**2)
    g0=np.maximum(np.interp(dx,XS,gp),2.);g1=np.maximum(g0+(G-gg0)*w,1.8)
    B=62.;y=Y-U;ys=np.where(y<=0,y,np.where(y<g1,y*g0/g1,0));t=np.clip((y-g1)/(B-g1),0,1);e=1-(1-t)**1.0
    d=(g1-g0)*(1-t)**1.6;ys=np.where(y>=g1,y-d,ys);Y2=U+ys
    sx=M[0,0]*X+M[0,1]*Y2+M[0,2];sy=M[1,0]*X+M[1,1]*Y2+M[1,2]
    r=cv2.remap(f,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # deeper shade inside when opened from a closed line
    ins=((y>0)&(y<g1)).astype(np.float32);sh=np.clip((g1-g0-3)/10,0,1)*ins*np.sin(np.clip(y/g1,0,1)*np.pi)*.45;s=max(1,int(3*np.hypot(M[0,0],M[1,0])))|1
    r=(r*(1-cv2.GaussianBlur(sh.astype(np.float32),(s,s),0))[...,None]).astype('u1');f[y0:y1,x0:x1]=r;return f
def env(path): # target opening per 1/24 s, 0..1, from vowel energy
    w=wave.open(path);sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    from numpy.fft import rfft
    n=int(len(a)/sr*24);W=int(sr*.05);h=np.hanning(W);fr=np.fft.rfftfreq(W,1/sr);o=[]
    for i in range(n):
        s=a[max(0,int((i+.5)/24*sr)-W//2):][:W];s=np.pad(s,(0,W-len(s)));p=abs(rfft(s*h))**2;o.append(p[(fr>250)&(fr<1300)].sum())
    d=10*np.log10(np.array(o)+1e-9);pk=np.percentile(d,95);loc=np.array([d[max(0,i-20):i+21].max() for i in range(n)]);loc=np.maximum(loc,pk-14)
    v=np.clip((d-loc+20)/18,0,1)**1.3
    return np.convolve(np.pad(v,1,'edge'),[.2,.6,.2],'valid')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as X
    with X(3) as e:list(e.map(meas,O))
    R=[]
    for n,ts in zip(O,([.4,3,4.5,6,8],[.5,1.2,2.5,4.5,6,8],[.3,.6,1,1.5,2],[.6,2,3,4.8,7],[.6,1.5,2.2,4,6,7],[.5,2.5,3.2,5.5,8.5],[.6,2,3,4.5,6,7.5])):
        N,U,V=model(n);r=[]
        for t in ts[:5]:
            i=int(t*24);f=cv2.imread(f'wolf/{n}/{i+1:03d}.jpg');v=cv2.convertScaleAbs(f,alpha=1.5)
            for j in range(0,len(XS),3):
                for yy,cl in((U[i][j],(0,255,0)),(V[i][j],(0,0,255))):q=Mx(n,i)@[N[i,0]+XS[j],N[i,1]+yy,1];cv2.circle(v,(int(q[0]),int(q[1])),3,cl,-1)
            q=Mx(n,i)@[115,80,1];x,y=q[:2].astype(int);x=np.clip(x,300,1620);y=np.clip(y,220,1220);cr=lambda f:cv2.resize(f[y-220:y+220,x-280:x+280],(300,236));r+=[cr(v)]
            if t in ts[1:3]:r+=[cv2.convertScaleAbs(cr(frame(n,i,G)),alpha=1.5) for G in(2,16)]
        R.append(np.hstack(r))
    cv2.imwrite('mouth/L.jpg',np.vstack(R))
