let T,DUR,P,CONT,UMB=[18,690];
window.pronto=(async()=>{const j=await(await fetch('ming.json')).json();T=j.tempos.map(x=>x[0]);DUR=j.duracao;P=j.palavras;CONT=await(await fetch('cont.json')).json();await Promise.all([load('c','clam.png'),document.fonts.load('900 50px Mont')]);prepara()})();
const w=s=>P.find(p=>p[0].toLowerCase().startsWith(s))[1];
let gelo=[];function ramo(x,y,a,L,nv,o){if(L<9||nv>4)return;const x2=x+Math.cos(a)*L,y2=y+Math.sin(a)*L;gelo.push([x,y,x2,y2,nv,o]);ramo(x2,y2,a+(rnd(x2+y2)-.5)*.35,L*.86,nv,o+.04);for(const s of[-1,1])if(rnd(x2*3+s)>.25)ramo(x2,y2,a+s*1.05,L*.5,nv+1,o+.05)}
function prepara(){for(let i=0;i<30;i++){const q=i/30*4,f=q%1;let x,y;if(q<1)[x,y]=[f*1080,0];else if(q<2)[x,y]=[1080,f*1920];else if(q<3)[x,y]=[1080-f*1080,1920];else[x,y]=[0,1920-f*1920];ramo(x,y,Math.atan2(960-y,540-x)+(rnd(i)-.5)*.5,58+46*rnd(i*3),0,rnd(i*7)*.25)}}
const camadas={};function geada(k){ // cristais crescendo das bordas
 c.save();c.lineCap='round';for(const[x,y,x2,y2,n,o]of gelo){const u=ss(o,o+.16,k);if(u<=0)continue;c.strokeStyle=`rgba(235,250,255,${.9-.13*n})`;c.lineWidth=[11,7,4.5,3,2][n];c.beginPath();c.moveTo(x,y);c.lineTo(mix(x,x2,u),mix(y,y2,u));c.stroke()}c.restore()}
function frio(t,f=1){for(let k=0;k<16;k++){const u=(t*.13+k/16)%1,x=rnd(k*3)*1300-100+120*Math.sin(t*.5+k),y=1920-u*2100,R=260+160*rnd(k);const g=c.createRadialGradient(x,y,0,x,y,R);g.addColorStop(0,`rgba(215,242,255,${.17*f*Math.sin(u*3.14)})`);g.addColorStop(1,'rgba(215,242,255,0)');c.fillStyle=g;c.fillRect(x-R,y-R,2*R,2*R)}
 for(let k=0;k<90;k++){const u=(t*.22*(.5+rnd(k))+rnd(k*5))%1;c.globalAlpha=.85*Math.sin(u*3.14);c.fillStyle='#fff';c.beginPath();c.arc(rnd(k*7)*1080+40*Math.sin(t*1.3+k),u*1960-20,2+5*rnd(k*9),0,7);c.fill()}c.globalAlpha=1}
const ass={};function concha(x,y,H,rot,br=1,filtro=''){const im=IM.c,k=br+filtro;if(!ass[k]){const o=document.createElement('canvas');o.width=im.width+200;o.height=im.height+200;const q=o.getContext('2d');q.filter=`brightness(${br}) ${filtro} drop-shadow(0 24px 40px rgba(0,0,0,.6))`;q.drawImage(im,100,100);ass[k]=o}const o=ass[k],s=H/im.height;c.save();c.translate(x,y);c.rotate(rot);c.drawImage(o,-o.width*s/2,-o.height*s/2,o.width*s,o.height*s);c.restore()}
function gancho(t,k){c.fillStyle=grad([[0,'#0c2f55'],[.5,'#2f7fb4'],[1,'#0a2544']]);c.fillRect(0,0,1080,1920);const g=c.createRadialGradient(540,900,100,540,900,1000);g.addColorStop(0,'rgba(190,240,255,.55)');g.addColorStop(1,'rgba(10,40,90,0)');c.fillStyle=g;c.fillRect(0,0,1080,1920);
 const pu=1+.012*Math.sin(t*2.2),tr=3*Math.sin(t*55); // treme de frio
 concha(560+tr,980,1660*pu,-.16+.02*Math.sin(t*1.1),1.1,'saturate(.9)');
 // gelo sobre a concha
 c.save();c.globalCompositeOperation='screen';const im=IM.c;c.translate(560+tr,980);c.rotate(-.16+.02*Math.sin(t*1.1));const s=1660*pu/im.height;c.beginPath();CONT.forEach(([x,y],i)=>{const X=(x-im.width/2)*s,Y=(y-im.height/2)*s;i?c.lineTo(X,Y):c.moveTo(X,Y)});c.clip();const gg=c.createLinearGradient(-400,-800,400,800);gg.addColorStop(0,`rgba(160,220,255,${.5*k+.15})`);gg.addColorStop(.45,'rgba(90,160,220,.10)');gg.addColorStop(.6,`rgba(235,250,255,${.10+.2*k})`);gg.addColorStop(1,`rgba(150,215,255,${.55*k+.15})`);c.fillStyle=gg;c.fillRect(-600,-900,1200,1800);c.restore();
 geada(k);frio(t,1.2);vin(.35)}
