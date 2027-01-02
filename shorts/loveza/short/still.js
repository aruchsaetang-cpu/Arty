// node still.js <page.html> <out.jpg>   (NM = node_modules)
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const T={'.js':'text/javascript','.html':'text/html','.css':'text/css','.woff2':'font/woff2'},[,,pg,out]=process.argv;
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=u.startsWith('/nm/')?path.join(process.env.NM,u.slice(4)):path.join(__dirname,'../..',u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log(m.text()));
 await p.goto(`http://127.0.0.1:${srv.address().port}/loveza/short/${pg}`);await p.waitForFunction('window.ready',null,{timeout:90000});await p.screenshot({path:out,type:'jpeg',quality:92});await b.close();srv.close()});
