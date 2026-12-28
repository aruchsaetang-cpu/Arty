// 3D scenes: the shopping cart (the picture that keeps coming back) and the big box store. scene3(name, k seconds since cut, e event times, p parameter)
import*as THREE from'three';import{sc,shoot}from'../../loveza/hook/studio.js';
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,lerp=(a,b,x)=>a+(b-a)*x,PI=Math.PI;
const rnd=i=>{const v=Math.sin(i*127.1+11.7)*43758.5453;return v-Math.floor(v)};
const G={};const grp=(n,f)=>{if(!G[n]){const g=new THREE.Group();f(g);sc.add(g);G[n]=g}for(const i in G)G[i].visible=i===n;return G[n]};
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.6,...o});
const mesh=(g,m,o={})=>{const h=new THREE.Mesh(g,m);h.castShadow=h.receiveShadow=true;h.position.set(o.x||0,o.y||0,o.z||0);h.rotation.set(o.rx||0,o.ry||0,o.rz||0);return h};
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const B=(w,h,d)=>new THREE.BoxGeometry(w,h,d),C=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n),V=(x,y,z)=>new THREE.Vector3(x,y,z);
const STEEL=M('#c9ced2',{metalness:.85,roughness:.28}),RED=M('#d8262c',{roughness:.35}),DK=M('#33302f',{roughness:.7});
const rod=(a,b,r,m=STEEL)=>{const d=b.clone().sub(a),h=mesh(C(r,r,d.length(),8),m);h.position.copy(a).addScaledVector(d,.5);h.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());return h};
// printed pack: big word on a colour, made for this video (no real brand)
const pack=(w,h,c,s,z=.34,c2='#fff')=>tex(Math.round(w*300),Math.round(h*300),x=>{const W=x.canvas.width,H=x.canvas.height;x.fillStyle=c;x.fillRect(0,0,W,H);x.fillStyle=c2;x.beginPath();x.ellipse(W/2,H*.48,W*.43,H*.27,-.12,0,7);x.fill();x.fillStyle=c2==='#fff'?c:'#fff';x.font=`800 ${H*z}px K`;x.textAlign='center';const m=x.measureText(s).width;if(m>W*.78)x.font=`800 ${H*z*W*.78/m}px K`;x.fillText(s,W/2,H*.6);x.fillStyle='#ffffff55';x.fillRect(W*.04,0,W*.03,H)});
const pbox=(w,h,d,c,s,z,c2)=>{const f=M('#fff',{map:pack(w,h,c,s,z,c2),roughness:.4}),e=M(c,{roughness:.45});return mesh(B(w,h,d),[e,e,e,e,f,f])};
const bag=(w,h,d,c,s)=>{const g=new THREE.Group(),b=pbox(w,h,d,c,s);const p=b.geometry.attributes.position;b.geometry=new THREE.BoxGeometry(w,h,d,8,8,4);const q=b.geometry.attributes.position;for(let i=0;i<q.count;i++){const X=q.getX(i)/w*2,Y=q.getY(i)/h*2;q.setZ(i,q.getZ(i)*(1.15-.45*Y*Y-.12*X*X));q.setX(i,q.getX(i)*(1-.05*Y*Y))}b.geometry.computeVertexNormals();g.add(b);return g};
const bottle=(c,cap,s=1)=>{const g=new THREE.Group();g.add(mesh(new THREE.LatheGeometry([[0,0],[.15,0],[.16,.03],[.16,.62],[.13,.74],[.06,.86],[.06,1]].map(([a,b])=>new THREE.Vector2(a,b)),24),M(c,{roughness:.18})),mesh(C(.075,.075,.12),M(cap),{y:1.02}),mesh(C(.163,.163,.3),M('#f8e9c0'),{y:.34}));g.scale.setScalar(s);return g};
const roll=()=>{const g=new THREE.Group();for(let i=0;i<8;i++)g.add(mesh(C(.19,.19,.36),M('#fbfaf7',{roughness:.95}),{x:(i%4-1.5)*.39,y:Math.floor(i/4)*.37}));const w=mesh(B(1.62,.8,.42),new THREE.MeshPhysicalMaterial({color:'#dff0ff',transparent:true,opacity:.28,roughness:.1}),{y:.18});g.add(w,mesh(B(1.0,.42,.44),M('#fff',{map:pack(1,.42,'#2f7fc4','ทิชชู่',.55)}),{y:.18}));return g};
const eggs=()=>{const g=new THREE.Group();g.add(mesh(B(1.05,.13,.72),M('#b9a48c',{roughness:.95})));const s=new THREE.SphereGeometry(.088,16,12);for(let i=0;i<24;i++){const e=mesh(s,M('#d9a06f',{roughness:.5}),{x:(i%6-2.5)*.168,y:.12,z:(Math.floor(i/6)-1.5)*.168});e.scale.y=1.25;g.add(e)}return g};
const fish=()=>{const g=new THREE.Group(),b=mesh(new THREE.SphereGeometry(.5,28,18),M('#9fb0ba',{metalness:.35,roughness:.3}));b.scale.set(1,.34,.2);const t=new THREE.Shape();t.moveTo(0,0);t.lineTo(.34,.26);t.lineTo(.26,0);t.lineTo(.34,-.26);t.closePath();g.add(b,mesh(new THREE.ExtrudeGeometry(t,{depth:.03,bevelEnabled:false}),M('#7f929d',{metalness:.3,roughness:.4}),{x:.44,z:-.015}),mesh(new THREE.SphereGeometry(.035,10,8),M('#111'),{x:-.36,y:.05,z:.075}));return g};
const mango=()=>{const m=mesh(new THREE.SphereGeometry(.2,24,16),M('#f2b52c',{roughness:.45}));m.scale.set(1.35,.95,.9);return m};
const greens=()=>{const g=new THREE.Group();for(let i=0;i<9;i++){const a=i*.7,l=mesh(new THREE.SphereGeometry(.2,12,8),M(i%2?'#4f9a3f':'#6db54e',{roughness:.7}),{x:Math.cos(a)*.13,y:.55+rnd(i)*.15,z:Math.sin(a)*.13});l.scale.set(.75,1.3,.35);l.rotation.y=a;g.add(l,rod(V(0,0,0),V(Math.cos(a)*.1,.45,Math.sin(a)*.1),.022,M('#c9e0a4')))}return g};
const snack=(c,s)=>bag(.56,.76,.24,c,s);
// name: [maker, x, y, z, rotation y, rotation z, class]  class h = heavy, t = today, b = bulk/value, f = fresh, s = small leftovers
const GOODS=[[()=>bag(1.0,1.35,.5,'#e8a72c','ข้าวสาร'),-.78,2.55,-.28,.12,.05,'b'],[()=>bag(.92,1.2,.46,'#2563b8','ผงซักฟอก'),.12,2.5,-.36,-.1,-.06,'b'],[roll,.5,3.12,.1,.18,.06,'h'],[()=>pbox(1.15,.86,.5,'#f07ba0','ผ้าอ้อม',.36),-.62,3.42,-.1,.15,-.08,'h'],[()=>pbox(.62,.82,.34,'#7a4bb0','น้ำยาซักผ้า',.3),1.05,2.42,-.05,-.3,.05,'h'],[()=>bottle('#7a2f12','#d8262c',1.05),-.98,1.72,.42,0,.05,'b'],[()=>bottle('#7a2f12','#d8262c',1.05),-.6,1.7,.5,0,-.04,'b'],[()=>bottle('#7a2f12','#d8262c',1.05),-.22,1.72,.46,0,.03,'b'],
 [eggs,.62,2.42,.5,.1,.04,'t'],[greens,1.08,1.75,.42,0,-.12,'t'],[()=>bottle('#f6f3ec','#3f8fd2',.95),.2,1.7,.55,0,.04,'t'],[()=>snack('#e4572e','ขนม'),-.15,3.35,.42,-.12,.2,'s'],[()=>snack('#3aa55a','ขนม'),.98,3.2,.42,.2,-.25,'s'],
 [fish,-.35,2.35,.35,.1,.16,'f'],[fish,-.2,2.6,.1,-.15,.05,'f'],[mango,.62,2.3,.42,0,.2,'f'],[mango,.9,2.36,.12,.5,-.2,'f'],[mango,.45,2.42,.02,1,.1,'f'],[greens,-.95,1.85,.1,.4,.15,'f'],[()=>pbox(.78,.24,.5,'#d9767e','หมู',.7),.1,2.05,.25,.2,.1,'f']];
