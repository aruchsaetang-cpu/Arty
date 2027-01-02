// Flat 2D art for the Lovely Drink short: original characters, thick ink outline, sunburst backgrounds. No 3D.
export const cl=v=>Math.max(0,Math.min(1,v)),pop=v=>{v=cl(v);return 1+2.6*(v-1)**3+1.6*(v-1)**2},lerp=(a,b,k)=>a+(b-a)*k,ease=v=>{v=cl(v);return v*v*(3-2*v)};
export const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const x=cv.getContext('2d'),INK='#17131c';
const at=(px,py,s,r,f)=>{x.save();x.translate(px,py);x.rotate(r);x.scale(Math.max(.001,s),Math.max(.001,s));f();x.restore()};
const paint=(c,w=10)=>{x.fillStyle=c;x.fill();if(w){x.lineWidth=w;x.strokeStyle=INK;x.lineJoin='round';x.stroke()}};
const rr=(l,t,w,h,r,c,lw)=>{x.beginPath();x.roundRect(l,t,w,h,r);paint(c,lw)};
const el=(px,py,rx,ry,c,lw)=>{x.beginPath();x.ellipse(px,py,rx,ry,0,0,7);paint(c,lw)};
const poly=(P,c,lw)=>{x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();paint(c,lw)};
const say=(s,px,py,size,c='#fff')=>{x.font=`800 ${size}px K`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=size*.16;x.strokeStyle=INK;x.strokeText(s,px,py);x.fillStyle=c;x.fillText(s,px,py)};
const limb=(x0,y0,x1,y1,c,w=46)=>{x.lineCap='round';for(const[col,lw]of[[INK,w+18],[c,w]]){x.strokeStyle=col;x.lineWidth=lw;x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke()}};
function bg(a,b,t,cy=700){x.fillStyle=a;x.fillRect(0,0,1080,1920);x.fillStyle=b;for(let i=0;i<14;i++){const q=i*Math.PI/7+t*.12;x.beginPath();x.moveTo(540,cy);x.arc(540,cy,2200,q,q+Math.PI/14);x.fill()}}
const floor=(y,c)=>{x.beginPath();x.rect(-20,y,1120,1940-y);paint(c)};
// (0,0) = the bottom of the bottle, 460 tall
function bottle(px,py,s=1,r=0){at(px,py,s,r,()=>{poly([[-105,0],[-118,-20],[-118,-300],[-100,-336],[-48,-400],[-48,-424],[48,-424],[48,-400],[100,-336],[118,-300],[118,-20],[105,0]],'#ffb3c8');
 rr(-56,-462,112,46,10,'#e4356e');x.fillStyle='#fff';x.fillRect(-113,-238,226,150);say2('Lovely',0,-188,58);say2('Drink',0,-124,58);x.fillStyle='#ffffff66';x.fillRect(-92,-320,22,60)})}
