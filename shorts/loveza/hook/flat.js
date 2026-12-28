// Flat 2D cut-out scenes on plain paper. draw(ctx, name, seconds since cut)
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,back=x=>{const c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2},lerp=(a,b,x)=>a+(b-a)*x;
const INK='#2a2224',FL=[['#ea8fa8','#d01530','#f0567e'],['#ab93c8','#5a1650','#a63cb5'],['#e2c34e','#c4a90f','#f7d80c'],['#f2937c','#ee6d0a','#e3121b'],['#dc5078','#dd1a1c','#74d313']];
let x;
const rr=(X,Y,W,H,r,f)=>{x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill()},el=(X,Y,a,b,f)=>{x.beginPath();x.ellipse(X,Y,a,b,0,0,7);x.fillStyle=f;x.fill()};
const at=(X,Y,r,s,f)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(s,s);f();x.restore()};
const shadow=(X,Y,w)=>el(X,Y,w,w*.09,'#2a222422');
const tx=(s,X,Y,z,f=INK)=>{x.font=`700 ${z}px K`;x.textAlign='center';x.fillStyle=f;x.fillText(s,X,Y)};
const coin=(r=34)=>{el(0,5,r,r,'#b98a2c');el(0,0,r,r,'#efc04a');el(0,0,r*.74,r*.74,'#f8d876');tx('฿',0,r*.38,r*1.1,'#b98a2c')};
const note=()=>{rr(-105,-48,210,96,8,'#cfc6bb');rr(-97,-40,194,80,5,'#efe9df');el(0,0,28,28,'#cfc6bb');tx('1000',0,10,28,'#7d7268')};
const heart=(s,f)=>{x.beginPath();x.moveTo(0,s*.9);x.bezierCurveTo(-s*1.5,-s*.1,-s*.75,-s*1.05,0,-s*.35);x.bezierCurveTo(s*.75,-s*1.05,s*1.5,-s*.1,0,s*.9);x.fillStyle=f;x.fill()};
// origin = middle of the base, 330 tall
const bottle=i=>{const[l,q,c]=FL[i];rr(-34,-330,68,44,8,c);rr(-26,-290,52,20,4,'#ffffffcc');x.beginPath();x.moveTo(-26,-275);x.bezierCurveTo(-30,-245,-62,-240,-62,-205);x.lineTo(62,-205);x.bezierCurveTo(62,-240,30,-245,26,-275);x.closePath();x.fillStyle=q;x.fill();
 rr(-62,-212,124,212,16,'#fff');x.strokeStyle='#e4dbd4';x.lineWidth=3;x.stroke();x.save();x.translate(0,-95);heart(40,l);heart(31,q);x.restore();x.font='700 21px Rok';x.textAlign='center';x.fillStyle=l;x.fillText('LOVE',0,-172);x.fillText('POTION',0,-151)};
