// Kluea TCG edit, same engine as the Big C one. data.json comes from build.py; window.renderAt(t) draws one frame.
import{fonts}from'../../loveza/hook/fonts.js';import{flat,tint,sticker,drawOver,OV}from'./flat.js';import{scene3}from'./d3.js';import{sceneX}from'./d3x.js';import{cam}from'../../loveza/hook/studio.js';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
// real pictures: YouTube covers and Pexels photos: [file, from [x,y,w], to [x,y,w], credit]
const Y=n=>'YouTube “ร้านเกลือ TCG ในชีวิตจริง” EP.'+n;
// one picture per shot, never used twice
const T15='YouTube “กาย หงิด” ตอนที่ 15';
const REAL={front:['front',[0,0,1280],[50,12,1180],Y(1)],talk:['o15a',[170,50,1690],[190,70,1620],T15],vsign:['visit',[350,6,700],[370,12,660],'YouTube “ร้านการ์ดกายหงิด”'],gai2:['ep2',[60,0,1160],[110,0,1060],Y(2)],full:['o6',[0,0,1280],[50,8,1190],Y(6)],shelf:['shelf5',[112,20,1160],[112,40,1080],Y(5)],
 build:['o1b',[0,0,1280],[50,20,1180],Y(1)],first:['o1c',[0,0,1280],[60,20,1180],Y(1)],day1:['t6b',[0,0,1280],[20,10,1200],'YouTube “ร้านการ์ดกายหงิด”'],price:['o4c',[112,30,1160],[120,40,1100],Y(4)],ep4:['ep4',[60,40,760],[80,50,700],Y(4)],five:['o5b',[112,20,1160],[112,40,1090],Y(5)],self:['o1a',[0,0,1280],[40,20,1200],Y(1)],cust:['o5c',[112,20,1160],[120,40,1090],Y(5)],ep5:['ep5',[0,0,1280],[50,14,1180],Y(5)],card:['o6b',[112,20,1160],[116,40,1090],Y(6)],point:['o15b',[172,50,1690],[180,80,1600],T15],
 play:['inside',[150,120,1700],[190,140,1630],T15],laugh:['o7c',[0,0,1280],[50,14,1180],Y(7)],jam:['o7a',[0,0,1280],[40,40,1190],Y(7)],pals:['oxc',[0,0,1280],[50,14,1180],'YouTube ร้านเกลือ TCG'],buy:['o2a',[60,50,1180],[90,70,1100],Y(2)],vlog:['o7b',[60,60,1180],[90,70,1110],Y(7)],near:['o3b',[112,20,1160],[120,40,1090],Y(3)],fresh:['o2c',[190,40,1080],[210,50,1020],Y(2)],fan:['pkback',[0,100,1600],[60,140,1480],'Pexels (ภาพประกอบ)'],hand:['liz',[0,40,1600],[60,70,1480],'pokemon-card.com (ภาพประกอบ)']};
