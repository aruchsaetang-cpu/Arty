# The edit, tied to script lines, so a new voice only moves the timing. (anchor, shot, options). anchor = "line" or "line:phrase"; line numbers = non-empty lines of ../script_voice.txt from 0.
# No wolf in this clip (asked for). K = sticker card (i = one sticker per text), R? = real picture, V? = stock footage, F? = 2D scene, 3D? = 3D scene
# ev = when things happen, t = texts (anchor, kind, small, big), s = extra sounds (anchor, file, dB)
B=lambda a,s,b:(a,'b',s,b);L=lambda a,s,b:(a,'l',s,b);D=lambda a,s,b:(a,'d',s,b)
SECT=[12,19,31,69,102,122,151,160,173,196,216,242,254]   # first line of each part
pops=lambda v,db=-19:[(a,"pop",db) for a in v]
SH=[
# the speaker stays a secret until line 2: no name and no face before it
("0","V",dict(v=[('r21', 1, 37)],t=[L("0","คนเต็มร้าน แต่มีคนบอกว่า","“ยังไงก็<i>รอดยาก</i>”")])),
("1","Fwho",dict(ev=["1:ไม่ใช่"],t=[L("1:ไม่ใช่","คนพูด","<i>ไม่ใช่</i>คนที่<br>เกลียดร้านนี้")])),
("2","V",dict(v=[('r06', 43, 96)],t=[L("2:เจ้าของ","แต่คือ","<i>เจ้าของร้าน</i>")])),
("3","Rfront",dict(t=[L("3:เกลือ","ร้านนี้ชื่อ","เกลือ <i>TCG</i>")])),
("4","V",dict(v=[('r15', 6, 74), ('r14', 76, 137)],t=[L("4:กายหงิด","ร้านขายการ์ดของยูทูบเบอร์","<i>กายหงิด</i>")])),
("5","Rfull",dict(t=[L("5","ร้านสวย","ป้าย<i>ใหญ่</i>")])),
("5:ของเต็ม","V",dict(v=[('r22', 100, 150)],t=[L("5:ของเต็ม","ในร้านจริง","ของ<i>เต็มชั้น</i>")])),
("5:คนรู้จัก","V",dict(v=[('r11', 100, 176)],t=[L("5:คนรู้จัก","คนรู้จัก","<i>ทั้งประเทศ</i>")])),
("6","V",dict(v=[('r01', 81, 185)],t=[B("6:ยังไง","เจ้าของบอกเองว่า","เปิดร้านแบบนี้<br><i>ยังไงก็รอดยาก</i>")])),
("7","V",dict(v=[("b01",8,60)],t=[B("7:เปิดทำไม","ถ้ารู้อยู่แล้ว","<i>เปิดทำไม?</i>")])),
("8","V",dict(v=[('r13', 205, 250)],t=[L("8","คำตอบไม่ได้อยู่ที่","การ์ดใบละ<i>แสน</i>")])),
("9","3Dbox",dict(t=[D("9:กล่อง","มันอยู่ใน","กล่อง<i>ธรรมดา ๆ</i> กล่องนี้")],s=[("9:กล่อง","thud",-12)])),
("10","3Dxgates",dict(ev=["10","11"],s=pops(["10","10:เข้าร้าน","10:จนถึง"]))),
("12","V",dict(v=[('r04', 5, 62), ('r04', 62, 150)],t=[B("13","ขอพูดตรง ๆ ก่อน","ร้าน <i>ยังไม่ได้ปิด</i>"),B("14","ขาดทุน","ไม่ได้แปลว่า<i>เจ๊ง</i>")])),
("15","Freg",dict(ev=["15:กลาง","16"],s=pops(["15:กลาง","16"]))),
("17","Frules",dict(ev=["17","18"],s=pops(["17","18"]))),
("19","Ftitle",dict(p="จากในเกม|สู่ร้านจริง",s=[("19","thud",-9)])),
("20","V",dict(v=[('r15', 78, 205)],t=[L("20:เป็นเจ้าของ","เกมคอมที่ให้เราเป็น","<i>เจ้าของร้านการ์ด</i>")])),
("21","V",dict(v=[('r19', 1, 70), ('r20', 1, 60)],t=[L("21:สั่ง","สั่งของ จัดชั้น","เปิดซอง <i>ขายใบแพง</i>"),L("21:แล้ว","แล้วก็","<i>รวย!</i>")])),
("22","V",dict(v=[('r16', 5, 70)],t=[B("22:ร้อย","กายหงิดเล่นจนจบ","<i>100%</i>")])),
("23","Rbuild",dict(t=[L("23:แถว","ทำขึ้นมาจริง ๆ","แถว<i>รามคำแหง</i>")],s=[("23","shutter",-17)])),
("24","3Dxmoney",dict(ev=['25'],t=[])),
("26","Rfirst",dict(t=[L("26:จาก","ชื่อคลิปแรก","จากในเกม<i>สู่ชีวิตจริง</i>")])),
("27","V",dict(v=[('r17', 195, 262)],t=[L("27","ในเกม","ลูกค้า<i>เข้ามาเรื่อย ๆ</i>")])),
("28","V",dict(v=[('r18', 1, 112)],t=[L("28","ในเกม ไม่มีใคร","<i>นั่งแช่</i>ทั้งวัน")])),
("29","V",dict(v=[('r19', 76, 168)],t=[L("29:ราคาตก","ราคาตก ก็แค่","<i>โหลดเซฟใหม่</i>")])),
("30","K",dict(i="1f6ab",black="30:ไม่มี",t=[B("30:ไม่มี","ชีวิตจริง","<i>ไม่มีปุ่มนั้น</i>")],s=[("30:ไม่มี","error",-18)])),
("31","Ftitle",dict(p="ด่านที่ 1|กล่องเดินเข้าร้าน",s=[("31","thud",-9)])),
("32","3Dxprice",dict(ev=["32:หนึ่ง","33","34"],s=[*pops(["32:หนึ่ง","33:สอง"]),("34","coins",-18)])),
("35","V",dict(v=[('r02', 1, 80)],t=[B("36:สามร้อย","300 บาทนี้","ยัง<i>ไม่ได้จ่าย</i><br>อะไรเลย")])),
("37","3Dxcosts",dict(ev=["37","38","39"],s=[*pops(["37","38"]),("39","thud",-13)])),
("40","3Dxcal",dict(ev=["40:หยุด","40:เหลือ","41:ตก"],s=[("40:หยุด","marker",-18),("40:เหลือ","pop",-19),("41:ตก","thud",-14)])),
("42","3Dxtwenty",dict(ev=["42","43:วันละ"],s=[("43:วันละ","swipe",-20)])),
("44","V",dict(v=[('r22', 195, 287)],t=[B("44:ยี่สิบกล่อง","ไม่ใช่ 20 ซอง","<i>20 กล่อง</i>"),B("45:เค้า","แล้วของจริง","ขายได้<i>เท่าไหร่?</i>")])),
("46","V",dict(v=[('r05', 1, 135)],t=[L("46:สาม","วันแรกวันเดียว","<i>382,000</i> บาท"),L("47:หมด","การ์ดบางชุด","หมดตั้งแต่<i>ชั่วโมงแรก</i>")])),
("48","3Dxsales",dict(ev=["48","48:สาม","49:หกหมื่น","49:บางวันเหลือ"],s=pops(["48:สาม","49:หกหมื่น","49:บางวันเหลือ"]))),
("50","V",dict(v=[('r14', 138, 250)],t=[B("51:คือ","30,000 คือยอดขาย","<i>ไม่ใช่กำไร</i>")])),
("52","3Dxgap",dict(ev=["52","53:เหลือ","54:เกือบ","55:ยังขาด"],s=[*pops(["53:เหลือ","54:เกือบ"]),("55:ยังขาด","error",-18)])),
("56","V",dict(v=[('r02', 80, 200)],t=[B("57:ยอดขาย","ยอดขายหลักหมื่น","ไม่ได้แปลว่า<i>รอด</i>")])),
("58","V",dict(v=[("b02",1,60)],t=[B("58:เงิน","ยังไม่นับ","เงินที่ต้อง<br><i>ควักก่อน</i>")])),
("59","3Dshelf",dict(p="fill",ev=["60:สมมติ"],t=[D("60:สาม","สมมุติ มีของบนชั้น","<i>300</i> กล่อง"),D("61:ห้า","สมมุติ กล่องละ 1,700","= <i>510,000</i> บาท")],s=[("60:สมมติ","swipe",-20),("61:ห้า","kaching",-17)])),
("62","V",dict(v=[('b03', 1, 70), ('r22', 28, 95)],t=[B("62:ไม่ได้","เงินห้าแสนกว่า","ไม่ได้อยู่ใน<i>ธนาคาร</i>"),B("63","","มัน<i>นอนอยู่บนชั้น</i>")])),
("64","V",dict(v=[("r20",62,128)],t=[L("64:ไม่ขาย","แล้วทำไม","ไม่ขาย<i>แพงขึ้น</i>?")])),
("65","3Dxphone",dict(ev=["65:เหมือน","66:หยิบ","66:ร้านไหน"],s=[*pops(["65:เหมือน"]),("66:หยิบ","click-soft",-14),("66:ร้านไหน","notification",-20)])),
("67","Vnoodle",dict(t=[L("67","ขายก๋วยเตี๋ยว","น้ำซุปเรา<i>ไม่เหมือนใคร</i>")])),
("68","3Dxnoodle",dict(ev=["68","68"],s=pops(["68"]))),
("69","Ftitle",dict(p="ด่านที่ 2|กล่องนอนอยู่บนชั้น",s=[("69","thud",-9)])),
("70","V",dict(v=[("b04",1,70)],t=[])),
("70:เขียน","3Dxexpiry",dict(ev=["70:เขียน","71"],s=pops(["70:เขียน","71"]))),
("72","3Dxset",dict(ev=["72","73:ราคา","74:ราคา"],s=[("72","pop",-19),("73:ราคา","swipe",-21),("74:ราคา","swipe",-19)])),
("75","3Dxdrop",dict(ev=['75:ราคา'],t=[])),
("76","3Dxten",dict(ev=['76', '77', '77:แต่', '78'],t=[])),
("79","V",dict(v=[('r27', 30, 74)],t=[B("79:ก็ได้","จะไม่ขาย ก็ได้","<i>มองมันทุกวัน</i>")])),
("80","3Dshelf",dict(p="fade",ev=["80:ราคา","81"],t=[])),
("82","3Dxdays",dict(ev=['82','83'],t=[])),
("84","3Dxstill",dict(ev=['84', '84:ไม่มีอะไร', '85:ซีล'],t=[])),
("86","3Dxwant",dict(ev=['86:เมื่อวาน', '86:วันนี้'],t=[])),
("87","V",dict(v=[('r07', 8, 146)],t=[B("88","ราคาขึ้น = รวย?","<i>ก็ไม่แน่</i>")])),
("90","3Dxorder",dict(h=1.2,ev=["90:ของบาง","90:อาจ"],s=[("90:สั่ง","swipe",-20),("90:อาจ","thud",-14)])),
("91","3Dxbuyon",dict(ev=['91:สั่ง', '92'],t=[])),
("93","3Dxresale",dict(ev=["93","94"],s=[("93:ห้าพัน","coins",-19),("94","error",-17)])),
("95","3Dxqueue",dict(ev=["95:ของ","95:คนมา","96","97"])),
("98","3Dxchoice",dict(ev=["98","99"],s=pops(["98","99"]))),
("100","V",dict(v=[('r02', 250, 318), ('r22', 290, 338)],t=[B("100","ของที่ขายดี","<i>ไม่พอขาย</i>"),B("101","ของที่มีเยอะ","<i>ไม่มีใครซื้อ</i>")])),
("102","Ftitle",dict(p="ด่านที่ 3|เปิดกล่อง",s=[("102","thud",-9)])),
("103","V",dict(v=[('r23', 1, 132)],t=[B("104:ทำไม","การ์ดเป็นร้อยกล่อง","ทำไม<br><i>ไม่เปิดเอง?</i>")])),
("105","V",dict(v=[('r10', 36, 90)],t=[D("105:ก็คืนทุน","เจอใบแพงใบเดียว","ก็<i>คืนทุน</i>แล้ว?")])),
("106","Rprice",dict(t=[])),
("107","V",dict(v=[('r23', 320, 395), ('r19', 43, 75)],t=[L("107:จะกำไร","กายหงิดเปิดกาชาที่ขายเอง","จะกำไรแบบ<i>ในเกม</i>มั้ย?")])),
("108","Rep4",dict(t=[L("108:ยืนห้าม","ตัวหนังสือบนปกคลิป","“<i>เดี๋ยวเจ๊ง</i>”")],s=[("108:ยืนห้าม","thud",-11)])),
("110","V",dict(v=[('r08', 5, 98)],t=[B("111:ก็แค่","ขายไม่ออก","ก็แค่<i>เปิดเอง</i>")])),
("112","V",dict(v=[('r23', 134, 262), ('r23', 270, 320)],t=[L("112:ในตอน","ตอนที่ 5","เปิดกล่องที่<i>กำลังจะขาย</i>"),L("113:ต่อให้","ต่อให้ขายหมด","ก็<i>ขาดทุนแล้ว</i>")])),
("114","3Dxopen",dict(ev=['114', '115', '115:เปิด', '116'],t=[])),
("117","V",dict(v=[('r09', 10, 58), ('r10', 92, 178), ('r10', 5, 34)],t=[B("118:กำไร","ถ้าเปิดแล้วกำไรทุกครั้ง","ก็<i>ไม่มีใครขาย</i><br>ให้เราหรอก")])),
("120","V",dict(v=[('r09', 62, 180)],t=[B("120","ได้ความสนุก","คนเปิด"),B("121","ได้เงินแน่ ๆ","คนที่<i>ไม่เปิด</i>")])),
("122","Ftitle",dict(p="ด่านที่ 4|โต๊ะ",s=[("122","thud",-9)])),
("123","3Dxtables",dict(ev=['124', '125'],t=[])),
("126","V",dict(v=[('r21', 100, 152)],t=[B("126:แพง","โต๊ะ","ของที่<i>แพงที่สุด</i><br>ในร้าน")])),
("127","3Dxfour",dict(ev=["127:มีเพื่อน","128","129","130"],s=[*pops(["127:มีเพื่อน","128"]),("129","swipe",-21),("130:ร้าน","coins",-19)])),
("131","3Dxfull",dict(ev=['131', '131:ไฟ', '131:เก้าอี้', '132'],t=[])),
("133","3Dxdrawer",dict(h=1.15,ev=['133', '133:แต่'],t=[])),
("134","3Dxkick",dict(h=.8,ev=['134', '135'],t=[])),
("136","V",dict(v=[('r21', 207, 260)],t=[L("136","ไม่มีคนเล่น","ก็<i>ไม่มีใครอยากซื้อ</i>")])),
("137","Rfan",dict(t=[L("137:มันก็","การ์ดที่ไม่มีเพื่อนเล่น","ก็แค่<i>กระดาษ</i>")])),
("138","V",dict(v=[('r17', 62, 175)],t=[L("138:จัดแข่ง","ทางออก?","<i>จัดแข่ง</i> เก็บค่าสมัคร")])),
("139","V",dict(v=[('r03', 5, 130)],t=[L("139:จัดอยู่","แล้วร้านนี้","ก็<i>จัดอยู่แล้ว</i>"),L("140:สามสิบ","วันนึง คนแข่ง","<i>32 คน</i>")])),
("141","3Dxtour",dict(ev=['141', '142', '142:หักของ', '143:จนเหลือ'],t=[])),
("144","3Dxmuch",dict(ev=['144:นี่'],t=[])),
("145","3Dxversus",dict(ev=["145","146"],s=pops(["145","146"],-18))),
("147","V",dict(v=[('b06', 20, 72),('r25', 1, 56)],note='เจ้าของบอก วันที่ 76 รับแข่ง 32 คน บางวันมาเกือบ 50',t=[B("148:กลับมา","การแข่ง มีไว้ให้คน","<i>กลับมา</i>อาทิตย์หน้า")])),
("149","3Dxlift",dict(ev=['149', '150:ยก'],t=[])),
("151","3Dxgates",dict(p="sum",ev=["152","153","154","155"],s=pops(["152","153","154","155"],-17))),
("156","V",dict(v=[('r01', 188, 290)],t=[B("156:ยังไง","“ยังไงก็รอดยาก”","เริ่ม<i>ไม่ใช่มุก</i>แล้ว")])),
("158","3Dxwhy",dict(ev=['158', '159'],t=[])),
("160","Rself",dict(t=[L("160:คลิป","เจ้าของตอบไว้ตั้งแต่","<i>คลิปแรก</i>แล้ว")],s=[("160","shutter",-17)])),
("162","Rnear",dict(t=[L("162","เจ้าของอยากมีร้านเล่นการ์ด","<i>ใกล้บ้าน</i>")])),
("163","V",dict(v=[('r27', 75, 174)],t=[B("163:จ่าย","ถือซะว่า","จ่ายเดือนละ<i>แสน</i>"),B("164:ได้นั่ง","เพื่อให้ตัวเอง","ได้เล่นการ์ด<br>กับ<i>เพื่อน</i>")])),
("165","3Dxinvest",dict(ev=['165', '166', '167', '168'],t=[])),
("169","V",dict(v=[('r24', 1, 89)],t=[B("170:รายได้","เงื่อนไขข้อเดียว","<i>รายได้หลัก</i><br>ยังไม่ลด")])),
("171","3Dxnine",dict(ev=['171', '172:เก้า'],t=[])),
("173","3Dxcam",dict(ev=['173:ด่าน', '175:กล้อง'],t=[])),
("176","3Dxlost",dict(ev=['176', '177'],t=[])),
("178","V",dict(v=[('r05', 137, 222)],t=[L("178:มีคนดู","ร้านนี้ ตอนเปิดกล่อง","มี<i>คนดูอยู่</i>"),L("179:กลาย","มันเลย","กลายเป็น<i>คลิป</i>")])),
("180","Rcust",dict(t=[L("180:มีคนดู","ตอนที่ 5 มีคนดูแล้ว","<i>ล้านกว่า</i>ครั้ง")],s=[("180:ล้าน","kaching",-17)])),
("181","3Dxclip",dict(ev=['181', '182', '183:จ่าย'],t=[])),
("185","3Dxdunno",dict(ev=['185:เรา'],t=[])),
("187","3Dxtwoshops",dict(ev=['187', '188', '188:แล้วขาย'],t=[])),
("189","V",dict(v=[('r14', 1, 60)],t=[L("189","ลูกค้าเต็มร้าน","ก็เป็น<i>คลิป</i>")])),
("190","Rvsign",dict(t=[L("190","ร้านเงียบ","ก็เป็น<i>คลิป</i>")])),
("191","V",dict(v=[('r09', 182, 260)],t=[L("191:ยิ่ง","เปิดแล้วไม่เจออะไร","<i>ยิ่ง</i>เป็นคลิป")])),
("192","3Dxwatch",dict(ev=['192', '193'],t=[])),
("194","3Dxstudio",dict(ev=['194:ร้านนี้', '195'],t=[])),
("196","3Dxwait",dict(ev=['196:ไม่ได้'],t=[])),
("197","V",dict(v=[('r12', 92, 130),('r26', 1, 39)],t=[L("197","คลิปเปิดร้าน","สนุก<i>ตอนแรก</i>"),L("198","แล้วตอนที่ 50","<i>ยังสนุกมั้ย?</i>")])),
("199","3Dxeight",dict(ev=['199', '200', '201'],t=[])),
("202","V",dict(v=[('r06', 98, 170), ('r06', 5, 43)],t=[B("203:จากคน","งานหนักไม่ได้หายไป","ย้ายจาก<i>คนขาย</i><br>ไปหา<i>คนถ่าย</i>")])),
("204","3Dxstop",dict(ev=['204', '205'],t=[])),
("206","Rep5",dict(t=[L("207","ชื่อคลิปตอนที่ 5","<i>กำแพงที่ยากจะก้าวข้าม</i>")])),
("208","3Dxwall",dict(ev=['208:คือ'],t=[])),
("209","V",dict(v=[('r12', 22, 150)],t=[L("209:มาครั้ง","มาเพราะอยากเจอเจ้าของ","มา<i>ครั้งเดียว</i>")])),
("210","V",dict(v=[('r27', 175, 250)],t=[L("210:เค้ามา","มาเพราะมีเพื่อนเล่น","มา<i>ทุกอาทิตย์</i>")])),
("211","3Dxfans",dict(ev=['211', '212', '213', '213:แต่คน'],t=[])),
("214","3Dxnight",dict(ev=['214:ไม่ได้', '215:วันที่', '215:แล้วโต๊ะ'],t=[])),
("216","3Dxplan",dict(ev=['216', '217'],t=[])),
("218","V",dict(v=[('r13', 58, 200)],t=[L("218","รับซื้อการ์ดจากลูกค้า","ขายแยก<i>ทีละใบ</i>")])),
("220","3Dxsingle",dict(ev=['220:รับซื้อ', '221', '222'],t=[])),
("223","Rbuy",dict(t=[B("224:จะทำ","ถ้าเป็นเรา","จะทำข้อนี้<i>ก่อนเลย</i>")])),
("225","V",dict(v=[('r13', 1, 57), ('r09', 226, 258), ('r13', 252, 300)],t=[B("225:ต้องดู","แต่ไม่ง่าย","ดู<i>ของปลอม</i>เป็น<br>รู้<i>ราคาทุกวัน</i>")])),
("227","3Dxmember0",dict(ev=['227:ทำ'],t=[])),
("228","3Dxhave",dict(ev=['228', '229', '230', '230:เหลือ'],t=[])),
("231","3Dxmember",dict(ev=['231', '232', '233'],t=[])),
("234","V",dict(v=[('r11', 1, 99)],t=[B("235:เค้า","คนที่จ่ายไปแล้ว","ก็อยากมา<i>ให้คุ้ม</i>")])),
("236","3Dxpockets",dict(ev=['236', '237', '237:เงินจากร้าน'],t=[])),
("238","3Dxfake",dict(ev=['238:เรา', '239'],t=[])),
("240","Rpoint",dict(t=[L("240:อยาก","เจ้าของบอกว่า อยาก","<i>สรุปกำไรขาดทุน</i>ให้ดู")])),
("242","3Dxask",dict(ev=['242', '243:เค้า'],t=[])),
("244","3Dxother",dict(ev=['244', '244:เพราะ', '245:เราไม่'],t=[])),
("246","Vcafe",dict(t=[L("246:เจ้าของ","ร้านกาแฟบางร้าน","เจ้าของ<i>มีที่ดินเอง</i>"),L("247","บางร้านขายถูกได้","เพราะ<i>เป็นคนผลิตเอง</i>")])),
("248","3Dxcopy",dict(ev=['248', '248:เราก็'],t=[])),
("249","3Dxnotsame",dict(ev=['250', '250:เงิน', '250:มัน'],t=[])),
("251","3Dxbook",dict(ev=['251', '252', '252:แล้วซื้อ', '253:พรุ่งนี้'],t=[])),
("254","3Dxsame",dict(h=.8,ev=["254"],t=[])),
("255","3Dxthree",dict(ev=['255', '256', '257'],t=[])),
("258","3Dxyou",dict(ev=['258:คิด', '259'],t=[])),
("260","3Dxfollow",dict(ev=['260:กด', '261'],t=[])),
]
# Sounds, placed by hand: shot | when sound, when sound ...   when: s = shot starts, e0 e1 = its 3D signs, t0 t1 = its texts, c0 c1 = its inner cuts.
# Taken from the reference clips: about one change in three has a sound, near 20 a minute, each acts out the line, none is above the voice. A shot that is not here stays silent on purpose.
STORY="""
0|t0 whoosh-short
1|t0 gasp
2|t0 sting
3|t0 ding_user
4|t0 shutter_user
5|s st_bell
5:ของเต็ม|s st_twinkle
5:คนรู้จัก|s shutter
6|t0 stamp
7|t0 st_scratch
8|t0 sparkle
9|t0 poof
10|e0 bloop_user, @0.75 st_gate, @2.07 st_gate, @2.96 st_gate, @3.85 st_gate
12|t0 correct_user, t1 stamp
15|e1 stamp, e0 click_user
17|e0 stamp, e1 stamp
19|s fanfare
20|s st_select, t0 st_levelup
21|t0 click_user, t1 kaching
22|t0 st_levelup
23|t0 st_boxopen
24|e0 st_coins3, @0.15 kaching
26|t0 whoosh-short
27|t0 click_user
28|t0 cricket
29|t0 rewind
30|t0 st_buzz
31|s st_bell
32|e0 bloop_user, e1 bloop_user, e2 st_coins3
35|t0 whoosh-short
37|e0 bloop_user, e1 bloop_user, e2 kaching
40|e0 bloop_user, e1 bloop_user, e2 bloop_user
42|e0 bloop_user, e1 st_count
44|t0 whoosh-short, t1 click_user
46|t0 kaching, t1 run
48|e0 bloop_user, e1 st_coins3, e2 bloop_user, e3 bloop_user
50|t0 st_scratch
52|e0 bloop_user, @1.10 bloop_user, e1 bloop_user, e2 bloop_user, e3 stamp
56|c0 blink
58|t0 st_count
59|t0 st_count, t1 kaching, @0.60 bloop_user
62|t0 st_lock, t1 whoosh-short
64|t0 click_user
65|e1 click-soft, e2 notification, e0 st_select
67|t0 swipe
68|e1 bloop_user
69|s st_bell
70|s st_boxopen
70:เขียน|e0 bloop_user, e1 bloop_user
72|e0 st_twinkle, e1 slideup, e2 slidedown
75|e0 slidedown
76|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
79|t0 blink
80|e0 bloop_user, e1 bloop_user
82|e0 bloop_user, e1 bloop_user
84|e0 bloop_user, e1 bloop_user, e2 bloop_user
86|e0 bloop_user, e1 bloop_user
87|s slideup, t0 st_scratch
90|e0 bloop_user, e1 bloop_user
91|e0 bloop_user, e1 bloop_user
93|e0 kaching, e1 bloop_user
95|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
98|e0 bloop_user, e1 bloop_user
100|t0 st_buzz, t1 st_scratch
102|s st_wrapper
103|t0 blink
105|s st_wrapper
106|s click_user
107|s st_wrapper, t0 st_drum
108|s gasp, t0 laugh
110|t0 clap1
112|c0 st_drum, t0 stamp, t1 stamp
114|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
117|s st_twinkle, t0 click_user
120|s st_cheer, t1 kaching
122|s st_shuffle
123|e0 bloop_user, e1 bloop_user
126|t0 click_user
127|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 kaching
131|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
133|e0 bloop_user, e1 bloop_user
134|e0 bloop_user, e1 bloop_user
136|t0 aww
137|t0 click_user
138|t0 st_applause
139|s correct_user, t1 st_cheer, t0 st_bell
141|e0 kaching, e1 bloop_user, e2 bloop_user, e3 bloop_user
144|e0 bloop_user
145|e0 bloop_user, e1 bloop_user
147|t0 st_bell
149|e0 bloop_user, e1 bloop_user
151|e0 stamp, e1 stamp, e2 stamp, e3 st_buzz
156|s st_heart, t0 sting
158|e0 bloop_user, e1 bloop_user
160|s rewind, t0 rewind
162|t0 st_bell
163|t0 st_coins3, t1 click_user
165|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
169|t0 whoosh-short
171|e0 bloop_user, e1 kaching
173|e0 bloop_user, e1 bloop_user
176|e0 bloop_user, e1 bloop_user
178|s st_wrapper, t1 shutter_user
180|t0 st_applause
181|e0 kaching, e1 bloop_user, e2 bloop_user
185|e0 bloop_user
187|e0 bloop_user, e1 bloop_user, e2 bloop_user
189|s st_murmur, t0 shutter_user
190|t0 shutter_user
191|t0 laugh
192|e0 bloop_user, e1 bloop_user
194|e0 bloop_user, e1 bloop_user
196|e0 bloop_user
197|s st_cheer, t1 whoosh-short
199|e0 bloop_user, e1 bloop_user, e2 bloop_user
202|t0 run
204|e0 bloop_user, e1 bloop_user
206|t0 stamp
208|e0 bloop_user
209|s shutter, t0 shutter_user
210|s st_shuffle, t0 whoosh-short
211|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
214|e0 bloop_user, e1 bloop_user, e2 bloop_user
216|e0 bloop_user, e1 bloop_user
218|s st_twinkle, c0 st_shuffle
220|e0 bloop_user, e1 bloop_user, e2 kaching
223|t0 correct_user
225|t0 blink, c1 notification
227|e0 bloop_user
228|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
231|e0 bloop_user, e1 kaching, e2 bloop_user
234|t0 st_bell
236|e0 bloop_user, e1 bloop_user, e2 bloop_user
238|e0 bloop_user, e1 bloop_user
240|t0 whoosh-short
242|e0 bloop_user, e1 bloop_user
244|e0 bloop_user, e1 bloop_user, e2 bloop_user
246|s st_cafe, t0 stamp, t1 st_gate
248|e0 bloop_user, e1 bloop_user
249|e0 bloop_user, e1 bloop_user, e2 bloop_user
251|e0 bloop_user, e1 bloop_user, e2 bloop_user, e3 bloop_user
254|e0 bloop_user
255|e0 bloop_user, e1 bloop_user, e2 bloop_user
258|e0 bloop_user, e1 bloop_user
260|e0 bloop_user, e1 bloop_user
"""
# Drawn effects on the punch line, same moments as above (seen in the reference clips, drawn our own way).
# reveal = the black figure of the shot before turns into the real person. gloom = colour drains and manga lines drip down, burst = focus lines, shake = the picture jolts, punch = quick step closer and back.
FX="""
2|s reveal
6|t0 gloom
8|s burst
30|t0 shake
35|t0 punch
37|e2 shake
44|t0 punch
46|t0 burst
50|t0 gloom
64|s punch
87|t0 gloom
100|t0 gloom
103|t0 punch
105|s burst
108|t0 shake
112|t0 gloom
117|s burst
126|t0 burst
137|t0 gloom
156|t0 shake
180|t0 burst
190|s gloom
206|t0 shake
225|t0 punch
"""
