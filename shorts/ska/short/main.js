// 9:16 cut of the SKA film. seg.json (from build.py) maps Short time -> film time, so the wolf's lips stay in step with the voice.
import{fonts}from'../../loveza/hook/fonts.js';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
const RV='YouTube “SKA หมูกะทะ กินจริง รีวิวจริง”',OP='YouTube “เปิดร้าน Ska หมูกะทะวันแรก”';
// shots in FILM time: [start, kind, args]. pic: file, logical width, from [x,y,w], to [x,y,w], shown height, credit
const SH=[[0,'pic','menu_real',1672,[366,12,1280],[474,24,1150],1920,'Wongnai',{ring:[1405,632,200,140]}],[2.08,'pic','x_plate',1624,[560,0,504],[640,20,480],1920,RV],[6.54,'pic','x_rev1',1280,[415,0,405],[445,4,370],1920,RV],
 [21.78,'pic','shop_real',2712,[760,0,1180],[820,20,1060],1370,'Facebook “SKA หมูกะทะ”',{gone:23.36}],
 [31.76,'wolf'],[34.5,'pic','pork_hq',2600,[830,0,975],[880,60,880],1920,'Pexels (ภาพประกอบ)'],[37.71,'wolf'],[290.3,'wolf'],
 [294,'sum'],[310.4,'add'],[328.76,'wolf'],[331.35,'doors'],[340.54,'wolf'],[670.1,'wolf'],[671.92,'pic','x_open',1280,[395,0,405],[405,10,385],1920,OP],[674.62,'pic','x_plate',1624,[640,20,480],[560,0,504],1920,RV],[696.15,'wolf']];
// captions in film time, first word = first frame of the caption
const CP=[[0,'<i>569</i> บาท'],[2.1,'หมูกระทะชุดนึง'],[4.3,'ชื่อว่า<br>“กิน<i>เอาตาย</i>”'],[6.55,'เจ้าของร้าน'],[7.32,'ยูทูบเบอร์<br>คนตาม<i>สิบล้าน</i>'],[21.8,'แต่ถ้าขับรถ<br>ไปกินวันนี้'],[23.36,'คุณจะ<br><i>ไม่เจอร้าน</i>'],[31.8,'หลายคนตอบทันที'],[33.12,'เจ๊งเพราะ<br><i>“ให้น้อย”</i>'],[34.5,'ถ้าแค่นั้น'],[36.2,'ก็แค่<i>เพิ่มหมู</i>'],[37.22,'จบ!'],[37.73,'แล้วทำไม<br>มัน<i>ถึงไม่จบ</i>?'],
 [290.35,'ต่อไปนี้คือ<br>ตัวเลข<i>สมมติ</i>'],[292.4,'<i>ไม่ใช่</i>บัญชีจริง<br>ของร้าน'],[294.03,'ขาย 569 บาท'],[296.35,'หักค่าหมู ค่าของ'],[308.25,'หักทุกอย่างแล้ว'],[309.2,'เหลือกำไร 56'],[310.48,'เพิ่มหมูให้ <i>3 ขีด</i>'],[322.44,'3 ขีด = <i>66 บาท</i>'],[324.95,'56 − 66'],[327.55,'<i>ติดลบ 10 บาท</i>'],[328.78,'แค่หมู 3 ขีด'],[329.9,'กำไรทั้งจาน<br><i>หายหมด</i>'],
 [331.42,'ขึ้นราคา'],[332.48,'คนด่าว่า<i>แพง</i>'],[334.3,'ให้เท่าเดิม'],[335.3,'คนด่าว่า<i>น้อย</i>'],[336.35,'เพิ่มหมู'],[337.4,'ขาย<i>ขาดทุน</i>'],[338.46,'<i>ล็อกหมด</i>ทุกบาน'],[340.56,'นี่แหละคำตอบ'],[341.8,'ทำไมเพิ่มหมู<br><i>ถึงไม่จบ</i>'],
 [670.18,'จำแค่<br>ประโยคเดียว'],[671.94,'<i>ชื่อเสียง</i><br>เปิดประตูครั้งแรก'],[674.7,'<i>จานตรงหน้า</i>'],[675.8,'ตัดสินว่า<br>จะมี<i>ครั้งที่สอง</i>ไหม'],[696.2,'กด<i>ติดตาม</i><br>ดูคลิปเต็มในช่อง']];
