const {createCanvas}=require('@napi-rs/canvas');const {spawn}=require('child_process');const fs=require('fs');
const W=1080,H=1920,FPS=30;const cv=createCanvas(W,H),c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k),rgb=(a,o=1)=>`rgba(${a.map(v=>v|0).join(',')},${o})`;
const rnd=i=>{const v=Math.sin(i*127.1+11.7)*43758.5;return v-Math.floor(v)};
const OURO=[255,190,40],OUROC=[255,240,160],AZUL=[30,110,255],AZULC=[150,215,255];
const X=540,Y=1330;
// pelo: camada fixa
const pelo=createCanvas(W+200,H+200),p=pelo.getContext('2d');p.fillStyle='#4d3b2e';p.fillRect(0,0,W+200,H+200);
for(let i=0;i<52000;i++){const x=rnd(i)*(W+200),y=rnd(i+.37)*(H+200),dx=(x-X-100)/620,dy=(y-Y-100)/430,r=Math.hypot(dx,dy),a=Math.atan2(dy,dx)+.25*Math.sin(x*.01)+(rnd(i+.71)-.5)*.5,l=22+rnd(i+.9)*46;const k=cl((r-.75)/1.5),b=34+k*95+rnd(i+.5)*55;p.strokeStyle=`rgba(${b*1.12|0},${b*.95|0},${b*.78|0},.55)`;p.lineWidth=1.5+rnd(i+.2)*2;p.beginPath();p.moveTo(x,y);p.quadraticCurveTo(x+Math.cos(a)*l*.5,y+Math.sin(a)*l*.5+4,x+Math.cos(a+.15)*l,y+Math.sin(a+.15)*l);p.stroke()}
function forma(ab){c.beginPath();c.moveTo(X-455,Y+36);c.bezierCurveTo(X-300,Y-300*ab,X+230,Y-345*ab,X+448,Y+8);c.bezierCurveTo(X+250,Y+275*ab,X-260,Y+290*ab,X-455,Y+36);c.closePath()}
function olho(t){
 // 0 ouro,1 azul
 let k=ez((t-.75)/1.1);if(t>2.7)k=1-ez((t-2.9)/.6);if(t>4)k=ez((t-4.1)/.8);
 const cor=mix(OURO,AZUL,k),clr=mix(OUROC,AZULC,k),bl=Math.abs(t-2.78)<.16?1-Math.abs(t-2.78)/.16:0,ab=1-bl*.97;
 c.save();const z=1.02+t*.018;c.translate(X,Y);c.scale(z,z);c.translate(-X,-Y);c.drawImage(pelo,-100,-100);
 c.save();c.shadowColor='rgba(0,0,0,.9)';c.shadowBlur=70;forma(ab);c.fillStyle='#0d0907';c.fill();c.restore();
 c.save();forma(ab);c.clip();
 let g=c.createRadialGradient(X,Y,60,X,Y,430);g.addColorStop(0,'#3a2414');g.addColorStop(.62,'#2a1a10');g.addColorStop(.8,'#150c07');g.addColorStop(1,'#050302');c.fillStyle=g;c.fillRect(0,Y-450,W,900);
 for(let i=0;i<240;i++){const a=i/240*6.283,r1=185,r2=330+rnd(i)*40;c.strokeStyle=`rgba(${120+rnd(i+3)*60|0},${72+rnd(i+4)*36|0},34,.28)`;c.lineWidth=3;c.beginPath();c.moveTo(X+Math.cos(a)*r1*1.25,Y+Math.sin(a)*r1*.95);c.lineTo(X+Math.cos(a)*r2,Y+Math.sin(a)*r2);c.stroke()}
 // brilho do fundo do olho atraves da pupila
 const pu=1+.03*Math.sin(t*3);c.save();c.beginPath();c.ellipse(X,Y,270*pu,188*pu,0,0,7);c.clip();
 g=c.createRadialGradient(X-20,Y+10,10,X,Y,275);g.addColorStop(0,rgb(clr));g.addColorStop(.35,rgb(cor));g.addColorStop(.8,rgb(mix(cor,[0,0,0],.45)));g.addColorStop(1,rgb(mix(cor,[0,0,0],.8)));c.fillStyle=g;c.fillRect(0,Y-300,W,600);
 for(let i=0;i<150;i++){const a=rnd(i+9)*6.283,r=40+rnd(i+19)*210;c.fillStyle=rgb(clr,.10+.16*Math.abs(Math.sin(t*2+i)));c.beginPath();c.ellipse(X+Math.cos(a)*r,Y+Math.sin(a)*r*.68,10+rnd(i)*22,3+rnd(i+2)*5,a,0,7);c.fill()}
 c.restore();c.strokeStyle='rgba(0,0,0,.75)';c.lineWidth=16;c.beginPath();c.ellipse(X,Y,272*pu,190*pu,0,0,7);c.stroke();
 g=c.createLinearGradient(0,Y-330,0,Y-60);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,Y-400,W,380);
 c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.ellipse(X-120,Y-105,58,36,-.4,0,7);c.fill();c.fillStyle='rgba(255,255,255,.4)';c.beginPath();c.ellipse(X+135,Y+95,30,16,-.4,0,7);c.fill();
 c.restore();
 forma(ab);c.strokeStyle='#070403';c.lineWidth=26;c.lineJoin='round';c.stroke();forma(ab);c.strokeStyle='rgba(150,110,85,.35)';c.lineWidth=5;c.stroke();
 for(let i=0;i<46;i++){const q=i/45,x=X-420+q*850,y=Y+20-(300*ab)*Math.pow(Math.sin(q*3.05+.05),.8)*.8,a=-1.95+q*1.1,l=70+rnd(i)*46;c.strokeStyle='#0a0604';c.lineWidth=5-2*rnd(i+1);c.lineCap='round';c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+Math.cos(a)*l*.6,y+Math.sin(a)*l*.6,x+Math.cos(a+.35)*l,y+Math.sin(a+.35)*l);c.stroke()}
 c.globalCompositeOperation='screen';g=c.createRadialGradient(X,Y,80,X,Y,820);g.addColorStop(0,rgb(cor,.34));g.addColorStop(1,rgb(cor,0));c.fillStyle=g;c.fillRect(-100,-100,W+200,H+200);c.restore();neve(t)}
