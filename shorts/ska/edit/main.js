// SKA edit. data.json comes from build.py; window.renderAt(t) draws one frame.
import{fonts}from'../../loveza/hook/fonts.js';import{flat,drawOver,OV}from'./flat.js';import{scene3,hideAll}from'./d3.js';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
// real pictures = YouTube covers, credited by clip title: [file, from [x,y,w], to [x,y,w], credit]
const RV='“SKA หมูกะทะ กินจริง รีวิวจริง”',OP='“เปิดร้าน Ska หมูกะทะวันแรก”';
const REAL={menu:['menu_real',[40,200,1590],[470,320,1190],'@Wongnai',[1385,632,235,165]],shop:['shop_real',[60,10,2600],[430,40,1900],'@Facebook “SKA หมูกะทะ”'],plate:['plate_hq',[40,30,1500],[110,70,1390],RV],grill:['rev1',[780,350,500],[800,368,440],RV],bie:['rev1',[215,138,640],[250,142,580],RV],sign:['rev1',[0,0,640],[0,0,600],RV],
 signbie:['open',[440,0,640],[465,0,590],OP],opening:['open',[90,0,1000],[120,0,940],OP],bie2:['open',[290,100,620],[325,105,560],OP],surp:['surp',[0,0,1280],[0,0,1190],'“เซอร์ไพรส์ทีมงานครั้งใหญ่ เปิดร้านสกาหมูกะทะ”'],
 logo:['kom',[320,40,490],[340,45,450],'คมชัดลึกออนไลน์'],kom:['kom',[0,0,1280],[20,8,1235],'คมชัดลึกออนไลน์'],drama:['drama',[0,0,640],[15,5,600],'DRAMA NEWs'],talk:['talk',[130,60,680],[160,70,620],'“กิน ska หมูกะทะ กระแสดราม่าหนัก”'],
 noodle:['noodle',[640,70,640],[700,90,580],'“Ska ก๋วยเตี๋ยวไก่มะระบุฟเฟ่ต์”'],br2:['br2',[380,0,900],[420,0,820],'“เปิดร้าน SKA หมูกะทะ สาขา2 วันแรก”'],teenoi:['teenoi',[0,0,640],[20,8,600],'กุ๊กขี้เมา'],china:['china',[540,125,580],[560,130,540],'“เที่ยวบินแรกจากจีน”']};
const VN={grill:180,pot:156,night:264,home:180,empty:204,empty1:216,street:216,scroll:192,crowd:192,table:216};
const{cuts,T,push,D,guide}=await(await fetch('data.json')).json();await fonts();window.DUR=D;
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0]),'p_bie'])){const i=new Image();i.src=`/wolf/ska/${k}.jpg`;await i.decode();IM[k]=i}
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
const pp=(f,n)=>{const m=Math.floor(f)%(2*n-2);return m<n?m:2*n-2-m},pad=(n,d)=>String(n).padStart(d,'0');
const at=t=>cuts.find(c=>t>=c.s-1e-4&&t<c.e-1e-4)||cuts.at(-1);
const paint=async t=>{const c=at(t),n=c.n,k=Math.max(0,t-c.s),p=k/(c.e-c.s),d3=n.startsWith('3D')&&n.slice(2),fl=n[0]==='F'&&n.slice(1),re=n[0]==='R'&&n.slice(1),v=n[0]==='V'&&n.slice(1),w=n==='W',ov=OV.includes(d3);let ring=0;
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('fl').style.display=fl||ov?'':'none';const im=$('im');im.style.display=w||v?'':'none';
 $('cr').textContent=re?'ภาพ: '+(REAL[re][3][0]==='@'?REAL[re][3].slice(1):'YouTube '+REAL[re][3]):v?'ภาพประกอบ: Pexels':'';
 if(fl)flat($('fl').getContext('2d'),fl,k,c.ev||[],IM,c.p);
 if(w||v){const u=v?`/wolf/ska/v_${v}/${pad(1+pp(k*24+.01,VN[v]),4)}.jpg`:c.d?`/wolf/LS/${c.d}/${pad(1+Math.floor(k*24+.01),4)}.jpg`:`/wolf/${c.clip}/${pad(1+Math.round(c.lo*24)+pp(k*24+.01,Math.round((c.hi-c.lo)*24)),3)}.jpg`;if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.filter=c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:'';im.style.transform=v?`scale(${1.02+p*.05})`:'none'}
 if(re){const[f,a,b]=REAL[re],e=io(p),W0=IM[f].naturalWidth,H0=IM[f].naturalHeight,ww=lerp(a[2],b[2],e),x=lerp(a[0],b[0],e)+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+Math.sin(t*2.6+1)*.5,s=1920/ww,i=$('ri');if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-ww,x)),my=Math.max(0,Math.min(H0-ww*9/16,y));i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;if(c.ring!==undefined&&REAL[re][4]){const[a,b,q,h]=REAL[re][4];oval((a-mx)*s,(b-my)*s,q*s,h*s);ring=P(k,c.ring,.35)}else if(c.ring!==undefined&&re==='kom'){oval((640-mx)*s,(562-my)*s,400*s,58*s);ring=P(k,c.ring,.5)}}
 if(d3){scene3(d3,k,c.ev,c.p);if(ov)drawOver($('fl').getContext('2d'),d3,k,c.ev||[],IM,c.p)}
 draw('ci',ring);$('blk').style.opacity=c.black!==undefined?.86*io(P(k,c.black,.35)):0;
 const N=T.filter(x=>t>=x[0]&&t<x[1]);$('scr').style.opacity=Math.max(0,...N.filter(x=>'lq'.includes(x[2])).map(x=>P(t,x[0],.3)));const box=document.createElement('div');box.className='bx';$('txt').replaceChildren(box);
 for(const x of N){const d=document.createElement('div'),q=out(P(t,x[0],.3));d.className='tx '+x[2];d.innerHTML=(x[3]?`<small>${x[3]}</small>`:'')+(x[4]?`<b>${x[4]}</b>`:'')+(x[2]==='l'&&x[4]?`<hr style="width:${340*io(P(t,Math.max(x[0]+.15,.12),.35))}px">`:'');d.style.opacity=q;d.style.translate=`0 ${(1-q)*36}px`;if(x[0]<0)d.style.transform+=` scale(${1+.55*(1-out(P(t,0,.28)))})`;(x[2]==='b'?box:$('txt')).append(d)}
 for(const g of box.querySelectorAll('img'))await g.decode();const g=!cuts.some(c=>c.d)&&guide.find(g=>t>=g[0]&&t<g[1]);$('guide').textContent=g?g[2]:'';return n};
const TD=.34;let last=-1;
window.renderAt=async t=>{const st=$('st'),pv=$('prev'),c=at(t),k=t-c.s,pu=push.some(a=>Math.abs(a-c.s)<.02),sl=pu&&k<TD-.01;st.style.transform='';
 if(sl){if(last!==c.s){await paint(c.s-1/24);const q=st.cloneNode(true),f=q.querySelector('#fl'),g=q.querySelector('#gl');f.getContext('2d').drawImage($('fl'),0,0);g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.replaceChildren(q);last=c.s}
  const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 last=-1;pv.replaceChildren();pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!pu&&c.n!=='Ftitle'&&c.n!=='W')st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
