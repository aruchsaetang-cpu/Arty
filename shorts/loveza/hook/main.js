// Hook edit 0-70.5 s: real event pictures first, wolf host tells the story, flat 2D for ideas, 3D once for the cap.
import{sc,shoot,cam}from'./studio.js';import{init,bottle}from'./bottle.js';import{fonts}from'./fonts.js';import{REAL,TRI,TRIC,W,NEWS}from'./real.js';import{flat}from'./flat.js';import*as THREE from'three';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
const cuts=await(await fetch('cuts.json')).json();await fonts();init();
const cap=bottle('straw');sc.add(cap);
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0]),...Object.values(TRI).flat().map(r=>r[0]),...NEWS])){const i=new Image();i.src=`/wolf/real/${k}.jpg`;await i.decode();IM[k]=i}
const T=[[0.15, 3.2, "l", "สิงหาคม 2568", "เพจ <i>LOVEPOTION</i>"], [3.2, 5.153, "c", "", "<i>หยุดผลิต</i> Lovely Drink"], [5.26, 8.59, "q", "ซุง ศตาวิน", "“ฝันที่ไปไม่รอด…”"], [9.64, 11.687, "l", "ไม่ใช่คนที่เอา", "เงินเก็บก้อนสุดท้ายมาเปิดร้าน"], [11.88, 14.451, "l", "ซุง ศตาวิน · ครีเอเตอร์", "คนตาม<i>หลายล้าน</i>"], [14.57, 17.0, "l", "ซ้อก้าด", "ปั้นแบรนด์ <i>Love Potion</i>"], [17.1, 18.508, "l", "Love Potion · ตามที่สื่อรายงาน", "รายได้<i>หลักร้อยล้าน</i>"], [18.63, 24.42, "b", "วันเปิดตัว Lovely Drink", "ดูเหมือน<i>แพ้ไม่ได้</i>"], [21.721, 24.42, "b", "สินค้า", "เป็นกระแส"], [23.27, 24.42, "b", "ราคา", "ขวดละ <i>15 บาท</i>"], [27.47, 28.063, "c", "", "<i>หยุดผลิต</i>"], [28.27, 31.837, "b", "เจ้าของเรื่องนี้", "ซุง ศตาวิน"], [30.74, 31.837, "b", "<img src=\"/wolf/real/five.jpg\">", "Lovely Drink"], [34.87, 38.019, "b", "ที่หลายคนคิด", "น้ำไม่อร่อย?"], [39.18, 43.438, "b", "ตอนประกาศหยุดผลิต", "ไม่ใช่แค่ขายไม่ออก"], [41.23, 43.438, "b", "ที่แบรนด์บอก", "ทำต่อแล้ว<i>ไม่คุ้ม</i>"], [44.99, 46.052, "l", "", "คู่แข่ง"], [52.63, 54.376, "d", "", "เล็กแค่นี้"]];
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const paint=async t=>{const c=cuts.find(c=>t>=c[2]&&t<c[3]),n=c[0],k=t-c[2],p=k/(c[3]-c[2]),d3=n.startsWith('3D'),fl=n[0]==='F'&&n.slice(1),tr=n.startsWith('RR')&&n.slice(2),re=!tr&&n[0]==='R'&&n.slice(1);let ring=0;
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('tri').style.display=tr?'':'none';const im=$('im');im.style.display=d3||re||tr||fl?'none':'';$('cr').textContent=re?'ภาพ: '+(REAL[re][3].includes('/')?'':'YouTube ')+REAL[re][3]:tr?TRIC[tr]:fl==='news'?'ภาพ: YouTube ไทยรัฐทีวี':'';
 $('fl').style.display=fl?'':'none';if(fl)flat($('fl').getContext('2d'),fl,k,IM);
 if(!d3&&!re&&!tr&&!fl){const w=n[0]==='W',f=1+Math.floor((w?c[1]+k:k)*24+.01),u=`/wolf/${w?n.slice(1):n}/${String(f).padStart(3,'0')}.jpg`;im.style.objectPosition=w?'50% 28%':'50% 50%';
  if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.filter=w?(n.startsWith('W10')&&c[1]>5?`grayscale(${P(k,.1,.5)}) contrast(1.05)`:''):'contrast(1.04)';im.style.transform=/W0[24569]/.test(n)||(n.startsWith('W10')&&c[1]<5)?`scale(${1.2+p*.05}) translateX(-155px)`:''}
 if(re){const[f,a,b]=REAL[re],e=io(p),x=lerp(a[0],b[0],e)+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+Math.sin(t*2.6+1)*.5,w=lerp(a[2],b[2],e),s=1920/w,i=$('ri'),W0=W[f]||720;
  if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.src=IM[f].src;i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-w,x)),my=Math.max(0,y);i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;
  if(re==='price'){oval((165-mx)*s,(710-my)*s,150,62);ring=P(k,.35,.35)}
  if(re==='post'){oval((1105-mx)*s,(630-my)*s,158*s,50*s);ring=P(k,1.5,.4)}}
 if(tr)$('tri').replaceChildren(...TRI[tr].map(([f,l],i)=>{const d=document.createElement('div'),g=IM[f],q=tr==='views'?1:out(P(k,i*.18,.3));d.style.left=i*644+'px';d.style.transform=`translateY(${(1-q)*1090*(i%2?-1:1)}px)`;g.style.transform=`translateY(${-p*30-10}px)`;d.append(g);if(l){const b=document.createElement('b');b.textContent=l;d.append(b)}return d}));
 if(n==='3DCAP'){const q=io(P(k,0,.95));shoot({cam:[lerp(.5,.1,q),lerp(4.6,5.35,q),lerp(6.4,1.55,q)],look:[0,lerp(2.6,3.72,q),0],fov:28,s:3});
  const v=new THREE.Vector3(0,3.83,0).project(cam),x=(v.x+1)*960,y=(1-v.y)*540;$('ci').setAttribute('d',`M${x-150} ${y-150} C${x+130} ${y-235} ${x+300} ${y-60} ${x+235} ${y+75} C${x+150} ${y+225} ${x-190} ${y+205} ${x-255} ${y+45} C${x-300} ${y-75} ${x-150} ${y-210} ${x+70} ${y-185}`);ring=P(k,1.05,.38)}
 draw('ci',ring);
 // "stop": colour drains, then the picture goes black
 const b=n==='Rkhao'?[2.95,3.1]:n==='W09_open_palm'&&c[1]>6?[.75,1.05]:0;$('re').style.filter=b?`grayscale(${P(k,b[0],.3)})`:'';if(b&&n[0]==='W')$('im').style.filter=`grayscale(${P(k,b[0],.3)})`;$('blk').style.opacity=b?io(P(k,b[1],.3)):0;
 const xs=n==='Rfridge'?45.64:99;draw('x1',P(t,xs,.14));draw('x2',P(t,xs+.19,.14));
 $('scr').style.opacity=Math.max(0,...T.filter(x=>'lq'.includes(x[2])&&t>=x[0]&&t<x[1]).map(x=>P(t,x[0],.3)));const box=document.createElement('div');box.className='bx';$('txt').replaceChildren(box);for(const x of T.filter(x=>t>=x[0]&&t<x[1])){const d=document.createElement('div'),q=out(P(t,x[0],.3));d.className='tx '+x[2];d.innerHTML=(x[3]?`<small>${x[3]}</small>`:'')+(x[4]?`<b>${x[4]}</b>`:'')+(x[2]==='l'&&x[4]?`<hr style="width:${340*io(P(t,x[0]+.15,.35))}px">`:'');d.style.opacity=q;d.style.translate=`0 ${(1-q)*36}px`;(x[2]==='b'?box:$('txt')).append(d)}
 for(const g of box.querySelectorAll('img'))await g.decode();
 return n};
// smooth cuts: PUSH slides the old picture out, every other cut settles from a slight zoom
const PUSH=[24.42,44.94,46.052],TD=.34;
window.renderAt=async t=>{const st=$('st'),pv=$('prev'),c=cuts.find(c=>t>=c[2]&&t<c[3]),k=t-c[2],push=PUSH.some(a=>Math.abs(a-c[2])<.02)&&k<TD;st.style.transform='';st.style.opacity=1;pv.replaceChildren();
 if(push){await paint(c[2]-1/24);const q=st.cloneNode(true);const f=q.querySelector('#fl');f.getContext('2d').drawImage($('fl'),0,0);const g=q.querySelector('#gl');g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';
  await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.append(q);const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!PUSH.some(a=>Math.abs(a-c[2])<.02))st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
