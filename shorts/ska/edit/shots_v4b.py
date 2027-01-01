# The film of ../script_v4.txt, file 2 of the voice: storm 4 to the three other shops. Old shots come from v3 parts 2-4, NEW holds the lines of v4.
import shots_v4 as Q
v3,refs_map=Q.v3,Q.refs_map
FROM,TO=('2','80.1'),('4','165.8a')
I=[tuple(l) for l in Q.L];I=I[I.index(FROM):I.index(TO)+1];K=[f'{p}/{i}' for p,i in I]
def ix(a):
    if not a:return a
    l,c,q=a.partition(':');return str(K.index(l))+c+q
refs=lambda o:[x[0] for k in('t','b','snd','card') for x in o.get(k,[])]+list(o.get('ev',[]))+([o['black']] if 'black' in o else [])
Z=[]
for p in(2,3,4):
    m=v3(p)
    def f(a,p=p):return a and f'{p}/{a}'
    for a,k,o in m.Z:
        if f(a).partition(':')[0] in K and all(f(r).partition(':')[0] in K for r in refs(o)):Z.append((f(a),k,refs_map(o,f)))
t=lambda *a:dict(t=list(a));ev=lambda *a:dict(ev=list(a))
h=lambda n,s='':f'2/80.10.{n}a'+(':'+s if s else '') # the family at dinner (made up)
g=lambda n,s='':f'3/110.6.{n}a'+(':'+s if s else '') # far fans and regulars
d=lambda n,s='':f'3/124.{n}a'+(':'+s if s else '') # ads faster than training
c=lambda n,s='':f'4/165.{n}a'+(':'+s if s else '') # can trust come back
NEW=[
(h(1),'Xfam0',ev(h(1),h(1,'เย็นวัน'))),
(h(2),'Xfam1',ev(h(2,'อยากไป'),h(3,'เท่าไหร่'))),
(h(4),'Xmom0',ev(h(4),h(4,'แม่เปิด'))),
(h(5),'Xmom1',ev(h(5),h(5,'ไม่ใช่'),h(6))),
(h(7),'Xfam2',ev(h(7),h(7,'ไว้คราว'))),
(h(8),'Vboy1',t((h(8),'คำว่า','“ไว้<i>คราวหน้า</i>”'),(h(8,'เด็กทุกคน'),'เด็กทุกคน','<i>รู้ความหมาย</i>'))),
(h(9),'Xvotes',ev(h(9),h(9,'แต่คนถือ'))),
(h(10),'Wp',t((h(10),'คลิปของคุณบี้','<i>ชนะใจลูก</i>ไปแล้ว'),(h(10,'แต่ไม่เคย'),'แต่ไม่เคยได้','<i>คุยกับแม่</i>เลย'))),
(g(1),'Xreplay',ev(g(1),g(1,'ร้อยรอบ'),g(1,'นอนดู'))),
(g(2),'Xleave',ev(g(2,'ต้องการ'),g(2,'แล้วกลับ'))),
(g(3),'Xtrip',ev(g(3),g(3,'อาจจะนั่ง'),g(3,'ถ่ายรูป'),g(3,'แล้วก็กลับ'))),
(g(4),'Wd',t((g(4),'เค้า','<i>มีความสุข</i>มาก'),(g(4,'แต่เค้า'),'แต่ไม่ใช่','<i>ลูกค้าประจำ</i>'))),
(g(5),'Vwalk',t((g(5),'ลูกค้าประจำตัวจริง','คนทำงาน<i>แถวนั้น</i>'))),
(g(5,'คนที่บ้าน'),'Vstall3',t((g(5,'คนที่บ้าน'),'คนที่บ้านอยู่','<i>ซอยข้าง ๆ</i>'))),
(g(6),'Wa',t((g(6),'คนพวกนี้อาจจะ','<i>ไม่เคยดู</i>เลยสักคลิป'))),
(g(7),'Xzero4',ev(g(7),g(7,'เค้าเริ่ม'))),
(g(8),'Vnight',t((g(8),'สิ่งเดียว','ที่ใช้<i>ตัดสิน</i>'),(g(8,'คือจาน'),'คือจาน','ที่วาง<i>ตรงหน้า</i>'))),
(d(1),'Wb',t((d(1),'แต่โฆษณา','มี<i>ข้อเสีย</i>อยู่ข้อนึง'))),
(d(2),'Xrace',ev(d(2),d(2,'กว่าที่'))),
(d(3),'Vnoodle1',t((d(3),'ร้านทั่วไป','เดือนแรก<i>คนน้อย</i>'))),
(d(3,'พลาดไป'),'Vchef1',t((d(3,'พลาดไป'),'พลาดก็','ค่อย ๆ <i>แก้</i>'),(d(3,'มีเวลา'),'มีเวลา','ให้<i>ซ้อม</i>'))),
(d(4),'Vexam',t((d(4),'แต่ร้านคนดัง','<i>ไม่มีวันซ้อม</i>'),(d(4,'วันแรก'),'วันแรก','คือ<i>วันสอบ</i>เลย'))),
(c(1),'Vempty1',t((c(1),'ถ้าเรื่อง','มัน<i>จบแค่นี้</i>'))),
(c(1,'คลิปนี้'),'Xfin',ev(c(1,'คลิปนี้'),c(1,'คลิปนี้'))),
(c(2),'Wa',t((c(2),'แต่ยังค้าง','<i>คำถามนึง</i>'))),
(c(3),'Xregain',ev(c(3),c(3,'มันเอา'))),
(c(4),'Xcases0',ev(c(4),c(5))),
(c(6),'Xcases1',ev(c(6),c(7))),
(c(8),'Xpaths',ev(c(8),c(8,'แล้วก็จบ'))),
]
# more real pictures, and never two wolves in a row
Z=[((a,'Vbuffet',t(('2/80.10','เค้าถามว่า','<i>คุ้ม</i>ไหม'),('2/80.10:สะอาด','แล้วก็','<i>สะอาด</i>ไหม'))) if a=='2/80.10' else (a,'Vt06',o) if a=='3/124:นี่' else (a,k,o)) for a,k,o in Z]
Z=[(a+':โรงเรียน',k,o) if k=='Xschool' else (a,k,dict(o,t=o['t']+[('2/80.4','คลิปหลายตอน','เป็นเรื่อง<i>อะไร</i>')])) if k=='Vscroll' else (a,k,o) for a,k,o in Z]
# no footage with its own text under our captions: the menu board and newspaper are drawn, the interview clip gives way
def clean(a,k,o):
    if k=='Vr4755b':return a,'Xc2_influ',dict(ev=[x[0] for x in o['t']]) # its band and hug shots are seen elsewhere
    if k in('Rmenu','Vnews'):return a,{'Rmenu':'Xc2_menu','Vnews':'Xc2_news'}[k],dict(ev=[x[0] for x in o['t']])
    return a,'Vr14' if k=='Vr4625c' else k,o
Z=[clean(*z) for z in Z]
Z+=NEW;Z=sorted(Z,key=lambda z:K.index(z[0].partition(':')[0]))
SH=[(ix(a),k,refs_map(o,ix)) for a,k,o in Z]
SECT=[int(ix(a.partition(':')[0])) for a,k,o in Z if k=='Ftitle']
TAIL=.08;BREATH=0
MUSIC=[(a and ix(a),n) for a,n in[(None,'koolkats'),(h(1),'hepcats'),('3/106','thief'),(g(1),'fretless'),('3/119','guy'),('4/153','bittersweet'),(c(1),'mirror')]]
miss=[l for l in K if l not in {a.partition(':')[0] for a,_,_ in Z}|{r.partition(':')[0] for _,_,o in Z for r in refs(o)}]
if miss:print('lines without a shot of their own',miss)
