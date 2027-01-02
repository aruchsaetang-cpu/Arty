# Part 1 with the new opening (../script_intro_new.txt): the hook, a guest who finds no shop, then the storms. The rest is shots_v2.py with its line numbers moved.
from shots_v2 import SH as OLD
def M(a): # line number in script_voice_v2.txt -> line number in script_part1.txt
    if not a:return a
    l,c,p=a.partition(':');l=int(l);return str(0 if l==0 else 14 if l==1 else l+2 if l<12 else l+3)+c+p
def mv(o):
    o=dict(o)
    for k in('t','b','snd','card'):
        if k in o:o[k]=[(M(v[0]),*v[1:]) for v in o[k]]
    for k in('ev',):
        if k in o:o[k]=[M(v) for v in o[k]]
    if 'black' in o:o['black']=M(o['black'])
    return o
at=lambda a:next(i for i,s in enumerate(OLD) if s[0]==a)
old=lambda i,j=None:[(M(a),k,mv(o)) for a,k,o in OLD[i:j]]
TAIL=.08
SECT=[9,15,26,32];HOOK=1;BREATH=0
SH=old(0,at('1'))+[
("1","Vr27",dict(t=[("1","ปลายปี","<i>2567</i>")])),
("1:มีคน","Vdrive",dict(t=[("1:มีคน","มีคนตั้งใจไปกิน","<i>หมูกระทะ</i>ร้านนึง")])),
("2","Wn",dict(t=[("2","ร้านนี้","<i>ไม่ธรรมดา</i>")])),
("2:เจ้าของ","Vr03",dict(t=[("2:เจ้าของ","เจ้าของมีคนตาม","<i>10 ล้าน</i>")])),
("3","Vgps",dict(t=[("3","แต่พอไปถึง","<i>หน้าร้าน</i>")])),
("3:ร้านไม่","Vclosed1",dict(t=[("3:ร้านไม่","ร้าน","<i>ไม่อยู่แล้ว</i>")])),
("4","Xpage",dict(ev=["4:ก็ปิด"],src='ภาพจำลอง')),
("5","Vr01",dict(t=[("5","ร้านนี้ชื่อ","<i>SKA</i> หมูกระทะ")])),
("5:ของคุณ","Xowner2",dict(ev=["5:ของคุณ"])),
("6","Vr07",dict(t=[("6","วันเปิดร้าน","อินฟลู<i>มากันเต็ม</i>")])),
("7","Wa",dict(bw=1,t=[("7","วันที่ปิด","<i>ไม่มีใครบอก</i>เลย")])),
("8","Xtwodays",dict(ev=["8","8:สองวัน","8:มันเกิด"])),
]+old(at('7'),at('12'))+old(at('1'),at('2'))+old(at('12'))
