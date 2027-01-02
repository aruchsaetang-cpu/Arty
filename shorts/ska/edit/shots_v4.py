# The film of ../script_v4.txt (about 15 min). V=1 is the first file of the voice: v3 parts 1 and 2 up to line 79, plus the new lines (ids ending in "a").
import os,sys,importlib
HERE=os.path.dirname(os.path.abspath(__file__))
def v3(p):
    os.environ['PART']=str(p);sys.modules.pop('shots_v3',None);m=importlib.import_module('shots_v3');return m
def refs_map(o,f):
    o=dict(o)
    for k in('t','b','snd','card'):
        if k in o:o[k]=[(f(v[0]),*v[1:]) for v in o[k]]
    if 'ev' in o:o['ev']=[f(v) for v in o['ev']]
    if 'black' in o:o['black']=f(o['black'])
    return o
A=v3(1);B=v3(2)
L=[l.split('|')[:2] for l in open(HERE+'/../script_v4.txt') if l.strip()]
I=[(p,i) for p,i in L if p=='1']+[(p,i) for p,i in L if p=='2']
I=I[:I.index(('2','79.19a') if ('2','79.19a') in I else ('2','79'))+1]
K=[f'{p}/{i}' for p,i in I]
def key(m,p): # "line:phrase" inside a v3 part -> "part/id:phrase"
    def f(a):
        if not a:return a
        l,c,q=a.partition(':');return f'{p}/{m.I[int(l)]}{c}{q}'
    return f
def ix(a):
    if not a:return a
    l,c,q=a.partition(':');return str(K.index(l))+c+q
old=[]
for m,p in((A,1),(B,2)):
    f=key(m,p)
    old+=[(f(a),k,refs_map(o,f)) for a,k,o in m.SH]
old=[s for s in old if s[0].partition(':')[0] in K and all(v.partition(':')[0] in K for v in [x[0] for k in('t','b','snd','card') for x in s[2].get(k,[])]+list(s[2].get('ev',[])))]
t=lambda *a:dict(t=list(a));ev=lambda *a:dict(ev=list(a))
def trust(n,s=''):return f'1/30.{n}a'+(':'+s if s else '')
def ae(n,s=''):
    base=[i for p,i in I if p=='2' and i.startswith('69.')][0].split('.')[0];return f'2/{base}.{n}a'+(':'+s if s else '')