const frame=g=>{const T=[[-1.55,3.0,-.86],[1.55,3.12,-.86],[1.55,3.12,.86],[-1.55,3.0,.86]].map(a=>V(...a)),D=[[-1.2,1.62,-.62],[1.22,1.62,-.62],[1.22,1.62,.62],[-1.2,1.62,.62]].map(a=>V(...a));
 for(let i=0;i<4;i++){const j=(i+1)%4,n=i%2?9:17;g.add(rod(T[i],T[j],.038),rod(D[i],D[j],.03),rod(T[i],D[i],.032));for(let a=1;a<n;a++)g.add(rod(T[i].clone().lerp(T[j],a/n),D[i].clone().lerp(D[j],a/n),.0115));for(const h of[.28,.56,.8])g.add(rod(T[i].clone().lerp(D[i],h),T[j].clone().lerp(D[j],h),.013))}
 for(let a=1;a<11;a++)g.add(rod(D[0].clone().lerp(D[1],a/11),D[3].clone().lerp(D[2],a/11),.012));
 for(const z of[-.62,.62]){g.add(rod(V(1.35,3.1,z*1.3),V(1.95,3.5,z*1.3),.045),rod(V(1.3,1.62,z),V(1.45,.62,z),.045),rod(V(1.45,.62,z),V(-1.35,.5,z*.9),.045),rod(V(-1.2,1.62,z*.95),V(-1.0,.53,z*.92),.035));for(const X of[1.3,-1.2]){g.add(mesh(C(.2,.2,.1,28),DK,{x:X,y:.21,z:z*1.02,rx:PI/2}),mesh(C(.09,.09,.115,20),STEEL,{x:X,y:.21,z:z*1.02,rx:PI/2}),rod(V(X,.21,z*1.02),V(X,.55,z*1.02),.035))}}
 g.add(rod(V(1.95,3.5,-.9),V(1.95,3.5,.9),.075,RED));g.add(mesh(B(.05,.42,.9),RED,{x:-1.52,y:2.55,z:0,rz:.24}))};
