// --- SHORT MUSICAL: reaproveita as melhores cenas dos episodios com legenda de karaoke (usa musica.json) ---
// uso: node _mN.cjs <ep> video  |  node _mN.cjs <ep> stills "t1,t2" saida.jpg
const MU=JSON.parse(fs.readFileSync(__dirname+'/musica.json')),B_=MU.B;
let CLEG=null;cap=function(ls,k){if(CLEG)CLEG(ls,k)};bar=function(){};
function palavraW(w){c.font='46px Pop';return c.measureText(w).width}
function karaoke(T){const L=MU.linhas.find(l=>T>=l.t0-.12&&T<l.t1-.1);if(!L)return;const big=L.tag?1.5:1;
 const Z=Math.min(1,...L.rows.map(r=>488/(big*(r.reduce((a,[w])=>a+palavraW(w),0)+15*(r.length-1)))))*big;
 const inn=pop((T-L.t0+.12)/.22);
 at(W/2,L.tag?158:146,()=>{L.rows.forEach((r,ri)=>{const tot=r.reduce((a,[w])=>a+palavraW(w),0)+15*(r.length-1);let x=-tot/2;
  for(const [w,tw] of r){const ww=palavraW(w),on=T>=tw,p=on?Math.exp(-(T-tw)*7):0;at(x+ww/2,ri*58-p*9,()=>txt(w,0,0,46,on?'#ffd43b':'#fff',INK,14),1+.16*p);x+=ww+15}})},Z*inn)}
function titulo(T){if(T>2*B_-.12)return;at(W/2,150,()=>{txt('A MÚSICA',0,0,62,'#fff',INK,16);txt('do Tonelada!',0,66,54,'#ffd43b',INK,15)},pop((T+.25)/.3))}
// cena nova: caminhao com os patinhos cantando no bau
function patos(u){PAL=P0;BGX=null;TT=u;start();zoom(.92,W/2,CL);const cam=u*420+600;sky(cam*.4);campo(cam,u,.2);
 const bt=u/B_,pulo=Math.abs(S(bt*Math.PI))*-9,tx=262,ty=CL+40;truck(tx,ty,S(u*9)*.01,u*9,u,false,.98,pulo*.5,true);
 for(let i=0;i<4;i++){const h=Math.pow(Math.abs(S((bt*.5+i*.25)*Math.PI)),.8)*34;duck(tx-188+i*62,ty-196+pulo*.5-h,.86,u+i*.13)}
 campoFrente(cam,u,.2);c.restore()}
// [batida inicial, duracao em batidas, episodio, cena(t no episodio) ou funcao, velocidade]
const R_=[[0,2,4,t=>frame(Math.min(t,1.07))],[2,4,3,t=>frame(1.12+t*.79)],[6,4,3,t=>patos(t)],[10,4,3,t=>frame(12.32+t*.97)],[14,6,3,t=>frame(14.57+t*.72)],
 [20,4,2,t=>frame(12.25+t)],[24,4,2,t=>frame(14.6+t)],[28,4,2,t=>frame(3.32+t)],[32,6,2,t=>frame(7.0+t)],
 [38,4,6,t=>frame(.1+t)],[42,4,6,t=>frame(2.42+t)],[46,4,6,t=>frame(4.74+t)],[50,6,6,t=>frame(7.06+t*.72)],
 [56,6.4,3,t=>{PAL=P0;BGX=null;TT=t;CLEG=(l,k)=>at(W/2,150,()=>{txt('Cantou junto?',0,0,50,'#fff',INK,14);txt('Se inscreve agora!',0,56,46,'#ffd43b',INK,14)},k);start();fimInscricao(t,['a']);c.restore();CLEG=null}]];
function quadro(T,r){const t=T-r[0]*B_;r[3](Math.max(0,t));c.setTransform(2,0,0,2,0,0);if(r[0]>0&&t<.1){c.fillStyle=`rgba(255,255,255,${.55*(1-t/.1)})`;c.fillRect(0,0,W,H)}titulo(T);karaoke(T)}
(async()=>{const a=process.argv,ep=+a[2],F=x=>Math.round(x*B_*FPS);
 if(a[3]=='stills'){const ts=a[4].split(',').map(Number).filter(t=>R_.find(r=>r[2]==ep&&t>=r[0]*B_&&t<(r[0]+r[1])*B_));for(const t of ts){quadro(t,R_.find(r=>t>=r[0]*B_&&t<(r[0]+r[1])*B_));const s=createCanvas(270,480);s.getContext('2d').drawImage(cv,0,0,270,480);fs.writeFileSync(`q/${t.toFixed(2).padStart(5,'0')}.jpg`,s.toBuffer('image/jpeg',88))}return}
 for(const r of R_.filter(r=>r[2]==ep)){const f0=F(r[0]),f1=F(r[0]+r[1]),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',`v/${String(r[0]).padStart(2,'0')}.mp4`],{stdio:['pipe','inherit','inherit']});
  for(let f=f0;f<f1;f++){quadro(f/FPS,r);if(!ff.stdin.write(Buffer.from(cv.data())))await new Promise(k=>ff.stdin.once('drain',k))}ff.stdin.end();await new Promise(k=>ff.on('close',k))}})();