function etiqueta(s,x,y,cor='#ffd600',tam=60){c.font=`900 ${tam}px Mont`;const l=c.measureText(s).width+60;c.fillStyle=cor;c.strokeStyle='#000';c.lineWidth=8;c.beginPath();c.roundRect(x-l/2,y-tam*.8,l,tam*1.6,24);c.stroke();c.fill();c.fillStyle='#000';c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y+3)}
function luva(x,y,ab){ // mao com luva azul, vista de cima segurando a concha
 c.save();c.translate(x,y);c.lineJoin='round';c.strokeStyle='#08315c';c.lineWidth=9;const g=c.createLinearGradient(-120,0,140,0);g.addColorStop(0,'#1f78d1');g.addColorStop(.45,'#69b7ff');g.addColorStop(1,'#1a61b0');
 c.fillStyle='#f4f8fb';c.beginPath();c.moveTo(-150,-620);c.lineTo(-118,-250);c.lineTo(128,-250);c.lineTo(160,-620);c.closePath();c.fill();c.stroke();c.fillStyle='#d5dfe7';c.beginPath();c.roundRect(-132,-275,272,52,18);c.fill();c.stroke();
 c.fillStyle=g;const dedo=(x0,y0,a,L,W)=>{c.save();c.translate(x0,y0);c.rotate(a);c.beginPath();c.roundRect(-W/2,-30,W,L,W/2);c.fill();c.stroke();c.restore()};
 dedo(-96,-70,.25+ab*.45,190,62);dedo(-36,-30,.08+ab*.2,210,62);dedo(28,-30,-.06-ab*.1,210,62);dedo(88,-60,-.2-ab*.35,190,60);
 c.beginPath();c.moveTo(-112,-235);c.lineTo(-132,-60);c.quadraticCurveTo(-120,20,0,20);c.quadraticCurveTo(124,20,126,-60);c.lineTo(116,-235);c.closePath();c.fill();c.stroke();c.restore()}