const cart=g=>{const f=new THREE.Group();frame(f);g.add(f);g.userData.it=GOODS.map(([mk,x,y,z,ry,rz,c],i)=>{const o=mk();o.position.set(x,y,z);o.rotation.set(0,ry,rz);o.userData={c,i,p:o.position.clone()};g.add(o);return o})};
// amount visible of each class: fn(class,i) -> [0..1 presence, lift]
const put=(g,fn)=>g.userData.it.forEach(o=>{const{c,i,p}=o.userData,[a,l=0,sx=0]=fn(c,i);o.visible=a>.001;o.scale.setScalar(1);o.position.set(p.x+sx,p.y+l,p.z)});
const IN={full:'hbts',nh:'bts',nt:'bs',nb:'s',few:'s',fresh:'fs'};
const W=(x,t='')=>tex(1024,512,c=>{c.fillStyle='#e8e4dd';c.fillRect(0,0,1024,512)});
const store=g=>{const wall=M('#f1ede6',{roughness:.8}),roof=M('#b9b2a9',{roughness:.8}),band=M('#5aa646',{roughness:.5});g.add(mesh(B(12,3.4,7),wall,{y:1.7}),mesh(B(12.3,.3,7.3),roof,{y:3.5}),mesh(B(12.1,.7,.2),band,{y:2.95,z:3.55}));for(let i=0;i<4;i++)g.add(mesh(B(1.2,.45,.9),roof,{x:-4+i*2.6,y:3.85,z:-1}));
 g.add(mesh(B(4.4,1.15,.2),RED,{y:4.2,z:3.3}),mesh(new THREE.PlaneGeometry(4.2,1.02),new THREE.MeshStandardMaterial({map:tex(840,204,x=>{x.fillStyle='#d8262c';x.fillRect(0,0,840,204);x.fillStyle='#fff';x.font='800 140px K';x.textAlign='center';x.fillText('ห้างใหญ่',420,152)}),roughness:.5}),{y:4.2,z:3.42}));
 const w=[];for(let i=0;i<10;i++){const m=new THREE.MeshStandardMaterial({color:'#ffe6a0',emissive:'#ffcf66',emissiveIntensity:.75});g.add(mesh(B(.98,1.75,.08),m,{x:-5.05+i*1.12,y:1.35,z:3.54}));w.push(m)}
 const cars=[];for(let i=0;i<24;i++){const c=new THREE.Group(),m=M(['#e4576b','#4a8fb0','#f4f1ec','#33383c','#e2a13e','#9aa5ab'][i%6],{roughness:.3,metalness:.2});c.add(mesh(B(.62,.26,1.25),m,{y:.26}),mesh(B(.54,.22,.66),M('#2f3b42',{roughness:.15}),{y:.48,z:-.05}));for(const X of[-.3,.3])for(const Z of[-.4,.4])c.add(mesh(C(.13,.13,.08,14),DK,{x:X,y:.13,z:Z,rz:PI/2}));c.position.set((i%12-5.5)*1.05,0,6.3+Math.floor(i/12)*2.3);g.add(c);cars.push(c)}
 for(let r=0;r<2;r++)for(let i=0;i<13;i++)g.add(mesh(B(.05,.012,1.7),M('#fff'),{x:(i-6)*1.05,y:.006,z:6.3+r*2.3}));g.userData={w,cars}};
