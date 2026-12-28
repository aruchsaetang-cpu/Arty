// Full edit. data.json comes from build.py; window.renderAt(t) draws one frame.
import{sc,shoot,cam}from'../hook/studio.js';import{init,bottle}from'../hook/bottle.js';import{fonts}from'../hook/fonts.js';import{REAL,TRI,TRIC,W,NEWS}from'../hook/real.js';import{flat}from'../hook/flat.js';import{flat2,drawOver}from'./flat2.js';import{scene3,hideAll}from'./d3.js';import*as THREE from'three';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
Object.assign(REAL,{so:['so',[0,30,1180],[30,60,1000],'4 MILLION (ริมเบียง)'],buddy:['buddy',[0,150,720],[0,555,720],'Miramarvelfamily'],gloss:['gloss',[0,820,720],[60,850,600],'Lovepotion'],lipbox:['lipbox',[0,500,720],[90,560,600],'waenannikar | แหวน'],
 cancel:['cancel',[0,430,720],[40,470,640],'Lovepotion'],hold2:['hold2',[0,400,720],[30,640,660],'Lovepotion'],cans:['cans',[0,770,720],[60,790,620],'Lovepotion'],shelf:['shelf',[0,300,720],[0,460,720],'Tonaor Family'],low:['fridge',[0,560,720],[40,700,620],'Bootsayarat Sensan']});
Object.assign(W,{so:1280,couple:1280,trio:1280});
const{cuts,T,push,D}=await(await fetch('data.json')).json();await fonts();init();window.DUR=D;const cap=bottle('straw');sc.add(cap);
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0]),...Object.values(TRI).flat().map(r=>r[0]),...NEWS])){const i=new Image();i.src=`/wolf/real/${k}.jpg`;await i.decode();IM[k]=i}
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const at=t=>cuts.find(c=>t>=c.s-1e-4&&t<c.e-1e-4)||cuts.at(-1);
const paint=async t=>{const c=at(t),n=c.n,k=Math.max(0,t-c.s),p=k/(c.e-c.s),d3=n.startsWith('3D'),over=n==='3Dcost',fl=n[0]==='F'&&n.slice(1),tr=n.startsWith('RR')&&n.slice(2),re=!tr&&n[0]==='R'&&n.slice(1),w=n==='W';let ring=0;
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('tri').style.display=tr?'':'none';$('fl').style.display=fl||over?'':'none';const im=$('im');im.style.display=w?'':'none';
 $('cr').textContent=re?'ภาพ: '+(REAL[re][3].includes('/')?'':'YouTube ')+REAL[re][3]:tr?TRIC[tr]:fl==='news'?'ภาพ: YouTube ไทยรัฐทีวี':'';
 if(fl){const x=$('fl').getContext('2d');x.setTransform(1,0,0,1,0,0);['months','news','card','shop'].includes(fl)?flat(x,fl,k,IM):flat2(x,fl,k,c.ev||[],IM,c.p)}
 if(w){const f=1+Math.floor(k*24+.01),u=`/wolf/LS/${c.d}/${String(f).padStart(4,'0')}.jpg`;if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.filter=c.gray?`grayscale(${P(k,.1,.5)})`:c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:'';im.style.transform=c.box?`scale(${1.2+p*.04}) translateX(-155px)`:`scale(${c.z+p*.04}) translateY(${(c.z-1)*140}px)`}
 if(re){const[f,a,b]=REAL[re],e=io(p),x=lerp(a[0],b[0],e)+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+Math.sin(t*2.6+1)*.5,ww=lerp(a[2],b[2],e),s=1920/ww,i=$('ri'),W0=W[f]||720,H0=W0*IM[f].naturalHeight/IM[f].naturalWidth;
  if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-ww,x)),my=Math.max(0,Math.min(H0-ww*9/16,y));i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;i.style.filter=c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:'';
  if(c.ring!==undefined){if(re==='price')oval((165-mx)*s,(710-my)*s,150,62);if(re==='post')oval((1105-mx)*s,(630-my)*s,158*s,50*s);ring=P(k,c.ring,.4)}}
 if(tr)$('tri').replaceChildren(...TRI[tr].map(([f,l],i)=>{const d=document.createElement('div'),g=IM[f],q=out(P(k,i*.18,.3));d.style.left=i*644+'px';d.style.transform=`translateY(${(1-q)*1090*(i%2?-1:1)}px)`;g.style.transform=`translateY(${-p*30-10}px)`;d.append(g);if(l){const b=document.createElement('b');b.textContent=l;d.append(b)}return d}));
 cap.visible=n==='3DCAP';
 if(cap.visible){hideAll();const q=io(P(k,0,.95));shoot({cam:[lerp(.5,.1,q),lerp(4.6,5.35,q),lerp(6.4,1.55,q)],look:[0,lerp(2.6,3.72,q),0],fov:28,s:3});const v=new THREE.Vector3(0,3.83,0).project(cam);oval((v.x+1)*960,(1-v.y)*540,250,170);ring=P(k,1.05,.38)}
 else if(d3){scene3(n.slice(2),k,c.ev,c.p);if(over)drawOver($('fl').getContext('2d'),'cost',k,c.ev,IM,c.p)}
 draw('ci',ring);$('blk').style.opacity=c.black!==undefined?io(P(k,c.black+.15,.3)):0;const xs=c.x??99;draw('x1',P(k,xs,.14));draw('x2',P(k,xs+.19,.14));
 const N=T.filter(x=>t>=x[0]&&t<x[1]);$('scr').style.opacity=Math.max(0,...N.filter(x=>'lq'.includes(x[2])).map(x=>P(t,x[0],.3)));const box=document.createElement('div');box.className='bx';$('txt').replaceChildren(box);
 for(const x of N){const d=document.createElement('div'),q=out(P(t,x[0],.3));d.className='tx '+x[2];d.innerHTML=(x[3]?`<small>${x[3]}</small>`:'')+(x[4]?`<b>${x[4]}</b>`:'')+(x[2]==='l'&&x[4]?`<hr style="width:${340*io(P(t,x[0]+.15,.35))}px">`:'');d.style.opacity=q;d.style.translate=`0 ${(1-q)*36}px`;(x[2]==='b'?box:$('txt')).append(d)}
 for(const g of box.querySelectorAll('img'))await g.decode();return n};
const TD=.34;let last=-1;
window.renderAt=async t=>{const st=$('st'),pv=$('prev'),c=at(t),k=t-c.s,pu=push.some(a=>Math.abs(a-c.s)<.02),sl=pu&&k<TD-.01;st.style.transform='';
 if(sl){if(last!==c.s){st.style.transform='';await paint(c.s-1/24);const q=st.cloneNode(true),f=q.querySelector('#fl'),g=q.querySelector('#gl');f.getContext('2d').drawImage($('fl'),0,0);g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.replaceChildren(q);last=c.s}
  const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 last=-1;pv.replaceChildren();pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!pu&&c.n!=='Ftitle')st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