const cross=(X,Y,s,p)=>{x.strokeStyle='#e02b2b';x.lineWidth=24;x.lineCap='round';const l=(a,b,c,d,q)=>{if(q<=0)return;x.beginPath();x.moveTo(X+a*s,Y+b*s);x.lineTo(X+lerp(a,c,q)*s,Y+lerp(b,d,q)*s);x.stroke()};l(-1,-.7,1,.7,P(p,0,.5));l(1,-.7,-1,.7,P(p,.5,.5))};
const bg=(floor=870)=>{x.fillStyle='#f3ece5';x.fillRect(0,0,1920,1080);x.fillStyle='#e6dbd1';x.fillRect(0,floor,1920,1080-floor)};
const F={
 // last savings -> a small shop
 shop(k){bg();const go=io(P(k,1.7,.55));
  at(lerp(960,470,go),870,0,1,()=>{shadow(0,6,190);const tip=0;rr(-150,-390,300,390,46,'#ffffff');x.strokeStyle='#cfc3b8';x.lineWidth=8;x.stroke();
   x.save();x.beginPath();x.roundRect(-140,-380,280,372,40);x.clip();const lv=lerp(5,1,io(P(k,.35,1.9)));for(let r=0;r<6;r++)for(let c=0;c<4;c++){const n=r*4+c;if(n<lv*4)at(-93+c*62+(r%2?14:-6),-42-r*56,0,1,()=>coin(32))}x.restore();
   rr(-160,-425,320,46,12,'#c98f5e');rr(-95,-210,190,70,8,'#fff6e8');x.strokeStyle='#cfc3b8';x.lineWidth=4;x.stroke();tx('เงินเก็บ',0,-162,44)});
  for(let i=0;i<9;i++){const q=P(k,1.75+i*.1,.55);if(q>0&&q<1)at(lerp(lerp(960,470,go),1310,q),500-Math.sin(q*Math.PI)*260+q*160,q*5,1,()=>coin(34))}
  const s=P(k,2.15,.45);if(s>0)at(1340,870,0,back(s),()=>{shadow(0,6,330);rr(-270,-330,540,330,10,'#fff');x.strokeStyle='#cfc3b8';x.lineWidth=6;x.stroke();rr(-235,-190,280,120,8,'#cfe3ea');rr(90,-220,140,220,8,'#c98f5e');el(205,-110,8,8,'#fff');rr(-270,-78,340,22,4,'#c98f5e');
   for(let i=0;i<8;i++){const X=-300+i*75;x.beginPath();x.moveTo(X,-430);x.lineTo(X+75,-430);x.lineTo(X+75,-320);x.arc(X+37.5,-320,37.5,0,Math.PI);x.closePath();x.fillStyle=i%2?'#fff':'#e4576b';x.fill()}
   rr(-170,-520,340,86,12,INK);tx('ร้านของเรา',0,-460,56,'#fff')});
  if(k>3.0)cross(1340,590,340,P(k,3.0,.4))},
 // money leaves
 loss(k){bg(930);const h=[9,13,8];h.forEach((n,c)=>{for(let i=0;i<n;i++){const o=(n-i)*.045+c*.06,q=io(P(k,.32+o,.6)),X=690+c*270+(i%3-1)*5,Y=900-i*31;if(q>=1)continue;at(X+q*(c-1)*300+Math.sin(q*9+i)*30*q,Y-q*(1000+i*30),q*(i%2?1.6:-1.4),1,()=>{rr(-108,-34,216,34,5,'#b9aea2');rr(-108,-40,216,30,5,'#efe9df');rr(-34,-40,68,30,2,'#e4576b')})}});tx('หายไปหลักสิบล้านบาท',960,190,122)},
 // real news covers pinned up like clippings; the strike is on the words, not on people
 news(k,I){bg(1080);[['stamp',610,400,-.05,0],['kan',1310,440,.045,.32]].forEach(([n,X,Y,r,a])=>{const q=P(k,a,.24);if(q>0)at(X,Y+(1-out(q))*-700,r,1,()=>{rr(-462,-262,936,536,4,'#2a222433');rr(-470,-275,940,540,4,'#fff');x.drawImage(I[n],-455,-260,910,510);rr(-60,-300,120,46,2,'#e8cf8fdd')})});tx('ข่าวฉาว',960,930,170);
  const s=P(k,.72,.2);if(s>0){x.strokeStyle='#e02b2b';x.lineWidth=22;x.lineCap='round';x.beginPath();x.moveTo(610,890);x.lineTo(lerp(610,1310,s),lerp(890,862,s));x.stroke()}},
 // months tear off: May to August, the last one is red
 months(k){bg(880);const M=['พ.ค.','มิ.ย.','ก.ค.','ส.ค.'];M.forEach((n,i)=>{const X=375+i*390,q=P(k,.08+i*.36,.24);if(q<=0)return;const e=out(q),z=i===3;at(X,520,(1-e)*-.12,1,()=>{x.globalAlpha=e;rr(-150,-190+(1-e)*-90,320,400,22,'#2a222422');rr(-160,-200+(1-e)*-90,320,400,22,'#fff');rr(-160,-200+(1-e)*-90,320,96,22,z?'#e61717':'#4a4246');x.globalAlpha=1});if(e>.6)tx(n,X,575,z?112:100)});
  const s=P(k,1.45,.25);tx('ไม่ถึง 4 เดือน',960,190,130);if(s>0){x.strokeStyle='#e61717';x.lineWidth=12;x.lineCap='round';x.beginPath();x.moveTo(660,232);x.lineTo(lerp(660,1260,s),lerp(232,226,s));x.stroke()}},
 // title card with the one question
 card(k){x.fillStyle='#8f0f12';x.fillRect(0,0,1920,1080);const g=x.createRadialGradient(960,520,200,960,540,1150);g.addColorStop(0,'#b5161a');g.addColorStop(1,'#6d090c');x.fillStyle=g;x.fillRect(0,0,1920,1080);const z=1+.03*(1-out(P(k,0,.3)))+k*.006;x.save();x.translate(960,540);x.scale(z,z);x.translate(-960,-540);x.fillStyle='#fff';x.textAlign='center';x.font='800 150px K';x.fillText('อะไรกันแน่',960,480);x.font='800 185px K';x.fillText('ที่ล้ม Lovely Drink?',960,700);x.restore()},
 // conveyor out of the factory
 line(k){bg(900);rr(-20,250,640,650,0,'#b9c4c9');for(let i=0;i<4;i++){x.beginPath();x.moveTo(-20+i*160,250);x.lineTo(-20+i*160,150);x.lineTo(140+i*160,250);x.closePath();x.fillStyle='#93a2a9';x.fill()}rr(60,330,130,100,6,'#e8f0f2');rr(230,330,130,100,6,'#e8f0f2');rr(400,330,130,100,6,'#e8f0f2');rr(300,500,340,300,0,'#3c4a50');
  const mv=k*250;for(let i=0;i<9;i++){const X=560+mv-i*235+440;if(X<420||X>2050)continue;x.save();x.beginPath();x.rect(620,0,1400,1080);x.clip();at(X,790,Math.sin(k*9+i)*.012,1.15,()=>bottle((i+5)%5));x.restore()}
  rr(300,790,1700,46,23,INK);for(let i=0;i<16;i++)at(345+i*108,813,k*7,1,()=>{el(0,0,16,16,'#8d8580');rr(-2,-14,4,28,1,INK)});rr(420,836,30,130,0,'#6f6763');rr(1100,836,30,130,0,'#6f6763');rr(1750,836,30,130,0,'#6f6763');rr(300,470,340,330,0,'#3c4a50');rr(280,450,380,36,6,'#93a2a9');tx('โรงงาน',310,640-55,0)},
};
export const flat=(c,n,k,I)=>{x=c;x.setTransform(1,0,0,1,0,0);x.lineJoin='round';F[n](k,I)};

// shared with ../full/flat2.js
export const setx=c=>{x=c;x.setTransform(1,0,0,1,0,0);x.lineJoin='round'};export{P,io,out,back,lerp,INK,rr,el,at,shadow,tx,coin,note,bottle,cross,bg};
