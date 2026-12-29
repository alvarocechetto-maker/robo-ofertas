// node quadro.js <ep> <folha|mp4> [n partes] [parte]
const fs=require('fs'),{spawn}=require('child_process');const{chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const[,,ep,modo,np='1',pt='0']=process.argv,D='/tmp/cv/'+ep+'/',L=JSON.parse(fs.readFileSync(D+'linha.json'));
const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});g.on('pageerror',e=>{console.log('ERRO',e.message);process.exit(1)});
const f=fs.readFileSync('/tmp/cv/lilita.woff2').toString('base64');
const js=fs.readFileSync('/tmp/cv/curio.js','utf8').replace(/module\.exports.*/,'')+fs.readFileSync('/tmp/cv/lib.js','utf8')+fs.readFileSync(`/tmp/cv/${ep}.js`,'utf8');
await g.setContent(`<style>@font-face{font-family:"Lilita One";src:url(data:font/woff2;base64,${f})}body{margin:0;background:#000}svg{display:block}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"></svg><script>const LINHA=${JSON.stringify(L)};${js}</script>`);
await g.evaluate('document.fonts.load("40px \'Lilita One\'").then(()=>document.fonts.ready)');
const cdp=await g.context().newCDPSession(g);const tira=async(t,q=93)=>{await g.evaluate(`draw(${t})`);return Buffer.from((await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:q,optimizeForSpeed:true})).data,'base64')};
if(modo=='folha'){fs.mkdirSync(D+'f',{recursive:true});const a=process.argv.slice(5).map(Number);const ts=a.length?a:L.seg.flatMap(([x,y])=>[.15,.5,.88].map(k=>x+(y-x)*k));for(const[i,t]of ts.entries())fs.writeFileSync(`${D}f/${String(i).padStart(3,'0')}.jpg`,await tira(t,80));await b.close();return}
const T=Math.round(L.dur*30),n=+np,p=+pt,i0=Math.round(T*p/n),i1=Math.round(T*(p+1)/n);const ff=spawn('ffmpeg',`-y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -threads 1 ${D}p${p}.mp4`.split(' '),{stdio:['pipe','inherit','inherit']});
for(let i=i0;i<i1;i++){if(!ff.stdin.write(await tira(i/30)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