const VN={cafe:180,noodle:216};
const{cuts,T,push,D,guide}=await(await fetch('data.json')).json();await fonts();await Promise.all(['700 50px K','400 50px K','700 50px M'].flatMap(f=>['ก','A'].map(a=>document.fonts.load(f,a))));window.DUR=D;
const OW=Object.fromEntries("front ep2 ep4 ep5 visit shelf5 o1a o1b o1c t6b o4c o5b o5c o6 o6b o7b o3b o2c o7a o7c oxc o2a".split(" ").map(k=>[k,1280])); // width the boxes above are measured in; the files themselves may be larger
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0])])){const i=new Image();i.src=`/wolf/kluea/${k}.jpg`;await i.decode();IM[k]=i}
for(const k of new Set(cuts.flatMap(c=>c.i||[])))if(k!=='pk'){const i=new Image();i.src=`st/${k}.webp`;await i.decode();IM['s'+k]=i}
const idx=new Map(cuts.map((c,i)=>[c.s,i]));
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
// Inner cuts: at each one the picture is reframed. Drawn scenes go close on whatever has just appeared (found by comparing small copies), then back to the whole picture.
const FULL=[0,0,1920],hc=new OffscreenCanvas(1920,1080),lo=new OffscreenCanvas(96,54),lx=lo.getContext('2d',{willReadFrequently:true}),memo={};
const snap=(c,k)=>{const g=hc.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1920,1080);flat(g,c.n.slice(1),k,c.ev||[],IM,c.p);lx.clearRect(0,0,96,54);lx.drawImage(hc,0,0,96,54);return lx.getImageData(0,0,96,54).data};
const fit=(x0,y0,x1,y1,mx=1.7)=>{const w=Math.min(1920,Math.max(x1-x0,(y1-y0)*16/9,1920/mx)),h=w*9/16;return[Math.max(0,Math.min(1920-w,(x0+x1-w)/2)),Math.max(0,Math.min(1080-h,(y0+y1-h)/2)),w]};
const frames=c=>memo[c.s]??=(()=>{const o=[FULL],U=c.cut||[];U.forEach((u,i)=>{const en=U[i+1]??c.e-c.s,pv=o[i];let f=null;
 if(c.n[0]==='F'){const a=snap(c,u-.05),b=snap(c,Math.min(en-.05,u+1.4));let q=[96,54,0,0];for(let j=0;j<5184;j++){const n=j*4;if(Math.abs(a[n]-b[n])+Math.abs(a[n+1]-b[n+1])+Math.abs(a[n+2]-b[n+2])>40){const X=j%96,Y=j/96|0;q=[Math.min(q[0],X),Math.min(q[1],Y),Math.max(q[2],X+1),Math.max(q[3],Y+1)]}}
  if(q[2]>q[0])f=fit(q[0]*20-110,q[1]*20-80,q[2]*20+110,q[3]*20+80);if(f&&(f[2]>1640||pv[2]<1900&&Math.abs(f[2]-pv[2])<200&&Math.hypot(f[0]-pv[0],f[1]-pv[1])<160))f=null;if(!f)f=pv[2]<1900?FULL:[140,Math.max(0,Math.min(157,(q[2]>q[0]?(q[1]+q[3])*10:540)-461)),1640]}
 else f=pv[2]>1900?(i%4<2?[150,60,1660]:[120,50,1680]):FULL;o.push(f)});return o})();
