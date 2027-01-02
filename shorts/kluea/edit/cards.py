# real card boxes, packs and cards, cut and flattened for the 2D and 3D scenes. python3 cards.py <scratch dir>
# sources: cover of episode 4 (Pokemon box), en.onepiece-cardgame.com (One Piece boxes, cards; their SAMPLE mark stays), www.pokemon-card.com (30th set), Pexels 7708411, 7708407, 9661254
import cv2,sys,os,numpy as np
S=sys.argv[1]+'/';O=S+'wolf/kluea/tcg/';os.makedirs(O,exist_ok=True)
rd=lambda f:cv2.imread(S+f,cv2.IMREAD_UNCHANGED)
def flat(i,q,w,h):return cv2.warpPerspective(i,cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def corners(i,r=.05):
    h,w=i.shape[:2];m=np.zeros((h*2,w*2),'u1');R=int(w*r*2);cv2.rectangle(m,(R,0),(w*2-R-1,h*2-1),255,-1);cv2.rectangle(m,(0,R),(w*2-1,h*2-R-1),255,-1)
    for x in(R,w*2-R-1):
        for y in(R,h*2-R-1):cv2.circle(m,(x,y),R,255,-1)
    return np.dstack([i[:,:,:3],cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)])
sh=lambda i,a=.6:np.clip(i.astype('f4')*(1+a)-cv2.GaussianBlur(i,(0,0),1.6).astype('f4')*a,0,255).astype('u1')
# Pokemon box: points measured on a 2.4x crop at (50,330)
e=cv2.resize(rd('wolf/kluea/ep4.jpg')[330:660,50:430],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4);e=sh(e)
m=np.zeros((e.shape[0]*4,e.shape[1]*4),'u1');cv2.fillPoly(m,[np.int32([[106,76],[160,40],[872,101],[844,695],[98,752],[40,712]])*4],255)
b=np.dstack([e,cv2.resize(m,e.shape[1::-1],interpolation=cv2.INTER_AREA)]);cv2.imwrite(O+'pk.png',b[36:758,34:880])
f=flat(e,[[160,42],[872,103],[843,693],[99,750]],840,750);cv2.imwrite(O+'pk_front.jpg',f);cv2.imwrite(O+'pk_side.jpg',flat(e,[[108,79],[158,44],[97,748],[42,710]],300,750));cv2.imwrite(O+'pk_pack.jpg',f[60:750,215:700])
def trim(i):
    y,x=np.where(i[:,:,3]>8);return i[y.min():y.max()+1,x.min():x.max()+1]
for n,s in dict(op16='op16_19',op18='op18_31',op19='op19_5',eb05='eb05_8').items():cv2.imwrite(O+n+'.png',trim(rd(f'cards/bx/{s}.webp')))
for n,s in dict(st37='op19_1',st38='op19_2',st30='eb05_1').items():
    i=trim(rd(f'cards/bx/{s}.webp'));k=i.shape[0]/600;cv2.imwrite(O+n+'.jpg',flat(i[:,:,:3],[[1*k,77*k],[272*k,136*k],[272*k,596*k],[1*k,520*k]],420,700))
