let T,DUR,P; // inicios das falas
window.pronto=(async()=>{const j=await(await fetch('peixe.json')).json();T=j.tempos.map(x=>x[0]);DUR=j.duracao;P=j.palavras;await Promise.all([load('f','fish.png'),load('c','coral.jpg'),document.fonts.load('900 50px Mont')]);prepara()})();
let rocha,nuvem,claro;function prepara(){nuvem=document.createElement('canvas');nuvem.width=nuvem.height=256;{const q=nuvem.getContext('2d'),g=q.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,246,222,1)');g.addColorStop(1,'rgba(255,240,205,0)');q.fillStyle=g;q.fillRect(0,0,256,256)}claro=document.createElement('canvas');claro.width=IM.f.width;claro.height=IM.f.height;{const q=claro.getContext('2d');q.filter='brightness(1.08)';q.drawImage(IM.f,0,0)} // rocha com borda irregular
 rocha=document.createElement('canvas');rocha.width=800;rocha.height=900;const r=rocha.getContext('2d');r.beginPath();for(let k=0;k<=40;k++){const a=k/40*6.283,R=1+.07*Math.sin(a*5+1)+.06*Math.sin(a*9)+.03*Math.sin(a*17);const x=420+Math.cos(a)*370*R,y=450+Math.sin(a)*400*R;k?r.lineTo(x,y):r.moveTo(x,y)}r.closePath();r.clip();r.drawImage(IM.c,0,0,1050,700,-170,0,1350,900);const g=r.createLinearGradient(0,100,500,900);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,10,30,.75)');r.fillStyle=g;r.fillRect(0,0,800,900)}
function peixe(x,y,L,t,rot=0,amp=1,brilho=1){const im=brilho!=1?claro:IM.f,s=L/im.width,h=im.height*s,n=Math.ceil(L/5);c.save();c.translate(x,y);c.rotate(rot);
 for(let i=0;i<n;i++){const u=i/n,o=amp*L*.045*Math.pow(1-u,1.7)*Math.sin(t*9-(1-u)*-3.6);const sx=u*im.width,sw=im.width/n;c.drawImage(im,sx,0,Math.min(sw+1.5,im.width-sx),im.height,-L/2+u*L,-h/2+o,L/n+1,h)}c.filter='none';c.restore();
 const R=(u,v)=>{const a=(u-.5)*L,b=(v-.5)*h+amp*L*.045*Math.pow(1-u,1.7)*Math.sin(t*9+(1-u)*3.6),C=Math.cos(rot),S=Math.sin(rot);return[x+a*C-b*S,y+a*S+b*C]};return{vent:R(.47,.80),bico:R(.985,.84)}}
function areia(vx,vy,t,chao,forca=1,deriva=-60){ // pluma: nuvem + graos
 const V=900,N=Math.floor(420*forca);
 c.save();for(let i=0;i<70*forca;i++){const vida=1.9,u=((t/vida+i/(70*forca))%1),y=vy+u*(chao-vy)*1.0,al=(u<.06?u/.06:1)*(1-ss(.55,1,u));const x=vx+deriva*Math.pow(u,1.2)*3+Math.sin(i*3.1+u*7)*(14+120*u),R=26+150*u;c.globalAlpha=.34*al;c.drawImage(nuvem,x-R,y-R,2*R,2*R)}c.globalAlpha=1;
 for(let i=0;i<N;i++){const vida=.9+.7*rnd(i),f=t/vida+rnd(i*7),u=f-Math.floor(f),id=i+Math.floor(f)*997;const esp=(rnd(id*3)-.5)*(22+250*u),y=vy+(chao-vy)*(u*.35+u*u*.65),x=vx+deriva*u*2.6+esp,r=3+5*rnd(id*5);c.fillStyle=['#fffaf0','#f6e6c0','#e6cf9c','#ffffff','#d9b98a'][id%5];c.beginPath();c.arc(x,y,r,0,7);c.fill()}c.restore()}
