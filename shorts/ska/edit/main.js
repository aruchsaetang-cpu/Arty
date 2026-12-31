// SKA edit. data.json comes from build.py; window.renderAt(t) draws one frame.
import{scene3}from'./d3.js';import{collage,chapter,gifScene,labels,cards,setVN,A,photo}from'./cut.js';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
// real pictures, each used once: [file, width the boxes are measured in, from [x,y,w], to [x,y,w], credit, ring [x,y,rx,ry]]. s:1 = a small picture, shown in a frame and never blown up
const RV='YouTube “SKA หมูกะทะ กินจริง รีวิวจริง”';
const REAL={menu:['x_menu',1672,[40,200,1590],[200,240,1440],'Wongnai',[1385,632,235,165]],shop:['shop_real',2712,[60,10,2600],[150,20,2450],'Facebook “SKA หมูกะทะ”'],plate:['x_plate',0,[0,0,1],[.03,.03,.94],RV],grill:['x_rev1',0,[0,0,1],[.03,.03,.94],RV],opening:['x_open',0,[0,0,1],[.03,.03,.94],'YouTube “เปิดร้าน Ska หมูกะทะวันแรก”'],
 kom:['kom',0,0,0,'คมชัดลึกออนไลน์'],drama:['drama',0,0,0,'YouTube DRAMA NEWs'],talk:['talk',0,0,0,'YouTube “กิน ska หมูกะทะ กระแสดราม่าหนัก”'],noodle:['noodle',0,0,0,'YouTube “Ska ก๋วยเตี๋ยวไก่มะระบุฟเฟ่ต์”'],br2:['br2',0,0,0,'YouTube “เปิดร้าน SKA หมูกะทะ สาขา2 วันแรก”'],china:['china',0,0,0,'YouTube “เที่ยวบินแรกจากจีน”']};
const{cuts,T,push,D,VN}=await(await fetch('data.json')).json();setVN(VN);await Promise.all(['700 50px K','400 50px K','700 50px M'].flatMap(f=>['ก','A'].map(a=>document.fonts.load(f,a))));window.DUR=D;
const IM={};for(const[f]of Object.values(REAL)){const i=new Image();i.src=`/wolf/ska/${f}.jpg`;await i.decode();IM[f]=i}
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p},pad=(n,d)=>String(n).padStart(d,'0');
const at=t=>cuts.find(c=>t>=c.s-1e-4&&t<c.e-1e-4)||cuts.at(-1);
const paint=async t=>{const c=at(t),n=c.n,k=Math.max(0,t-c.s),p=k/(c.e-c.s),d3=n.startsWith('3D')&&n.slice(2),x=n[0]==='X'&&n.slice(1),re=n[0]==='R'&&n.slice(1),v=n[0]==='V'&&n.slice(1),gi=n[0]==='G'&&n.slice(1),w=n==='W',small=re&&!REAL[re][2];let ring=0;
 const g=$('fl').getContext('2d'),show=(i,b)=>$(i).style.display=b?'':'none';show('gl',d3);show('re',re&&!small);show('im',w||v);show('fl',x||gi||small||n==='Ftitle'||c.b||c.card);
 $('cr').textContent=re?'ภาพ: '+REAL[re][4]:v?(/^r\d/.test(v)?'ภาพจากคลิปร้าน SKA บน YouTube':/^y\d/.test(v)?'ภาพจาก YouTube':'ภาพประกอบ: Pexels'):'';$('cr').style.color=small?'#1d2230':'#fff';$('cr').style.textShadow=small?'none':'';$('src').textContent=c.src||'';show('src',c.src);$('src').className=(c.src||'').includes('สมมุติ')?'a':'';
 if(x)await collage(g,x,k,c.ev||[],c.e-c.s);if(gi)await gifScene(g,gi,k);if(n==='Ftitle')await chapter(g,k,c.p);if(small)await photo(g,IM[REAL[re][0]],k,re==='kom'?c.ring:undefined);if(d3){scene3(d3,k,c.ev,c.p);if(c.b)await labels(g,k,c.b)}if(w&&c.card)await cards(g,t,c.card);
 if(w||v){const im=$('im'),u=v?`/wolf/ska/v_${v}/${pad(1+Math.min(VN[v]-1,Math.floor((c.o+k*c.sp)*24+.01)),4)}.jpg`:`/wolf/LS/${c.d}/${pad(1+Math.floor(k*24+.01),4)}.jpg`;if(im.getAttribute('src')!==u){im.src=u;await im.decode()}im.style.filter=c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:''}
 if(re&&!small){const[f,W,a0,b0,,rg]=REAL[re],e=io(p),W0=W||IM[f].naturalWidth,H0=W0*IM[f].naturalHeight/IM[f].naturalWidth,m=W?1:W0,a=a0.map(q=>q*m),b=b0.map(q=>q*m),ww=lerp(a[2],b[2],e),X=lerp(a[0],b[0],e),Y=lerp(a[1],b[1],e),s=1920/ww,i=$('ri');if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-ww,X)),my=Math.max(0,Math.min(H0-ww*9/16,Y));i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;if(c.ring!==undefined&&rg){oval((rg[0]-mx)*s,(rg[1]-my)*s,rg[2]*s,rg[3]*s);ring=P(k,c.ring,.35)}}
 draw('ci',ring);$('blk').style.opacity=c.black!==undefined?.86*io(P(k,c.black,.35)):0;
 const N=T.filter(q=>t>=q[0]&&t<q[1]);$('scr').style.opacity=Math.max(0,...N.map(q=>P(t,q[0],.3)));$('txt').replaceChildren();
 for(const q of N){const d=document.createElement('div'),u=P(t,q[0],.16),i=T.indexOf(q);d.className='tx l'+(c.up?' up':'');d.innerHTML=(q[3]?`<small>${q[3]}</small>`:'')+`<b>${q[4]}</b>`;$('txt').append(d);
  for(const e of d.children){const W=e.getBoundingClientRect().width;if(W>1700)e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*1700/W+'px'}
  for(const e of d.querySelectorAll('i')){const h=document.createElement('u');h.style.width=100*io(P(t,q[0]+.2,.3))+'%';e.append(h)}
  d.style.opacity=Math.min(1,u*3);d.style.transform=`rotate(${i%2?1.6:-1.8}deg) scale(${u<1?1.7-.7*out(u):1+.045*Math.exp(-9*(t-q[0]-.16))*Math.cos((t-q[0])*38)})`}
 if(c.tag){const d=document.createElement('div');d.className='tag';d.textContent=c.tag;d.style.opacity=Math.min(1,k/.12);$('txt').append(d)}
 return n};
const TD=.34;let last=-1;
window.renderAt=async t=>{const st=$('st'),pv=$('prev');if(t<.02){await paint(0);const g=$('fl').getContext('2d');g.setTransform(1,0,0,1,0,0);$('fl').style.display='';$('txt').replaceChildren();$('cr').textContent='';$('scr').style.opacity=0;g.drawImage(A.cover,0,0,1920,1080);return'cover'} // the owner's cover is the very first frame
 const c=at(t),k=t-c.s,pu=push.some(a=>Math.abs(a-c.s)<.02),sl=pu&&k<TD-.01;st.style.transform='';
 if(sl){if(last!==c.s){await paint(c.s-1/24);const q=st.cloneNode(true),f=q.querySelector('#fl'),g=q.querySelector('#gl');f.getContext('2d').drawImage($('fl'),0,0);g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.replaceChildren(q);last=c.s}
  const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 last=-1;pv.replaceChildren();pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!pu&&c.n!=='Ftitle'&&c.n!=='W')st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
