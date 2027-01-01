# The film of ../script_v3.txt (trust first). PART=1-4 picks the part. Each script line is "part|id|text": an old line keeps its old number, a new one is <line before>.<k>.
# Old shots come from shots_p1..p4; those on lines that are gone drop out, NEW puts in the shots for new lines.
import os,sys
P=int(os.environ['PART']);HERE=os.path.dirname(os.path.abspath(__file__))
I=[l.split('|')[1] for l in open(HERE+'/../script_v3.txt') if l.startswith(f'{P}|')]
old=__import__(f'shots_p{P}')
def ix(a): # id -> line number inside this part
    if not a:return a
    l,c,p=a.partition(':');return str(I.index(l))+c+p
M=(lambda a:ix(old.M(a))) if P==1 else (lambda a:a) # music.py names part 1 places by the oldest numbers
TAIL=.6 if P==4 else .08;BREATH=0
if P==1:HOOK=1;PLAN1=[(None,'rynos'),('12','bittersweet'),('23','mirror'),('29','thief'),('43','ddgroove')]
t=lambda *a:dict(t=list(a))
NEW={ # after this id: shots
'12':[("12.1","Vcut1",t(("12.1","ไม่ได้ถามว่า","<i>หมูแพงแค่ไหน</i>"))),
 ("12.2","Vshake",dict(at=3.3,**t(("12.2","แต่ถามว่า","<i>ความเชื่อใจ</i>")))),
 ("12.2:ของคน","Vtable",dict(bw=1,**t(("12.2:ของคน","ของ 10 ล้านคน","<i>หายไปตอนไหน?</i>"))))],
'47':[("47.1","Vy02",t(("47.1","เรื่องราคา คนพูดกัน","<i>เยอะแล้ว</i>"))),
 ("47.2","Wb",t(("47.2","พาไปดูสิ่งที่","<i>หนักกว่านั้น</i>")))],
'79':[("80.1","Ftitle",dict(p="มรสุมลูกที่ 4|คนดู ไม่ใช่คนจ่าย")),
 ("80.2","Wa",t(("80.2","อันนี้","เรา<i>คิดเอง</i>"),("80.2:ยังไม่มี","ยังไม่มี","<i>ตัวเลขยืนยัน</i>"))),
 ("80.3","Vscroll",t(("80.3","ลองเปิดดู","<i>ช่องคุณบี้</i>"))),
 ("80.4","Xschool",dict(ev=["80.4:โรงเรียน","80.4:การบ้าน","80.4:โรงอาหาร"])),
 ("80.5","Vpupils",t(("80.5","เราเลยคิดว่า คนดู","<i>จำนวนไม่น้อย</i>"),("80.5:น่าจะ","น่าจะ","<i>ยังเรียนอยู่</i>"))),
 ("80.6","Vboys",t(("80.6","เด็กจะชอบคุณบี้","<i>แค่ไหน</i>"))),
 ("80.6:ก็ยัง","Vfamily",t(("80.6:ก็ยัง","ก็ยังต้อง","ขอเงิน<i>พ่อแม่</i>"))),
 ("80.7","Xpays",dict(ev=["80.7","80.7:แต่พ่อแม่"])),
 ("80.8","Wd",t(("80.8","แล้วพ่อแม่","ไม่ได้เป็น<i>แฟนคลับ</i>"))),
 ("80.9","Veat",t(("80.9","เค้าไม่ได้ถามว่า","ร้าน<i>ของใคร</i>"))),
 ("80.10","Xasks",dict(ev=["80.10:คุ้ม","80.10:สะอาด"]))],
'110':[("110.1","Vt04",t(("110.1","แล้วมีอีก","<i>เรื่องนึง</i>"))),
 ("110.2","Xfans",dict(ev=["110.2","110.2:อยู่ทั่ว","110.3"])),
 ("110.4","Vsleep",t(("110.4","คลิปไปถึงทุกบ้าน","<i>ได้ฟรี</i>"))),
 ("110.5","Vrural",t(("110.5","แต่จะกิน","<i>ร้านนี้</i>"))),
 ("110.5:ต้อง","Vbus",t(("110.5:ต้อง","ต้อง","<i>เดินทางมาเอง</i>"))),
 ("110.6","Wc",t(("110.6","อยู่ไกล","<i>ชอบแค่ไหน</i>"),("110.6:ก็มากิน","มากินทุกอาทิตย์","ก็<i>ไม่ได้</i>")))],
'180':[("180.1","Xhits2",dict(ev=["180.1","182"]))],
'208':[("208.1","Xfollow",dict(ev=["208.1","208.1:เพราะ"])),
 ("208.2","Xagain2",dict(ev=["208.2","208.2:เพราะ"])),
 ("208.3","Xnotsame",dict(ev=["208.3","208.3:เชื่อใจ","208.3:ไม่ใช่"]))],
'212':[("212.1","Vlie",t(("212.1","มีคนดังคนไหนไหม","ที่<i>ดูทุกคลิป</i>"))),
 ("212.1:แต่","Vr11",t(("212.1:แต่","แต่ยังไม่เคย","<i>ซื้อของเค้าเลย</i>")))],
}
li=lambda a:a.partition(':')[0]
def refs(o):return [v[0] for k in('t','b','snd','card') for v in o.get(k,[])]+list(o.get('ev',[]))+([o['black']] if 'black' in o else [])
def mv(o):
    o=dict(o)
    for k in('t','b','snd','card'):
        if k in o:o[k]=[(ix(v[0]),*v[1:]) for v in o[k]]
    if 'ev' in o:o['ev']=[ix(v) for v in o['ev']]
    if 'black' in o:o['black']=ix(o['black'])
    return o
SWAP={('50:ทั้งที่','Vempty1'):'Vthai3',('164','Vr4545b'):'Vstall1'} # clips that looked like one shown elsewhere in this cut
Z=[]
for i,(a,k,o) in enumerate(old.SH):
    l=li(a)
    if l in I and all(li(r) in I for r in refs(o)):Z.append((a,SWAP.get((a,k),k),o))
for key,add in NEW.items():
    if li(add[0][0]) not in I:continue
    at=max([i for i,s in enumerate(Z) if I.index(li(s[0]))<=I.index(key)])+1;Z[at:at]=add
SH=[(ix(a),k,mv(o)) for a,k,o in Z]
SECT=[int(ix(li(a))) for a,k,o in Z if k=='Ftitle']
if P>1:
    have={s[0] for s in Z};MUSIC=[(a and ix(a),n) for a,n in {1:[],
    2:[(None,'thief'),('60','backbay'),('66','fretless'),('70','bittersweet'),('77','mirror'),('80.1','koolkats')],
    3:[(None,'thief'),('110.1','hepcats'),('119','guy')],4:old.MUSIC}[P]]
miss=[l for l in I if l not in {li(a) for a,_,_ in Z}|{li(r) for _,_,o in Z for r in refs(o)}]
if miss:print('lines without a shot of their own',miss,file=sys.stderr)