const say2=(s,px,py,size)=>{x.font=`800 ${size}px K`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#e4356e';x.fillText(s,px,py)};
// characters: (0,0) = between the feet, about 620 tall; L/R = hand positions relative to the shoulder
function body(px,py,s,{skin,top,pants},L,R,head,tilt=0){at(px,py,s,0,()=>{for(const k of[-1,1]){limb(45*k,-170,45*k,-45,pants,60);el(52*k,-22,56,28,'#2b2730')}
 rr(-130,-370,260,235,80,top);for(const[k,h]of[[-1,L],[1,R]]){limb(112*k,-325,112*k+h[0],-325+h[1],top);el(112*k+h[0],-325+h[1],34,34,skin)}
 at(0,-360,1,tilt,head)})}
const eyes=()=>{for(const k of[-1,1]){el(62*k,-125,23,31,INK,0);el(62*k+8,-138,8,8,'#fff',0)}};
const smile=(y=-70)=>{x.beginPath();x.arc(0,y,34,0,Math.PI);x.closePath();paint('#a8324a',8)};
export function wolf(px,py,s,L=[-40,120],R=[40,120],tilt=0){body(px,py,s,{skin:'#9aa1b0',top:'#2a2633',pants:'#3a3f55'},L,R,()=>{
 for(const k of[-1,1]){poly([[55*k,-215],[150*k,-345],[158*k,-170]],'#9aa1b0');poly([[88*k,-214],[136*k,-298],[142*k,-200]],'#f0aab2',0)}
 rr(-165,-255,330,270,110,'#9aa1b0');el(0,-52,98,62,'#f1f2f6');el(0,-88,30,23,INK);smile(-52);
 for(const k of[-1,1]){rr(k<0?-140:18,-165,122,66,18,'#121019');limb(k*95,-148,k*62,-132,'#9fd8ff',1)}limb(-18,-142,18,-142,'#121019',4)},tilt);
 at(px,py,s,0,()=>{x.beginPath();x.arc(0,-352,70,.15,Math.PI-.15);x.lineWidth=18;x.strokeStyle='#f2c14e';x.stroke()})}
const owner=(girl)=>(px,py,s,L,R,tilt=0)=>body(px,py,s,girl?{skin:'#f6cfae',top:'#f2659a',pants:'#f4f1ea'}:{skin:'#f3c7a2',top:'#2f6fed',pants:'#2b2f3f'},L,R,()=>{
 const h=girl?'#4a261c':'#2a1c18',sk=girl?'#f6cfae':'#f3c7a2';if(girl)rr(-180,-230,360,330,90,h);rr(-160,-245,320,255,105,sk);
 poly([[-170,-150],[-150,-255],[-60,-292],[80,-285],[160,-235],[170,-150],[110,-185],[20,-205],[-60,-180],[-120,-188]],h);eyes();smile();
 if(girl){for(const k of[-1,1])el(108*k,-75,30,18,'#ff8fae',0);el(112,-245,38,38,'#ffd24a')}},tilt);
export const sung=owner(false),card2=owner(true);
const barH=[150,250,370,500,660],barC=['#37d6a4','#37d6a4','#ffd24a','#ffd24a','#ff7a59'];
const bars=(y,f)=>barH.forEach((h,i)=>{const v=f(h,i);rr(140+i*170,y-v,120,v,22,barC[i])});
const coin=(px,py,r=0)=>at(px,py,1,r,()=>{el(0,0,70,26,'#ffc933');el(0,-6,40,11,'#ffe27a',0)});
const caseCard=(px,py,s,i,r=0)=>at(px,py,s,r,()=>{rr(-135,-170,270,340,30,i==4?'#15101f':'#3b3060');el(0,-150,18,18,'#e5383b',7);say(String(i+1),0,-40,150);say(['ราคา','ขวด','เงินสด','รสชาติ','? ? ?'][i],0,100,62)});
const spots=[[210,300],[540,300],[870,300],[370,670],[710,670]];
export const G={
 graph(t){bg('#221a47','#2b2258',t);floor(1620,'#6a4fb0');bars(780,(h,i)=>h*.9*pop((t-i*.13)/.45)+1);const u=ease((t-.4)/.8);poly([[860,lerp(700,110,u)],[950,lerp(790,200,u)],[770,lerp(790,200,u)]],'#37d6a4');bottle(540,1600,pop(t/.6)*1.1,(1-pop(t/.9))*.5)},
 fall(t){bg('#4a0d1c','#5a1426',t);const f=ease((t-.15)/.4),sh=t>.55&&t<1?Math.sin(t*70)*22*(1-t):0;at(sh,0,1,0,()=>{floor(1600,'#7a2438');bottle(lerp(540,330,f),lerp(1580,1470,f),1.25,f*Math.PI/2);
  if(t>.7)for(let i=0;i<5;i++)el(330+i*110,1625-Math.sin(i*2.1)*14,40,12,'#ff8fb0',0);const k=ease((t-.6)/.3);at(lerp(2100,540,k),1770,1,-.1,()=>{rr(-700,-55,1400,110,0,'#c22a30');for(const o of[-460,0,460])say('ห้ามเข้า • คดีน้ำขวด',o,0,48)})})},
 owners(t){bg('#1d5b78','#256a89',t);floor(1740,'#174a63');const b=Math.sin(t*6)*.05;const y=lerp(2700,1720,pop(t/.45)),y2=lerp(2700,1720,pop((t-.18)/.45));
  sung(300,y,1.05,[-55,110],[70,10],b);bottle(440,y-250,.5);card2(780,y2,1.05,[-70,10],[55,110],-b);bottle(640,y2-250,.5);say('ซุง',300,y+90,80);say('ซ้อก้าด',780,y2+90,80)},
 shelf(t){bg('#1c3f63','#234b73',t);for(let r=0;r<4;r++){const yy=[330,640,1420,1730][r];for(let c=0;c<6;c++){const i=r*6+c,k=(i*7)%24,u=cl((t-.2-k*.05)/.25);if(u<1)bottle(140+c*160+u*(c<3?-260:260),yy-u*260,.52*(1-u*.4),u*(c<3?-2:2))}rr(40,yy,1000,40,14,'#e8ecf2')}},
 stop(t){bg('#4a0d1c','#5a1426',t);const m=Math.min(t,.35)*700,sh=t>.45&&t<.7?Math.sin(t*70)*18:0;at(sh,0,1,0,()=>{rr(-40,1500,1160,90,20,'#3a3f4d');for(let i=0;i<8;i++){el(60+i*150,1625,55,55,'#8d94a3');limb(60+i*150,1625,60+i*150+Math.cos(m/55)*36,1625+Math.sin(m/55)*36,INK,4)}
   for(let i=0;i<6;i++)bottle((i*230+m)%1380-140,1500,.72);at(540,lerp(-400,520,ease((t-.25)/.2)),1,-.05,()=>{limb(0,-700,0,-150,'#8d94a3',30);rr(-440,-170,880,340,60,'#e5383b');say('หยุดผลิต',0,10,170)})})},
 coins(t){bg('#3b1440','#491b50',t);floor(1700,'#5d2a66');for(let s=0;s<3;s++)for(let i=0;i<9-s*2;i++){const u=cl((t-.35-(8-i)*.1-s*.05)/.5);if(u<1)coin(560+s*180+u*s*90,1660-i*50-u*900,u*5)}
  const a=pop((t-.8)/.4);wolf(230,1710,.95,[lerp(-40,-110,a),lerp(120,-90,a)],[lerp(40,110,a),lerp(120,-90,a)],Math.sin(t*6)*.12)},
 scale(t){bg('#0f4a4e','#14575b',t,1400);floor(1780,'#0c3b3e');const a=.2*pop((t-.5)/.5);rr(505,1250,70,540,20,'#f2c14e');at(540,1270,1,a,()=>rr(-390,-28,780,56,28,'#f2c14e'));
  for(const k of[-1,1]){const px=540+k*370*Math.cos(a),py=1270+k*370*Math.sin(a);limb(px,py,px-120,py+230,'#b98f2e',10);limb(px,py,px+120,py+230,'#b98f2e',10);if(k<0)bottle(px,py+225,.45);else rr(px-75,py+90,150,140,18,'#7b8494');el(px,py+245,165,36,'#f2c14e')}
  say('ขายไม่ดี',270,640,110);at(810,640,pop((t-.7)/.35),0,()=>say('เจ๊ง',0,0,170));if(t>1.5)at(540,330,pop((t-1.5)/.35),0,()=>{el(0,0,130,130,'#37d6a4');limb(-60,0,-15,48,'#fff',34);limb(-15,48,68,-42,'#fff',34)})},
 shadow(t){bg('#14081a','#220c28',t,620);const s=lerp(.75,1.05,ease(t/.8));el(540,640,430,430,'#5a0f22',0);at(540,860,s,0,()=>{x.beginPath();x.ellipse(0,0,330,260,0,Math.PI,0);x.closePath();paint('#000',0);el(0,-330,200,200,'#000',0);if(t>.45)for(const k of[-1,1])at(k*80,-340,1,k*.25,()=>rr(-55,-15,110,30,10,'#ff2d3f',0))});
  at(540,170,pop((t-.7)/.35),0,()=>say('?',0,0,260));floor(1720,'#2a1533');bottle(540,1700,1)},
 suspects(t){bg('#2d2560','#382f73',t);spots.forEach(([px,py],i)=>caseCard(px,py,pop((t-.15-i*.22)/.35),i,(i%2?-1:1)*.05));floor(1760,'#5b4a9c');const no=t>2,q=no?1:0;
  wolf(540,1770,1,[lerp(-40,-130,q),lerp(120,-30,q)],[lerp(40,130,q),lerp(120,-30,q)],no?Math.sin((t-2)*11)*.18:0)},
 wrong(t){bg('#46141f','#571b28',t);const sh=t>1.5&&t<1.8?Math.sin(t*70)*16:0;at(sh,0,1,0,()=>{spots.forEach(([px,py],i)=>{if(i!=3)caseCard(px,py,.9,i)});const[px,py]=spots[3],s=1+.22*pop(t/.4);caseCard(px,py,s,3);
  poly([[px-60,lerp(330,370,Math.abs(Math.sin(t*6)))],[px+60,lerp(330,370,Math.abs(Math.sin(t*6)))],[px,470]],'#ffd21f');if(t>1.3)at(px,py,1+1.5*(1-ease((t-1.3)/.2)),0,()=>{for(const[w,c]of[[100,INK],[70,'#e5383b']]){limb(-150,-180,150,180,c,w-18);limb(150,-180,-150,180,c,w-18)}})});
  floor(1760,'#6b2d44');wolf(760,1770,.95,[-150,-150],[40,120],Math.sin(t*8)*.06)},
 end(t){bg('#221a47','#2b2258',t);floor(1730,'#6a4fb0');at(540,330,pop(t/.4)*(1+.04*Math.sin(t*6)),0,()=>say('ใครฆ่า?',0,0,250));at(540,640,pop((t-1)/.4),0,()=>{rr(-330,-90,660,180,90,'#e5383b');say('คลิปเต็ม ▶',0,6,96)});
  bottle(300,1700,1.05,Math.sin(t*2)*.05);const a=pop((t-.6)/.4);wolf(760,1720,1.1,[lerp(-40,-150,a),lerp(120,-170,a)],[40,120],Math.sin(t*3)*.08)}};
