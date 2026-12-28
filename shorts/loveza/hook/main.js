// Hook edit 0-55 s: real footage first, wolf host tells the story, 3D only where the product must be shown.
import{sc,shoot,cam}from'./studio.js';import{init,bottle}from'./bottle.js';import{fonts}from'./fonts.js';import*as THREE from'three';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
const cuts=await(await fetch('cuts.json')).json();await fonts();init();
const row=['straw','grape','melon','honey','fruit'].map(k=>{const g=bottle(k);sc.add(g);return g});
// stills of the real event: credit, tilt, vertical pan
const PH={PHOTO1:['ภาพ: YouTube Lovepotion',-1.1,0,0],PHOTO2:['ภาพ: YouTube Lovepotion',.9,0,0],PHOTO3:['ภาพ: YouTube Bootsayarat Sensan',-.6,0,100]};
for(const k in PH){const i=new Image();i.src=`/wolf/${k}.jpg`;await i.decode();PH[k].im=i}
const T=[[9.05,11.15,'คนตามหลายล้าน',800,130,'w'],[14.3,16.2,'รายได้หลักร้อยล้าน',830,130,'d'],[23.5,24.35,'เดือนที่ 1',800,130,'w'],[24.35,25.2,'เดือนที่ 2',800,130,'w'],[25.2,26,'เดือนที่ 3',800,130,'w'],
[30.55,32.2,'ซุง ศตาวิน',918,96,'d'],[33.75,35.6,'Lovely Drink',30,124,'d'],[36.5,39,'หายไปหลักสิบล้านบาท',120,130,'d'],[40.6,42.05,'คู่แข่ง',918,96,'d'],[42.1,43.45,'ข่าวฉาว',870,130,'w'],[50,51.4,'เล็กแค่นี้',60,120,'d']];
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
window.renderAt=async t=>{const c=cuts.find(c=>t>=c[2]&&t<c[3]),n=c[0],k=t-c[2],p=k/(c[3]-c[2]),d3=n.startsWith('3D'),ph=PH[n];
 $('gl').style.display=d3?'':'none';$('ph').style.display=ph?'':'none';const im=$('im');im.style.display=d3||ph?'none':'';
 if(!d3&&!ph){const w=n[0]==='W',f=1+Math.floor((w?c[1]+k:k)*24+.01),u=`/wolf/${w?n.slice(1):n}/${String(f).padStart(3,'0')}.jpg`;im.style.objectPosition=w?'50% 28%':'50% 50%';
  if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.transform=['shop_welcome','jar_kid','news2','closed2'].includes(n)?`scale(${1+p*.03})`:'';im.style.filter=w?'':n==='crowd2'?'brightness(1.7) contrast(1.1)':/^(line2|caps1)/.test(n)?'brightness(1.25)':n==='fall'?'brightness(1.04)':'contrast(1.04)'}
 if(ph){$('pi').style.backgroundImage=`url(${ph.im.src})`;$('pi').style.backgroundPosition=`50% ${lerp(ph[2],ph[3],p)}%`;$('pc').textContent=ph[0];$('ph').style.transform=`rotate(${ph[1]}deg) scale(${1+p*.02})`}
 if(n==='3DLINE'){row.forEach((b,i)=>{const o=i-2,q=o?out(P(k,.35+Math.abs(o)*.13,.55)):1;b.visible=true;b.position.set(o*1.3+Math.sign(o)*(1-q)*9,0,-Math.abs(o)*.12);b.rotation.set(0,o?(1-q)*o*1.2:lerp(-.35,0,out(P(k,0,.8))),0)});shoot({cam:[0,3.1,lerp(10.6,10.1,p)],look:[0,2.42,0],fov:29,s:5.5})}
 let ring=0;if(n==='3DCAP'){row.forEach((b,i)=>b.visible=i===0);row[0].position.set(0,0,0);row[0].rotation.y=0;const q=io(P(k,0,.95));shoot({cam:[lerp(.5,.1,q),lerp(4.6,5.35,q),lerp(6.4,1.55,q)],look:[0,lerp(2.6,3.72,q),0],fov:28,s:3});
  const v=new THREE.Vector3(0,3.83,0).project(cam),x=(v.x+1)*960,y=(1-v.y)*540;$('ci').setAttribute('d',`M${x-150} ${y-150} C${x+130} ${y-235} ${x+300} ${y-60} ${x+235} ${y+75} C${x+150} ${y+225} ${x-190} ${y+205} ${x-255} ${y+45} C${x-300} ${y-75} ${x-150} ${y-210} ${x+70} ${y-185}`);ring=P(k,1.05,.38)}
 draw('ci',ring);const xs=n==='PHOTO3'?41.25:n==='news2'?42.75:99;draw('x1',P(t,xs,.14));draw('x2',P(t,xs+.19,.14));
 const x=T.find(x=>t>=x[0]&&t<x[1]),e=$('t');e.style.display=x?'':'none';if(x){e.textContent=x[2];e.className='t '+x[5];e.style.top=x[3]+'px';e.style.fontSize=x[4]+'px'}
 return n};
window.ready=1;
