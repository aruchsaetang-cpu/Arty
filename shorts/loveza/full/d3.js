// 3D scenes on the clean studio floor. scene3(name, k seconds since cut, e event times, p parameter)
import*as THREE from'three';import{sc,shoot}from'../hook/studio.js';import{bottle}from'../hook/bottle.js';import{lip}from'./lip.js';
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,lerp=(a,b,x)=>a+(b-a)*x,FL=['straw','grape','honey','fruit','melon'];
const bounce=x=>{const n=7.5625,d=2.75;return x<1/d?n*x*x:x<2/d?n*(x-=1.5/d)*x+.75:x<2.5/d?n*(x-=2.25/d)*x+.9375:n*(x-=2.625/d)*x+.984375};
const G={};const grp=(n,f)=>{if(!G[n]){const g=new THREE.Group();f(g);sc.add(g);G[n]=g}for(const i in G)G[i].visible=i===n;return G[n]};
const add=(g,o,x,y,z,s=1)=>{o.position.set(x,y,z);o.scale.setScalar(s);g.add(o);return o};
// a bottle that can fall sideways around its bottom edge
const faller=(k)=>{const o=new THREE.Group(),b=bottle(k);b.position.x=.49;o.add(b);o.userData.b=b;return o};
const fall=(o,x,q,dir=1)=>{o.position.x=x+dir*.49;o.children[0].position.x=-dir*.49;o.rotation.z=-dir*q*Math.PI/2};
const card=()=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#c4915f';x.fillRect(0,0,512,512);for(let i=0;i<512;i+=8){x.fillStyle=i%16?'#0000000a':'#ffffff0d';x.fillRect(i,0,8,512)}for(let i=0;i<900;i++){x.fillStyle=`rgba(90,50,20,${.04+(i%5)*.01})`;x.fillRect((i*97)%512,(i*193)%512,14,2)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
const crate=g=>{const m=new THREE.MeshStandardMaterial({map:card(),roughness:.85}),mk=(w,h,d,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.castShadow=o.receiveShadow=true;o.position.set(x,y,z);g.add(o);return o};
 const W=4.5,D=3.4,H=2.5;mk(W,.08,D,0,.04,0);mk(W,H,.08,0,H/2,-D/2);mk(W,H,.08,0,H/2,D/2);mk(.08,H,D,-W/2,H/2,0);mk(.08,H,D,W/2,H/2,0);
 const flap=(w,d,x,z,ax)=>{const p=new THREE.Group(),o=new THREE.Mesh(new THREE.BoxGeometry(w,.06,d),m);o.castShadow=true;p.position.set(x,H,z);o.position.set(ax==='x'?0:-Math.sign(x)*w/2,0,ax==='x'?-Math.sign(z)*d/2:0);p.add(o);g.add(p);return p};
 g.userData={f:[flap(W,D/2,0,D/2,'x'),flap(W,D/2,0,-D/2,'x')],b:[]};for(let i=0;i<4;i++)for(let j=0;j<3;j++)g.userData.b.push(add(g,bottle(FL[(i+j)%5]),-1.6+i*1.07,.08,-1.08+j*1.08))};