C=dict(luffy='OP13-118',ace='OP13-119')
for n,c in C.items():cv2.imwrite(O+n+'.png',corners(cv2.resize(rd(f'cards/op/{c}.png')[:,:,:3],(420,586),interpolation=cv2.INTER_AREA)))
# Pokemon 30th set (M6a, each with the 30 mark), www.pokemon-card.com
import glob
M=dict(charizard=50714,mewtwo=50958,mew=50959,gengar=50961,pikaex=50956,pika1=50629,pika2=50635,pika3=50640,pika4=50643,pika5=50648,pika6=50655)
P3={n:rd('cards/p30/'+os.path.basename(glob.glob(S+f'cards/p30/0{c}_*')[0])) for n,c in M.items()}
for n,i in P3.items():cv2.imwrite(O+n+'.png',corners(cv2.resize(i,(420,586),interpolation=cv2.INTER_AREA)))
# One Piece OP-13: display box and pack
cv2.imwrite(O+'op13.png',trim(rd('cards/o13/i02.webp')));kk=trim(rd('cards/o13/i01.webp'));cv2.imwrite(O+'op13p.jpg',kk[24:-24,3:-3,:3])
# the shop itself, from the cover of episode 1 and 4: sign, neon logo
f=rd('wolf/kluea/front.jpg');cv2.imwrite(O+'sign.jpg',sh(flat(f,[[331,11],[958,12],[960,156],[329,154]],1256,288),.4))
cv2.imwrite(O+'guy.jpg',cv2.resize(f[322:582,478:738],(520,520),interpolation=cv2.INTER_CUBIC)) # the owner, episode 1 cover
g=cv2.resize(rd('wolf/kluea/ep4.jpg')[150:335,828:994],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);v=((g[:,:,0].astype(int)>205)&(g[:,:,0].astype(int)-g[:,:,2]>25)|(g.min(2)>225)).astype('u1')*255
v=cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));q=np.zeros_like(v)
for c in cv2.findContours(v,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
    if cv2.contourArea(c)>3000:cv2.fillPoly(q,[c],255)
cv2.imwrite(O+'logo.png',np.dstack([g,cv2.GaussianBlur(q,(0,0),1.2)]))
# still: the 30th Charizard between two other cards of the set, on the blurred table of the Pexels photo
def fan(o,bg,L):
    c=cv2.GaussianBlur(cv2.resize(bg,(1600,1068),interpolation=cv2.INTER_AREA),(0,0),16).astype('f4')*.62
    for n,X,Y,H,A in L:
        i=corners(P3[n],.045);r=H/i.shape[0];m=cv2.getRotationMatrix2D((i.shape[1]/2,i.shape[0]/2),A,r);m[:,2]+=[X-i.shape[1]/2,Y-i.shape[0]/2]
        i=cv2.resize(i,None,fx=max(r*2,.01),fy=max(r*2,.01),interpolation=cv2.INTER_AREA) if r<.5 else i
        if r<.5:m=cv2.getRotationMatrix2D((i.shape[1]/2,i.shape[0]/2),A,.5);m[:,2]+=[X-i.shape[1]/2,Y-i.shape[0]/2]
        w=cv2.warpAffine(i,m,(1600,1068),flags=cv2.INTER_AREA);a=w[:,:,3:].astype('f4')/255;s=cv2.GaussianBlur(np.roll(a[:,:,0],(16,10),(0,1)),(0,0),18)[...,None];c=c*(1-s*.6);c=c*(1-a)+w[:,:,:3]*a
    return np.clip(c,0,255).astype('u1')
t=rd('cards/px/9661254.jpg')[900:2180]
cv2.imwrite(S+'wolf/kluea/liz.jpg',fan(O,t,[('mewtwo',470,520,640,13),('gengar',1130,520,640,-13),('charizard',800,470,780,0)]))
p=rd('cards/px/7708407.jpg');cv2.imwrite(O+'back.png',corners(flat(p,[[x*k,y*k] for x,y in((632,159),(839,284),(696,546),(461,326))],420,586)))
cv2.imwrite(S+'wolf/kluea/pkback.jpg',cv2.resize(p,(1600,1104),interpolation=cv2.INTER_AREA))
p=rd('cards/px/7708411.jpg');cv2.imwrite(O+'energy.png',corners(flat(p,[[1168,1530],[1552,2025],[820,2763],[432,1935]],420,586)))
# the real room, from the owner's episode 15 (user's screenshot): video picture only
i=cv2.imread('/root/.claude/uploads/850f0f2e-d712-5a7f-92a0-77d71a44d544/ece94357-image.jpg')
if i is not None:cv2.imwrite(S+'wolf/kluea/inside.jpg',i[64:1116,:1876])
