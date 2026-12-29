// Fastwork edit, same engine as the kluea one. data.json comes from build.py; window.renderAt(t) draws one frame.
import{fonts}from'../../loveza/hook/fonts.js';import{flat,drawOver,OV}from'./flat.js';import{scene3}from'./d3.js';
const $=i=>document.getElementById(i),P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),out=x=>1-(1-x)**4,io=x=>x*x*(3-2*x),lerp=(a,b,x)=>a+(b-a)*x;
// real pictures: news and company pictures found by the channel owner: [file, from [x,y,w], to [x,y,w], credit]
const H=n=>'@ภาพ: '+n;
const REAL={
 // 5th value = card: [width on screen, top]: the box (its height is the 4th number) sits as a framed card on a blurred copy of itself
 ad:['h_ad',[0,0,2560],[110,30,2380],H('Thairath Money / Fastwork')],bow:['h_bow',[0,0,2560],[180,0,2200],H('ไทยรัฐออนไลน์')],bowt:['h_bowt',[0,0,2560],[100,56,2360],H('ไทยรัฐออนไลน์')],face:['h_bow',[560,0,1500],[600,0,1380],H('ไทยรัฐออนไลน์')],
 ann:['h_ann',[30,30,2100,2140],0,H('Extreme IT'),[950,56]],notclose:['h_notclose',[40,40,2080,1200],0,H('Sanook'),[1560,90]],co:['h_co',[40,40,2080,1156],0,H('Talk About Market'),[1560,106]],team:['h_team',[60,60,2040,1290],0,H('Fastwork Blog'),[1080,36]],table:['h_table',[60,665,2040,1200],0,H('Brand Inside'),[1120,36]],com:['h_com',[40,40,2080,2690],0,H('ประชาชาติธุรกิจ'),[760,48]],box:['h_box',[60,50,2040,1330],0,H('Fastwork'),[1050,36]],
 move:['h_move',[0,0,1600],[60,30,1480],H('Fastwork')],old:['h_old',[0,0,2414],[60,40,2280],H('Techsauce')],ck:['h_ck',[0,20,2400],[70,34,2310],H('Forbes Thailand')],ck2:['h_std2',[70,0,2232],[70,30,2060],H('THE STANDARD')],ck3:['h_ck3',[0,20,2400],[60,34,2320],H('Forbes Thailand')],ck4:['h_std1',[84,0,2232],[84,10,2232],H('THE STANDARD')],ck5:['h_ck5',[0,60,2560],[330,80,2100],H('ไทยรัฐ')],cut:['h_cut',[0,240,2400],[0,1650,2400],H('Marketing Oops!')],
 prof:['h_prof',[0,0,1650],[60,20,1520],H('Fastwork')],strong:['h_strong',[0,0,2048],[0,16,1960],H('Marketing Oops!')],show:['h_show',[60,0,1840],[170,40,1680],H('Marketing Oops!')],laptop:['h_man',[300,500,4600],[700,640,3900],H('THE STANDARD')]};
