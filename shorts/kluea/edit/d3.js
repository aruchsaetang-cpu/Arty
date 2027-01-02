// 3D scenes: the one sealed box we follow, the wall of 300 boxes, and the shop with 32 seats. scene3(name, k seconds since cut, e event times, p parameter)
import*as THREE from'three';import{sc,shoot}from'../../loveza/hook/studio.js';import{TC}from'./tcg.js';
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,lerp=(a,b,x)=>a+(b-a)*x,PI=Math.PI;
const rnd=i=>{const v=Math.sin(i*127.1+11.7)*43758.5453;return v-Math.floor(v)};
const G={};export const grp=(n,f)=>{if(!G[n]){const g=new THREE.Group();f(g);sc.add(g);G[n]=g}for(const i in G)G[i].visible=i===n;return G[n]};
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.6,...o}),B=(w,h,d)=>new THREE.BoxGeometry(w,h,d),C=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
export const mesh=(g,m,o={})=>{const h=new THREE.Mesh(g,m);h.castShadow=h.receiveShadow=true;h.position.set(o.x||0,o.y||0,o.z||0);h.rotation.set(o.rx||0,o.ry||0,o.rz||0);return h};
export const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const star=(x,X,Y,r,c)=>{x.beginPath();for(let i=0;i<10;i++){const a=i*PI/5-PI/2,q=i%2?r*.45:r;x.lineTo(X+Math.cos(a)*q,Y+Math.sin(a)*q)}x.closePath();x.fillStyle=c;x.fill()};
const COL=['#d9a441','#c23a33','#3f8a5b','#7a4bb0'],WOOD=M('#c98f5e'),WD2=M('#8f6242'),INK=M('#2a2224'),STEEL=M('#c9ced2',{metalness:.8,roughness:.3});
// real prints: Pokemon 30th box, One Piece decks, real cards
export const pic=n=>{const t=new THREE.Texture(TC[n]);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
const PRN=['pk_front','op13p','st37','st38'],BW=[.47,.42,.42,.42],BH=[.42,.7,.7,.7];
const bigbox=g=>{const f=M('#fff',{map:pic('pk_front'),roughness:.35}),s=M('#fff',{map:pic('pk_side'),roughness:.35}),pl=M('#3a57b8'),b=new THREE.Group();
 b.add(mesh(B(2.9,.06,1.3),pl,{y:.03}),mesh(B(2.9,2.6,.05),f,{y:1.3,z:.63}),mesh(B(2.9,2.6,.05),f,{y:1.3,z:-.63}),mesh(B(.05,2.6,1.22),s,{x:-1.43,y:1.3}),mesh(B(.05,2.6,1.22),s,{x:1.43,y:1.3}));
 const lid=new THREE.Group();lid.position.set(0,2.6,-.65);lid.add(mesh(B(2.9,.06,1.3),pl,{y:.03,z:.65}));b.add(lid);
 const packs=[],PK=M('#fff',{map:pic('pk_pack'),roughness:.25,metalness:.15}),KB=['charizard','pika1','pika2','pikaex','mew','pika3','pika4','gengar','mewtwo'].map(n=>{const t=pic(n);return M('#fff',{map:t,roughness:.3,transparent:true,alphaTest:.5})});for(let i=0;i<10;i++){const c=COL[(i+1)%4],m=mesh(B(.95,1.35,.09),[c,c,c,c].map(q=>M(q)).concat([PK,M(c)]),{x:i%2?.68:-.68,y:1.9,z:-.45+Math.floor(i/2)*.22});b.add(m);packs.push(m)}
 const cards=[];for(let i=0;i<9;i++){const c=['#6b6460','#8b8580','#4a8fb0','#8b8580','#e0a400','#6b6460','#5aa06b','#8b8580','#6b6460'][i],m=mesh(new THREE.PlaneGeometry(.86,1.2),KB[i===4?0:i<4?i+1:i]);g.add(m);cards.push(m)}
 // camera on a tripod
 const cam=new THREE.Group();cam.add(mesh(B(.9,.62,.55),INK,{y:2.6}),mesh(C(.23,.26,.5),INK,{y:2.6,z:.5,rx:PI/2}),mesh(C(.18,.18,.03),M('#7fb0d6',{roughness:.05,metalness:.4}),{y:2.6,z:.76,rx:PI/2}),mesh(B(.3,.16,.3),INK,{y:2.98}));for(let i=0;i<3;i++){const a=i*2.094+.5,l=mesh(C(.035,.045,2.5,10),INK,{x:Math.cos(a)*.42,y:1.16,z:Math.sin(a)*.42});l.rotation.set(Math.sin(a)*-.33,0,Math.cos(a)*.33);cam.add(l)}
 const led=mesh(new THREE.SphereGeometry(.06,16,12),new THREE.MeshStandardMaterial({color:'#ff2a22',emissive:'#ff1a10',emissiveIntensity:2}),{x:-.3,y:2.8,z:.29});cam.add(led);g.add(b,cam);g.userData={b,lid,packs,cards,cam,led}};
const N=300,Q=new THREE.Object3D(),shelfAt=i=>{const r=Math.floor(i/60),c=i%20,d=Math.floor(i/20)%3;return[(c-9.5)*.5,.12+r*.92,.42-d*.34]};
const shelfG=g=>{for(let r=0;r<6;r++)g.add(mesh(B(10.5,.07,1.25),WOOD,{y:.05+r*.92}));for(const X of[-5.28,-1.75,1.75,5.28])g.add(mesh(B(.07,4.7,1.25),WD2,{x:X,y:2.36}));g.add(mesh(B(10.6,4.7,.05),M('#efe4d8'),{y:2.36,z:-.66}));
 const t=PRN.map(n=>M('#fff',{map:pic(n),roughness:.4})),I=t.map((f,j)=>{const s=M(COL[j]),m=new THREE.InstancedMesh(B(BW[j],BH[j],.3),[s,s,s,s,f,s],N/4);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;g.add(m);return m});g.userData.I=I};
const JER=tex(512,512,(x,w,h)=>{x.fillStyle='#f7f3e8';x.fillRect(0,0,w,h);x.fillStyle='#8d8f9c';for(let i=0;i<32;i++)x.fillRect(i*16,0,2,h);x.fillStyle='#1f3f9a';for(const u of[.25,.75]){x.fillRect(w*u-3,0,6,h);x.font='800 50px K';x.textAlign='center';x.fillText('เกลือ',w*u,250);x.font='800 24px K';x.fillText('TCG',w*u,284)}});
export const staff=h=>{const g=man('#1d46b0',h);g.children[0].material=M('#fff',{map:JER,roughness:.7});g.add(mesh(C(.15,.17,.62),M('#2a2c36'),{y:.3}));return g};
export const man=(c,h)=>{const g=new THREE.Group();g.add(mesh(new THREE.CapsuleGeometry(.2,.42,6,16),M(c),{y:.78}),mesh(new THREE.SphereGeometry(.17,20,16),M('#e8bb95'),{y:1.32}),mesh(new THREE.SphereGeometry(.18,20,12,0,7,0,1.5),M(h),{y:1.35}));for(const s of[-1,1])g.add(mesh(new THREE.CapsuleGeometry(.055,.3,4,8),M(c),{x:s*.2,y:.86,z:.2,rx:-1.1}));return g};
// the real shop: front from the cover of episode 1; room from episode 15: card cabinets and screens on the left wall, counter and box shelves back left, tiled wall with display windows back right, oak tables, white chairs, black tables
const lines=(w,h,c,d,n)=>tex(w,h,(x)=>{x.fillStyle=c;x.fillRect(0,0,w,h);x.fillStyle=d;for(let i=0;i<n;i++)x.fillRect(i*w/n,0,w/n*.22,h)});
const glow=(c,i=1.4)=>new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const W2=8.4,ZB=-4.8,ZF=4.9;
const CT=['luffy','charizard','ace','mewtwo','pika1','gengar','mew','pikaex'].map(pic);
// a graded card: clear case, red and white PSA label, real card
const slab=n=>tex(300,500,(x,w,h)=>{x.fillStyle='#e6edf0';x.beginPath();x.roundRect(0,0,w,h,16);x.fill();x.fillStyle='#c4d0d5';x.fillRect(12,12,w-24,h-24);x.fillStyle='#d3202c';x.fillRect(24,22,w-48,84);x.fillStyle='#fff';x.fillRect(32,30,w-64,68);x.fillStyle='#d3202c';x.font='800 46px K';x.textAlign='left';x.fillText('PSA',42,82);x.fillStyle='#222';x.textAlign='right';x.fillText('10',w-44,82);x.drawImage(TC[n],27,122,246,344)});
const PSA=['charizard','luffy','mewtwo','ace','mew','gengar'].map(slab);
// playmat as printed for the tables, number tent
const mat=tex(256,170,(x,w,h)=>{x.fillStyle='#fdfdfd';x.fillRect(0,0,w,h);x.fillStyle='#9a9c9f';x.fillRect(8,8,w-16,h-16);x.fillStyle='#e9eaeb';for(let i=0;i<5;i++)x.fillRect(52+i*31,22,24,34);x.fillRect(18,70,28,40);x.fillRect(210,70,28,40);x.fillRect(18,122,220,26);x.fillStyle='#fff';x.font='800 17px K';x.textAlign='center';x.fillText('CHARACTER AREA',128,95)});
const num=n=>tex(96,96,x=>{x.fillStyle='#1c3f98';x.fillRect(0,0,96,96);x.fillStyle='#fff';x.font='800 62px K';x.textAlign='center';x.fillText(n,48,70)});
const shopG=g=>{const U={t:[],m:[]},GR=M('#8b8987'),GD=M('#5f5d5d'),WL=M('#7b7877'),WH=M('#f4f2ee',{roughness:.45}),TOP=M('#d3a263',{roughness:.45}),LEG=M('#c99555'),BLK=M('#22201f'),CLO=M('#2b2a2c',{roughness:.9}),STR=glow('#ffffff',1.1),SM=PRN.map((n,j)=>{const c=M(COL[j]);return[c,c,c,c,M('#fff',{map:pic(n),roughness:.4}),c]}),SL=PSA.map(q=>M('#fff',{map:q,roughness:.3})),FC=CT.map(q=>M('#fff',{map:q,roughness:.35})),MT=M('#fff',{map:mat});
 const tile=M('#fff',{map:tex(1024,512,(x,w,h)=>{x.fillStyle='#6f6d6d';x.fillRect(0,0,w,h);x.fillStyle='#8e8c8b';for(let r=0;r<8;r++)for(let c=0;c<20;c++)x.fillRect(c*51.2+2,r*64+2,47.2,60)})});
 g.add(mesh(B(W2*2,.1,ZF-ZB),M('#d8d5cf',{roughness:.35}),{y:-.05,z:(ZF+ZB)/2}),mesh(B(W2*2,3.7,.14),WL,{y:1.85,z:ZB-.07}),mesh(B(.14,3.7,ZF-ZB),WL,{x:-W2-.07,y:1.85,z:(ZF+ZB)/2}));
 // back left: boxes in rows behind the counter, light strips between the bays, low ceiling edge above
 const unit=(X,w,k)=>{const u=new THREE.Group();u.position.set(X,0,ZB+.24);u.add(mesh(B(w,2.9,.05),GD,{y:1.5,z:-.2}),mesh(B(w,.95,.5),GD,{y:.47,z:.02}));for(const s of[-1,1])u.add(mesh(B(.1,2.9,.42),GR,{x:s*(w/2-.05),y:1.5}),mesh(B(.09,1.95,.03),STR,{x:s*(w/2-.05),y:2.0,z:.225}));
  for(let r=0;r<3;r++){u.add(mesh(B(w-.2,.04,.4),GR,{y:1.0+r*.64}));const n=Math.floor((w-.4)/.36);for(let i=0;i<n;i++){const j=(Math.floor(i/3)+r+k)%4,h=j?.48:.29;u.add(mesh(B(.29,h,.22),SM[j],{x:-(w-.4)/2+.2+i*.36,y:1.02+h/2+r*.64,z:.02}))}}g.add(u)};
 unit(-6.8,2.9,0);unit(-3.85,2.9,1);unit(-.9,2.9,2);g.add(mesh(B(9.2,.72,1.1),GR,{x:-3.8,y:3.34,z:ZB+.55}));
 // back right: tiled wall with six lit display windows
 g.add(mesh(B(7.6,3.7,.3),tile,{x:4.6,y:1.85,z:ZB+.15}));const IN=glow('#c9b79a',.35);for(let i=0;i<6;i++){const X=2.75+(i%3)*1.55,Y=i<3?2.62:1.5;g.add(mesh(B(1.02,.84,.08),BLK,{x:X,y:Y,z:ZB+.32}),mesh(B(.86,.68,.05),IN,{x:X,y:Y,z:ZB+.345}),mesh(B(.36,.6,.05),[WH,WH,WH,WH,M('#fff',{map:PSA[i],roughness:.25}),WH],{x:X,y:Y-.02,z:ZB+.4}))}
 // counter: dark, light under the top, white end with the kettle logo, till, signs
 const lt=pic('logo');g.add(mesh(B(6.2,.92,.7),GD,{x:-4.0,y:.46,z:-2.75}),mesh(B(6.3,.07,.84),M('#4a4038'),{x:-4.0,y:1.0,z:-2.75}),mesh(B(6.2,.05,.03),STR,{x:-4.0,y:.92,z:-2.385}),mesh(B(6.2,.05,.03),STR,{x:-4.0,y:.05,z:-2.385}),mesh(B(1.05,1.02,.06),WH,{x:-1.5,y:.53,z:-2.36}),mesh(B(.48,.32,.05),INK,{x:-3.6,y:1.26,z:-2.8,rx:-.2}),mesh(B(.26,.36,.03),WH,{x:-2.6,y:1.22,z:-2.5,rx:-.2}),mesh(B(.26,.36,.03),WH,{x:-5.4,y:1.22,z:-2.5,rx:-.2}));
 g.add(mesh(new THREE.PlaneGeometry(.8,.9),new THREE.MeshStandardMaterial({map:lt,transparent:true,alphaTest:.3}),{x:-1.5,y:.54,z:-2.32}));
 // left wall: glass card cabinets with light strips, two screens above, hooks by the front
 const L=new THREE.Group();L.position.set(-W2,0,0);L.rotation.y=PI/2;g.add(L);const GLS=new THREE.MeshStandardMaterial({color:'#cfe0e6',transparent:true,opacity:.14,roughness:.05});
 for(let q=0;q<4;q++){const X=-2.75+q*1.62;L.add(mesh(B(1.5,2.4,.06),GD,{x:X,y:1.22,z:.03}),mesh(B(1.54,.1,.36),BLK,{x:X,y:2.42,z:.18}),mesh(B(1.54,.16,.36),BLK,{x:X,y:.08,z:.18}),mesh(B(1.46,2.3,.02),GLS,{x:X,y:1.25,z:.35}),mesh(B(.08,2.5,.36),GR,{x:X-.81,y:1.25,z:.18}),mesh(B(.07,2.3,.03),STR,{x:X-.81,y:1.25,z:.375}));
  for(let r=0;r<5;r++){L.add(mesh(B(1.44,.03,.28),GR,{x:X,y:.3+r*.43,z:.18}));for(let i=0;i<5;i++)L.add(mesh(B(.2,.33,.03),[WH,WH,WH,WH,SL[(i*3+r*5+q)%6],WH],{x:X-.54+i*.27,y:.49+r*.43,z:.24,rx:-.08}))}}
 L.add(mesh(B(.07,2.3,.03),STR,{x:2.92,y:1.25,z:.375}));for(const X of[-1.6,1.3])L.add(mesh(B(2.0,1.02,.06),BLK,{x:X,y:3.08,z:.05}),mesh(B(1.88,.9,.02),M('#2c3038',{roughness:.12}),{x:X,y:3.08,z:.09}));
 const tl=tile.clone();tl.map=tile.map.clone();tl.map.repeat.set(.23,1);tl.map.needsUpdate=true;L.add(mesh(B(1.75,3.7,.08),tl,{x:-3.98,y:1.85,z:.04}));for(let i=0;i<12;i++)L.add(mesh(B(.24,.34,.05),[WH,WH,WH,WH,FC[i%8],WH],{x:-4.5+(i%4)*.34,y:1.25+Math.floor(i/4)*.5,z:.14}));
 // staff in the shop's own shirt: two behind the counter, one by the cabinets
 U.st=[[-4.9,-3.35,0],[-3.0,-3.35,.25],[-6.9,3.9,1.2]].map(([X,Z,r],i)=>{const p=staff(['#1c1a1d','#4b3527','#2a2224'][i]);p.position.set(X,.12,Z);p.rotation.y=r;p.scale.setScalar(1.12);g.add(p);return p});
 // a chair with a back, a black stool
 const chair=()=>{const ch=new THREE.Group();ch.add(mesh(B(.5,.05,.46),WH,{y:.46}),mesh(B(.5,.42,.04),WH,{y:.8,z:-.24}));for(const a of[-.22,.22])for(const b of[-.2,.2])ch.add(mesh(B(.035,.45,.035),WH,{x:a,y:.22,z:b}));return ch},stool=()=>{const ch=new THREE.Group();ch.add(mesh(C(.2,.2,.05),BLK,{y:.48}));for(const a of[-.13,.13])for(const b of[-.13,.13])ch.add(mesh(B(.03,.47,.03),BLK,{x:a,y:.23,z:b}));return ch};
 const seat=(t,n,X,s,ch,d)=>{ch.position.set(X,0,s*d);ch.rotation.y=s<0?0:PI;t.add(ch);const p=man(['#4a8fb0','#c98f5e','#5aa06b','#b9563f','#3b3a3f','#d9a441','#7a4bb0'][n*3%7],['#2a2224','#4b3527','#1c1a1d'][n%3]);p.position.set(X,.02,s*(d-.04));p.rotation.y=s<0?0:PI;t.add(p);U.m.push(p);
  t.add(mesh(B(.8,.006,.5),[WH,WH,MT,WH,WH,WH],{x:X,y:.804,z:s*.29,ry:s<0?PI:0}));for(const[q,o]of[[n,-.17],[n*3+2,.15]])t.add(mesh(B(.22,.012,.3),[WH,WH,FC[q%8],WH,WH,WH],{x:X+o,y:.815,z:s*.3,ry:(s<0?PI:0)+(rnd(q+o)-.5)*.4}))};
 // 4 long oak tables, 32 white chairs, mats and number tents
 for(let i=0;i<4;i++){const t=new THREE.Group();t.position.set(i%2?5.75:.95,0,i<2?-1.35:2.55);t.add(mesh(B(4.4,.08,1.15),TOP,{y:.76}));for(const X of[-2.05,0,2.05])for(const Z of[-.48,.48])t.add(mesh(B(.09,.74,.09),LEG,{x:X,y:.37,z:Z}));
  for(let j=0;j<8;j++)seat(t,i*8+j,(j%4-1.5)*1.05,j<4?-1:1,chair(),1.02);for(let j=0;j<4;j++)t.add(mesh(B(.2,.2,.05),M('#fff',{map:num(i*4+j+1)}),{x:(j-1.5)*1.05+.47,y:.9,rx:-.2}));
  g.add(t);U.t.push(t)}
 // 2 tables in black cloth with black stools, the ones added later
 U.b=[-.7,2.35].map((Z,i)=>{const t=new THREE.Group();t.position.set(-4.6,0,Z);t.add(mesh(B(3.3,.78,1.1),CLO,{y:.4}));for(let j=0;j<6;j++)seat(t,33+i*6+j,(j%3-1)*1.05,j<3?-1:1,stool(),.9);g.add(t);return t});
 // front wall: lifts away to show the inside
 const F=new THREE.Group(),cr=M('#fff',{map:lines(2048,64,'#ece4d4','#d2c7b3',44)}),bl=M('#fff',{map:lines(1024,64,'#6d7c8f','#5a687a',40)}),gl=new THREE.MeshStandardMaterial({color:'#bcd3da',transparent:true,opacity:.28,roughness:.05,metalness:.2}),sg=M('#fff',{map:pic('sign'),roughness:.4});
 F.add(mesh(B(W2*2+.3,2.9,.16),cr,{y:4.55}),mesh(B(4.4,3.1,.16),bl,{x:-W2+2.05,y:1.55}),mesh(B(4.4,3.1,.16),bl,{x:W2-2.05,y:1.55}),mesh(B(W2*2+.3,.26,.34),M('#f2b705'),{y:3.16,z:.1}),mesh(B(8.9,.1,1.3),M('#b9bcc0'),{y:3.05,z:.7}),mesh(B(6.9,1.55,.2),[BLK,BLK,BLK,BLK,sg,BLK],{y:4.72,z:.17}),mesh(B(8.0,3.0,.03),gl,{y:1.5}));
 for(const X of[-4.05,-1.05,1.05,4.05])F.add(mesh(B(.1,3.05,.14),BLK,{x:X,y:1.52}));F.add(mesh(B(8.1,.1,.14),BLK,{y:3.0}),mesh(B(8.1,.1,.14),BLK,{y:.05}),mesh(B(2.1,.08,.14),BLK,{y:2.35}),mesh(B(.05,1.3,.05),WH,{x:-.12,y:1.2,z:.12}),mesh(B(.05,1.3,.05),WH,{x:.12,y:1.2,z:.12}));
 F.position.z=ZF;g.add(F,mesh(B(W2*2+.3,.08,1.9),M('#c9c1b4'),{y:-.06,z:ZF+1}));
 const c=new THREE.Group();c.add(mesh(B(.62,.42,.4),INK,{y:2.1}),mesh(C(.16,.18,.36),INK,{y:2.1,z:.36,rx:PI/2}),mesh(C(.13,.13,.02),M('#7fb0d6',{roughness:.05}),{y:2.1,z:.55,rx:PI/2}));for(let i=0;i<3;i++){const a=i*2.094+.5,l=mesh(C(.025,.03,2.0,8),INK,{x:Math.cos(a)*.34,y:.95,z:Math.sin(a)*.34});l.rotation.set(Math.sin(a)*-.33,0,Math.cos(a)*.33);c.add(l)}const led=mesh(new THREE.SphereGeometry(.05,12,10),glow('#ff2a22',2),{x:-.2,y:2.26,z:.21});c.add(led);c.position.set(-1.9,0,4.4);c.rotation.y=2.1;
 const soft=[];for(const[X,Z,r]of[[7.6,4.4,-2.5],[-3.4,4.6,2.5]]){const s=new THREE.Group();s.add(mesh(C(.03,.03,2.8,8),INK,{y:1.4}),mesh(B(1.1,1.1,.16),INK,{y:2.9}),mesh(B(1.0,1.0,.02),glow('#fff6e0',1),{y:2.9,z:.09}));s.position.set(X,0,Z);s.rotation.y=r;g.add(s);soft.push(s)}
 // round ceiling light over the tables, as in the real room
 g.add(c);const lamps=[];for(const t of U.t){const pt=new THREE.PointLight('#ffd9a0',0,9,1.4);pt.position.set(t.position.x,3,t.position.z);g.add(pt);lamps.push(pt)}
 g.userData={...U,c,led,soft,lamps,F}};
const S={
 box(k,e,p=''){const g=grp('box',bigbox),{b,lid,packs,cards,cam,led}=g.userData,o=p==='open',s=p==='cam',q=o?out(P(k,e[0]??.4,.7)):s?1:0;b.rotation.y=(p==='still'?-.5:-.42)+k*.045;b.position.set(s?-1.5:0,0,0);lid.rotation.x=-q*2.1;
  packs.forEach((m,i)=>{const u=o?out(P(k,(e[0]??.4)+.5+i*.05,.5)):0;m.position.y=1.42+u*(.62+(i%3)*.16)*(o?1:0);m.visible=o||s});
  cards.forEach((m,i)=>{const u=o?out(P(k,(e[1]??1.6)+i*.07,.6)):s?1:0;m.visible=u>0;const a=(i-4)*.2;m.position.set(lerp(0,Math.sin(a)*4.6,u)+(s?-1.5:0),lerp(2.6,(s?3.1:3.35)+Math.cos(a)*1.4-.55,u),lerp(0,.9+i*.03,u));m.rotation.set(-.08,0,-a*u);m.scale.setScalar(lerp(.6,s?.8:1,u));if(s)m.position.x=-1.5+Math.sin(a)*3.4});
  cam.visible=s;if(s){const u=out(P(k,e[0]??.3,.6));cam.position.set(lerp(7,3.3,u),0,2.1);cam.rotation.y=-2.15;led.visible=(k*1.6)%1<.6}
  const d=o?17:s?16.5:12.4;shoot({cam:[lerp(-.6,.6,P(k,0,8)),o?5.2:4.6,d],look:[s?.5:0,o?3.35:s?3.05:2.0,0],s:6})},
 shelf(k,e,p){const g=grp('shelf',shelfG),f=p==='fade';const ct=[0,0,0,0],a=e[0]??.3,L=[0,1,2,3].map(()=>new THREE.Color());for(let i=0;i<N;i++){const j=(Math.floor((i%20)/5)+Math.floor(i/60))%4,m=g.userData.I[j];if(ct[j]>=N/4)continue;const[X,Y,Z]=shelfAt(i),q=f?1:out(P(k,a+(i/N)*2.6,.3));Q.position.set(X,Y+BH[j]/2+(1-q)*.7,Z);Q.scale.setScalar(Math.max(.0001,q));Q.updateMatrix();m.setMatrixAt(ct[j],Q.matrix);const u=f?P(k,a+(i%20)*.07+Math.floor(i/60)*.05,.6):0;m.setColorAt(ct[j],L[j].set('#ffffff').lerp(new THREE.Color('#6b625c'),u));ct[j]++}
  g.userData.I.forEach((m,j)=>{m.count=ct[j];m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true});const u=io(P(k,0,8));shoot({cam:[lerp(-3.2,1.8,u),4.6,17.6],look:[0,3.15,0],s:7})},
 shop(k,e,p){const g=grp('shop',shopG),{t,m,c,led,soft,lamps,F,st:sf,b:bk}=g.userData,a=e[0]??.4,st=p==='studio',nt=p==='night',tb=p==='tables';
  const o=tb?io(P(k,Math.max(.9,a-1.5),1.1)):1;F.visible=o<1;F.position.y=o*11;
  t.forEach((x,i)=>{x.position.y=p==='lift'?io(P(k,a+i*.16,1.0))*13:0;x.visible=x.position.y<12.5;const s=tb?out(P(k,a-.25+i*.14,.45)):1;x.scale.setScalar(Math.max(.001,s))});
  bk.forEach(x=>{x.visible=!tb;x.position.y=t[0].position.y});
  m.forEach((x,i)=>{const s=tb?out(P(k,(e[1]??99)+i*.035,.35)):1;x.visible=s>0;x.scale.setScalar(Math.max(.001,s));x.rotation.x=Math.sin(k*1.5+i*2.1)*.035;x.position.y=.02+Math.sin(k*2+i*1.3)*.008});
  sf.forEach((x,i)=>{x.rotation.x=Math.sin(k*1.7+i*2)*.03;x.position.y=.12+Math.sin(k*2.1+i)*.008});
  c.visible=st||nt;c.position.x=st?lerp(-11,-1.9,out(P(k,a,.6))):-1.9;led.visible=st?(k*1.6)%1<.6:nt&&k<a;soft.forEach((x,i)=>x.visible=st&&k>a+.2+i*.25);
  const n=nt?io(P(k,a,.6)):0,u=io(P(k,0,8));sc.environmentIntensity=lerp(.8,.3,n);lamps.forEach(q=>q.intensity=n*16);
  shoot({cam:[lerp(tb?0:2.2,tb?3.2:4.8,tb?o:u),lerp(tb?4.2:13.6,13.6,o),lerp(26,22.4,o)],look:[0,lerp(tb?3.6:2.3,2.3,o),lerp(tb?4:-.2,-.2,o)],s:11,fy:-.1})},
};
export const scene3=(n,k,e,p)=>{sc.environmentIntensity=.9;sc.children.forEach(l=>{if(l.isDirectionalLight)l.intensity=n==='shop'&&p==='night'?.34*(1-.7*io(P(k,(e||[])[0]??.4,.6))):.34});S[n](k,e||[],p)};