const seg=await(await fetch('seg.json')).json(),D=await(await fetch('../edit/data.json')).json();await fonts();
const film=t=>{const s=seg.findLast(s=>t>=s[2]-1e-6)||seg[0];return[Math.min(s[1]-.001,s[0]+t-s[2]),s]};
const IM={};for(const f of new Set([...SH.filter(s=>s[1]==='pic').map(s=>s[2])])){const i=new Image();i.src=`/wolf/ska/${f}.jpg`;await i.decode();IM[f]=i}
const x=$('c').getContext('2d'),INK='#2a2224',RED='#dc2626',GRN='#1f9d55',BG='#f3ebe4';
const T=(s,X,Y,z,c,al='center')=>{x.font=`800 ${z}px K`;x.textAlign=al;x.fillStyle=c;x.fillText(s,X,Y)},rr=(X,Y,w,h,r,c)=>{x.beginPath();x.roundRect(X,Y,w,h,r);x.fillStyle=c;x.fill()};
const at=(X,Y,s,f)=>{x.save();x.translate(X,Y);x.scale(s,s);f();x.restore()},pop=(t,a)=>{const q=P(t,a,.24);return q<=0?0:out(q)*(1+.12*Math.sin(q*Math.PI))};
const photo=(im,Y,h,fx,fy,fw)=>{x.save();x.beginPath();x.roundRect(60,Y,960,h,28);x.fillStyle='#fff';x.shadowColor='#2a222244';x.shadowBlur=26;x.shadowOffsetY=10;x.fill();x.shadowColor='transparent';x.clip();x.drawImage(im,fx,fy,fw,fw*h/960,60,Y,960,h);x.restore()};
const tag=()=>{rr(730,205,262,58,12,INK);T('ตัวเลขสมมติ',861,248,38,'#ffd83a')};
const row=(q,Y,a,b,c)=>{if(q<=0)return;x.save();x.globalAlpha=Math.min(1,q*1.5);x.translate((1-Math.min(1,q))*80,0);rr(90,Y,900,82,14,'#fff');T(a,130,Y+58,50,INK,'left');T(b,950,Y+60,56,c,'right');x.restore()};
const G={
 sum(t){photo(IM.x_plate,180,330,IM.x_plate.naturalWidth*.1,IM.x_plate.naturalHeight*.2,IM.x_plate.naturalWidth*.88);tag();
  row(pop(t,295.1),535,'ขายชุดละ','569',GRN);row(pop(t,297.4),627,'ค่าหมู ค่าของ','−228',RED);[['พนักงาน','−114'],['ค่าเช่า','−85'],['ถ่าน น้ำ ไฟ','−46'],['อื่น ๆ','−40']].forEach(([a,b],i)=>row(pop(t,308.27+i*.17),719+i*92,a,b,RED));
  const q=pop(t,309.2);if(q)at(540,1215,q,()=>T('เหลือ 56',0,0,130,GRN))},
 add(t){const w=IM.pork_hq.naturalWidth;photo(IM.pork_hq,180,470,w*.08,w*.1,w*.8);tag();row(pop(t,310.4),690,'กำไรเดิม','56',GRN);row(pop(t,311.6),786,'เพิ่มหมู 3 ขีด',t>322.44?'−66':'?',RED);const q=pop(t,327.55);if(q)at(540,1120,q,()=>T('−10',0,40,260,RED))},
 doors(t){[['ขึ้นราคา','“แพง”',331.42,332.5],['ให้เท่าเดิม','“น้อย”',334.3,335.33],['เพิ่มหมู','ขาดทุน',336.35,337.44]].forEach(([a,b,s,l],i)=>{const X=200+i*340,on=t>=s;rr(X-150,400,300,560,10,'#8f6242');rr(X-130,420,260,540,4,'#c98f5e');for(const Y of[455,700])rr(X-96,Y,192,210,6,'#b57c4c');x.beginPath();x.arc(X+100,695,11,0,7);x.fillStyle='#ffd83a';x.fill();rr(X-155,290,310,86,16,on?INK:'#b9aea8');T(a,X,350,52,'#fff');
   const q=pop(t,l);if(q){at(X,690,q,()=>{x.save();x.rotate(-.12);rr(-170,-32,340,64,8,RED);x.restore();rr(-58,-48,116,100,16,INK);x.beginPath();x.arc(0,-48,34,Math.PI,0);x.lineWidth=16;x.strokeStyle=INK;x.stroke();x.beginPath();x.arc(0,-6,13,0,7);x.fillStyle='#ffd83a';x.fill();rr(-5,-4,10,30,4,'#ffd83a')});at(X,1060,q,()=>T(b,0,0,66,RED))}})}};