NEW=[
('1/47m1','Xprice1',ev('1/47m1','1/47m1:จากคำ','1/47m1:ก่อนจะ')),
('1/47m2','Xworth',ev('1/47m2:ใคร','1/47m2:มันคุ้ม')),
('1/47m3','Wa',t(('1/47m3','แล้วถ้าวันนั้น','มีอะไร<i>พลาด</i>'),('1/47m3:มันจะ','มันจะ','<i>ไม่ใช่เรื่องเล็ก</i>'))),
# 61.1u-61.4u: lines the owner added while recording
('2/61.1u','Vmoto',t(('2/61.1u','เหมือนคนขี่','<i>มอเตอร์ไซค์</i>'))),
('2/61.1u:ย้อนศร','Xbikes',ev('2/61.1u:ย้อนศร','2/61.1u:ไม่มีใคร')),
('2/61.2u','Vferr1',t(('2/61.2u','แต่ถ้าขับ','<i>เฟอร์รารี่</i>คันเดียว'))),
('2/61.2u:คนทั้ง','Vferr2',t(('2/61.2u:คนทั้ง','คนทั้งประเทศ','<i>จะเห็น</i>'))),
('2/61.3u','Wp',t(('2/61.3u:พอคุณ','พอร้านคุณ','<i>ได้รับความสนใจ</i>'))),
('2/61.4u','Xwatch',ev('2/61.4u')),
(trust(1),'Wa',t((trust(1),'คำว่าเชื่อใจ','ไม่ได้มี<i>แบบเดียว</i>'))),
(trust(2),'Xlay0',ev(trust(2),trust(2,'สามชั้น'))),
(trust(3),'Xlay1',ev(trust(3))),
(trust(4),'Vdin3',t((trust(4),'กดคลิปแล้ว','ได้<i>หัวเราะ</i>'))),
(trust(5),'Xshut',ev(trust(5),trust(5,'คนก็แค่'))),
(trust(6),'Xlay2',ev(trust(6))),
(trust(7),'Vcash1',t((trust(7),'ชั้นนี้','จ่าย<i>เงินจริง</i>'))),
(trust(7,'แล้วก็'),'Vt01',t((trust(7,'แล้วก็'),'เอาของ','<i>เข้าปาก</i>จริง'))),
(trust(8),'Xlose',ev(trust(8,'เสียทั้งเงิน'),trust(8,'เสียทั้งวัน'),trust(8,'บางคน'))),
(trust(9),'Xlay3',ev(trust(9))),
(trust(10),'Vsign1',dict(at=4.5,**t((trust(10),'วันที่มีปัญหา','ออกมา<i>บอกตรง ๆ</i>')))),
(trust(11),'Xlay4',ev(trust(11))),
(trust(12),'Xlay5',ev(trust(12),trust(12,'วันเปิด'))),
(trust(13),'Xskill',ev(trust(13),trust(13,'ไม่ได้แปล'),trust(13,'มันคนละ'))),
(trust(14),'Xmerge',ev(trust(14),trust(14,'มันรวม'))),
(trust(15),'Xlay6',ev(trust(15),trust(15,'เพราะ'))),
(ae(1),'Wb',t((ae(1),'ลองเป็น','<i>แฟนคลับ</i>คนนึง'))),
(ae(2),'Xae0',ev(ae(2),ae(2,'เป็นคน'))),
(ae(3),'Xae1',ev(ae(3),ae(3,'ตอนนี้'))),
(ae(4),'Xchat0',ev(ae(4),ae(4,'บอกว่า'))),
(ae(5),'Xchat1',ev(ae(5),ae(5,'เอาจริง'))),
(ae(6),'Xchat2',ev(ae(6,'บอกว่า'))),
(ae(7),'Xchat3',ev(ae(7))),
(ae(8),'Xchat4',ev(ae(8,'แต่ไม่'))),
(ae(9),'Vcash2',t((ae(9),'สิ้นเดือน','<i>เงินเดือนออก</i>'),(ae(9,'เพื่อน'),'สรุป','ไป<i>ร้านไหน</i>?'))),
(ae(10),'Vhome',t((ae(10),'ร้านเดิม','<i>แถวบ้าน</i>ก็ได้'))),
(ae(11),'Wc',t((ae(11),'ไม่มีใครด่า','ไม่มีใคร<i>เลิกตาม</i>'))),
(ae(12),'Xnight',ev(ae(12))),
(ae(13),'Xgone1',ev(ae(13),ae(13,'โดยที่'))),
(ae(14),'Wd',t((ae(14),'เรื่องที่','<i>น่ากลัว</i>ที่สุด'))),
(ae(15),'Xmute',ev(ae(15))),
(ae(16),'Xstats',ev(ae(16),ae(16,'ตัวเลข'))),
(ae(17),'Vstreet',t((ae(17),'ที่หายไป','คือคน<i>ที่โต๊ะ</i>'))),
]
Z=[z for z in old if z[1]!='Xeyes'] # small shop / famous shop is out: the Ferrari says it
used={k for _,k,_ in Z}
assert not [k for _,k,_ in NEW if k[0]=='V' and k in used],[k for _,k,_ in NEW if k[0]=='V' and k in used]
for s in NEW: # each goes after the last shot that starts on an earlier line
    n=K.index(s[0].partition(':')[0]);at=max(i for i,z in enumerate(Z) if K.index(z[0].partition(':')[0])<n or z in NEW)+1;Z.insert(at,s)
Z.sort(key=lambda z:K.index(z[0].partition(':')[0])) # stable: shots on one line keep their order
SH=[(ix(a),k,refs_map(o,ix)) for a,k,o in Z]
SECT=[int(ix(a.partition(':')[0])) for a,k,o in Z if k=='Ftitle']
TAIL=.08;HOOK=1;BREATH=0
def M(a): # music.py: raw names of places in the first minutes, or "@key"
    if not a:return a
    return str(K.index(a[1:])) if a[0]=='@' else str(K.index('1/'+A.I[int(A.M(a))]))
PLAN1=[(None,'rynos'),('12','bittersweet'),('23','mirror'),('@'+trust(1),'koolkats'),('@1/31','thief'),('@1/46','ddgroove'),('@2/46','backbay'),('@2/60','fretless'),('@'+ae(1),'hepcats'),('@2/70','bittersweet'),('@2/77','mirror')]
