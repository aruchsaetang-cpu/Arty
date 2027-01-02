// Lovely Drink bottle, measured from photos of the real product. 1 unit = bottle width, height 3.82.
import * as THREE from 'three';
export const FL={
 straw:{line:'#ea8fa8',txt:'#d9566f',bg:'#fcf1f4',liq:'#d01530',cap:'#f0567e',n:['STRAW','BERRY'],th:'กลิ่นสตรอว์เบอร์รี่',sky:['#f6b9da','#efc4e4','#f7d9e6'],ic:'straw'},
 grape:{line:'#ab93c8',txt:'#7f6ba5',bg:'#f5f4fb',liq:'#5a1650',cap:'#a63cb5',n:['KYOHO','GRAPE'],th:'กลิ่นองุ่นเคียวโฮ',sky:['#cdbbe6','#d9cbee','#ece4f6'],ic:'grape'},
 honey:{line:'#e2c34e',txt:'#d8b13c',bg:'#fbf9f0',liq:'#c4a90f',cap:'#f7d80c',n:['HONEY','LEMON'],th:'กลิ่นน้ำผึ้งเลมอน',sky:['#cfe3ee','#dfe9e6','#f3eecb'],ic:'lemon'},
 fruit:{line:'#f2937c',txt:'#e25a43',bg:'#fcf2ef',liq:'#ee6d0a',cap:'#e3121b',n:['FRUITY','POP'],th:'กลิ่นผลไม้รวม',sky:['#d3e6ea','#eee9d4','#f8dfae'],ic:'pine'},
 melon:{line:'#dc5078',txt:'#c92f5a',bg:'#fcf0f3',liq:'#dd1a1c',cap:'#74d313',n:['WATER','MELON'],th:'กลิ่นแตงโม',sky:['#a9d6ef','#c5e0f0','#f3cfe0'],ic:'melon'}};
const U=1000,RR=.49,W=Math.round(2*Math.PI*RR*U),H=3110;
// photo pixel -> unwrapped label
const px=x=>W/2+RR*U*Math.asin(Math.max(-.999,Math.min(.999,(x-232)/218))), py=y=>H-(1720-y)/440*U;
function spline(x,p,close){for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;x.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}}
const q=a=>a.map(([a,b])=>[px(a),py(b)]);
const hR=q([[220,884],[243,848],[287,820],[338,812],[388,830],[414,878],[414,932],[394,1000],[350,1070],[285,1145],[213,1225]]),hL=q([[213,1225],[150,1140],[100,1052],[62,970],[45,900],[52,850],[86,816],[132,813],[180,836],[207,864],[220,884]]);
const heart=x=>{x.beginPath();x.moveTo(...hR[0]);spline(x,hR);spline(x,hL);x.closePath()};
export function icon(x,k,cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);const c=(X,Y,r,f)=>{x.fillStyle=f;x.beginPath();x.arc(X,Y,r,0,7);x.fill()};
 const leaf=(X,Y,a,f='#3f8f47')=>{x.save();x.translate(X,Y);x.rotate(a);x.fillStyle=f;x.beginPath();x.ellipse(0,-.16,.1,.2,0,0,7);x.fill();x.restore()};
 const pine=()=>{for(const a of[-.6,-.3,0,.3,.6])leaf(0,-.32,a);x.fillStyle='#f3b21c';x.beginPath();x.ellipse(0,.1,.3,.42,0,0,7);x.fill();x.strokeStyle='#c98410';x.lineWidth=.03;for(let i=-3;i<4;i++){x.beginPath();x.moveTo(-.25,i*.13+.02);x.lineTo(.25,i*.13+.18);x.moveTo(.25,i*.13+.02);x.lineTo(-.25,i*.13+.18);x.stroke()}};
 const mel=()=>{x.beginPath();x.moveTo(0,-.45);x.lineTo(.5,.3);x.quadraticCurveTo(0,.58,-.5,.3);x.closePath();x.fillStyle='#3f9a55';x.fill();x.beginPath();x.moveTo(0,-.45);x.lineTo(.43,.2);x.quadraticCurveTo(0,.44,-.43,.2);x.closePath();x.fillStyle='#e2435b';x.fill();x.fillStyle='#fff';for(const[a,b]of[[0,-.1],[-.15,.12],[.15,.12],[0,.24]]){x.beginPath();x.ellipse(a,b,.03,.05,0,0,7);x.fill()}};
 if(k==='straw'){x.fillStyle='#d2263c';x.beginPath();x.moveTo(0,.5);x.bezierCurveTo(-.6,.1,-.5,-.3,0,-.22);x.bezierCurveTo(.5,-.3,.6,.1,0,.5);x.fill();for(const a of[-1.2,-.6,0,.6,1.2])leaf(0,-.2,a);x.fillStyle='#ffe3a0';for(const[a,b]of[[-.2,0],[.2,0],[0,.08],[-.1,.24],[.12,.24]]){x.beginPath();x.ellipse(a,b,.025,.04,0,0,7);x.fill()}}
 if(k==='grape'){for(const[a,b]of[[-.24,-.08],[0,-.12],[.24,-.08],[-.13,.12],[.13,.12],[0,.33]]){c(a,b,.17,'#7a4fa3');c(a-.05,b-.05,.05,'#b797d4')}leaf(.1,-.22,.9)}
 if(k==='lemon'){x.fillStyle='#f0c92c';x.beginPath();x.ellipse(0,.08,.42,.33,-.3,0,7);x.fill();c(.18,.2,.2,'#fbe88a');c(.18,.2,.15,'#f5d23f');leaf(-.05,-.2,.5)}
 if(k==='melon')mel();
 if(k==='pine'){x.translate(-.18,-.08);x.scale(.85,.85);pine();x.translate(.42,.28);x.scale(.7,.7);x.rotate(.15);mel()}
 x.restore()}