const oval=(x,y,r,q)=>`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`;
window.DUR=seg.at(-1)[2]+seg.at(-1)[1]-seg.at(-1)[0];
window.renderAt=async t=>{const[f,sg]=film(t),i=SH.findLastIndex(s=>f>=s[0]-.001),s=SH[i],k=s[1],s0=Math.max(s[0],sg[0]),nx=SH[i+1]?.[0]??1e9,e=Math.min(nx,sg[1]),a=f-s0,p=Math.min(1,a/(e-s0)),g=k in G;
 $('pic').style.display=k==='pic'?'':'none';$('w').style.display=k==='wolf'?'':'none';$('c').style.display=g?'':'none';$('cr').textContent='';let ring=0;
 $('sh').style.background=g?'none':k==='wolf'?'linear-gradient(#0b0a0f00,#0b0a0f 58%)':SH[i][6]<1920?'linear-gradient(#0000 20%,#0b0a0f 49%)':'linear-gradient(#0000 18%,#000b 48%,#000d)';
 if(k==='pic'){const[,,n,L,A,B,H,cr,o={}]=s,im=IM[n],S=L/im.naturalWidth,q=io(p),w=lerp(A[2],B[2],q),X=lerp(A[0],B[0],q)+Math.sin(t*1.9)*.5,Y=lerp(A[1],B[1],q)+Math.sin(t*2.6+1)*.4,z=1080/w,r=$('ri');if(r.getAttribute('src')!==im.getAttribute('src')){r.src=im.getAttribute('src');await r.decode()}
  r.style.width=L+'px';$('pic').style.height=H+'px';const mx=Math.max(0,Math.min(L-w,X)),my=Math.max(0,Math.min(L*im.naturalHeight/im.naturalWidth-H/z,Y));r.style.transform=`scale(${z}) translate(${-mx}px,${-my}px)`;const gone=o.gone?P(f,o.gone,.3):0;r.style.filter=gone?`grayscale(${gone}) brightness(${1-.4*gone})`:'';$('cr').textContent='ภาพ: '+cr;
  if(o.ring){const[a1,b1,c1,d1]=o.ring;$('ci').setAttribute('d',oval((a1-mx)*z,(b1-my)*z,c1*z,d1*z));ring=P(a,.35,.4)}}
 if(k==='wolf'){const far=c=>Math.max(c.s-f,f-c.e+.001,0),c=D.cuts.filter(c=>c.n==='W').reduce((a,b)=>far(b)<far(a)?b:a),m=Math.max(0,Math.min(Math.round((c.e-c.s)*24)-1,Math.floor((f-c.s)*24+.01))),u=`/wolf/LS/${c.d}/${String(m+1).padStart(4,'0')}.jpg`,w=$('w');if(w.getAttribute('src')!==u){w.src=u;await w.decode()}const z=1.36*1080/w.naturalHeight;w.style.transform=`translate(${540-.515*w.naturalWidth*z}px,0) scale(${z})`}
 if(g){x.fillStyle=BG;x.fillRect(0,0,1080,1920);G[k](f)}
 const ci=$('ci');ci.style.display=ring>0?'':'none';ci.style.strokeDasharray='1 1.02';ci.style.strokeDashoffset=1-ring;
 const j=CP.findLastIndex(c=>f>=c[0]-.001),c=CP[j],q=f<.3?1:out(P(f,Math.max(c[0],sg[0]),.2)),b=$('cap');b.className=g?'g':'';b.innerHTML=`<b>${c[1]}</b>`+(g?'':`<hr style="width:${340*io(P(f,Math.max(c[0],sg[0])+.12,.3))}px">`);b.style.opacity=q;b.style.transform=`translateY(calc(-50% + ${(1-q)*30}px)) scale(${t<.28?1+.5*(1-out(t/.28)):1})`;
 $('st').style.transform=t>.3&&a<.3&&k!=='wolf'?`scale(${1+.05*(1-out(P(a,0,.3)))})`:''};
window.ready=1;
