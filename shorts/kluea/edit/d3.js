// 3D scenes: the one sealed box we follow, the wall of 300 boxes, and the shop with 32 seats. scene3(name, k seconds since cut, e event times, p parameter)
import*as THREE from'three';import{sc,shoot}from'../../loveza/hook/studio.js';import{TC}from'./tcg.js';
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,lerp=(a,b,x)=>a+(b-a)*x,PI=Math.PI;
const rnd=i=>{const v=Math.sin(i*127.1+11.7)*43758.5453;return v-Math.floor(v)};
const G={};const grp=(n,f)=>{if(!G[n]){const g=new THREE.Group();f(g);sc.add(g);G[n]=g}for(const i in G)G[i].visible=i===n;return G[n]};
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.6,...o}),B=(w,h,d)=>new THREE.BoxGeometry(w,h,d),C=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
const mesh=(g,m,o={})=>{const h=new THREE.Mesh(g,m);h.castShadow=h.receiveShadow=true;h.position.set(o.x||0,o.y||0,o.z||0);h.rotation.set(o.rx||0,o.ry||0,o.rz||0);return h};
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const star=(x,X,Y,r,c)=>{x.beginPath();for(let i=0;i<10;i++){const a=i*PI/5-PI/2,q=i%2?r*.45:r;x.lineTo(X+Math.cos(a)*q,Y+Math.sin(a)*q)}x.closePath();x.fillStyle=c;x.fill()};
const COL=['#d9a441','#c23a33','#3f8a5b','#7a4bb0'],WOOD=M('#c98f5e'),WD2=M('#8f6242'),INK=M('#2a2224'),STEEL=M('#c9ced2',{metalness:.8,roughness:.3});
// real prints: Pokemon 30th box, One Piece decks, real cards
const pic=n=>{const t=new THREE.Texture(TC[n]);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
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
const JER=tex(512,512,(x,w,h)=>{x.fillStyle='#fbfbfd';x.fillRect(0,0,w,h);x.fillStyle='#8fa3d6';for(let i=0;i<32;i++)x.fillRect(i*16,0,2,h);x.fillStyle='#1f3f9a';for(const u of[.25,.75]){x.fillRect(w*u-3,0,6,h);x.font='800 50px K';x.textAlign='center';x.fillText('เกลือ',w*u,250);x.font='800 24px K';x.fillText('TCG',w*u,284)}});
const staff=h=>{const g=man('#1d46b0',h);g.children[0].material=M('#fff',{map:JER,roughness:.7});g.add(mesh(C(.15,.17,.62),M('#2a2c36'),{y:.3}));return g};
const man=(c,h)=>{const g=new THREE.Group();g.add(mesh(new THREE.CapsuleGeometry(.2,.42,6,16),M(c),{y:.78}),mesh(new THREE.SphereGeometry(.17,20,16),M('#e8bb95'),{y:1.32}),mesh(new THREE.SphereGeometry(.18,20,12,0,7,0,1.5),M(h),{y:1.35}));for(const s of[-1,1])g.add(mesh(new THREE.CapsuleGeometry(.055,.3,4,8),M(c),{x:s*.2,y:.86,z:.2,rx:-1.1}));return g};
// the real shop, read from its own covers: cream steel front with the yellow sign and black glass door; inside, grey shelves with light strips and a counter on the left, wood tables and white chairs on the right, neon logo on the back wall
const lines=(w,h,c,d,n)=>tex(w,h,(x)=>{x.fillStyle=c;x.fillRect(0,0,w,h);x.fillStyle=d;for(let i=0;i<n;i++)x.fillRect(i*w/n,0,w/n*.22,h)});
const glow=(c,i=1.4)=>new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const W2=8.4,ZB=-4.8,ZF=4.9;
const shopG=g=>{const U={t:[],m:[]},GR=M('#8b8987'),GD=M('#6f6d6c'),WH=M('#f4f2ee',{roughness:.45}),TOP=M('#a5673f',{roughness:.45}),LEG=M('#d8a878'),BLK=M('#22201f'),STR=glow('#fff3dc',1.1),SM=PRN.map((n,j)=>{const c=M(COL[j]);return[c,c,c,c,M('#fff',{map:pic(n),roughness:.4}),c]});
 g.add(mesh(B(W2*2,.1,ZF-ZB),M('#cbc6be',{roughness:.35}),{y:-.05,z:(ZF+ZB)/2}),mesh(B(W2*2,3.7,.14),M('#7d7a78'),{y:1.85,z:ZB-.07}),mesh(B(.14,3.7,ZF-ZB),M('#7d7a78'),{x:-W2-.07,y:1.85,z:(ZF+ZB)/2}));
 // shelf units along the back left, as on the cover of episode 2
 const unit=(X,Z,ry,w,k)=>{const u=new THREE.Group();u.position.set(X,0,Z);u.rotation.y=ry;u.add(mesh(B(w,3.3,.05),GR,{y:1.75,z:-.2}),mesh(B(w,.95,.5),GD,{y:.47,z:.02}),mesh(B(w+.04,.06,.56),GR,{y:.97,z:.02}));for(const s of[-1,1]){u.add(mesh(B(.1,3.3,.42),GR,{x:s*(w/2-.05),y:1.75}),mesh(B(.09,2.3,.03),STR,{x:s*(w/2-.05),y:2.15,z:.225}))}
  for(let r=0;r<4;r++){u.add(mesh(B(w-.2,.04,.4),GR,{y:1.0+r*.6}));const n=Math.floor((w-.4)/.36);for(let i=0;i<n;i++){const j=(Math.floor(i/3)+r+k)%4,h=j?.46:.28;u.add(mesh(B(.29,h,.22),SM[j],{x:-(w-.4)/2+.18+i*.36,y:1.02+h/2+r*.6,z:.02}))}}g.add(u)};
 unit(-6.75,ZB+.24,0,3.1,0);unit(-3.6,ZB+.24,0,3.1,1);unit(-.45,ZB+.24,0,3.1,2);unit(-W2+.24,-2.5,PI/2,3.4,3);
 // counter in an L, till, round glass case by the door
 g.add(mesh(B(4.6,.92,.72),GD,{x:-5.0,y:.46,z:-2.55}),mesh(B(4.7,.08,.86),TOP,{x:-5.0,y:.96,z:-2.55}),mesh(B(.48,.32,.05),INK,{x:-4.3,y:1.22,z:-2.6,rx:-.2}),mesh(B(.8,.1,.4),WH,{x:-6.2,y:1.05,z:-2.5}));
 g.add(mesh(B(3.4,.8,.7),WH,{x:-W2+2.1,y:.4,z:.5}),mesh(B(3.4,.42,.7),new THREE.MeshStandardMaterial({color:'#cfe3ea',transparent:true,opacity:.35,roughness:.05}),{x:-W2+2.1,y:1.02,z:.5}));for(let i=0;i<8;i++)g.add(mesh(B(.26,.03,.36),[WH,WH,M('#fff',{map:pic(['charizard','luffy','mewtwo','ace','mew','pikaex','gengar','pika3'][i])}),WH,WH,WH],{x:-W2+.7+i*.4,y:.84,z:.52,rx:.35}));
 // staff in the shop's own shirt: two behind the counter, one at the glass case
 U.st=[[-5.7,-3.15,0],[-3.7,-3.15,.25],[-W2+1.6,-.35,.1]].map(([X,Z,r],i)=>{const p=staff(['#1c1a1d','#4b3527','#2a2224'][i]);p.position.set(X,.12,Z);p.rotation.y=r;p.scale.setScalar(1.12);g.add(p);return p});
 // neon logo on the back wall, right side
 const lt=pic('logo');g.add(mesh(new THREE.PlaneGeometry(1.75,1.95),new THREE.MeshStandardMaterial({map:lt,emissive:'#fff',emissiveMap:lt,emissiveIntensity:.75,transparent:true,alphaTest:.3}),{x:4.7,y:2.25,z:ZB+.05}));
 // 4 long wood tables, 32 white chairs
 for(let i=0;i<4;i++){const t=new THREE.Group();t.position.set(i%2?5.6:.6,0,i<2?-1.75:2.35);t.add(mesh(B(4.4,.08,1.15),TOP,{y:.76}));for(const X of[-2,2])for(const Z of[-.45,.45])t.add(mesh(B(.09,.74,.09),LEG,{x:X,y:.37,z:Z}));
  for(let j=0;j<8;j++){const s=j<4?-1:1,X=(j%4-1.5)*1.05,ch=new THREE.Group();ch.position.set(X,0,s*1.02);ch.rotation.y=s<0?0:PI;ch.add(mesh(B(.5,.05,.46),WH,{y:.46}),mesh(B(.5,.42,.04),WH,{y:.8,z:-.24}));for(const a of[-.2,.2])for(const b of[-.18,.18])ch.add(mesh(B(.035,.45,.035),WH,{x:a*1.1,y:.22,z:b*1.1}));t.add(ch);
   const n=i*8+j,p=man(['#4a8fb0','#c98f5e','#5aa06b','#b9563f','#3b3a3f','#d9a441','#7a4bb0'][n*3%7],['#2a2224','#4b3527','#1c1a1d'][n%3]);p.position.set(X,.02,s*.98);p.rotation.y=s<0?0:PI;t.add(p);U.m.push(p);
   const cm=k=>{const w=WH;return[w,w,M('#fff',{map:CT[k%CT.length]}),w,w,w]};t.add(mesh(B(.24,.012,.33),cm(n),{x:X-.15,y:.808,z:s*.3,ry:(s<0?PI:0)+(rnd(n)-.5)*.5}),mesh(B(.24,.012,.33),cm(n*3+2),{x:X+.17,y:.808,z:s*.3,ry:(s<0?PI:0)+(rnd(n+9)-.5)*.5}))}
  g.add(t);U.t.push(t)}
 // front wall: lifts away to show the inside
 const F=new THREE.Group(),cr=M('#fff',{map:lines(2048,64,'#ece4d4','#d2c7b3',44)}),bl=M('#fff',{map:lines(1024,64,'#6d7c8f','#5a687a',40)}),gl=new THREE.MeshStandardMaterial({color:'#bcd3da',transparent:true,opacity:.28,roughness:.05,metalness:.2}),sg=M('#fff',{map:pic('sign'),roughness:.4});
 F.add(mesh(B(W2*2+.3,2.9,.16),cr,{y:4.55}),mesh(B(4.4,3.1,.16),bl,{x:-W2+2.05,y:1.55}),mesh(B(4.4,3.1,.16),bl,{x:W2-2.05,y:1.55}),mesh(B(W2*2+.3,.26,.34),M('#f2b705'),{y:3.16,z:.1}),mesh(B(8.9,.1,1.3),M('#b9bcc0'),{y:3.05,z:.7}),mesh(B(6.9,1.55,.2),[BLK,BLK,BLK,BLK,sg,BLK],{y:4.72,z:.17}),mesh(B(8.0,3.0,.03),gl,{y:1.5}));
 for(const X of[-4.05,-1.05,1.05,4.05])F.add(mesh(B(.1,3.05,.14),BLK,{x:X,y:1.52}));F.add(mesh(B(8.1,.1,.14),BLK,{y:3.0}),mesh(B(8.1,.1,.14),BLK,{y:.05}),mesh(B(2.1,.08,.14),BLK,{y:2.35}),mesh(B(.05,1.3,.05),WH,{x:-.12,y:1.2,z:.12}),mesh(B(.05,1.3,.05),WH,{x:.12,y:1.2,z:.12}));
 F.position.z=ZF;g.add(F,mesh(B(W2*2+.3,.08,1.9),M('#c9c1b4'),{y:-.06,z:ZF+1}));
 const c=new THREE.Group();c.add(mesh(B(.62,.42,.4),INK,{y:2.1}),mesh(C(.16,.18,.36),INK,{y:2.1,z:.36,rx:PI/2}),mesh(C(.13,.13,.02),M('#7fb0d6',{roughness:.05}),{y:2.1,z:.55,rx:PI/2}));for(let i=0;i<3;i++){const a=i*2.094+.5,l=mesh(C(.025,.03,2.0,8),INK,{x:Math.cos(a)*.34,y:.95,z:Math.sin(a)*.34});l.rotation.set(Math.sin(a)*-.33,0,Math.cos(a)*.33);c.add(l)}const led=mesh(new THREE.SphereGeometry(.05,12,10),glow('#ff2a22',2),{x:-.2,y:2.26,z:.21});c.add(led);c.position.set(-4.2,0,3.6);c.rotation.y=2.1;
 const soft=[];for(const[X,Z,r]of[[7.6,4.4,-2.5],[-2.6,4.2,2.5]]){const s=new THREE.Group();s.add(mesh(C(.03,.03,2.8,8),INK,{y:1.4}),mesh(B(1.1,1.1,.16),INK,{y:2.9}),mesh(B(1.0,1.0,.02),glow('#fff6e0',1),{y:2.9,z:.09}));s.position.set(X,0,Z);s.rotation.y=r;g.add(s);soft.push(s)}
 // round ceiling light over the tables, as in the real room
 g.add(c);const lamps=[];for(const t of U.t){const pt=new THREE.PointLight('#ffd9a0',0,9,1.4);pt.position.set(t.position.x,3,t.position.z);g.add(pt);lamps.push(pt)}
 g.userData={...U,c,led,soft,lamps,F}};
const CT=['luffy','charizard','ace','mewtwo','pika1','gengar','mew','pikaex'].map(pic);
const S={
 box(k,e,p=''){const g=grp('box',bigbox),{b,lid,packs,cards,cam,led}=g.userData,o=p==='open',s=p==='cam',q=o?out(P(k,e[0]??.4,.7)):s?1:0;b.rotation.y=(p==='still'?-.5:-.42)+k*.045;b.position.set(s?-1.5:0,0,0);lid.rotation.x=-q*2.1;
  packs.forEach((m,i)=>{const u=o?out(P(k,(e[0]??.4)+.5+i*.05,.5)):0;m.position.y=1.42+u*(.62+(i%3)*.16)*(o?1:0);m.visible=o||s});
  cards.forEach((m,i)=>{const u=o?out(P(k,(e[1]??1.6)+i*.07,.6)):s?1:0;m.visible=u>0;const a=(i-4)*.2;m.position.set(lerp(0,Math.sin(a)*4.6,u)+(s?-1.5:0),lerp(2.6,(s?3.1:3.35)+Math.cos(a)*1.4-.55,u),lerp(0,.9+i*.03,u));m.rotation.set(-.08,0,-a*u);m.scale.setScalar(lerp(.6,s?.8:1,u));if(s)m.position.x=-1.5+Math.sin(a)*3.4});
  cam.visible=s;if(s){const u=out(P(k,e[0]??.3,.6));cam.position.set(lerp(7,3.3,u),0,2.1);cam.rotation.y=-2.15;led.visible=(k*1.6)%1<.6}
  const d=o?17:s?16.5:12.4;shoot({cam:[lerp(-.6,.6,P(k,0,8)),o?5.2:4.6,d],look:[s?.5:0,o?3.35:s?3.05:2.0,0],s:6})},
 shelf(k,e,p){const g=grp('shelf',shelfG),f=p==='fade';const ct=[0,0,0,0],a=e[0]??.3,L=[0,1,2,3].map(()=>new THREE.Color());for(let i=0;i<N;i++){const j=(Math.floor((i%20)/5)+Math.floor(i/60))%4,m=g.userData.I[j];if(ct[j]>=N/4)continue;const[X,Y,Z]=shelfAt(i),q=f?1:out(P(k,a+(i/N)*2.6,.3));Q.position.set(X,Y+BH[j]/2+(1-q)*.7,Z);Q.scale.setScalar(Math.max(.0001,q));Q.updateMatrix();m.setMatrixAt(ct[j],Q.matrix);const u=f?P(k,a+(i%20)*.07+Math.floor(i/60)*.05,.6):0;m.setColorAt(ct[j],L[j].set('#ffffff').lerp(new THREE.Color('#6b625c'),u));ct[j]++}
  g.userData.I.forEach((m,j)=>{m.count=ct[j];m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true});const u=io(P(k,0,8));shoot({cam:[lerp(-3.2,1.8,u),4.6,17.6],look:[0,3.15,0],s:7})},
 shop(k,e,p){const g=grp('shop',shopG),{t,m,c,led,soft,lamps,F,st:sf}=g.userData,a=e[0]??.4,st=p==='studio',nt=p==='night',tb=p==='tables';
  const o=tb?io(P(k,Math.max(.9,a-1.5),1.1)):1;F.visible=o<1;F.position.y=o*11;
  t.forEach((x,i)=>{x.position.y=p==='lift'?io(P(k,a+i*.16,1.0))*13:0;x.visible=x.position.y<12.5;const s=tb?out(P(k,a-.25+i*.14,.45)):1;x.scale.setScalar(Math.max(.001,s))});
  m.forEach((x,i)=>{const s=tb?out(P(k,(e[1]??99)+i*.035,.35)):1;x.visible=s>0;x.scale.setScalar(Math.max(.001,s));x.rotation.x=Math.sin(k*1.5+i*2.1)*.035;x.position.y=.02+Math.sin(k*2+i*1.3)*.008});
  sf.forEach((x,i)=>{x.rotation.x=Math.sin(k*1.7+i*2)*.03;x.position.y=.12+Math.sin(k*2.1+i)*.008});
  c.visible=st||nt;c.position.x=st?lerp(-11,-4.2,out(P(k,a,.6))):-4.2;led.visible=st?(k*1.6)%1<.6:nt&&k<a;soft.forEach((x,i)=>x.visible=st&&k>a+.2+i*.25);
  const n=nt?io(P(k,a,.6)):0,u=io(P(k,0,8));sc.environmentIntensity=lerp(.8,.3,n);lamps.forEach(q=>q.intensity=n*16);
  shoot({cam:[lerp(tb?0:2.2,tb?3.2:4.8,tb?o:u),lerp(tb?4.2:13.6,13.6,o),lerp(26,22.4,o)],look:[0,lerp(tb?3.6:2.3,2.3,o),lerp(tb?4:-.2,-.2,o)],s:11,fy:-.1})},
};
export const scene3=(n,k,e,p)=>{sc.environmentIntensity=.9;sc.children.forEach(l=>{if(l.isDirectionalLight)l.intensity=n==='shop'&&p==='night'?.34*(1-.7*io(P(k,(e||[])[0]??.4,.6))):.34});S[n](k,e||[],p)};
