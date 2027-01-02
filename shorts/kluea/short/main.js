// guyknid Short, 1080x1920: same flat collage as the SKA short. Pictures and video frames come from outside git (WOLF).
const c=document.getElementById('c'),x=c.getContext('2d'),D=await(await fetch('data.json')).json(),A={},P={};
const LEN=await(await fetch('lens.json')).json(),GIF={"spark": ["a_spark4", 25], "nod": ["a_nod8", 30], "shock": ["a_shock3", 25]};
const load=u=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(new Error(u));i.src=u});
await Promise.all([['shop','cu/shop.jpg'],['who','who_c.png'],['owner','cu/owner.png'],['coin','cu/s2.png'],['inside','inside.jpg'],['cover','cover_full.jpg'],['logo','logo.png']].map(async([k,u])=>A[k]=await load('/wolf/kluea/'+u)));
await Promise.all(['700 40px K','700 40px M'].map(f=>document.fonts.load(f,'กA1')));
const INK='#1d2230',RED='#c4202f',GRN='#14854c',BLU='#1f3f9e',YEL='#fdc220',GRY='#7d828e',cl=v=>Math.max(0,Math.min(1,v)),p=(k,a,d)=>cl((k-a)/d),out=v=>1-(1-v)**3,io=v=>v*v*(3-2*v),back=v=>v<=0?0:1+2.2*(v-1)**3+1.2*(v-1)**2,lerp=(a,b,v)=>a+(b-a)*v,rnd=n=>{const s=Math.sin(n*127.1+3)*43758.5;return s-Math.floor(s)};
const at=(X,Y,r,s,f)=>{x.save();x.translate(X,Y);x.rotate(r||0);x.scale(s,s);f();x.restore()},sh=(b,y,C='#0005')=>{x.shadowColor=C;x.shadowBlur=b;x.shadowOffsetY=y},T=(s,X,Y,z,C=INK,a='center',f='M')=>{x.font=`700 ${z}px ${f}`;x.textAlign=a;x.fillStyle=C;x.fillText(s,X,Y)};
const bg=(fl=0)=>{let g=x.createRadialGradient(540,800,100,540,900,1250);g.addColorStop(0,'#fff');g.addColorStop(1,'#e4ddcd');x.fillStyle=g;x.fillRect(0,0,1080,1920);if(fl){g=x.createLinearGradient(0,fl,0,1920);g.addColorStop(0,'#d9d0bb');g.addColorStop(1,'#ebe4d4');x.fillStyle=g;x.fillRect(0,fl,1080,1920-fl)}},foot=(X,Y,w,o=.3)=>{x.save();x.translate(X,Y);x.scale(1,.12);const g=x.createRadialGradient(0,0,0,0,0,w*.6);g.addColorStop(0,`rgba(0,0,0,${o})`);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.beginPath();x.arc(0,0,w*.6,0,7);x.fill();x.restore()};
const cover=(i,W,H,fx=.5,fy=.5)=>{const s=Math.max(W/i.width,H/i.height),w=W/s,h=H/s;x.drawImage(i,(i.width-w)*fx,(i.height-h)*fy,w,h,-W/2,-H/2,W,H)},win=(i,W,H,b=14,fx,fy)=>{x.save();sh(36,18);x.fillStyle='#fff';x.fillRect(-W/2-b,-H/2-b,W+2*b,H+2*b);x.restore();if(i)cover(i,W,H,fx,fy)};
// one picture fills the whole screen (crops: shots.json, made by prep.py); t = when it starts inside the scene
const full=(n,k,t=0)=>x.drawImage(P[`/wolf/kluea/sh/${n}/${String(Math.min(LEN[n],Math.floor(Math.max(0,k-t)*24+.01)+1)).padStart(4,'0')}.jpg`],0,0,1080,1920);
const seq=(k,L)=>{const q=L.filter(q=>k>=q[1]-1e-3).at(-1);full(q[0],k,q[1])};
const gif=(n,k,X,Y,w,h,t=.3,r=.04)=>{const q=back(p(k,t,.28));if(q>0){const[d,l]=GIF[n];at(X,Y,r,q,()=>win(P[`/wolf/ska2/${d}/${String(Math.floor(Math.max(0,k-t)*24)%l+1).padStart(4,'0')}.jpg`],w,h,12))}};
const cut=(n,X,Y,w,k,t=0)=>{const q=back(p(k,t-.05,.3));if(q>0)at(X,Y,0,lerp(.7,1,q),()=>{const i=A[n],h=w*i.height/i.width;x.save();sh(46,10,'#0008');x.drawImage(i,-w/2,-h,w,h);x.restore()})};
const tag=()=>{x.font='700 30px K';const s='ภาพ: YouTube กาย หงิด',w=x.measureText(s).width+28;x.fillStyle='#000a';x.fillRect(24,24,w,46);T(s,38,57,30,'#fff','left','K')};
const front=(k,g)=>{const I=A.shop,h=1920,w=I.width*h/I.height;x.save();x.filter=`grayscale(${g}) brightness(${1-.18*g})`;x.drawImage(I,540-w/2,-120,w,h*1.07);x.restore()};
const S={
 hook(k){front(k,.75);cut('who',540,1930,820,k,0);tag()},
 owner(k){front(k,0);cut('owner',540,1935,1500,k);gif('spark',k,540,450,760,570,.55,-.02);tag()},
 shop(k){seq(k,CUT.shop);tag()},
 game(k){seq(k,CUT.game);tag()},
 first(k){seq(k,CUT.first);tag()},
 queue(k){seq(k,CUT.queue);tag()},
 many(k){seq(k,CUT.many);gif('nod',k,540,1450,700,500,D.cue.profit+.02,.02);for(let i=0;i<9;i++){const v=back(p(k,D.cue.profit+.1+i*.04,.3));if(v>0)at(76+i*116,1905,0,v,()=>{const c=A.coin,h=170*c.height/c.width;x.drawImage(c,-85,-h,170,h)})}tag()},
 books(k){seq(k,CUT.books);gif('shock',k,540,1520,680,680,D.cue.shock+.45,.02);tag()},
 why(k){x.save();x.filter='grayscale(1) brightness(.55)';at(540,960,0,1,()=>cover(A.inside,1080,1920,.55));x.restore();cut('who',540,1930,820,k,0);tag()},
 // only the owner's cover of the full clip; the same cover, out of focus, fills the rest of the screen
 stop(k){const I=A.cover,q=out(p(k,-.05,.35));x.save();x.filter='blur(38px) brightness(.6)';at(540,960,0,1.1,()=>cover(I,1080,1920));x.restore();at(540,570,0,lerp(1.1,1,q),()=>{x.save();sh(50,16,'#000c');x.fillRect(-540,-304,1080,608);x.restore();x.drawImage(I,-540,-304,1080,608)});
  // the channel, then a button that a pointer clicks (above the part YouTube covers with its own buttons)
  const c=back(p(k,.35,.35));if(c>0)at(540,1235,0,c,()=>{x.save();sh(30,12,'#0009');x.fillStyle='#fff';x.beginPath();x.roundRect(-440,-125,880,250,125);x.fill();x.restore();x.drawImage(A.logo,-425,-110,220,220);T('ARTY CLIPS',-175,8,86,INK,'left');T('@ARTYCLIP-y1k',-172,72,50,GRY,'left')});
  const b=back(p(k,.8,.35)),d=p(k,1.45,.12)-p(k,1.6,.2),on=k>1.55;if(b>0)at(540,1480,0,b*(1-.09*d),()=>{x.save();sh(28,12,'#0009');x.fillStyle=on?GRN:RED;x.beginPath();x.roundRect(-270,-85,540,170,85);x.fill();x.restore();T(on?'ติดตามแล้ว':'กดติดตาม',0,30,on?84:96,'#fff')});
  const h=out(p(k,.95,.5));if(h>0)at(lerp(1000,690,h),lerp(1800,1510,h),0,2.1*(1-.12*d),()=>{x.save();sh(14,6,'#0008');x.beginPath();x.moveTo(0,0);for(const[u,v]of[[0,68],[16,53],[27,78],[40,72],[29,48],[51,48]])x.lineTo(u,v);x.closePath();x.fillStyle='#fff';x.fill();x.restore();x.strokeStyle=INK;x.lineWidth=5;x.lineJoin='round';x.stroke()})}
};
const CUT=D.cut,NEED={owner:['spark'],many:['nod'],books:['shock']};
// subtitle of the spoken words, always on the same line in the middle; the word being said is yellow (times: subs.json)
const SUB=await(await fetch('subs.json')).json(),sub=t=>{const q=SUB.find(q=>t>=q[1][0]-.02&&t<q[0]);if(!q)return;const W=q.slice(1);let z=112;const w=()=>{x.font=`700 ${z}px M`;return W.map(a=>x.measureText(a[1]).width)};let m=w(),n=m.reduce((a,b)=>a+b);if(n>980){z*=980/n;m=w();n=m.reduce((a,b)=>a+b)}const e=out(p(t,q[1][0]-.06,.16));at(540,985,0,lerp(.85,1,e),()=>{x.lineJoin='round';let X=-n/2;x.save();sh(16,8,'#0008');x.strokeStyle=INK;x.lineWidth=26;x.textAlign='left';W.forEach((a,i)=>{x.strokeText(a[1],X,0);X+=m[i]});x.restore();X=-n/2;W.forEach((a,i)=>{const on=t>=a[0]-.02&&(i+1>=W.length||t<W[i+1][0]-.02);T(a[1],X,0,z,on?YEL:'#fff','left');X+=m[i]})})};
window.renderAt=async t=>{t=Math.min(t,D.D-1e-3);const[n,s,e]=D.sc.find(q=>t>=q[1]-1e-6&&t<q[2])||D.sc.at(-1);const L=[],f=(d,i)=>`/wolf/${d}/${String(i).padStart(4,'0')}.jpg`;for(const m of NEED[n]||[]){const[d,l]=GIF[m];for(let i=1;i<=l;i++)L.push(f('ska2/'+d,i))}for(const[c]of CUT[n]||[])for(let i=1;i<=LEN[c];i++)L.push(f('kluea/sh/'+c,i));for(const u in P)if(!L.includes(u))delete P[u];await Promise.all(L.filter(u=>!P[u]).map(async u=>P[u]=await load(u)));x.setTransform(1,0,0,1,0,0);x.imageSmoothingQuality='high';x.globalAlpha=1;S[n](t-s);sub(t)};
await renderAt(0);window.ready=1;
