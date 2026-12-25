const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const {spawn}=require('child_process');
const [,,mode,...a]=process.argv;
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking']});
const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,600)));p.on('console',m=>m.type()=='error'&&console.log(m.text().slice(0,300)));p.setDefaultTimeout(900000);await p.setContent('<body></body>');
const F=[['Inter','800','Inter-ExtraBold'],['Inter','900','Inter-Black'],['Inter','700','Inter-Bold']].map(([f,w,n])=>[f,w,fs.readFileSync('/usr/share/fonts/opentype/inter/'+n+'.otf').toString('base64')]);
await p.evaluate(async F=>{for(const[f,w,d]of F){const x=new FontFace(f,`url(data:font/otf;base64,${d})`,{weight:w});await x.load();document.fonts.add(x)}},F);
await p.evaluate(tl=>{window.TL=tl},JSON.parse(fs.readFileSync('tl.json')));await p.addScriptTag({path:'anim.out.js'});
const get=async t=>Buffer.from((await p.evaluate(t=>frame(t),t)).split(',')[1],'base64');
if(mode=='stills'){fs.mkdirSync('st',{recursive:true});for(const s of a){const t0=Date.now(),t=+s;fs.writeFileSync(`st/${t.toFixed(2).padStart(5,'0')}.jpg`,await get(t));const bad=await p.evaluate(()=>boxes.filter(b=>b[1]<65||b[3]>1015||b[2]<269||b[4]>1248||(b[4]>900&&b[2]<1248&&b[3]>920)));console.log(s,Date.now()-t0,'ms',JSON.stringify(bad))}}
else{const[i0,i1,out]=[+a[0],+a[1],a[2]];const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-r','30',out],{stdio:['pipe','inherit','inherit']});const t0=Date.now();
for(let i=i0;i<i1;i++){const d=await get(i/30);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r));if((i-i0)%30==0)console.log(i,((Date.now()-t0)/1000).toFixed(0)+'s')}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done')}
await b.close()})()