function neve(t){for(let i=0;i<70;i++){const d=.4+rnd(i)*1.1,y=(rnd(i+5)*2100+t*170*d)%2050-60,x=rnd(i+8)*1180-50+Math.sin(t*1.3+i)*26;c.fillStyle=`rgba(255,255,255,${.35+.4*rnd(i+2)})`;c.beginPath();c.arc(x,y,3.5*d+2,0,7);c.fill()}}
// corte do olho: luz entra, bate no espelho, volta
function corte(t){let g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0a1430');g.addColorStop(1,'#152a52');c.fillStyle=g;c.fillRect(0,0,W,H);for(let i=0;i<90;i++){c.fillStyle=`rgba(255,255,255,${.2+.5*rnd(i)})`;c.beginPath();c.arc(rnd(i+1)*W,rnd(i+2)*700,1.5+rnd(i+3)*2,0,7);c.fill()}
 const x=560,y=1320,R=330,k=ez((t-2.6)/.9),cor=mix(OURO,AZUL,k),clr=mix(OUROC,AZULC,k);
 c.save();c.shadowColor=rgb(cor,.8);c.shadowBlur=60;c.beginPath();c.arc(x,y,R,0,7);c.fillStyle='#f4ece4';c.fill();c.restore();c.beginPath();c.arc(x,y,R-34,0,7);c.fillStyle='#2b1830';c.fill();
 c.beginPath();c.arc(x,y,R-30,-1.15,1.15);c.strokeStyle=rgb(cor);c.lineWidth=46;c.lineCap='round';c.stroke();c.beginPath();c.arc(x,y,R-44,-1.1,1.1);c.strokeStyle=rgb(clr,.55+.3*Math.sin(t*6));c.lineWidth=9;c.stroke();
 c.beginPath();c.arc(x-R+72,y,120,1.9,4.38);c.fillStyle='rgba(190,225,255,.55)';c.fill();c.strokeStyle='#fff';c.lineWidth=8;c.stroke();
 c.beginPath();c.ellipse(x-R+95,y,44,104,0,0,7);c.fillStyle='rgba(210,235,255,.85)';c.fill();c.lineCap='butt';c.strokeStyle='#6b3d1e';c.lineWidth=26;for(const s of[-1,1]){c.beginPath();c.moveTo(x-R+62,y+s*62);c.lineTo(x-R+92,y+s*178);c.stroke()}
 c.lineCap='round';c.globalCompositeOperation='screen';for(let i=0;i<3;i++){const oy=(i-1)*34,ph=(t*.9+i*.12)%1.6,x0=-60,x1=x+R-62,a=cl(ph/.7),b=cl((ph-.7)/.7);
  c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=12;c.beginPath();c.moveTo(x0+(x1-x0)*cl(a-.35),y+oy);c.lineTo(x0+(x1-x0)*a,y+oy);if(ph<.95)c.stroke();
  if(b>0){c.strokeStyle=rgb(clr,.95);c.lineWidth=15;c.beginPath();c.moveTo(x1-(x1-x0)*cl(b-.35),y+oy*(1+b*1.4));c.lineTo(x1-(x1-x0)*b,y+oy*(1+b*1.4));c.stroke()}}
 c.globalCompositeOperation='source-over';neve(t)}
const a=process.argv,base={olho,corte}[a[2]],fn=t=>base(Math.max(0,t-(a[3]=="fotos"?0:1.5)));
if(a[3]=='fotos'){const ts=a[4].split(',').map(Number),g=createCanvas(ts.length*270,480),x=g.getContext('2d');ts.forEach((t,i)=>{fn(t);x.drawImage(cv,i*270,0,270,480)});fs.writeFileSync(a[5],g.toBuffer('image/jpeg',88))}
else{const n=Math.round(+a[3]*FPS),q=spawn('ffmpeg',['-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',`${W}x${H}`,'-r',''+FPS,'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',a[4]],{stdio:['pipe','inherit','inherit']});(async()=>{for(let f=0;f<n;f++){fn(f/FPS);if(!q.stdin.write(Buffer.from(c.getImageData(0,0,W,H).data.buffer)))await new Promise(r=>q.stdin.once('drain',r))}q.stdin.end()})()}