const SKY=[['#fff3cf','#ffcf57'],['#e4f4ff','#86c5f4'],['#e6f9e4','#8fd594'],['#ffe9e4','#ff9f8f'],['#f1eaff','#b79bf0']].map(([a,b])=>`radial-gradient(1500px 1000px at 50% 42%,${a},${b})`);
const pp=(f,n)=>{const m=Math.floor(f)%(2*n-2);return m<n?m:2*n-2-m},pad=(n,d)=>String(n).padStart(d,'0');
const at=t=>cuts.find(c=>t>=c.s-1e-4&&t<c.e-1e-4)||cuts.at(-1);
const paint=async t=>{const c=at(t),n=c.n,k=Math.max(0,t-c.s),p=k/(c.e-c.s),d3=n.startsWith('3D')&&n.slice(2),fl=n==='K'||n[0]==='F'&&n.slice(1),re=n[0]==='R'&&n.slice(1),v=n[0]==='V'&&(n.slice(1)||'rec'),w=n==='W',ov=OV.includes(d3);let ring=0;const fr=c.cut?.length&&!c.seg&&!n.startsWith('3Dx')?(c.n==='K'?[FULL,FULL,FULL,FULL]:frames(c))[c.cut.filter(u=>k>=u-1e-4).length]:FULL,Z=1920/fr[2];
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('fl').style.display=fl||ov?'':'none';const im=$('im');im.style.display=w||v?'':'none';
 $('cr').textContent=re?'ภาพ: '+REAL[re][3]:c.seg?'ภาพ: YouTube กาย หงิด':v?'ภาพประกอบ: Pexels':'';
 if(fl){const g=$('fl').getContext('2d');g.setTransform=(a,b,d,e,x,y)=>CanvasRenderingContext2D.prototype.setTransform.call(g,a*Z,b*Z,d*Z,e*Z,(x-fr[0])*Z,(y-fr[1])*Z);tint(idx.get(c.s));if(c.n==='K'){g.setTransform(1,0,0,1,0,0);sticker(g,k,c,IM,idx.get(c.s))}else flat(g,fl,k,c.ev||[],IM,c.p);delete g.setTransform;g.setTransform(1,0,0,1,0,0)}
 if(w||v){const sg=c.seg&&c.seg.findLast(q=>k>=q[0]-1e-4),u=sg?`/wolf/kluea/rec/${sg[1]}/${pad(sg[2]+Math.floor((k-sg[0])*24*c.sp+.01),4)}.jpg`:v?`/wolf/kluea/v_${v}/${pad(1+pp(k*24+.01,VN[v]),4)}.jpg`:c.d?`/wolf/LS/${c.d}/${pad(1+Math.floor(k*24+.01),4)}.jpg`:`/wolf/${c.clip}/${pad(1+Math.round(c.lo*24)+pp(k*24+.01,Math.round((c.hi-c.lo)*24)),3)}.jpg`;if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.filter=c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:'';im.style.transformOrigin=sg&&sg[1]>'r20'&&sg[1]<'r23'?'100% 100%':'50% 45%';im.style.transform=sg?`scale(${(sg[1]>'r20'&&sg[1]<'r23'?1.09:1)*(sg[3]?1.14:1)*(1+(k-sg[0])*.008)})`:v?`scale(${(1.02+p*.05)*Z})`:'none'}
 if(re){const[f,a,b]=REAL[re],e=io(p),RZ=fr[2]/1920,W0=OW[f]||IM[f].naturalWidth,H0=W0*IM[f].naturalHeight/IM[f].naturalWidth,wz=lerp(a[2],b[2],e),ww=wz*RZ,x=lerp(a[0],b[0],e)+fr[0]/1920*wz+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+fr[1]/1920*wz+Math.sin(t*2.6+1)*.5,s=1920/ww,i=$('ri');if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-ww,x)),my=Math.max(0,Math.min(H0-ww*9/16,y));i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;if(c.ring!==undefined&&false){oval((640-mx)*s,(562-my)*s,400*s,58*s);ring=P(k,c.ring,.5)}}
 if(d3){Z>1?cam.setViewOffset(1920,1080,fr[0],fr[1],fr[2],fr[2]*9/16):cam.clearViewOffset();$('clean').style.background=SKY[idx.get(c.s)%SKY.length];d3[0]==='x'?sceneX(d3.slice(1),k,c.ev||[],c.p,c.e-c.s,idx.get(c.s)):scene3(d3,k,c.ev,c.p);if(ov)drawOver($('fl').getContext('2d'),d3,k,c.ev||[],IM,c.p)}
 draw('ci',ring);$('blk').style.opacity=c.black!==undefined&&n!=='K'?.86*io(P(k,c.black,.35)):0;
 const N=T.filter(x=>t>=x[0]&&t<x[1]);$('scr').style.opacity=Math.max(0,...N.filter(x=>'lq'.includes(x[2])).map(x=>P(t,x[0],.3)));const box=document.createElement('div');box.className='bx';$('txt').replaceChildren(box);
 for(const x of N){const d=document.createElement('div'),q=P(t,x[0],.16),b=x[4]||x[3],i=T.indexOf(x);d.className='tx '+x[2]+(x[2]==='k'&&idx.get(c.s)%2?' r':'');d.innerHTML=(x[3]&&x[4]?`<small>${x[3]}</small>`:'')+`<b>${b}</b>`;const mw=x[2]==='k'?1060:1700;$('txt').append(d);
  for(const e of d.children){const w=e.getBoundingClientRect().width;if(w>mw)e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*mw/w+'px'}
  if(x[2]==='l')for(const i of d.querySelectorAll('i')){const u=document.createElement('u');u.style.width=100*io(P(t,x[0]+.2,.3))+'%';i.append(u)}const s=q<1?1.7-.7*out(q):1+.045*Math.exp(-9*(t-x[0]-.16))*Math.cos((t-x[0])*38);d.style.opacity=Math.min(1,q*3);d.style.transform=`rotate(${(i%2?1.6:-1.8)}deg) scale(${s})`}
 for(const g of box.querySelectorAll('img'))await g.decode();const g=!cuts.some(c=>c.d)&&guide.find(g=>t>=g[0]&&t<g[1]);$('guide').textContent=g?g[2]:'';return n};
const TD=.34;let last=-1;
window.renderAt=async t=>{const st=$('st'),pv=$('prev'),c=at(t),k=t-c.s,pu=push.some(a=>Math.abs(a-c.s)<.02),sl=pu&&k<TD-.01;st.style.transform='';
 if(sl){if(last!==c.s){await paint(c.s-1/24);const q=st.cloneNode(true),f=q.querySelector('#fl'),g=q.querySelector('#gl');f.getContext('2d').drawImage($('fl'),0,0);g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.replaceChildren(q);last=c.s}
  const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 last=-1;pv.replaceChildren();pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!pu&&c.n!=='Ftitle'&&c.n!=='W')st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