function back(x,f,cx){ // illustrated side, centred at cx
 const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,f.sky[0]);g.addColorStop(.5,f.sky[1]);g.addColorStop(.8,f.sky[2]);x.fillStyle=g;x.fillRect(cx-W*.27,0,W*.54,H);
 const r=i=>{const v=Math.sin(i*91.7+f.n[0].charCodeAt(0))*4375.5;return v-Math.floor(v)};
 x.strokeStyle='#6a4a35';x.lineWidth=26;x.beginPath();x.moveTo(cx+470,2350);x.quadraticCurveTo(cx+420,1900,cx+480,1500);x.stroke();
 for(let i=0;i<60;i++){x.fillStyle=['#7f9440','#93a347','#6d8238','#a9ad4c'][i%4];x.globalAlpha=.8;x.beginPath();x.arc(cx+430+(r(i)-.5)*520,1560+(r(i+99)-.5)*620,70+r(i+50)*70,0,7);x.fill()}x.globalAlpha=1;
 x.fillStyle='#e7b98a';x.beginPath();x.ellipse(cx,2790,W*.3,330,0,0,7);x.fill();
 for(let i=0;i<46;i++)icon(x,i%5==4&&f.ic!=='pine'?f.ic:f.ic==='pine'?(i%2?'melon':'pine'):f.ic,cx+(r(i+7)-.5)*W*.5,2380+r(i+70)*520,150+r(i+31)*70);
 x.save();x.translate(cx-270,2330);x.rotate(-Math.PI/2);x.fillStyle=f.txt;x.font='400 262px Cap';x.textAlign='left';const tw=x.measureText('LOVE POTION').width;x.scale(1790/tw,1);x.fillText('LOVE POTION',0,0);x.restore();
 x.save();x.translate(cx-60,1420);x.rotate(-Math.PI/2);x.fillStyle='#ffffffdd';x.font='700 118px K';x.fillText('LOVELY DRINK',0,0);x.restore();
 x.fillStyle='#ffffffdd';x.textAlign='center';x.font='700 190px K';x.fillText('0%',cx+230,560);x.font='700 50px K';x.fillText('SUGAR',cx+230,622);icon(x,f.ic,cx+240,880,250);
 x.strokeStyle=f.line;x.lineWidth=44;x.beginPath();x.moveTo(cx-W*.27,py(1403));x.quadraticCurveTo(cx,py(1430),cx+W*.27,py(1397));x.stroke()}
