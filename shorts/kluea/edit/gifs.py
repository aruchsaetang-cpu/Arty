# Meme / anime GIF cards laid on the finished frames. gifs.py frames_dir gif_dir out_dir [test]
# Untouched frames are hard links. GIF pictures stay outside git (gif_dir/<name>/0001.jpg ..., 24 fps; found on giphy.com, one is the owner's).
import sys,os,json,glob
from PIL import Image,ImageDraw,ImageFilter
# scene (shots.py name): gif, centre x, centre y, width, tilt
AT={'24':('m_shock5',280,590,360,-4),'32':('m_math5',300,420,370,-4),'59':('m_mind2',1650,430,400,4),'86':('m_cry1',1630,650,400,4),'93':('m_travolta2',1650,810,300,4),
    '141':('a_nod8',960,200,290,-3),'149':('a_panic2',1640,810,290,4),'158':('pika',300,620,430,-5),'171':('a_spark4',1340,870,330,3),'185':('m_shock2',340,480,430,-4),
    '196':('a_jaw6',330,430,370,-4),'216':('a_shock3',320,660,400,-4),'227':('m_pop3',290,700,400,-4),'236':('m_drool1',260,430,360,-4)}
LATE={'59':5.2,'141':7.5}  # seconds into the scene, where the default start would cover somebody
src,gdir,out=sys.argv[1:4];test=len(sys.argv)>4;FPS=24;cuts={c['a']:c for c in json.load(open('data.json'))['cuts']}
os.makedirs(out,exist_ok=True);G={}
def card(n,i,w,rot,scale):
    if n not in G:G[n]=sorted(glob.glob(f'{gdir}/{n}/*.jpg'))
    f=G[n];im=Image.open(f[int(i*(10 if n=='pika' else 24)/24)%len(f)]).convert('RGB');h=round(w*im.height/im.width);im=im.resize((w,h),Image.LANCZOS)
    c=Image.new('RGBA',(w+24,h+24),(255,255,255,255));c.paste(im,(12,12))
    b=Image.new('RGBA',(c.width+100,c.height+100),(0,0,0,0));sh=Image.new('L',b.size,0);ImageDraw.Draw(sh).rectangle((50,64,50+c.width,64+c.height),fill=95)
    b.putalpha(sh.filter(ImageFilter.GaussianBlur(17)));b.alpha_composite(c,(50,50))
    b=b.rotate(rot,Image.BICUBIC,expand=True);return b.resize((max(2,round(b.width*scale)),max(2,round(b.height*scale))),Image.LANCZOS)
todo={}
for a,(n,X,Y,w,r) in AT.items():
    c=cuts[a];d=c['e']-c['s'];t0=c['s']+LATE.get(a,min(d*.35,1.6));k0,k1=round(t0*FPS),round(c['e']*FPS)
    for k in ([min(k1-1,k0+20),k1-2] if test else range(k0,k1)):todo[k]=(n,X,Y,w,r,k-k0)
def back(v):return 1+2.2*(v-1)**3+1.2*(v-1)**2
for f in sorted(glob.glob(f'{src}/f_*.jpg')):
    k=int(f[-9:-4]);o=f'{out}/f_{k:05d}.jpg'
    if test and k not in todo:continue
    if os.path.lexists(o):os.remove(o)
    if k not in todo:os.link(f,o);continue
    n,X,Y,w,r,i=todo[k];s=back(min(1,(i+1)/7));c=card(n,i,w,r,max(.05,s));im=Image.open(f).convert('RGBA');im.alpha_composite(c,(max(0,X-c.width//2),max(0,Y-c.height//2)));im.convert('RGB').save(o,quality=93)
print(len(todo),'frames with a gif')
