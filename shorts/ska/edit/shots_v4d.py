# The film of ../script_v4.txt, file 4 of the voice: summary, what we would do, three questions, ending. Old shots come from v3 part 4.
import shots_v4 as Q
v3,refs_map=Q.v3,Q.refs_map
I=[tuple(l) for l in Q.L];I=I[I.index(('4','166')):I.index(('4','217'))+1];K=[f'{p}/{i}' for p,i in I]
def ix(a):
    if not a:return a
    l,c,q=a.partition(':');return str(K.index(l))+c+q
m=v3(4)
def f(a):return a and f'4/{a}'
Z=[(f(a),k,refs_map(o,f)) for a,k,o in m.Z if f(a).partition(':')[0] in K]
# clips already seen in the earlier files give way to others
Z=[(a,{'Vcash1':'Vy01'}.get(k,k),o) for a,k,o in Z]
# footage with its own text, or shots the earlier files already show, give way
Z=[z for z in Z if not(z[0]=='4/171' or z[1]=='Vsign1')]
def L(n,s=''):return f'4/{n}'+(':'+s if s else '')
def X(n,name,*ev):Z.append((L(n),'X'+name,dict(ev=[L(*e) if isinstance(e,tuple) else L(e) for e in ev])))
def T(n,k,*t):Z.append((L(n),k,dict(t=[(L(n,s),a,b) for s,a,b in t])))
T('171','Wb',('','จุดอ่อนที่ 2','ของที่ได้ <i>น้อย</i>'),('กว่า','','น้อยกว่าที่<i>คิดไว้</i>'))
X('188','c4_price','188',('188','ยังแก้'))
X('182.1a','c4_l0','182.1a')
X('182.2a','c4_l1','182.2a',('182.2a','ยังอยู่'))
X('182.3a','c4_l2','182.3a',('182.3a','หายไป'))
X('182.4a','c4_l3','182.4a',('182.4a','หายไป'),('182.4a','แล้วไม่มี'))
T('182.5a','Wa',('','ร้านไม่ได้แพ้','เพราะคน<i>เลิกรัก</i>คุณบี้'))
X('182.6a','c4_cover','182.6a',('182.6a','ไปใช้'))
T('189.1a','Wp',('','ตรงนี้ขอ','<i>เถียงตัวเอง</i>หน่อย'))
X('189.2a','c4_argue','189.2a',('189.2a','ร้านอาหาร'))
X('189.3a','c4_closed','189.3a')
X('189.4a','c4_why',('189.4a','เรื่องเงิน'),('189.4a','เรื่องหุ้น'),('189.4a','เรื่องไม่มี'))
X('189.5a','c4_tired','189.5a',('189.5a','แล้วอยาก'))
T('189.6a','Wd',('','เราไม่มีทางรู้','เจ้าของ<i>ยังไม่เคยเล่า</i>'))
X('189.7a','c4_front','189.7a',('189.7a','ไม่ใช่'))
T('189.8a','Wb',('','แต่ต่อให้ปิดเพราะเรื่องอื่น','คำถามนึง<i>ก็ยังอยู่</i>'))
X('189.9a','c4_quiet','189.9a',('189.9a','ถึงปิด'))
X('196.1a','c4_open','196.1a',('196.1a','ยังเลือก'))
X('207.1a','c4_ask','207.1a',('207.1a','ต้องดู'))
X('207.2a','c4_q0','207.2a')
X('207.3a','c4_sign','207.3a',('207.3a','เอาชื่อ'),('207.3a','คนยัง'))
X('207.4a','c4_photo','207.4a',('207.4a','เราแค่'))
X('207.5a','c4_check','207.5a',('207.5a','ผักจาน'))
T('207.6a','Vbuffet2',('','เค้ามาเจอ','พนักงานที่<i>เราเลือก</i>'))
X('207.7a','c4_day','207.7a',('207.7a','เราจะบอก'))
T('207.8a','Vdoor1',('','ข้อนี้ไม่มีใครอยากคิด','ใน<i>วันเปิดร้าน</i>'))
X('207.9a','c4_next','207.9a',('207.9a','คนจะ'))
Z.sort(key=lambda z:K.index(z[0].partition(':')[0]))
SH=[(ix(a),k,refs_map(o,ix)) for a,k,o in Z]
SECT=[int(ix(a.partition(':')[0])) for a,k,o in Z if k=='Ftitle']
TAIL=.6;BREATH=0
MUSIC=[(a and ix(a),n) for a,n in[(None,'bittersweet'),('4/176','koolkats'),('4/189.1a','hepcats'),('4/190','fretless'),('4/197','guy'),('4/207.1a','backbay'),('4/208','mirror')]]
have={a.partition(':')[0] for a,_,_ in Z}|{v.partition(':')[0] for _,_,o in Z for v in [x[0] for x in o.get('t',[])]+o.get('ev',[])}
print('lines without a shot of their own',[l for l in K if l not in have])