function monte(x,y,w,h){c.save();c.beginPath();c.moveTo(x-w,y+30);c.bezierCurveTo(x-w*.45,y,x-w*.25,y-h,x,y-h);c.bezierCurveTo(x+w*.25,y-h,x+w*.45,y,x+w,y+30);c.closePath();const g=c.createLinearGradient(x,y-h,x,y+20);g.addColorStop(0,'#fffaf0');g.addColorStop(.6,'#f1dfb6');g.addColorStop(1,'#cfae78');c.fillStyle=g;c.fill();c.clip();for(let i=0;i<900;i++){c.fillStyle=i%3?'rgba(150,115,65,.35)':'rgba(255,255,255,.7)';c.fillRect(x-w+rnd(i)*2*w,y-h+rnd(i*3)*(h+30),4,4)}c.restore()}
async function mar(t,esc=.0,z=1.12){const im=await quadroVideo('reef',Math.round((t+4)*15),120);c.filter='saturate(1.25) contrast(1.05)';cover(im,z,12*Math.sin(t*.7),0);c.filter='none';c.fillStyle=`rgba(0,20,50,${esc})`;c.fillRect(0,0,1080,1920);
 for(let k=0;k<30;k++){const u=(t*.12*(.6+rnd(k))+rnd(k*3))%1;c.globalAlpha=.35*Math.sin(u*3.14);c.fillStyle='#dff';c.beginPath();c.arc(rnd(k*7)*1080+20*Math.sin(t+k),1920*(1-u),2+4*rnd(k*9),0,7);c.fill()}c.globalAlpha=1}
// A e F: peixe soltando areia; F termina exatamente no quadro 0
async function gancho(t,cheio){await mar(t);const g=c.createRadialGradient(540,480,100,540,480,900);g.addColorStop(0,'rgba(255,255,255,.10)');g.addColorStop(1,'rgba(0,15,45,.42)');c.fillStyle=g;c.fillRect(0,0,1080,1920);
 monte(470,1640,760,200*cheio);{const g=c.createLinearGradient(0,1640,0,1920);g.addColorStop(0,'#d9bd88');g.addColorStop(1,'#8d7247');c.fillStyle=g;c.fillRect(0,1655,1080,265);for(let i=0;i<500;i++){c.fillStyle=i%3?'rgba(110,80,40,.3)':'rgba(255,245,215,.5)';c.fillRect(rnd(i)*1080,1660+rnd(i*3)*260,5,5)}}const y=430+14*Math.sin(t*2.1),x=560+16*Math.sin(t*1.3);
 const u=.47,L=1040,h=L*IM.f.height/IM.f.width;const v=[x+(u-.5)*L+10,y+.27*h];areia(v[0],v[1],t+20,1560,1.25,-25);peixe(x,y,L,t,0,1,1.08)}
