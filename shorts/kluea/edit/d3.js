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
const PRN=['pk_front','st30','st37','st38'],BW=[.47,.42,.42,.42],BH=[.42,.7,.7,.7];
const bigbox=g=>{const f=M('#fff',{map:pic('pk_front'),roughness:.35}),s=M('#fff',{map:pic('pk_side'),roughness:.35}),pl=M('#3a57b8'),b=new THREE.Group();
 b.add(mesh(B(2.9,.06,1.3),pl,{y:.03}),mesh(B(2.9,2.6,.05),f,{y:1.3,z:.63}),mesh(B(2.9,2.6,.05),f,{y:1.3,z:-.63}),mesh(B(.05,2.6,1.22),s,{x:-1.43,y:1.3}),mesh(B(.05,2.6,1.22),s,{x:1.43,y:1.3}));
 const lid=new THREE.Group();lid.position.set(0,2.6,-.65);lid.add(mesh(B(2.9,.06,1.3),pl,{y:.03,z:.65}));b.add(lid);
 const packs=[],PK=M('#fff',{map:pic('pk_pack'),roughness:.25,metalness:.15}),KB=['charizard','back','energy'].map(n=>{const t=pic(n);return M('#fff',{map:t,roughness:.3,transparent:true,alphaTest:.5})});for(let i=0;i<10;i++){const c=COL[(i+1)%4],m=mesh(B(.95,1.35,.09),[c,c,c,c].map(q=>M(q)).concat([PK,M(c)]),{x:i%2?.68:-.68,y:1.9,z:-.45+Math.floor(i/2)*.22});b.add(m);packs.push(m)}
 const cards=[];for(let i=0;i<9;i++){const c=['#6b6460','#8b8580','#4a8fb0','#8b8580','#e0a400','#6b6460','#5aa06b','#8b8580','#6b6460'][i],m=mesh(new THREE.PlaneGeometry(.86,1.2),KB[i===4?0:i%3===1?2:1]);g.add(m);cards.push(m)}
 // camera on a tripod
 const cam=new THREE.Group();cam.add(mesh(B(.9,.62,.55),INK,{y:2.6}),mesh(C(.23,.26,.5),INK,{y:2.6,z:.5,rx:PI/2}),mesh(C(.18,.18,.03),M('#7fb0d6',{roughness:.05,metalness:.4}),{y:2.6,z:.76,rx:PI/2}),mesh(B(.3,.16,.3),INK,{y:2.98}));for(let i=0;i<3;i++){const a=i*2.094+.5,l=mesh(C(.035,.045,2.5,10),INK,{x:Math.cos(a)*.42,y:1.16,z:Math.sin(a)*.42});l.rotation.set(Math.sin(a)*-.33,0,Math.cos(a)*.33);cam.add(l)}
 const led=mesh(new THREE.SphereGeometry(.06,16,12),new THREE.MeshStandardMaterial({color:'#ff2a22',emissive:'#ff1a10',emissiveIntensity:2}),{x:-.3,y:2.8,z:.29});cam.add(led);g.add(b,cam);g.userData={b,lid,packs,cards,cam,led}};
const N=300,Q=new THREE.Object3D(),shelfAt=i=>{const r=Math.floor(i/60),c=i%20,d=Math.floor(i/20)%3;return[(c-9.5)*.5,.12+r*.92,.42-d*.34]};
const shelfG=g=>{for(let r=0;r<6;r++)g.add(mesh(B(10.5,.07,1.25),WOOD,{y:.05+r*.92}));for(const X of[-5.28,-1.75,1.75,5.28])g.add(mesh(B(.07,4.7,1.25),WD2,{x:X,y:2.36}));g.add(mesh(B(10.6,4.7,.05),M('#efe4d8'),{y:2.36,z:-.66}));
 const t=PRN.map(n=>M('#fff',{map:pic(n),roughness:.4})),I=t.map((f,j)=>{const s=M(COL[j]),m=new THREE.InstancedMesh(B(BW[j],BH[j],.3),[s,s,s,s,f,s],N/4);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;g.add(m);return m});g.userData.I=I};