const S={
 hero(k,e,p){const g=grp('hero'+p,g=>add(g,bottle(p),0,0,0));g.rotation.y=-.35+k*.16;shoot({cam:[1.35-k*.03,2.4,9.2-k*.12],look:[1.35,1.95,0],s:4})},
 line(k){const g=grp('line',g=>FL.forEach((f,i)=>add(g,bottle(f),(i-2)*1.45,0,Math.abs(i-2)*.25)));g.children.forEach((b,i)=>{const q=out(P(k,i*.09,.4));b.position.y=(1-q)*-.2;b.scale.setScalar(Math.max(.001,q))});shoot({cam:[lerp(-.7,.5,P(k,0,7)),2.9,12.2-k*.15],look:[0,2.35,0],s:6})},
 lip(k,e){const g=grp('lip',g=>{for(let i=0;i<13;i++)add(g,lip(i===0),i?-2.6+((i-1)%6)*1.12:0,0,i?-1.9-Math.floor((i-1)/6)*1.3:0)});const q=io(P(k,e[0]-.3,.8));g.children.forEach((o,i)=>{if(i)o.scale.setScalar(Math.max(.001,out(P(k,e[0]+i*.06,.3))))});g.children[0].rotation.y=-.2+k*.12;shoot({cam:[lerp(1.5,2.6,q),lerp(2.4,4.1,q),lerp(8,14.5,q)],look:[lerp(1.6,2.9,q),lerp(2,1.7,q),0],s:7})},
 // both at true scale: bottle 5.7 cm wide, lip 2 cm wide
 size(k,e){const g=grp('size',g=>{add(g,lip(),-1.5,0,.4,.35);add(g,faller('straw'),0,0,0)});const q=out(P(k,e[0],.5)),f=bounce(P(k,e[1],.75));g.children[1].position.y=(1-q)*3;fall(g.children[1],.2,f);g.children[1].visible=k>=e[0];shoot({cam:[2.6,2.3,12.6-k*.1],look:[2.6,1.75,0],s:5})},
 tip(k,e){const g=grp('tip',g=>{['grape','honey','straw','fruit'].forEach((f,i)=>add(g,faller(f),0,0,(i%2)*-.3))});const sh=Math.sin(k*17)*.03*(k<e[0]+.6);g.children.forEach((o,i)=>{const X=-3.2+i*1.3;fall(o,X,i<2?0:i===3?bounce(P(k,e[0],.7)):bounce(P(k,e[0]+.35,.75))*.985);o.position.x+=i===3?P(k,e[0]+.2,.8)*1.7:0;o.rotation.z+=sh*(i%2?1:-1)*(k<e[0])});shoot({cam:[1.3,3,15.6-k*.12],look:[1.3,2.9,0],s:7})},
 crate(k,e,p){const g=grp('crate',crate),u=g.userData,op=p==='open',q=op?io(P(k,e[0],.8)):1-io(P(k,e[0]+.3,.8));u.f[0].rotation.x=q*2.2;u.f[1].rotation.x=-q*2.2;u.b.forEach((b,i)=>{b.scale.y=.6;b.scale.x=b.scale.z=.98;b.rotation.z=op&&i%5===1?.13:0;b.visible=true});g.rotation.y=.42+k*.05;shoot({cam:[op?2.6:0,lerp(5.4,7,q),op?14.5:12.5],look:[op?2.6:0,op?1.7:2.1,0],s:6})},
 cap(k,e){const g=grp('cap',g=>add(g,bottle('straw'),0,0,0)),b=g.children[0],s=b.children[b.children.length-1],q=io(P(k,0,1.1)),d=out(P(k,e[1],.45));s.visible=k>=e[1];s.position.y=3.83+(1-d)*1.1;s.rotation.z=(1-d)*1.2;b.rotation.y=-.2;shoot({cam:[lerp(.6,.1,q),lerp(4.8,5.7,q),lerp(8,2.5,q)],look:[0,lerp(2.9,3.85,q),0],s:3})},
 many(k,e){const g=grp('many',g=>{for(let j=0;j<6;j++)for(let i=0;i<9;i++)add(g,bottle(FL[(i*2+j)%5]),(i-4)*1.12,0,-j*1.12+1)});g.children.forEach((b,i)=>{const s=b.children[b.children.length-1],t=e[0]+.2+i*.075,d=out(P(k,t,.25));s.visible=k>=t;s.position.y=3.83+(1-d)*1.4});shoot({cam:[lerp(-1.4,1.2,P(k,0,6)),7.6,10.4],look:[0,4.6,-1.6],s:8})},
 cost(k,e,p){const g=grp('cost',g=>add(g,bottle('straw'),0,0,0));g.rotation.y=-.25+k*.02;const f=p===2&&k>e[1]?1+.05*Math.sin(Math.min(1,(k-e[1])/.4)*Math.PI):1;g.scale.set(f,1,f);shoot({cam:[2.55,2.3,9.6],look:[2.55,1.9,0],s:4})},
};
export const scene3=(n,k,e,p)=>{S[n](k,e||[],p)};
export const hideAll=()=>{for(const i in G)G[i].visible=false};