async function quadro(t){
 const fl=(a,d=.16)=>{if(t>=a&&t<a+d){c.fillStyle=`rgba(255,255,255,${.45*(1-(t-a)/d)})`;c.fillRect(0,0,1080,1920)}};
 const A=T.map(x=>x-.08);
 if(t<A[1]||t>=A[5]){const q=t>=A[5]?t-DUR:t;return await gancho(q,t>=A[5]?1:1+.0*t)}
 if(t<A[2]){ // B: morde a rocha
  const u=t-A[1],per=.78,f=u/per,n=Math.floor(f),w=f-n,av=w<.45?ss(0,.45,w):1-ss(.5,1,w),bat=Math.max(0,1-Math.abs(w-.47)/.1);
  const z=1+.05*u;c.translate(540,560);c.scale(z,z);c.translate(-540+bat*12*Math.sin(t*90),-560+bat*12*Math.cos(t*70));
  await mar(t,.12,1.5);
  // rocha com mordidas
  const ry=270,rx=590;const o=document.createElement('canvas');o.width=800;o.height=900;const r=o.getContext('2d');r.drawImage(rocha,0,0);r.globalCompositeOperation='destination-out';const M=[[75,470],[80,560],[110,500],[105,600],[150,530]];const feitas=n+(w>.46?1:0);for(let k=0;k<Math.min(feitas,M.length);k++){r.beginPath();for(let q=0;q<9;q++){const a=q/9*6.28,R=58+16*rnd(k*9+q);const X=M[k][0]+Math.cos(a)*R,Y=M[k][1]+Math.sin(a)*R;q?r.lineTo(X,Y):r.moveTo(X,Y)}r.fill()}
  c.drawImage(o,rx,ry);
  const X=mix(-190,-95,av)+Math.min(n,4)*12,Y=mix(480,505,av);const q=peixe(X,Y,1750,t,.03+.05*av,.5,1.08);
  // lascas
  for(let k=0;k<=n;k++){const d=u-(k+.46)*per;if(d<0||d>1.5)continue;for(let i=0;i<46;i++){const a=-2.6+rnd(k*50+i)*3.6,v=180+620*rnd(k*31+i*3),x=705+Math.cos(a)*v*d*.8,y=775+Math.sin(a)*v*d*.7+780*d*d,s=7+20*rnd(i*7+k);c.save();c.globalAlpha=1-ss(1.1,1.5,d);c.translate(x,y);c.rotate(d*8*(rnd(i)-.5)+i);c.fillStyle=['#f2e7dc','#d9b9b4','#b98d7f','#fff','#cfae7f'][i%5];c.beginPath();c.moveTo(-s,-s*.4);c.lineTo(s*.3,-s*.8);c.lineTo(s,s*.3);c.lineTo(-s*.2,s*.8);c.closePath();c.fill();c.restore()}
   if(d<.35){const g=c.createRadialGradient(705,775,0,705,775,260);g.addColorStop(0,`rgba(255,245,225,${.7*(1-d/.35)})`);g.addColorStop(1,'rgba(255,245,225,0)');c.fillStyle=g;c.fillRect(400,480,680,600)}}
  c.setTransform(1,0,0,1,0,0);vin(.45);fl(A[1]);return}
 if(t<A[3]){ // C: moinho da garganta (desenho)
  const u=t-A[2];c.fillStyle=grad([[0,'#2a0712'],[.3,'#7a1c2c'],[.55,'#4e0f1f'],[1,'#1a040c']]);c.fillRect(0,0,1080,1920);
  const z=1+.03*u;c.translate(540,600);c.scale(z,z);c.translate(-540,-600);
  for(let k=0;k<9;k++){c.strokeStyle=`rgba(255,130,130,${.10})`;c.lineWidth=34;c.beginPath();for(let x=-50;x<=1130;x+=40)c.lineTo(x,230+k*200+30*Math.sin(x*.006+k+t*1.5));c.stroke()}
  const mo=Math.sin(t*9),dx=46*mo,dy=16*Math.cos(t*18);
  const placa=(y,dir,dx)=>{c.save();c.translate(dx,y);const g=c.createLinearGradient(0,0,0,-dir*210);g.addColorStop(0,'#f2a0a0');g.addColorStop(.5,'#c5525f');g.addColorStop(1,'rgba(90,20,36,0)');c.fillStyle=g;c.beginPath();c.moveTo(-90,-dir*230);c.lineTo(-90,0);c.quadraticCurveTo(540,dir*46,1170,0);c.lineTo(1170,-dir*230);c.fill();
   for(let f=0;f<2;f++)for(let i=0;i<13;i++){const x=-60+i*96+f*48,b=dir*(18-Math.pow((x-540)/600,2)*26)-dir*(f?34:0);const g2=c.createLinearGradient(x-40,0,x+40,0);g2.addColorStop(0,'#fffdf0');g2.addColorStop(.5,'#ecdcb0');g2.addColorStop(1,'#a98a58');c.fillStyle=g2;c.strokeStyle='#4a2418';c.lineWidth=5;c.beginPath();c.moveTo(x-42,b-dir*26);c.quadraticCurveTo(x-40,b+dir*62,x,b+dir*78);c.quadraticCurveTo(x+40,b+dir*62,x+42,b-dir*26);c.closePath();c.fill();c.stroke()}c.restore()};
  // pedras entram pela direita, encolhem e viram graos a esquerda
  for(let i=0;i<26;i++){const f=u*.62+i/26,p=f%1,x=1150-p*1250,tam=mix(58,10,ss(.05,.62,p))*(.7+.6*rnd(i)),y=590+(rnd(i*3)-.5)*70+10*Math.sin(t*18+i);if(p>.66)continue;c.save();c.translate(x,y);c.rotate(t*3*(rnd(i)-.5)+i);c.fillStyle=['#cbb39c','#e8d9c6','#b78f86','#d8c08f'][i%4];c.strokeStyle='#4b352c';c.lineWidth=4;c.beginPath();for(let q=0;q<7;q++){const a=q/7*6.28,R=tam*(.75+.4*rnd(i*9+q));q?c.lineTo(Math.cos(a)*R,Math.sin(a)*R):c.moveTo(R,0)}c.closePath();c.fill();c.stroke();c.restore()}
  for(let i=0;i<620;i++){const p=(u*.7+rnd(i))%1,x=760-p*900+30*Math.sin(i),y=590+(rnd(i*5)-.5)*(40+70*p);c.globalAlpha=ss(0,.2,p);c.fillStyle=['#fff8e6','#f0ddb0','#dcc08c'][i%3];c.fillRect(x,y,7,7)}c.globalAlpha=1;
  placa(480+dy,1,dx);placa(705-dy,-1,-dx);
  // graos caindo embaixo
  for(let i=0;i<520;i++){const p=(u*.55+rnd(i*3))%1,x=rnd(i)*1080+30*Math.sin(p*6+i),y=1100+p*860;c.globalAlpha=.85*ss(0,.15,p)*ss(0,.8,u);c.fillStyle=['#fff8e6','#f0ddb0','#dcc08c'][i%3];c.beginPath();c.arc(x,y,3+4*rnd(i*9),0,7);c.fill()}c.globalAlpha=1;
  for(let i=0;i<14;i++){const d=(t*9/3.1416+i/14)%1;c.fillStyle=`rgba(255,240,200,${.5*(1-d)})`;c.beginPath();c.arc(60+i*75,590+(rnd(i+Math.floor(t*3))-.5)*50,6+22*d,0,7);c.fill()}
  c.setTransform(1,0,0,1,0,0);texto('DENTRO DA GARGANTA',540,1440,58,'#ffd600');vin(.5);fl(A[2]);return}
 if(t<A[4]){ // D: areia na balanca
  const u=t-A[3],k=ss(.3,2.4,u);await mar(t,.28);const y=400+12*Math.sin(t*2.1),L=1000;
  const X=560,v=[X-.03*L+10,y+.27*L*IM.f.height/IM.f.width];
  // balanca
  const by=1500;c.fillStyle='#e9eef2';c.strokeStyle='#10202c';c.lineWidth=8;c.beginPath();c.roundRect(200,by,680,190,40);c.fill();c.stroke();c.fillStyle='#b9c6cf';c.beginPath();c.roundRect(130,by-34,820,44,20);c.fill();c.stroke();c.fillStyle='#0b1a12';c.beginPath();c.roundRect(330,by+36,420,122,20);c.fill();
  const kg=Math.round(90*k);c.font='900 92px Mont';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#5dff9b';c.fillText((k>=.995?'+':'')+kg+' kg',540,by+100);
  monte(530,by-46,330*mix(.35,1,k),300*k+10);areia(v[0],v[1],t+20,by-60-260*k,1.25,0);peixe(X,y,L,t,0,1,1.08);vin(.4);fl(A[3]);return}
 { // E: praia, 70% da areia
  const u=t-A[4];const im=await quadroVideo('praia',Math.round(u*30),240);c.filter='saturate(1.3) contrast(1.06)';cover(im,1+.02*u);c.filter='none';
  const k=ss(.9,2.6,u);c.fillStyle='rgba(0,0,0,.0)';
  // 10 montinhos: 7 viram "peixe"
  for(let i=0;i<10;i++){const x=540+((i%5)-2)*196,y=1330+(i>4?200:0),on=i<Math.round(k*10*.7+.001)&&k>.02;const e=ss(.1+i*.05,.35+i*.05,u);c.save();c.translate(x,y);c.scale(e,e);c.fillStyle=on?'#ffd600':'rgba(255,255,255,.85)';c.strokeStyle='#000';c.lineWidth=7;c.beginPath();c.roundRect(-88,-84,176,168,30);c.fill();c.stroke();if(on){const h=150*IM.f.height/IM.f.width;c.drawImage(IM.f,-78,-h/2-6,156,h*1.05)}else{monte(0,36,70,62)}c.restore()}
  vin(.25);fl(A[4]);return}
}