const man=(c,h)=>{const g=new THREE.Group();g.add(mesh(new THREE.CapsuleGeometry(.2,.42,6,16),M(c),{y:.78}),mesh(new THREE.SphereGeometry(.17,20,16),M('#e8bb95'),{y:1.32}),mesh(new THREE.SphereGeometry(.18,20,12,0,7,0,1.5),M(h),{y:1.35}));for(const s of[-1,1])g.add(mesh(new THREE.CapsuleGeometry(.055,.3,4,8),M(c),{x:s*.2,y:.86,z:.2,rx:-1.1}));return g};
const shopG=g=>{const U={t:[],m:[]},SM=PRN.map((n,j)=>{const c=M(COL[j]);return[c,c,c,c,M('#fff',{map:pic(n),roughness:.4}),c]});g.add(mesh(B(13.4,.1,9.6),M('#e6d3b8'),{y:-.05}),mesh(B(13.4,3.4,.12),M('#f6efe4'),{y:1.7,z:-4.75}),mesh(B(.12,3.4,9.6),M('#efe4d8'),{x:-6.65,y:1.7}));
 for(let r=0;r<4;r++){g.add(mesh(B(8,.06,.5),WD2,{x:-1.6,y:.5+r*.68,z:-4.4}));for(let i=0;i<20;i++){const j=(Math.floor(i/5)+r)%4,h=j?.54:.34;g.add(mesh(B(.33,h,.24),SM[j],{x:-5.35+i*.395,y:.53+h/2+r*.68,z:-4.4}))}}
 g.add(mesh(B(2.7,1.05,.8),WD2,{x:4.6,y:.52,z:-3.3}),mesh(B(2.8,.07,.9),WOOD,{x:4.6,y:1.08,z:-3.3}),mesh(B(.45,.3,.35),INK,{x:4.2,y:1.26,z:-3.3}));
 for(let i=0;i<4;i++){const t=new THREE.Group();t.position.set(i%2?3.1:-3.1,0,i<2?-1.35:2.5);t.add(mesh(B(4.4,.08,1.15),WOOD,{y:.76}));for(const X of[-2,2])for(const Z of[-.45,.45])t.add(mesh(B(.08,.74,.08),WD2,{x:X,y:.37,z:Z}));
  for(let j=0;j<8;j++){const s=j<4?-1:1,X=(j%4-1.5)*1.05,ch=new THREE.Group();ch.position.set(X,0,s*1.02);ch.rotation.y=s<0?0:PI;ch.add(mesh(B(.5,.06,.46),M('#c23a33'),{y:.46}),mesh(B(.5,.5,.05),M('#c23a33'),{y:.76,z:-.22}));for(const a of[-.2,.2])for(const b of[-.18,.18])ch.add(mesh(B(.04,.45,.04),INK,{x:a,y:.22,z:b}));t.add(ch);
   const n=i*8+j,p=man(['#4a8fb0','#c98f5e','#5aa06b','#b9563f','#6b6460','#d9a441','#7a4bb0'][n*3%7],['#2a2224','#4b3527','#1c1a1d'][n%3]);p.position.set(X,.02,s*.98);p.rotation.y=s<0?0:PI;t.add(p);U.m.push(p);
   t.add(mesh(B(.17,.012,.24),M(['#fff','#f2c14e','#7fb0d6'][n%3]),{x:X-.1,y:.808,z:s*.3,ry:(rnd(n)-.5)*.5}),mesh(B(.17,.012,.24),M(COL[n%4]),{x:X+.14,y:.808,z:s*.3,ry:(rnd(n+9)-.5)*.5}))}
  g.add(t);U.t.push(t)}
 const c=new THREE.Group();c.add(mesh(B(.62,.42,.4),INK,{y:2.1}),mesh(C(.16,.18,.36),INK,{y:2.1,z:.36,rx:PI/2}),mesh(C(.13,.13,.02),M('#7fb0d6',{roughness:.05}),{y:2.1,z:.55,rx:PI/2}));for(let i=0;i<3;i++){const a=i*2.094+.5,l=mesh(C(.025,.03,2.0,8),INK,{x:Math.cos(a)*.34,y:.95,z:Math.sin(a)*.34});l.rotation.set(Math.sin(a)*-.33,0,Math.cos(a)*.33);c.add(l)}const led=mesh(new THREE.SphereGeometry(.05,12,10),new THREE.MeshStandardMaterial({color:'#ff2a22',emissive:'#ff1a10',emissiveIntensity:2}),{x:-.2,y:2.26,z:.21});c.add(led);c.position.set(-5.4,0,4.3);c.rotation.y=2.25;
 const soft=[];for(const[X,Z,r]of[[5.7,4.2,-2.3],[-6,-.2,1.7]]){const s=new THREE.Group();s.add(mesh(C(.03,.03,2.8,8),INK,{y:1.4}),mesh(B(1.1,1.1,.16),INK,{y:2.9}),mesh(B(1.0,1.0,.02),new THREE.MeshStandardMaterial({color:'#fff',emissive:'#fff6e0',emissiveIntensity:1}),{y:2.9,z:.09}));s.position.set(X,0,Z);s.rotation.y=r;g.add(s);soft.push(s)}
 g.add(c);const lamps=[];for(const t of U.t){const l=mesh(C(.12,.4,.28,20),INK,{x:t.position.x,y:3.3,z:t.position.z}),b=mesh(new THREE.SphereGeometry(.13,14,10),new THREE.MeshStandardMaterial({color:'#ffe6a0',emissive:'#ffcf66',emissiveIntensity:1.6}),{x:t.position.x,y:3.17,z:t.position.z}),pt=new THREE.PointLight('#ffd089',0,9,1.4);pt.position.set(t.position.x,3,t.position.z);g.add(l,b,pt);lamps.push([l,b,pt])}
 g.userData={...U,c,led,soft,lamps}};