async function quadro(t){const A=T.map(x=>x-.08);const fl=(a,d=.16)=>{if(t>=a&&t<a+d){c.fillStyle=`rgba(255,255,255,${.45*(1-(t-a)/d)})`;c.fillRect(0,0,1080,1920)}};
 if(t<A[1])return gancho(t,.42+.33*ss(0,A[1],t));
 if(t>=A[5])return gancho(t-DUR,mix(.5,.42,ss(A[5],DUR,t)));
 if(t<A[2]){const u=t-A[1]; // B: caixa de gelo, luva solta a concha
  c.fillStyle=grad([[0,'#123a5f'],[.5,'#1d5f8f'],[1,'#0a2038']]);c.fillRect(0,0,1080,1920);
  const solta=.75,cai=ss(solta,solta+.5,u),ty=mix(560,1385,cai*cai);
  const mX=540+30*Math.sin(t*2)*(1-cai);
  // caixa: fundo
  const by=1180;c.fillStyle='#0a2a44';c.beginPath();c.roundRect(70,by,940,600,40);c.fill();
  const g=c.createLinearGradient(0,by,0,by+600);g.addColorStop(0,'rgba(190,235,255,.55)');g.addColorStop(1,'rgba(120,190,235,.1)');c.fillStyle=g;c.fillRect(90,by+10,900,560);
  if(!ass.caixa){const o=document.createElement('canvas');o.width=1080;o.height=1920;const v=c;c=o.getContext('2d');
  for(let i=0;i<26;i++){const r=Math.floor(i/9),x=130+(i%9)*104+(r%2)*40,y=by+230+r*120;if(x>960)continue;c.save();c.translate(x,y);concha(0,0,190,1.57+(rnd(i)-.5)*.9,.95,'hue-rotate(0deg)');c.restore()}
  for(let i=0;i<60;i++){const x=90+rnd(i)*880,y=by+150+rnd(i*3)*400,s=26+34*rnd(i*5);c.save();c.translate(x,y);c.rotate(rnd(i*7)*3);const q=c.createLinearGradient(-s,-s,s,s);q.addColorStop(0,'rgba(255,255,255,.85)');q.addColorStop(.5,'rgba(170,225,255,.35)');q.addColorStop(1,'rgba(230,248,255,.7)');c.fillStyle=q;c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=3;c.beginPath();c.roundRect(-s,-s,2*s,2*s,10);c.fill();c.stroke();c.restore()}
  c=v;ass.caixa=o}c.drawImage(ass.caixa,0,0);
  concha(mX,ty,330,1.57+.5*cai,1.35);
  if(u>solta+.45){const k=ss(solta+.45,solta+.75,u);c.save();c.translate(mX,ty-165);c.scale(k,k);etiqueta('IDADE: ?',0,0,'#ffd600',58);c.restore()}
  luva(mX,mix(420,120,ss(solta+.1,solta+.9,u)),ss(solta-.1,solta+.15,u));
  // borda da caixa
  c.fillStyle='#e8eef3';c.strokeStyle='#0b2233';c.lineWidth=8;c.beginPath();c.roundRect(40,by+500,1000,170,36);c.fill();c.stroke();c.fillStyle='#0b2233';c.font='900 62px Mont';c.textAlign='center';c.textBaseline='middle';c.fillText('CONGELADOR',540,by+585);
  frio(t,1.3);const k=ss(1.9,4,u);geada(k*.55);vin(.35);fl(A[1]);return}
 if(t<A[3]){const u=t-A[2],D=A[3]-A[2]; // C: linhas da concha
  c.fillStyle=grad([[0,'#071522'],[.5,'#12344c'],[1,'#050e18']]);c.fillRect(0,0,1080,1920);
  const z=mix(1,1.22,ss(0,D,u)),H=1420,s=H/IM.c.height,ox=540-IM.c.width*s/2,oy=1040-H/2;c.translate(540,1040);c.scale(z,z);c.translate(-540,-1040);
  concha(540,1040,H,0,1.25);const k=ss(.35,D-1.1,u),N=34;
  c.save();c.translate(ox+UMB[0]*s,oy+UMB[1]*s);c.lineJoin='round';for(let i=1;i<=N;i++){const f=i/N;if(f>k+.0001)break;const e=.14+.85*f,novo=cl(1-(k-f)*9);c.strokeStyle=novo>0?`rgba(255,214,0,${.55+.45*novo})`:'rgba(255,214,0,.5)';c.lineWidth=(3+7*novo)/1;c.beginPath();CONT.forEach(([x,y],j)=>{const X=(x-UMB[0])*s*e,Y=(y-UMB[1])*s*e;j?c.lineTo(X,Y):c.moveTo(X,Y)});c.closePath();c.stroke()}c.restore();
  c.setTransform(1,0,0,1,0,0);c.fillStyle='rgba(0,0,0,.72)';c.beginPath();c.roundRect(190,225,700,190,44);c.fill();const n=Math.round(507*k),p=n>=507?1+.06*Math.max(0,Math.sin((u-(D-1.1))*9)):1;texto(n+' ANOS',540,322,118*p,'#ffd600');vin(.45);fl(A[2]);return}
 if(t<A[4]){const u=t-A[3]; // D: caravelas em cima, o filhote no fundo
  const H=640+10*Math.sin(t*1.6);c.fillStyle=grad([[0,'#f9a94a'],[.17,'#ffd98a'],[.33,'#ffeec4'],[1,'#ffeec4']]);c.fillRect(0,0,1080,1920);
  const sg=c.createRadialGradient(820,420,20,820,420,300);sg.addColorStop(0,'#fff');sg.addColorStop(.25,'rgba(255,244,190,.9)');sg.addColorStop(1,'rgba(255,220,120,0)');c.fillStyle=sg;c.fillRect(500,100,600,640);
  const nau=(x,y,e,f)=>{c.save();c.translate(x,y+9*Math.sin(t*1.9+f));c.rotate(.035*Math.sin(t*1.5+f));c.scale(e,e);c.lineJoin='round';c.strokeStyle='#3a1e0c';c.lineWidth=8;c.beginPath();for(const m of[-120,10,130]){c.moveTo(m,-20);c.lineTo(m,m==10?-420:-340)}c.stroke();
   const vela=(x,y,w,h,cr)=>{c.beginPath();c.moveTo(x-w/2,y);c.quadraticCurveTo(x+14,y+12,x+w/2,y);c.quadraticCurveTo(x+w/2+34,y+h/2,x+w/2-4,y+h);c.quadraticCurveTo(x+14,y+h-20,x-w/2,y+h);c.quadraticCurveTo(x-w/2+30,y+h/2,x-w/2,y);c.fillStyle='#fff6e2';c.fill();c.lineWidth=5;c.stroke();if(cr){c.fillStyle='#c8201f';const q=Math.min(w,h)*.34,X=x+20,Y=y+h/2;c.fillRect(X-q*.17,Y-q,q*.34,q*2);c.fillRect(X-q,Y-q*.17,q*2,q*.34)}};
   vela(-120,-310,120,120);vela(-120,-180,140,110,0);vela(10,-390,140,120);vela(10,-262,190,180,1);vela(130,-310,110,110);vela(130,-190,130,120,0);
   c.fillStyle='#7a4318';c.lineWidth=8;c.beginPath();c.moveTo(-230,-70);c.lineTo(-150,-60);c.lineTo(-140,-25);c.lineTo(150,-25);c.lineTo(160,-75);c.lineTo(250,-90);c.quadraticCurveTo(225,50,150,70);c.lineTo(-130,70);c.quadraticCurveTo(-215,30,-230,-70);c.closePath();c.fill();c.stroke();c.strokeStyle='#d79a4d';c.lineWidth=6;c.beginPath();c.moveTo(-205,5);c.quadraticCurveTo(0,32,222,-8);c.stroke();c.restore()};
  nau(200+u*14,H-30,.62,1);nau(930+u*10,H-40,.5,4);nau(560+u*22,H-20,1.0,0);
  const ag=c.createLinearGradient(0,H-40,0,1920);ag.addColorStop(0,'#35b6c9');ag.addColorStop(.25,'#0f7fa6');ag.addColorStop(.75,'#08385e');ag.addColorStop(1,'#04223e');c.fillStyle=ag;c.beginPath();c.moveTo(0,1920);for(let x=0;x<=1080;x+=20)c.lineTo(x,H+16*Math.sin(x*.016+t*2.2)+7*Math.sin(x*.04-t*3));c.lineTo(1080,1920);c.fill();c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=7;c.beginPath();for(let x=0;x<=1080;x+=20)c.lineTo(x,H+16*Math.sin(x*.016+t*2.2)+7*Math.sin(x*.04-t*3));c.stroke();
  c.save();c.globalCompositeOperation='lighter';for(let k=0;k<6;k++){const x=120+k*180+30*Math.sin(t*.6+k);c.fillStyle='rgba(150,230,255,.07)';c.beginPath();c.moveTo(x,H+10);c.lineTo(x+60,H+10);c.lineTo(x-60,1750);c.lineTo(x-240,1750);c.fill()}c.restore();
  const ar=c.createLinearGradient(0,1480,0,1920);ar.addColorStop(0,'#b79a6c');ar.addColorStop(1,'#4f3f2c');c.fillStyle=ar;c.beginPath();c.moveTo(0,1920);for(let x=0;x<=1080;x+=30)c.lineTo(x,1520+22*Math.sin(x*.008+1));c.lineTo(1080,1920);c.fill();for(let i=0;i<300;i++){c.fillStyle=i%2?'rgba(60,40,20,.35)':'rgba(255,240,200,.3)';c.fillRect(rnd(i)*1080,1545+rnd(i*3)*370,6,5)}
  for(let k=0;k<12;k++){const q=(t*.25+rnd(k))%1;c.strokeStyle=`rgba(220,250,255,${.7*(1-q)})`;c.lineWidth=4;c.beginPath();c.arc(560+30*Math.sin(q*9+k),1440-q*700,6+10*rnd(k*3),0,7);c.stroke()}
  const ll=c.createRadialGradient(540,1470,10,540,1470,330);ll.addColorStop(0,`rgba(255,225,120,${.55+.15*Math.sin(t*5)})`);ll.addColorStop(1,'rgba(255,225,120,0)');c.fillStyle=ll;c.fillRect(200,1130,680,680);
  const e=ss(.1,.6,u);concha(540,1480,220*e+1,1.57+.06*Math.sin(t*3),1.5);if(u>.6){c.save();c.translate(540,1275);const q=ss(.6,.9,u);c.scale(q,q);etiqueta('ELE, BEBÊ',0,0,'#ffd600',56);c.beginPath();c.restore()}
  vin(.3);fl(A[3]);return}
 {const u=t-A[4];const im=await quadroVideo('sopa',Math.round(u*30),180);c.filter='saturate(1.15) brightness(.88)';cover(im,1.0+.03*u);c.filter='none';
  const t2=w('comido')-A[4]-.5;[[680,700,'?'],[330,1330,'?'],[800,1420,'507?']].forEach(([x,y,s],i)=>{const q=ss(t2+i*.28,t2+.3+i*.28,u);if(q<=0)return;c.save();c.translate(x,y+6*Math.sin(t*4+i));c.scale(q,q);etiqueta(s=='?'?'? ANOS':'507 ANOS?',0,0,i==2?'#ffd600':'#fff',i==2?66:52);c.restore()});
  vin(.4);fl(A[4]);return}
}