const VN={dark:264,chat:123,cafe:264,design:264,walk:264,barista:264};
const{cuts,T,push,D,guide}=await(await fetch('data.json')).json();await fonts();window.DUR=D;
const IM={};for(const k of new Set([...Object.values(REAL).map(r=>r[0])])){const i=new Image();i.src=`/wolf/fastwork/${k}.jpg`;await i.decode();IM[k]=i}
const oval=(x,y,r,q)=>$('ci').setAttribute('d',`M${x-r*.6} ${y-q} C${x+r*.5} ${y-q*1.5} ${x+r*1.2} ${y-q*.4} ${x+r*.95} ${y+q*.5} C${x+r*.6} ${y+q*1.45} ${x-r*.75} ${y+q*1.35} ${x-r} ${y+q*.3} C${x-r*1.2} ${y-q*.5} ${x-r*.6} ${y-q*1.4} ${x+r*.3} ${y-q*1.2}`);
const draw=(id,p)=>{const e=$(id);e.style.display=p>0?'':'none';e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-p};
const pp=(f,n)=>{const m=Math.floor(f)%(2*n-2);return m<n?m:2*n-2-m},pad=(n,d)=>String(n).padStart(d,'0');
const at=t=>cuts.find(c=>t>=c.s-1e-4&&t<c.e-1e-4)||cuts.at(-1);
const paint=async t=>{const c=at(t),n=c.n,k=Math.max(0,t-c.s),p=k/(c.e-c.s),d3=n.startsWith('3D')&&n.slice(2),fl=n[0]==='F'&&n.slice(1),re=n[0]==='R'&&n.slice(1),v=n[0]==='V'&&n.slice(1),w=n==='W',ov=OV.includes(d3);let ring=0;
 $('gl').style.display=d3?'':'none';$('re').style.display=re?'':'none';$('fl').style.display=fl||ov?'':'none';const im=$('im');im.style.display=w||v?'':'none';
 $('cr').className=['ck','ck3','team'].includes(re)?'lf':'';$('cr').textContent=re?REAL[re][3].slice(1):v?'ภาพประกอบ: Pexels':'';
 if(fl)flat($('fl').getContext('2d'),fl,k,c.ev||[],IM,c.p);
 if(w||v){const u=v?`/wolf/fastwork/v_${v}/${pad(1+pp(k*24+.01,VN[v]),4)}.jpg`:c.d?`/wolf/LS/${c.d}/${pad(1+Math.floor(k*24+.01),4)}.jpg`:`/wolf/${c.clip}/${pad(1+Math.round(c.lo*24)+pp(k*24+.01,Math.round((c.hi-c.lo)*24)),3)}.jpg`;if(im.getAttribute('src')!==u){im.src=u;await im.decode()}
  im.style.filter=c.black!==undefined?`grayscale(${P(k,c.black,.3)})`:'';im.style.transform=v?`scale(${1.02+p*.05})`:'none'}
 const card=re&&REAL[re][4];$('cb').style.display=$('cd').style.display=card?'':'none';
 if(card){const[f,a]=REAL[re],[cw,top]=card,s=cw/a[2]*(1+.03*p),h=a[3]*s,src=IM[f].getAttribute('src');for(const j of['cb','cj'])if($(j).getAttribute('src')!==src){$(j).setAttribute('src',src);await $(j).decode()}
  $('cd').style.cssText=`left:${960-a[2]*s/2}px;top:${top-(h-a[3]*cw/a[2])/2}px;width:${a[2]*s}px;height:${h}px`;$('cj').style.cssText=`width:${IM[f].naturalWidth}px;transform:scale(${s}) translate(${-a[0]}px,${-a[1]}px)`}
 $('ri').style.display=card?'none':'';
 if(re&&!card){const[f,a,b]=REAL[re],e=io(p),W0=IM[f].naturalWidth,H0=IM[f].naturalHeight,ww=lerp(a[2],b[2],e),x=lerp(a[0],b[0],e)+Math.sin(t*1.9)*.6,y=lerp(a[1],b[1],e)+Math.sin(t*2.6+1)*.5,s=1920/ww,i=$('ri');if(i.getAttribute('src')!==IM[f].getAttribute('src')){i.setAttribute('src',IM[f].getAttribute('src'));await i.decode()}
  i.style.width=W0+'px';const mx=Math.max(0,Math.min(W0-ww,x)),my=Math.max(0,Math.min(H0-ww*9/16,y));i.style.transform=`scale(${s}) translate(${-mx}px,${-my}px)`;if(c.ring!==undefined&&false){oval((640-mx)*s,(562-my)*s,400*s,58*s);ring=P(k,c.ring,.5)}}
 $('clean').style.filter=c.p==='night'?`brightness(${1-.6*io(P(k,(c.ev||[0])[0],.8))})`:'';if(d3){scene3(d3,k,c.ev,c.p);if(ov)drawOver($('fl').getContext('2d'),d3,k,c.ev||[],IM,c.p)}
 draw('ci',ring);$('blk').style.opacity=c.black!==undefined?.86*io(P(k,c.black,.35)):0;
 const N=T.filter(x=>t>=x[0]&&t<x[1]);$('scr').style.opacity=Math.max(0,...N.filter(x=>'lq'.includes(x[2])).map(x=>P(t,x[0],.3)));const box=document.createElement('div');box.className='bx';$('txt').replaceChildren(box);
 for(const x of N){const d=document.createElement('div'),q=out(P(t,x[0],.3));d.className='tx '+x[2];d.innerHTML=(x[3]?`<small>${x[3]}</small>`:'')+(x[4]?`<b>${x[4]}</b>`:'')+(x[2]==='l'&&x[4]?`<hr style="width:${340*io(P(t,x[0]+.15,.35))}px">`:'');d.style.opacity=q;d.style.translate=`0 ${(1-q)*36}px`;(x[2]==='b'?box:$('txt')).append(d)}
 for(const g of box.querySelectorAll('img'))await g.decode();const g=!cuts.some(c=>c.d)&&guide.find(g=>t>=g[0]&&t<g[1]);$('guide').textContent=g?g[2]:'';return n};
const TD=.34;let last=-1;
window.renderAt=async t=>{const st=$('st'),pv=$('prev'),c=at(t),k=t-c.s,pu=push.some(a=>Math.abs(a-c.s)<.02),sl=pu&&k<TD-.01;st.style.transform='';
 if(sl){if(last!==c.s){await paint(c.s-1/24);const q=st.cloneNode(true),f=q.querySelector('#fl'),g=q.querySelector('#gl');f.getContext('2d').drawImage($('fl'),0,0);g.getContext('2d').drawImage($('gl'),0,0);q.removeAttribute('id');q.style.cssText='position:absolute;inset:0;overflow:hidden';await Promise.all([...q.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>0)));pv.replaceChildren(q);last=c.s}
  const e=io(Math.min(1,(k+1/24)/TD));pv.style.transform=`translateX(${-e*1920}px)`;const n=await paint(t);st.style.transform=`translateX(${(1-e)*1920}px)`;return n}
 last=-1;pv.replaceChildren();pv.style.transform='';const n=await paint(t);if(t>.3&&k<.3&&!pu&&c.n!=='Ftitle'&&c.n!=='W')st.style.transform=`scale(${1+.05*(1-out(P(k,0,.3)))})`;return n};
window.ready=1;
