# prep.py wolf_dir : full-screen 1080x1920 crops of the shots in shots.json, sharpened -> kluea/sh/<name>/0001.jpg
# name: [source, start s, seconds (0 = still), centre x 0-1, enlarge, top 0 .. bottom 1, speed]
import json,sys,os,shutil
from multiprocessing import Pool
from PIL import Image,ImageFilter
W=sys.argv[1]+'/kluea/';Q=json.load(open('shots.json'))
def one(a):
    f,o,cx,z,fy=a;i=Image.open(f).convert('RGB');h=i.height/z;w=h*9/16;l=min(max(cx*i.width-w/2,0),i.width-w);t=(i.height-h)*fy
    i.resize((1080,1920),Image.LANCZOS,box=(l,t,l+w,t+h)).filter(ImageFilter.UnsharpMask(2.4,75,3)).save(o,quality=94)
if __name__=='__main__':
    shutil.rmtree(W+'sh',ignore_errors=True);J=[]
    for n,(s,a,d,cx,z,fy,sp) in Q.items():
        os.makedirs(W+'sh/'+n)
        if not d:J.append((W+s,W+f'sh/{n}/0001.jpg',cx,z,fy));continue
        N=len(os.listdir(W+s))
        for k in range(int(d*24)+1):J.append((W+s+f'/{min(N,int((a+k/24*sp)*24+1e-6)+1):04d}.jpg',W+f'sh/{n}/{k+1:04d}.jpg',cx,z,fy))
    with Pool(4) as p:p.map(one,J,8)
    json.dump({n:len(os.listdir(W+'sh/'+n)) for n in Q},open('lens.json','w'));print(len(J))
