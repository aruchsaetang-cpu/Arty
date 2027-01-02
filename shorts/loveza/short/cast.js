// Original chunky "toy figure" cast for the Lovely Drink short: rounded box heads, bean bodies, mitten hands, dark outline.
import * as THREE from '/nm/three/build/three.module.js';
import {RoundedBoxGeometry} from '/nm/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {THREE};
const ramp=new THREE.DataTexture(new Uint8Array([120,190,255]),3,1,THREE.RedFormat);ramp.needsUpdate=true;
export const toon=c=>new THREE.MeshToonMaterial({color:c,gradientMap:ramp});
const ink=new THREE.MeshBasicMaterial({color:'#17131c',side:THREE.BackSide});
export function part(g,c,parent,x=0,y=0,z=0,o=.022){const m=new THREE.Mesh(g,toon(c));m.position.set(x,y,z);m.castShadow=true;parent.add(m);
  if(o){g.computeBoundingBox();const s=g.boundingBox.getSize(new THREE.Vector3()),h=new THREE.Mesh(g,ink);h.scale.set(1+2*o/Math.max(s.x,.05),1+2*o/Math.max(s.y,.05),1+2*o/Math.max(s.z,.05));m.add(h)}return m}
export const box=(w,h,d,r)=>new RoundedBoxGeometry(w,h,d,5,r);
const ball=r=>new THREE.SphereGeometry(r,32,24),cap=(r,l)=>new THREE.CapsuleGeometry(r,l,8,24);
export function figure({skin,top,pants,shoe='#2b2730'}){
  const g=new THREE.Group(),body=new THREE.Group(),head=new THREE.Group();g.add(body);
  for(const s of[-1,1]){part(cap(.14,.2),pants,body,.17*s,.34,0);part(box(.3,.16,.4,.07),shoe,body,.17*s,.09,.05)}
  part(box(.74,.72,.46,.22),top,body,0,.86,0);
  head.position.set(0,1.24,0);body.add(head);part(box(.94,.82,.78,.3),skin,head,0,.4,0);
  const arms=[-1,1].map(s=>{const a=new THREE.Group();a.position.set(.42*s,1.12,0);a.rotation.z=.28*s;body.add(a);part(cap(.11,.3),top,a,0,-.2,0);part(ball(.13),skin,a,0,-.48,0);return a});
  return{g,body,head,arms}}
const eyes=(head,y=.43,z=.4)=>{for(const s of[-1,1]){part(ball(.07),'#17131c',head,.19*s,y,z,0).scale.set(1,1.35,.5);part(ball(.022),'#ffffff',head,.19*s+.025,y+.045,z+.035,0)}};
const mouth=(head,y=.2,z=.4)=>{const m=part(new THREE.TorusGeometry(.1,.022,8,24,Math.PI),'#6b2630',head,0,y,z,0);m.rotation.z=Math.PI};
export function wolf(){const f=figure({skin:'#8d94a3',top:'#23202b',pants:'#3a3f55'}),h=f.head;
  for(const s of[-1,1]){const e=part(new THREE.ConeGeometry(.19,.42,4),'#8d94a3',h,.31*s,.93,0);e.rotation.z=-.25*s;part(new THREE.ConeGeometry(.09,.24,4),'#e7a7ad',e,0,-.03,.11,0)}
  part(box(.48,.28,.34,.13),'#eceef2',h,0,.22,.44);part(ball(.085),'#17131c',h,0,.33,.62,0);mouth(h,.17,.62);
  for(const s of[-1,1]){part(box(.31,.17,.07,.06),'#111018',h,.2*s,.49,.41);part(box(.09,.022,.01,.006),'#9fd8ff',h,.2*s-.06,.52,.452,0).rotation.z=.5}
  part(box(.12,.035,.05,.01),'#111018',h,0,.52,.42,0);
  const chain=part(new THREE.TorusGeometry(.19,.028,8,32,Math.PI),'#f2c14e',f.body,0,1.2,.25,0);chain.rotation.z=Math.PI;
  part(box(.36,.2,.06,.07),'#322e3c',f.body,0,.66,.23,0);return f}
export function owner1(){const f=figure({skin:'#f3c7a2',top:'#2f6fed',pants:'#2b2f3f'}),h=f.head;eyes(h);mouth(h);
  part(box(1.0,.3,.84,.14),'#2a1c18',h,0,.8,-.02);part(box(.5,.2,.3,.09),'#2a1c18',h,.12,.92,.24).rotation.z=-.22;for(const s of[-1,1])part(box(.08,.34,.6,.04),'#2a1c18',h,.47*s,.6,-.1,0);return f}
export function owner2(){const f=figure({skin:'#f6cfae',top:'#f2659a',pants:'#f4f1ea'}),h=f.head,c='#4a261c';eyes(h);mouth(h);
  part(box(1.04,.32,.86,.15),c,h,0,.8,-.03);part(box(1.02,1.06,.28,.14),c,h,0,.3,-.38);for(const s of[-1,1]){part(box(.17,.92,.5,.08),c,h,.5*s,.33,-.08);part(ball(.075),'#ff9db8',h,.29*s,.25,.385,0).scale.z=.25}
  part(ball(.11),'#ffd24a',h,.34,.95,.28);return f}
export function bottle(){const g=new THREE.Group(),P=[[0,0],[.2,0],[.23,.04],[.23,.62],[.2,.7],[.09,.84],[.09,.9],[0,.9]].map(p=>new THREE.Vector2(...p));
  part(new THREE.LatheGeometry(P,40),'#ffb3c8',g);part(new THREE.CylinderGeometry(.105,.105,.09,32),'#e4356e',g,0,.94,0);
  const c=document.createElement('canvas');c.width=1024;c.height=256;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,1024,256);x.fillStyle='#e4356e';x.textAlign='center';for(const u of[0,512,1024]){x.font='800 66px K';x.fillText('Lovely',u,112);x.fillText('Drink',u,196)};
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const l=new THREE.Mesh(new THREE.CylinderGeometry(.234,.234,.34,48,1,true),new THREE.MeshBasicMaterial({map:t}));l.position.y=.34;l.rotation.y=Math.PI;g.add(l);return g}
