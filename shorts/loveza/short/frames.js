// node frames.js <page.html> <outdir> <seconds> [still,times]   (NM = node_modules, 24 fps)
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.jpg':'image/jpeg','.woff2':'font/woff2'},[,,pg,out,dur,stills]=process.argv;fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=u.startsWith('/real/')?path.join(process.env.REAL,u.slice(6)):u.startsWith('/nm/')?path.join(process.env.NM,u.slice(4)):path.join(__dirname,'../..',u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const L=stills?stills.split(',').map(Number):[...Array(Math.round(dur*24))].map((_,i)=>i/24);let n=0;
 await Promise.all([0,1].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${srv.address().port}/loveza/short/${pg}`);await p.waitForFunction('window.ready',null,{timeout:90000});
  while(n<L.length){const i=n++;await p.evaluate(async t=>{await renderAt(t)},L[i]);await p.screenshot({path:`${out}/f_${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})}}));
 await b.close();srv.close()});