const S={
 box(k,e,p=''){const g=grp('box',bigbox),{b,lid,packs,cards,cam,led}=g.userData,o=p==='open',s=p==='cam',q=o?out(P(k,e[0]??.4,.7)):s?1:0;b.rotation.y=(p==='still'?-.5:-.42)+k*.045;b.position.set(s?-1.5:0,0,0);lid.rotation.x=-q*2.1;
  packs.forEach((m,i)=>{const u=o?out(P(k,(e[0]??.4)+.5+i*.05,.5)):0;m.position.y=1.42+u*(.62+(i%3)*.16)*(o?1:0);m.visible=o||s});
  cards.forEach((m,i)=>{const u=o?out(P(k,(e[1]??1.6)+i*.07,.6)):s?1:0;m.visible=u>0;const a=(i-4)*.2;m.position.set(lerp(0,Math.sin(a)*4.6,u)+(s?-1.5:0),lerp(2.6,(s?3.1:3.35)+Math.cos(a)*1.4-.55,u),lerp(0,.9+i*.03,u));m.rotation.set(-.08,0,-a*u);m.scale.setScalar(lerp(.6,s?.8:1,u));if(s)m.position.x=-1.5+Math.sin(a)*3.4});
  cam.visible=s;if(s){const u=out(P(k,e[0]??.3,.6));cam.position.set(lerp(7,3.3,u),0,2.1);cam.rotation.y=-2.15;led.visible=(k*1.6)%1<.6}
  const d=o?17:s?16.5:12.4;shoot({cam:[lerp(-.6,.6,P(k,0,8)),o?5.2:4.6,d],look:[s?.5:0,o?3.35:s?3.05:2.0,0],s:6})},
 shelf(k,e,p){const g=grp('shelf',shelfG),f=p==='fade';const ct=[0,0,0,0],a=e[0]??.3,L=[0,1,2,3].map(()=>new THREE.Color());for(let i=0;i<N;i++){const j=(Math.floor((i%20)/5)+Math.floor(i/60))%4,m=g.userData.I[j];if(ct[j]>=N/4)continue;const[X,Y,Z]=shelfAt(i),q=f?1:out(P(k,a+(i/N)*2.6,.3));Q.position.set(X,Y+BH[j]/2+(1-q)*.7,Z);Q.scale.setScalar(Math.max(.0001,q));Q.updateMatrix();m.setMatrixAt(ct[j],Q.matrix);const u=f?P(k,a+(i%20)*.07+Math.floor(i/60)*.05,.6):0;m.setColorAt(ct[j],L[j].set('#ffffff').lerp(new THREE.Color('#6b625c'),u));ct[j]++}
  g.userData.I.forEach((m,j)=>{m.count=ct[j];m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true});const u=io(P(k,0,8));shoot({cam:[lerp(-3.2,1.8,u),4.6,17.6],look:[0,3.15,0],s:7})},
 shop(k,e,p){const g=grp('shop',shopG),{t,m,c,led,soft,lamps}=g.userData,a=e[0]??.4,st=p==='studio',nt=p==='night';
  t.forEach((x,i)=>{x.position.y=p==='lift'?io(P(k,a+i*.16,1.0))*12:0;x.visible=x.position.y<11.5;const s=p==='tables'?out(P(k,a+i*.16,.45)):1;x.scale.setScalar(Math.max(.001,s))});
  m.forEach((x,i)=>{const s=p==='tables'?out(P(k,(e[1]??99)+i*.035,.35)):1;x.visible=s>0;x.scale.setScalar(Math.max(.001,s));x.rotation.x=Math.sin(k*1.5+i*2.1)*.035;x.position.y=.02+Math.sin(k*2+i*1.3)*.008});
  c.visible=st||nt;if(st)c.position.x=lerp(-10,-5.4,out(P(k,a,.6)));else c.position.x=-5.4;led.visible=st?(k*1.6)%1<.6:nt&&k<a;soft.forEach((x,i)=>x.visible=st&&k>a+.2+i*.25);
  const n=nt?io(P(k,a,.6)):0;sc.environmentIntensity=lerp(.9,.34,n);lamps.forEach(([l,b,q])=>{l.visible=b.visible=nt;q.intensity=n*16});const u=io(P(k,0,8));shoot({cam:[lerp(4.2,7.4,u),12.4,19.4],look:[0,2.35,-.3],s:10,fy:-.1})},
};
export const scene3=(n,k,e,p)=>{sc.environmentIntensity=.9;sc.children.forEach(l=>{if(l.isDirectionalLight)l.intensity=n==='shop'&&p==='night'?.34*(1-.7*io(P(k,(e||[])[0]??.4,.6))):.34});S[n](k,e||[],p)};