function label(f){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
 back(x,f,0);back(x,f,W);x.fillStyle=f.bg;x.fillRect(W*.23,0,W*.57,H);
 // side panel: ingredients
 x.fillStyle='#2b2527';const sx=W*.735;x.save();x.translate(sx,120);x.font='500 34px K';x.textAlign='left';
 const L=['เครื่องดื่มเลิฟลี่ '+f.th,'(ตรา เลิฟโพชั่น)','Lovely Drink (Love Potion Brand)','ส่วนประกอบที่สำคัญ','ปริมาตรสุทธิ','เก็บในที่แห้งและเย็น'];L.forEach((s,i)=>x.fillText(s,-150,i*50,520));x.restore();
 x.strokeStyle='#2b2527';x.lineWidth=4;x.strokeRect(sx-150,520,330,900);for(let i=1;i<16;i++){x.beginPath();x.moveTo(sx-150,520+i*56);x.lineTo(sx+180,520+i*56);x.stroke();x.fillRect(sx-135,540+i*56,110+(i*37%90),14);x.fillRect(sx+110,540+i*56,40,14)}
 x.fillStyle='#fff';x.fillRect(sx-150,2050,330,420);x.fillStyle='#1c1a1b';for(let i=0;i<44;i++)if(i*7%3||i%5==0)x.fillRect(sx-130+i*6.8,2070,(i*5%3)+2.2,350);
 // ribbon + heart
 x.strokeStyle=f.line;x.lineWidth=46;x.lineCap='round';x.lineJoin='round';
 let p=[...q([[205,1218],[165,1290],[112,1358],[78,1394],[36,1404]]),[W*.22,py(1403)]];x.beginPath();x.moveTo(...p[0]);spline(x,p);x.stroke();
 p=[...q([[205,1222],[250,1255],[308,1272],[358,1260],[392,1222],[400,1178],[376,1150],[346,1166],[329,1215],[336,1290],[360,1340],[398,1382],[436,1393]]),[W*.81,py(1396)]];x.beginPath();x.moveTo(...p[0]);spline(x,p);x.stroke();
 heart(x);x.save();x.globalCompositeOperation='destination-out';x.fill();x.restore();x.lineWidth=50;x.stroke();
 // brand
 x.fillStyle=f.txt;x.textAlign='left';x.font='800 158px Rok';const fit=(s,X,Y,w)=>{x.save();x.translate(X,Y);x.scale(w/x.measureText(s).width,1);x.fillText(s,0,0);x.restore()};
 fit('LOVE',px(68)+30,py(648),262);fit('POTION',px(68)+30,py(698),415);
 // LOVELYDRINK over left lobe
 x.font='700 92px Cou';x.textAlign='center';const s='LOVELYDRINK',cx=px(128),cy=py(990),R=py(990)-py(794);[...s].forEach((ch,i)=>{const a=(i-5)*.148-.03;x.save();x.translate(cx+Math.sin(a)*R*1.0,cy-Math.cos(a)*R);x.rotate(a);x.fillText(ch,0,0);x.restore()});
 // flavour
 const mx=W/2-55;icon(x,f.ic,mx,py(1455),165);x.font='800 118px Rok';x.fillText(f.n[0],mx,py(1528));x.fillText(f.n[1],mx,py(1562)+8);x.font='500 52px K';x.fillText('เครื่องดื่มเลิฟลี่ '+f.th,mx,py(1598));x.fillText('(ตรา เลิฟโพชั่น)',mx,py(1626));
 // GDA
 const gx=W*.675;x.fillStyle='#2b2527';x.font='500 30px K';x.fillText('คุณค่าทางโภชนาการ',gx,py(1487));x.strokeStyle='#2b2527';x.lineWidth=5;for(let i=0;i<4;i++){x.beginPath();x.roundRect(gx-168+i*85,py(1498),76,215,34);x.stroke();x.font='500 22px K';x.fillText(['พลังงาน','น้ำตาล','ไขมัน','โซเดียม'][i],gx-130+i*85,py(1498)+60);x.font='700 34px K';x.fillText(['0','0','0','0'][i],gx-130+i*85,py(1498)+120)}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
const sm=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
function surf(prof,seg,mod,vmax){const pos=[],uv=[],idx=[],n=prof.length;for(let j=0;j<n;j++)for(let i=0;i<=seg;i++){const a=i/seg*2*Math.PI-Math.PI,[r0,y]=prof[j],r=mod?mod(r0,y,a):r0;pos.push(Math.sin(a)*r,y,Math.cos(a)*r);uv.push(i/seg,y/vmax)}
 for(let j=0;j<n-1;j++)for(let i=0;i<seg;i++){const a=j*(seg+1)+i,b=a+1,c=a+seg+1,d=c+1;idx.push(a,b,d,a,d,c)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();
 const N=g.attributes.normal;for(let j=0;j<n;j++){const a=j*(seg+1),b=a+seg,v=new THREE.Vector3(N.getX(a)+N.getX(b),N.getY(a)+N.getY(b),N.getZ(a)+N.getZ(b)).normalize();N.setXYZ(a,v.x,v.y,v.z);N.setXYZ(b,v.x,v.y,v.z)}return g}
const facet=(r,y,a)=>{const k=sm(.56,.7,y)*(1-sm(2.6,2.78,y));if(!k)return r;const s=Math.PI/4,m=((a+s/2)%s+s)%s-s/2;return r*(1-k+k*Math.min(1,Math.cos(s/2)/Math.cos(m)*1.004+.004))};
// smooth profile through control points
function prof(c,n){const v=new THREE.CatmullRomCurve3(c.map(([r,y])=>new THREE.Vector3(r,y,0)),false,'centripetal').getPoints(n);return v.map(p=>[p.x,p.y])}
const body=[[.43,.012],[.475,.04],[.5,.1],[.506,.2],[.504,.36],[.494,.45],[.474,.5],[.478,.55],[.484,.62],[.484,1.2],[.484,1.8],[.484,2.4],[.484,2.72],[.476,2.79],[.47,2.83],[.482,2.875],[.499,2.93],[.502,2.99],[.488,3.06],[.462,3.115]];
const should=[[.462,3.115],[.425,3.19],[.365,3.27],[.3,3.33],[.262,3.365],[.25,3.4],[.25,3.46]];
const G={};
function geos(){G.label=surf(prof(body,110),256,facet,3.115);const inn=body.map(([r,y])=>[r-.008,y]);G.liq=surf([[0,.004],[.4,.004],...prof(inn,90),...prof(should.map(([r,y])=>[r-.012,y]),30),[.238,3.47],[0,3.47]],192,(r,y,a)=>facet(r,y,a),3.2);
 G.neck=surf([...prof(should,40),[.25,3.47],[.31,3.472],[.313,3.482],[.31,3.492],[.25,3.494],[.25,3.55]],96,null,3.6);
 const rib=(r,y,a)=>r+(y>3.56&&y<3.79&&r>.28?.0045*Math.cos(a*90):0);
 G.cap=surf([[.25,3.5],[.293,3.5],[.297,3.51],[.297,3.545],[.29,3.552],[.292,3.562],[.292,3.6],[.291,3.7],[.29,3.775],[.284,3.803],[.27,3.818],[.25,3.822],[0,3.822]],540,rib,1);
 G.disc=new THREE.CircleGeometry(.165,64)}
let stk;function sticker(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#33304a';x.beginPath();x.arc(256,256,256,0,7);x.fill();x.fillStyle='#fbe9e4';x.beginPath();x.arc(256,256,222,0,7);x.fill();x.fillStyle='#d9566f';x.font='400 84px Cap';x.textAlign='center';x.fillText('LOVE',256,240);x.fillText('POTION',256,320,370);stk=new THREE.CanvasTexture(c);stk.colorSpace=THREE.SRGBColorSpace;stk.anisotropy=8}
const M={};
export function init(){geos();sticker();for(const k in FL){const f=FL[k];M[k]={label:new THREE.MeshPhysicalMaterial({map:label(f),alphaTest:.5,roughness:.42,clearcoat:.55,clearcoatRoughness:.12,envMapIntensity:.8}),
  liq:new THREE.MeshPhysicalMaterial({color:f.liq,roughness:.3,clearcoat:1,clearcoatRoughness:.04,emissive:f.liq,emissiveIntensity:.3,envMapIntensity:.55}),cap:new THREE.MeshPhysicalMaterial({color:f.cap,roughness:.38,clearcoat:.25,envMapIntensity:.7})}}
 const w='#f3f1ee';M.blank={label:new THREE.MeshPhysicalMaterial({color:w,roughness:.5,clearcoat:.3,clearcoatRoughness:.3,envMapIntensity:.8}),liq:new THREE.MeshPhysicalMaterial({color:'#dfe3e6',roughness:.25,clearcoat:1,envMapIntensity:.8}),cap:new THREE.MeshPhysicalMaterial({color:w,roughness:.45,envMapIntensity:.8})};
 M.pet=new THREE.MeshPhysicalMaterial({color:'#fff',transparent:true,opacity:.07,roughness:.03,envMapIntensity:1.6,clearcoat:1,depthWrite:false});
 M.stk=new THREE.MeshStandardMaterial({map:stk,roughness:.35})}
export function bottle(k='straw',clip){const g=new THREE.Group(),m=clip?Object.fromEntries(['label','liq','cap'].map(n=>{const c=M[k][n].clone();c.clippingPlanes=[clip];c.clipShadows=false;return[n,c]})):M[k];
 for(const n of['liq','label','cap']){const o=new THREE.Mesh(G[n],m[n]);o.castShadow=true;o.receiveShadow=n!=='liq';g.add(o)}
 const nk=new THREE.Mesh(G.neck,M.pet);nk.renderOrder=3;g.add(nk);
 if(k!=='blank'){const s=new THREE.Mesh(G.disc,clip?Object.assign(M.stk.clone(),{clippingPlanes:[clip]}):M.stk);s.rotation.x=-Math.PI/2;s.position.y=3.826;g.add(s)}
 return g}
