# To the owner's script (script.txt) and voice file (outside git). Times below are seconds in the voice file; long silences are shortened (CUTS).
import json
CUTS=[(1.56,2.03),(4.24,4.52),(10.42,10.90),(14.98,15.34),(18.28,18.66),(21.85,22.25),(23.05,23.40)] # taken out of the voice
END=24.9
to=lambda s:round(s-sum(min(max(s-a,0),b-a) for a,b in CUTS),3)
# scene: subtitle phrases, each made of spoken pieces (start, end, [(word, syllables)...])
LINES=[('hook',[[(0,.67,[('รู้อย่างงี้',4),('แล้ว',1)]),(.82,1.41,[('เปิดทำไม',3)])]]),
 ('owner',[[(2.33,3.51,[('ยูทูบเบอร์',4),('สายเกม',2),('ชื่อดัง',2)])],[(3.73,4.09,[('กายหงิด',2)])]]),
 ('shop',[[(4.67,5.48,[('เปิดตัว',2),('ร้านการ์ด',2)])],[(5.48,6.49,[('เกลือ',2),('ทีซีจี',3)])]]),
 ('game',[[(6.85,8.04,[('ที่อิงมาจาก',4),('ร้านขายการ์ด',3)])],[(8.04,8.72,[('ของเขา',2),('ในเกม',2)])],[(8.72,10.26,[('TCG ',3),('การ์ด ',1),('Shop ',1),('Simulator',4)])]]),
 ('first',[[(11.10,11.82,[('เปิดตัว',2),('วันแรก',2)])],[(11.97,12.70,[('เป็น',1),('กระแส',2),('มาก',1)])]]),
 ('queue',[[(12.97,14.0,[('มีคนรอ',3),('ต่อคิว',2)])],[(14.0,14.82,[('เข้าร้าน',2),('เป็นร้อย',2)])]]),
 ('many',[[(15.55,16.25,[('หลายคน',2),('คิดว่า',2)])],[(16.25,17.12,[('คนแน่น',2),('ขนาดนี้',3)])],[(17.38,18.12,[('ยังไง',2),('ก็กำไร',3)])]]),
 ('books',[[(18.86,19.65,[('แต่พอ',2),('เปิดบัญชี',4)])],[(19.65,20.18,[('มาดู',2),('จริง ๆ',2)])],[(20.46,21.63,[('ทำให้ผู้ชม',4),('ถึงกับ',2),('ช็อค',1)])]]),
 ('why',[[(22.60,22.85,[('เพราะ...',1)])]]),
 ('stop',[[(23.95,24.9,[('ติดตามต่อ',3),('คลิปเต็ม',2)])]])]
D=round(to(END)+1.7,2);ph=[(n,p) for n,P in LINES for p in P];SUB=[];SC=[]
for n,P in LINES:SC.append([n,0 if not SC else round(to(P[0][0][0])-.12,2),D])
SC[8][1]=round(to(21.95),2) # "because..." : the picture comes in the silence before the word
for a,b in zip(SC,SC[1:]):a[2]=b[1]
at={n:a for n,a,b in SC}
for i,(n,p) in enumerate(ph):
    row=[round(to(ph[i+1][1][0][0])-.02,2) if i+1<len(ph) else D]
    if n=='books' and ph[i+1][0]=='why':row[0]=at['why']
    for a,b,W in p:
        c=sum(k for _,k in W)
        for w,k in W:row.append([round(max(0,to(a)),2),w]);a+=(b-p[-1 if len(p)==1 else p.index((next(q for q in p if q[1]==b)))][0])*k/c
    SUB.append(row)
g=[l for l in SUB];gk=lambda s,w:round(next(x[0] for l in SUB for x in l[1:] if x[1].startswith(w))-at[s],2)
CUE=dict(name=gk('owner','กายหงิด'),tcg=gk('game','ของเขา'),profit=gk('many','ยังไง'),shock=gk('books','ทำให้ผู้ชม'))
CUT=dict(shop=[['box',0],['in',gk('shop','เกลือ')]],game=[['gamer',0],['g1',CUE['tcg']],['g2',round(CUE['tcg']+1.25,2)]],first=[['day',0],['table',gk('first','เป็น')]],
 queue=[['crowd',0]],many=[['full',0],['laugh',gk('many','คนแน่น')],['flower',CUE['profit']]],books=[['talk',0],['cry',CUE['shock']]])
# one sound per picture change, taking turns; the cash register only on the profit line
SND=[('hook',.05,'whoosh_user'),('owner',0,'shutter_user'),('owner',.55,'bloop_user'),('stop',0,'shutter_user'),('stop',.38,'bloop_user'),('stop',.82,'whoosh_user'),('stop',1.5,'click_user'),('why',0,'whoosh_user'),('books',round(CUE['shock']+.45,2),'bloop_user')]
V=['whoosh_user','click_user','shutter_user'];n=0
for s in CUT:
    for c,o in CUT[s]:SND.append((s,o,'kaching' if c=='flower' else V[n%3]));n+=1
E1=[0]+[b for a,b in CUTS];E2=[a for a,b in CUTS]+[END]
json.dump([[a,b,to(a+1e-6)] for a,b in zip(E1,E2)],open('edl.json','w'))
json.dump(SUB,open('subs.json','w'),ensure_ascii=False);json.dump([[f,round(at[s]+o,3),-5,1.6] for s,o,f in SND],open('sfx.json','w'))
json.dump(dict(D=D,at=at,sc=SC,cue=CUE,cut=CUT,cuts=[]),open('data.json','w'));print('D',D,SC,CUE);print(SUB)
