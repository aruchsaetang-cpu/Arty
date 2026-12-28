// Hook edit 0-55 s: real footage first, wolf host tells the story, 3D only where the product must be shown.
import{sc,shoot,cam}from'./studio.js';import{init,bottle}from'./bottle.js';import{fonts}from'./fonts.js';import{REAL,TRI,TRIC,W}from'./real.js';import*as THREE from'three';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
const cuts=await(await fetch('cuts.json')).json();await fonts();init();
const cap=bottle('straw');sc.add(cap);
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0]),...Object.values(TRI).flat().map(r=>r[0])])){const i=new Image();i.src=`/wolf/real/${k}.jpg`;await i.decode();IM[k]=i}
const T=[[9.05,11.15,'คนตามหลายล้าน',840,130,'w'],[14.3,16.2,'รายได้หลักร้อยล้าน',830,130,'w'],[21.95,23.5,'ขวดละ 15 บาท',850,130,'w'],[23.5,24.35,'เดือนที่ 1',850,130,'w'],[24.35,25.2,'เดือนที่ 2',850,130,'w'],[25.2,26,'เดือนที่ 3',850,130,'w'],
[30.55,32.2,'ซุง ศตาวิน',890,115,'w'],[33.75,35.6,'Lovely Drink',885,130,'w'],[36,37.1,'หายไปหลักสิบล้านบาท',120,130,'d'],[40.6,42.05,'คู่แข่ง',860,130,'w'],[42.1,43.45,'ข่าวฉาว',870,130,'w'],[50,51.4,'เล็กแค่นี้',60,120,'d']];
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
window.renderAt=async t=>{const c=cuts.find(c=>t>=c[2]&&t<c[3]),n=c[0],k=t-c[2],p=k/(c[3]-c[2]),d3=n.startsWith('3D'),tr=n.startsWith('RR')&&n.slice(2),re=!tr&&n[0]==='R'&&n.slice(1);let ring=0;
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('tri').style.display=tr?'':'none';const im=$('im');im.style.display=d3||re||tr?'none':'';$('cr').textContent=re?'ภาพ: '+(REAL[re][3].includes('/')?'':'YouTube ')+REAL[re][3]:tr?TRIC[tr]:'';
 if(!d3&&!re&&!tr){const w=n[0]==='W',f=1+Math.floor((w?c[1]+k:k)*24+.01),u=`/wolf/${w?n.slice(1):n}/${String(f).padStart(3,'0')}.jpg`;im.style.objectPosition=w?'50% 28%':'50% 50%';
  if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.transform=['shop_welcome','jar_kid','news2'].includes(n)?`scale(${1+p*.03})`:'';im.style.filter=w?'':/^line2/.test(n)?'brightness(1.25)':'contrast(1.04)'}
 if(re){const[f,a,b]=REAL[re],e=io(p),x=lerp(a[0],b[0],e)+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+Math.sin(t*2.6+1)*.5,w=lerp(a[2],b[2],e),s=1920/w,i=$('ri'),W0=W[f]||720;
  if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.src=IM[f].src;i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-w,x)),my=Math.max(0,y);i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;
  if(re==='price'){oval((165-mx)*s,(710-my)*s,150,62);ring=P(k,.35,.35)}
  if(re==='post'){oval((160-mx)*s,(247-my)*s,86*s,17*s);ring=P(k,.5,.4)}}
 if(tr)$('tri').replaceChildren(...TRI[tr].map(([f,l],i)=>{const d=document.createElement('div'),g=IM[f],q=out(P(k,i*.18,.3));d.style.left=i*644+'px';d.style.transform=`translateY(${(1-q)*1090*(i%2?-1:1)}px)`;g.style.transform=`translateY(${-p*30-10}px)`;d.append(g);if(l){const b=document.createElement('b');b.textContent=l;d.append(b)}return d}));
 if(n==='3DCAP'){const q=io(P(k,0,.95));shoot({cam:[lerp(.5,.1,q),lerp(4.6,5.35,q),lerp(6.4,1.55,q)],look:[0,lerp(2.6,3.72,q),0],fov:28,s:3});
  const v=new THREE.Vector3(0,3.83,0).project(cam),x=(v.x+1)*960,y=(1-v.y)*540;$('ci').setAttribute('d',`M${x-150} ${y-150} C${x+130} ${y-235} ${x+300} ${y-60} ${x+235} ${y+75} C${x+150} ${y+225} ${x-190} ${y+205} ${x-255} ${y+45} C${x-300} ${y-75} ${x-150} ${y-210} ${x+70} ${y-185}`);ring=P(k,1.05,.38)}
 draw('ci',ring);const xs=n==='Rfridge'?41.25:n==='news2'?42.75:99;draw('x1',P(t,xs,.14));draw('x2',P(t,xs+.19,.14));
 const x=T.find(x=>t>=x[0]&&t<x[1]),e=$('t');e.style.display=x?'':'none';if(x){e.textContent=x[2];e.className='t '+x[5];e.style.top=x[3]+'px';e.style.fontSize=x[4]+'px'}
 return n};
window.ready=1;