const lit=(g,f,cars=24)=>{g.userData.w.forEach((m,i)=>{const a=f(i);m.emissiveIntensity=.75*a;m.color.set('#4a4a4e').lerp(new THREE.Color('#ffe6a0'),a)});g.userData.cars.forEach((c,i)=>c.visible=rnd(i*5)<cars/24)};
const shopM=(c,s)=>{const g=new THREE.Group();g.add(mesh(B(1.7,1.25,1.3),M('#f6efe4'),{y:.62}),mesh(B(1.9,.12,.7),M(c),{y:1.2,z:.85,rx:.25}),mesh(B(.95,.75,.06),M('#ffe6a0',{emissive:'#ffcf66',emissiveIntensity:.5}),{x:-.25,y:.55,z:.66}),mesh(B(.36,.85,.06),M('#8f6242'),{x:.55,y:.43,z:.66}));if(s)g.add(mesh(new THREE.PlaneGeometry(1.5,.4),new THREE.MeshStandardMaterial({map:tex(450,120,x=>{x.fillStyle=c;x.fillRect(0,0,450,120);x.fillStyle='#fff';x.font='800 84px K';x.textAlign='center';x.fillText(s,225,90)})}),{y:1.55,z:.7}));return g};
const cs=(k,side,o={})=>shoot({cam:[side,5.2,12.4-Math.min(k,8)*.09],look:[side,2.55,0],s:4.5,...o});
const S={
 cart(k,e,p='full',I){const g=grp('cart',cart),[m,s]=p.split(':'),side=s==='l'?2.1:s==='r'?-2.1:0;g.rotation.y=-.42+k*.05;g.scale.setScalar(1);
  if(m==='fill')put(g,(c,i)=>{if(!IN.full.includes(c))return[0];const j=c==='s'?1:0,t=(e[j]??e[0]??.2)+(j?0:i*.13),q=out(P(k,t,.38));return[q>0?1:0,(1-q)*3]});
  else if(m==='heavy')put(g,(c,i)=>c==='h'?((q)=>[q<1?1:0,q*5.5])(P(k,(e[0]??1)+(i%3)*.16,.55)**2):[IN.full.includes(c)?1:0]);
  else if(m==='today')put(g,(c,i)=>c==='t'?((q)=>[q<1?1:0,q*5.5])(P(k,(e[0]??1)+(i%3)*.16,.55)**2):[IN.nh.includes(c)?1:0]);
  else if(m==='bulk')put(g,(c,i)=>c==='b'?((q)=>[q<1?1:0,q*5.5])(P(k,(e[0]??1)+(i%4)*.16,.55)**2):[IN.nt.includes(c)?1:0]);
  else if(m==='refill')put(g,(c,i)=>c==='f'||c==='t'?((q)=>[q>0?1:0,(1-q)*3])(out(P(k,(e[0]??.3)+(i%11)*.15,.38))):[c==='s'?1:0]);
  else if(m==='all')put(g,(c,i)=>c==='s'?[1]:((j)=>{const q=P(k,(e[j]??9)+(i%3)*.12,.5)**2;return c==='f'?[1]:[q<1?1:0,q*5.5]})({h:0,t:1,b:2}[c]));
  else if(m==='shrink'){put(g,c=>[IN.full.includes(c)?1:0]);g.scale.setScalar(lerp(1,.42,io(P(k,e[0]??.6,1.1))))}
  else put(g,c=>[IN[m].includes(c)?1:0]);
  cs(k,side)},
 two(k,e){const g=grp('two',g=>{const a=new THREE.Group(),b=new THREE.Group();cart(a);cart(b);a.position.x=-2.7;b.position.x=2.7;g.add(a,b);put(a,c=>[IN.full.includes(c)?1:0]);put(b,c=>[c==='s'?1:0]);g.userData={a,b}});const{a,b}=g.userData;a.rotation.y=b.rotation.y=-.42+k*.05;b.visible=k>=(e[0]??0);shoot({cam:[0,5.4,16.4-k*.08],look:[0,2,0],s:7})},
 store(k,e,p=''){const g=grp('store',g=>{const m=new THREE.Group();store(m);const a=shopM('#c98f5e','โชห่วย'),b=shopM('#5aa06b','ตลาด'),c=shopM('#e2a13e','ร้านป้า');a.position.set(-9,0,5);b.position.set(-9.3,0,8);c.position.set(9.2,0,6.4);g.add(m,a,b,c);g.userData.m=m;g.userData.w=m.userData.w;g.userData.cars=m.userData.cars});const m=g.userData.m;
  m.scale.y=p==='rise'?Math.max(.002,out(P(k,e[0]??.6,1.1))):1;m.visible=m.scale.y>.003;const d=e[0]??.6;
  if(p==='rise')lit(g,()=>io(P(k,d+1.2,.4)),24*P(k,d+1.4,1.4));else if(p==='dark')lit(g,i=>1-P(k,d+i*.16,.1),24*(1-P(k,d,1.8)));else if(p==='half')lit(g,i=>i<5?1:1-P(k,d+(i-5)*.12,.1),8);else if(p==='few')lit(g,()=>1,5);else lit(g,()=>1,24);
  const q=io(P(k,0,7));shoot({cam:[lerp(-5,3.5,q),8.4,25],look:[0,1.9,1.5],s:13,c:[0,0,3]})},
};
export const scene3=(n,k,e,p)=>S[n](k,e||[],p);
