// Clean product studio: transparent canvas over a flat CSS backdrop, floor only catches shadows.
import * as THREE from 'three';
export const R=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),alpha:true,antialias:true,preserveDrawingBuffer:true});
R.setSize(1920,1080,false);R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.0;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.localClippingEnabled=true;
const env=new THREE.Scene();env.background=new THREE.Color(0xe2e2e4);
const box=(i,x,y,z,w,h)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(i,i,i),side:2}));m.position.set(x,y,z);m.lookAt(0,1,0);env.add(m)};
box(5,-5,3,4,2.2,5);box(3,5.5,2.5,3,1.4,5);box(2.5,0,7,0,6,6);box(.25,0,1,-7,12,5);box(.3,8,0,-2,3,8);box(.3,-8,0,-2,3,8);
export const sc=new THREE.Scene();sc.environment=new THREE.PMREMGenerator(R).fromScene(env,.015).texture;sc.environmentIntensity=.9;
export const cam=new THREE.PerspectiveCamera(28,16/9,.05,120);
const L=[],T=new THREE.Object3D();sc.add(T);
for(let i=0;i<4;i++){const l=new THREE.DirectionalLight('#fffaf4',.34);l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0012;l.shadow.normalBias=.004;l.shadow.radius=9;l.target=T;sc.add(l);L.push(l)}
const floor=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.ShadowMaterial({opacity:.26,color:'#2a1c22'}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;sc.add(floor);
export function shoot(o){const c=o.c||[0,1.5,0],s=o.s||5;T.position.set(...c);L.forEach((l,i)=>{l.position.set(c[0]-4.4+[0,1.1,.2,-.9][i],c[1]+8+[0,-.6,1,.3][i],c[2]+5+[0,.5,-1,1][i]);const k=l.shadow.camera;k.left=k.bottom=-s;k.right=k.top=s;k.near=.5;k.far=30+s;k.updateProjectionMatrix()});
 floor.position.y=o.fy||0;floor.visible=o.floor!==0;floor.material.opacity=o.sh||.24;cam.position.set(...o.cam);cam.up.set(0,1,0);cam.fov=o.fov||28;cam.updateProjectionMatrix();cam.lookAt(...o.look);if(o.roll)cam.rotateZ(o.roll);R.render(sc,cam)}
