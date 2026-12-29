# real card boxes, packs and cards, cut and flattened for the 2D and 3D scenes. python3 cards.py <scratch dir>
# sources: cover of episode 4 (Pokemon box), en.onepiece-cardgame.com (One Piece boxes, cards; their SAMPLE mark stays), Pexels 7708411, 7708407, 9661254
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
C=dict(luffy='OP01-003',zoro='OP01-025',nami='OP01-016',law='OP01-047',ace='OP02-013',shanks='OP01-120')
for n,s in C.items():cv2.imwrite(O+n+'.png',corners(cv2.resize(rd(f'cards/op/{s}.png')[:,:,:3],(420,586),interpolation=cv2.INTER_AREA)))
p=rd('cards/px/9661254.jpg');k=1920/940;cv2.imwrite(O+'charizard.png',corners(flat(p,[[x*k,(y+380)*k] for x,y in((443,107),(762,115),(760,564),(432,557))],420,586),.06))
p=rd('cards/px/7708407.jpg');cv2.imwrite(O+'back.png',corners(flat(p,[[x*k,y*k] for x,y in((632,159),(839,284),(696,546),(461,326))],420,586)))
cv2.imwrite(S+'wolf/kluea/pkback.jpg',cv2.resize(p,(1600,1104),interpolation=cv2.INTER_AREA))
p=rd('cards/px/7708411.jpg');cv2.imwrite(O+'energy.png',corners(flat(p,[[1168,1530],[1552,2025],[820,2763],[432,1935]],420,586)))
