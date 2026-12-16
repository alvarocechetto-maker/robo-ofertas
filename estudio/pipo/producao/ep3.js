const L=require('./lib'),S=require('./scenes');const{createCanvas,W,H,TAU,sin,cos,clamp,lerp,ss,U,K,boing,back,mix,rgba,WHT,hsv,COL,rnd,ell,rr,glow,lg,rg,shadow,pipo,soap,spark}=L;
const{hops,pick,between,blur,block,garden,gfront,ball,butterfly,card}=S._;const G=COL.green;
const RC=[[255,92,108],[255,158,60],[255,222,80],[104,214,118],[84,176,255],[112,120,240],[186,120,240]];
const RB=u=>{u=clamp(u)*6;const i=Math.min(5,Math.floor(u));return mix(RC[i],RC[i+1],ss(u-i))};
S.r0=card('PIPO',[-335,-115,95,355],'e o Arco-Íris');
// arco-iris no ceu, desenhado uma vez
let _rb;function skyRainbow(c,a=1,grow=1){if(!_rb){_rb=createCanvas(W,H);const k=_rb.getContext('2d');RC.forEach((q,i)=>{k.strokeStyle=rgba(q,.95);k.lineWidth=31;k.beginPath();k.arc(1000,800,690-i*30,Math.PI,TAU);k.stroke()});k.globalCompositeOperation='destination-in';k.fillStyle=lg(k,0,80,0,700,0,'rgba(0,0,0,.9)',.7,'rgba(0,0,0,.8)',1,'rgba(0,0,0,0)');k.fillRect(0,0,W,H)}
 c.save();c.globalAlpha=a;if(grow<1){c.beginPath();c.moveTo(1000,800);c.arc(1000,800,1200,Math.PI,Math.PI+Math.PI*grow);c.closePath();c.clip()}c.drawImage(_rb,0,0);c.restore()}
function snail(c,x,y,s,t,o={}){const{dir=-1,happy=false,rb=0,hide=0}=o;c.save();c.translate(x,y);c.scale(s*-dir,s);const st=1+.06*sin(t*4);shadow(c,0,2,95,14,.25);
 c.fillStyle=lg(c,0,-40,0,0,0,'#ffe3b0',1,'#f2bd7c');c.beginPath();c.moveTo(78*st,0);c.quadraticCurveTo(30,-26,-30,-26);c.lineTo(-48-12*(1-hide),-70+50*hide);c.bezierCurveTo(-60,-104+60*hide,-104,-100+60*hide,-102,-64+44*hide);c.quadraticCurveTo(-98,-6,-70,0);c.closePath();c.fill();
 if(hide<.6){for(const d of[-1,1]){const ex=-84+d*15,ey=-122+3*sin(t*3+d)+50*hide;c.strokeStyle='#f2bd7c';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(-82+d*8,-88+50*hide);c.lineTo(ex,ey);c.stroke();if(happy){c.strokeStyle='#2a1c33';c.lineWidth=4;c.beginPath();c.arc(ex,ey+3,8,Math.PI*1.1,Math.PI*1.9);c.stroke()}else{ell(c,ex,ey,11,13,'#fff');ell(c,ex-3,ey+1,6,8,'#2a1c33');ell(c,ex-5,ey-3,2.4,2.8,'#fff')}}
  c.strokeStyle='#8a4a3a';c.lineWidth=4;c.beginPath();c.arc(-84,-66+50*hide,10,.3,2.6);c.stroke();ell(c,-66,-62+50*hide,8,6,'rgba(255,120,140,.5)')}
 const sx=14,sy=-58;ell(c,sx,sy,58,54,rb>0?(()=>{const g=c.createLinearGradient(-44,-112,72,-4);RC.forEach((q,i)=>g.addColorStop(i/6,rgba(mix([255,140,170],q,rb))));return g})():rg(c,sx-16,sy-18,4,sx,sy,62,0,'#ffc0d4',.6,'#ff8cab',1,'#e0638a'));c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=7;c.beginPath();for(let a=0;a<TAU*2.1;a+=.15){const r=4+a*3.4;c.lineTo(sx+r*cos(a+.6),sy+r*.93*sin(a+.6))}c.stroke();ell(c,sx-22,sy-30,13,7,'rgba(255,255,255,.7)',-.6);c.restore()}
function leaf(c,x,y,s,r){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.strokeStyle='#3f8f45';c.lineWidth=15;c.lineCap='round';c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(12,-60,0,-130);c.stroke();c.fillStyle=lg(c,0,-230,0,-90,0,'#8fe07a',1,'#43a850');c.beginPath();c.moveTo(-210,-118);c.bezierCurveTo(-170,-245,170,-245,210,-118);c.bezierCurveTo(120,-140,-120,-140,-210,-118);c.fill();c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=5;for(const q of[-120,-60,0,60,120]){c.beginPath();c.moveTo(q*.35,-212);c.quadraticCurveTo(q*.9,-180,q*1.1,-134);c.stroke()}c.restore()}
function cloud(c,x,y,s,col='#fff',sh='#d6e6f8'){c.save();c.translate(x,y);c.scale(s,s);for(const[o,k]of[[10,sh],[0,col]])for(const[a,b,r,q]of[[0,0,90,46],[70,12,66,36],[-70,12,62,34],[14,-34,58,46],[-34,-22,46,36]])ell(c,a,b+o,r,q,k);c.restore()}
const PY=930,PS=1.5,PX=820;
const gcam=(z,x,y)=>({z,cx:x,cy:y});
const gbg=c=>{blur(c,garden,3);gfront(c)};

// ---- 1: chuva
S.r1={d:62,bg:gbg,cam:t=>gcam(K(t,0,1,4,1.02,7,1.3,9.5,1.3,11,1.04,14,1.2,19,1.12,22,1,33,1,36,1.14,48,1.14,50,1,55,1,57,1.08,62,1.04),K(t,0,960,5,880,11,880,34,900,48,930,51,960),K(t,0,540,5,600,9.5,600,11,540,14,600,22,540,34,600,48,600,51,520)),
 draw(c,t){const X=PX,h=hops(t,[[.4,.5,120],[1,.5,120],[1.6,.5,110],[45.2+5,.5,110],[51.2,.5,110]]);let x=K(t,.4,-250,.9,120,1,120,1.5,480,1.6,480,2.1,X),sy=1+h.sy,fat=1,lean=0,eye='open',mouth='smile',open=0,lx=0,ly=0,aL=.25,aR=.25,puff=0;
  const gl=ss(U(t,5.5,8.5))*(1-ss(U(t,48,50.5)));if(gl>0){c.fillStyle=`rgba(62,84,130,${.46*gl})`;c.fillRect(-50,-50,W+100,H+100)}
  const rainA=ss(U(t,51.5,52.5));if(t>51){c.save();c.beginPath();c.rect(0,-60,W,640);c.clip();skyRainbow(c,rainA,ss(U(t,51.5,55.5)));c.restore()}
  if(t>51){/* colinas por cima do arco */}
  const cx=K(t,3,-420,6.5,700,47.5,760,52,2500);for(const[a,b,s]of[[0,0,2.1],[430,-40,1.7],[-400,-30,1.6],[800,10,1.8]])if(t>3)cloud(c,cx+a,120+b,s,'#aab7cf','#8797b5');
  // gotas iniciais
  const dr=(a)=>{if(between(t,a-.6,a)){const u=(t-a+.6)/.6;ell(c,X+12,lerp(200,PY-PS*312,u*u),11,16,'#8fd0ff')}if(between(t,a,a+.35)){const u=(t-a)/.35;for(let i=0;i<7;i++){const q=-Math.PI*(i+.5)/7;ell(c,X+12+110*u*cos(q),PY-PS*312+90*u*sin(q)+60*u*u,7*(1-u)+2,7*(1-u)+2,'#aee0ff')}}};dr(6.2);dr(7.5);dr(8.5);for(const a of[6.2,7.5,8.5])sy-=boing(t,a,.14);
  // crescer
  const big=K(t,10,0,20,1,26.5,1,30,0);const s=PS*(1+.42*big);fat=1+.14*big;
  if(between(t,6.2,7.5)){eye='wide';mouth='o';ly=-1.2}if(between(t,7.5,9)){eye='wide';ly=-1.3;lx=.5*sin(t*4);mouth='o'}
  if(between(t,9,20)){mouth='big';open=.7+.15*sin(t*9);eye='happy';aL=aR=.85;lean=.07*sin(t*3);ly=-.5}
  if(between(t,20,22.5)){eye='wide';mouth='o';ly=1.2;aL=aR=.6;sy+=.05*sin(t*8)}
  if(between(t,22.5,25.5)){eye='happy';mouth='laugh';lean=.13*sin(t*5);sy+=.06*sin(t*10);aL=aR=.8}
  if(between(t,25.5,26.6)){eye='tight';mouth='chew';puff=1;sy-=.16*ss((t-25.5)/1);aL=aR=.1}
  if(between(t,26.6,30)){eye='tight';mouth='laugh';sy+=.05*sin(t*40);aL=aR=1}
  if(between(t,30,32.5)){eye='happy';mouth='laugh';lean=.07*sin(t*9);aL=aR=.8}
  const lf=ss(U(t,33,33.8))*(1-ss(U(t,50,50.6)));const shareX=K(t,40.5,0,42,1,47.5,1,49,0);
  if(between(t,32.5,38)){eye='open';mouth='smile';lx=between(t,32.5,33.6)?-1:0;if(t>34)mouth='laugh';aR=.85}
  const sx=K(t,36,2100,42.6,1245,50.6,1245,61,600+-0);
  if(between(t,37.2,42)){lx=1;ly=.5;aR=.85;eye='open';mouth=t<39?'o':'smile'}
  if(between(t,42,49.8)){aR=.85;lx=.6;ly=.4;eye=t%4<2.4?'happy':'open';mouth='laugh'}
  lean+=.13*shareX;
  if(between(t,49.8,52)){ly=-1;lx=0;eye='open';mouth='laugh';aL=aR=.8}
  if(t>=52){eye='wide';mouth=t<55?'o':'laugh';ly=-1.2;lx=K(t,52,-.8,55,.8,57,0);aL=aR=K(t,52,.2,54,.95);if(t>58)eye='happy'}
  if(t<3){eye='happy';mouth='laugh';aL=aR=.8}
  const y=PY;
  if(t>36&&t<60.5)snail(c,t>50.6?K(t,50.6,1245,60,1180):sx,PY+18,1.05,t,{happy:t>42.5&&t<50,hide:K(t,39,0,39.5,0)});
  pipo(c,{x,y:y+h.dy,gy:y,s,t,sy,fat,lean,eye,mouth,open,lx,ly,aL,aR,puff,light:t>52?1.15:1});
  // jatos de agua
  if(between(t,26.6,30.2)){const p=1-U(t,28.6,30.2);for(let i=0;i<90;i++){const u=(rnd(i)+t*1.35)%1,j=i%6,a=[-2.75,-2.3,-1.85,-1.3,-.85,-.4][j],v=(620+80*rnd(i+3))*p,px=X+cos(a)*(170*s/PS)+v*u*cos(a),py=PY-230*s*.8+sin(a)*120+v*u*sin(a)+620*u*u;ell(c,px,py,12*(1-u*.5),12*(1-u*.5),'rgba(140,212,255,.9)')}}
  if(lf>0){const hx=x+PS*(112+30)+14,hy=PY-PS*195;leaf(c,hx+shareX*110,hy+(1-lf)*300+6*sin(t*2),1.45*lf,.02+.12*shareX+.03*sin(t*2.3)+(t>50?(t-50)*4:0))}
  // chuva
  const ra=ss(U(t,8.6,10.5))*(1-ss(U(t,46.5,49.5)));if(ra>0){c.lineCap='round';for(let i=0;i<150*ra;i++){const u=(rnd(i)+t*(1.1+.5*rnd(i+4)))%1,q=rnd(i+7+Math.floor(rnd(i)+t*(1.1+.5*rnd(i+4))))*(W+200)-100,yy=-60+u*1120;if(lf>.5&&q>X-260&&q<X+650&&yy>PY-PS*195-230)continue;c.strokeStyle='rgba(190,225,255,.6)';c.lineWidth=5;c.beginPath();c.moveTo(q,yy);c.lineTo(q-5,yy+36);c.stroke()}
   for(let i=0;i<22*ra;i++){const p=(t*1.8+rnd(i))%1,k=Math.floor(t*1.8+rnd(i)),q=rnd(i*3+k)*W,yy=780+rnd(i+k*5)*270;c.strokeStyle=`rgba(210,235,255,${.7*(1-p)})`;c.lineWidth=4;c.beginPath();c.ellipse(q,yy,34*p,10*p,0,0,TAU);c.stroke()}}
  if(t>52.5)for(let i=0;i<14;i++){const p=(t*.6+rnd(i))%1,k=Math.floor(t*.6+rnd(i));spark(c,200+rnd(i+k*3)*1500,80+rnd(i*2+k)*420,34*sin(p*Math.PI),.95)}
 }};

// ---- 2: tentativas
const SX=860;
S.r2={d:74,bg:c=>{garden(c);const o=createCanvas(W,H),k=o.getContext('2d');k.drawImage(c.canvas,0,0);c.save();c.beginPath();c.rect(0,0,W,700);c.clip();skyRainbow(c,.92);c.restore();
  c.save();c.filter='blur(3px)';c.beginPath();c.moveTo(0,600);c.ellipse(350,860,760,300,0,0,TAU);c.ellipse(1500,880,820,300,0,0,TAU);c.ellipse(950,900,700,240,0,0,TAU);c.rect(0,700,W,400);c.clip();c.drawImage(o,0,0);c.restore();gfront(c)},
 cam:t=>gcam(K(t,0,1.1,3,1.02,13,1.02,14.5,1.25,17.5,1.25,19,1,40,1,55,1,57,1.2,62,1.2,64,1,74,1),SX+100,K(t,0,560,13,540,14.5,640,17.5,640,19,540,56,540,58,640,62,640,64,540)),
 draw(c,t){const j=[[3.4,.7,230],[5.6,.8,330],[8.2,1,470]],bl=[19.6,21.4,23.2,25];const bh=96;let n=0,ex=0;
  const h=hops(t,[...j,[53.8,.4,60]]);let sy=1+h.sy,dy=h.dy,lean=0,rot=0,eye='open',mouth='smile',open=0,lx=.1,ly=-1,aL=.3,aR=.3,puff=0,x=SX;
  // blocos
  const cols=[[255,120,140],[110,190,255],[255,200,80],[140,215,130]];
  let lift=0;const fall=32.2,pb=[];
  bl.forEach((a,i)=>{if(t<a-.9)return;const u=U(t,a-.9,a);if(t<fall){if(u<1){const q=lerp(2050,SX,ss(u));pb.push([q,PY+10,i,(q-SX)/150])}else pb.push([SX,0,i,0])}
   if(between(t,a-.25,a+.35)){const v=(t-a+.25)/.6;dy-=170*4*v*(1-v)}sy-=boing(t,a+.35,.14);if(t>=a)lift=i+1;else if(t>a-.25)ex=0});
  const liftS=bl.reduce((q,a)=>q+ss(U(t,a-.2,a+.15)),0);const wob=between(t,27.5,fall)?.05*sin(t*6)*(t-27.5)/4:0;
  if(t<fall){const put=pb.filter(p=>p[1]===0),roll=pb.filter(p=>p[1]!==0);put.forEach((p,k)=>{const lv=put.length-1-k;});roll.forEach(p=>block(c,p[0],p[1],bh/2,cols[p[2]],p[3]));
   // pilha: o mais novo entra por baixo
   const m=put.length;put.forEach((p,k)=>{const lev=(m-1-k),pop=lev>0?lev-1+ss(U(t,bl[m-1],bl[m-1]+.15)):0;const yy=PY+10-(k==m-1?0:pop*bh);block(c,SX+wob*yy*-.0+wob*(PY-yy)*1.2,yy,bh/2*1.15,cols[p[2]],wob*.6)})}
  let base=PY-liftS*bh*1.06;
  if(t<fall){lean+=wob*1.6;x=SX+wob*(PY-base)*1.3}
  else if(t<fall+1){const u=t-fall;base=Math.min(PY,PY-4*bh*1.06+1500*u*u*.9);x=SX-260*Math.min(1,u*1.6);rot=-.0}
  else x=K(t,35.2,SX-260,36.4,SX);
  if(t>=fall){base=Math.min(base,PY);if(t>=fall+1)base=PY;sy-=boing(t,fall+.55,.42,15,3.5);bl.forEach((a,i)=>{const u=t-fall;const vx=[-260,180,380,520][i]*1.1,y0=PY+10-(3-i)*bh;let yy=y0-120*u+1400*u*u,xx=SX+vx*Math.min(u,.9);if(yy>PY+10)yy=PY+10;const out=K(t,36.5,0,38.5,1500)*(i?1:-1);if(t<38.6)block(c,xx+out+(i==0?-140:80),yy,bh/2*1.15,cols[i],Math.min(u,.9)*[ -1.75,1.75,1.75,3.49][i])})}
  // pulos
  if(t<3.2){eye='wide';mouth='laugh';aL=aR=K(t,0,.3,1,.95)}if(between(t,3.2,13)){aL=aR=1;mouth='o';for(const[a,d]of j)if(between(t,a,a+d)){eye='tight';mouth='big';open=.35}}
  if(between(t,9.4,11)){eye='tight';mouth='o'}
  if(between(t,13,17.4)){eye='open';mouth='sad';ly=t<15?-.8:1;aL=aR=.02;sy-=.1*ss(U(t,14,15.4))}
  if(between(t,17.4,19)){eye='wide';mouth='laugh';ly=0;lx=1;aL=aR=.9}
  if(between(t,19,27)){eye='open';mouth='laugh';ly=-1;lx=.4;aL=aR=.8}if(between(t,27,fall)){aL=aR=1;sy+=.2*ss(U(t,27.6,29));ly=-1.3;mouth='o';eye=t>30?'tight':'wide'}
  if(between(t,fall,fall+.6)){eye='wide';mouth='big';open=.9;aL=aR=1;ly=1}if(between(t,fall+.6,34.6)){eye='tight';mouth='o'}if(between(t,34.6,38)){eye='happy';mouth='laugh';aL=aR=.7}
  // bola trampolim
  const bz=[[39.8,1.0,260],[41.1,1.3,520],[42.7,1.7,900],[44.7,2.6,1500]];const r=110;let onb=false;
  if(t>37.6&&t<50.5){const bx=K(t,37.6,2100,39,SX,49,SX,50.4,-300);let sq=0;for(const[a,d]of bz){sq+=boing(t,a+d,.3,18,6);if(between(t,a-.2,a))sq+=.2*ss((t-a+.2)/.2)}
   const by=PY+16;shadow(c,bx,by+4,r,20,.3);c.save();c.translate(bx,by);c.scale(1+sq*.5,1-sq);ball(c,0,-r,r,(bx-SX)/r);c.restore();
   if(between(t,39,47.6)){const up=K(t,39,0,39.5,1);base=PY-up*(2*r*(1-sq)-34);if(t<39.6){const v=(t-39)/.6;dy-=140*4*v*(1-v)}for(const[a,d,hh]of bz)if(between(t,a,a+d)){const u=(t-a)/d;dy-=hh*4*u*(1-u);sy+=.12*sin(u*Math.PI)}}
   if(between(t,47.3,48.4)){base=PY-(2*r-34)*(1-ss(U(t,47.3,47.9)));x=SX-K(t,47.3,0,48,0)}}
  if(between(t,38,39.6)){lx=1;ly=.3;mouth='laugh';eye='open'}if(between(t,39.6,47.3)){eye='happy';mouth='laugh';aL=aR=1;ly=-1}
  const hat=t>46&&t<52.6;if(between(t,47.3,49.4)){eye='open';mouth='o';lx=0;ly=0;aL=aR=.3}if(between(t,49.4,51)){eye='wide';ly=-1.3;mouth='o'}if(between(t,51,52.8)){eye='tight';mouth='laugh';lean=.09*sin(t*38)}
  if(between(t,52.8,55)){eye='happy';mouth='laugh';aL=aR=.8}
  if(between(t,55,59.5)){eye='open';mouth='sad';ly=-.8;lx=.5;aL=aR=.02;sy-=.1}
  // caracol ajuda: bolha
  const snx=K(t,56,2050,60.4,1290),bt=61.6;if(between(t,59.5,61.6)){lx=1;ly=.6;mouth='smile'}
  if(t>56)snail(c,snx,PY+18,1.05,t,{happy:t>66});
  let bub=0;const rise=K(t,67,0,73.6,1400);
  if(t>bt){bub=K(t,bt,20,66,395);const bx=K(t,bt,snx-105,63,snx-160,66,SX),byy=K(t,bt,PY-70,63.5,PY-250,66,PY-255);if(between(t,bt,65)){eye='wide';mouth='o';lx=1;ly=-.1}if(between(t,65,66.6)){eye='wide';mouth='laugh';aL=aR=.7}if(t>66.6){eye='happy';mouth='laugh';aL=aR=.9;lean=.06*sin(t*2.4)}
   base=PY-K(t,65.6,0,66.6,14)-rise*1;P0(c,()=>0);c._b=[bx+12*sin(t*1.8)*(t>66?1:0),byy-rise,bub]}
  const gy=t<fall?base:PY;
  pipo(c,{x:x+(t>67?12*sin(t*1.8):0),y:base+dy,gy:t>39&&t<47.6?PY+16:(t>66?PY:gy),s:PS*(t>65?.94:1),t,sy,lean,rot,eye,mouth,open,lx,ly,aL,aR,puff,sh:t>67?K(t,67,1,68.5,0):1});
  if(hat){const u=ss(U(t,46,46.6));const fly=U(t,51.6,52.6);cloud(c,x+lean*-380+fly*500,base+dy-PS*300*sy-30-fly*500,.95*u,'#fff','#d6e6f8')}
  if(c._b&&t>bt){const[a,b,q]=c._b;soap(c,a,b,q*(1+.015*sin(t*7)),[170,220,255]);for(let i=0;i<3;i++){c.strokeStyle=rgba(RC[i*2],.35);c.lineWidth=8;c.beginPath();c.arc(a,b,q*.93,-.9+i*.5+sin(t)*.2,-.5+i*.5+sin(t)*.2);c.stroke()}}
 }};
function P0(){}

// ---- 3: ceu e escorregador
function slideY(u){return 0}
S.r3={d:56,bg:c=>{c.fillStyle=lg(c,0,0,0,H,0,'#4db2ff',.6,'#a5e0ff',1,'#e8f8ff');c.fillRect(0,0,W,H);glow(c,1560,210,420,[255,246,180],.9);ell(c,1560,210,95,95,'#fff4b0')},
 cam:t=>gcam(K(t,0,1,10,1.04,13.4,1.04,15,1.22,24,1.22,26,1,56,1),960,K(t,0,540,13.4,540,15,600,24,600,26,540)),
 draw(c,t){const sl=t>26.4,v=K(t,26.4,0,29,1,48,1.35,56,1.5);const dist=t<26.4?0:(t-26.4)*900*Math.min(1,(t-26.4)/3);
  for(let i=0;i<11;i++){const dp=.35+.65*rnd(i+3),sp=sl?dist*dp:0,up=t<13?t*70*dp:13*70*dp;let x=(rnd(i)*2600-sp)%2600;if(x<0)x+=2600;let y=(rnd(i+20)*1300+up-sp*.35)%1300;if(y<0)y+=1300;cloud(c,x-340,y-110,.7+1.2*dp)}
  // faixa do arco-iris
  const ry=K(t,9,1500,13,800,26,800,27.6,650);const ang=K(t,26,0,28,.36)+.09*sin(t*1.7)*ss(U(t,26.4,28.4));const wa=16*ss(U(t,26.4,27.8));
  const band=()=>{c.save();c.translate(960,ry);c.rotate(ang);if(!sl||t<28){const a=K(t,26,1,28,0);RC.forEach((q,i)=>{c.strokeStyle=rgba(q);c.lineWidth=39;c.beginPath();for(let x=-1400;x<=1400;x+=40)c.lineTo(x,18+i*37+x*x*.00022*a+(sl?wa*sin((x+dist)*.005):0));c.stroke()})}
   else RC.forEach((q,i)=>{c.strokeStyle=rgba(q);c.lineWidth=39;c.beginPath();for(let x=-1400;x<=1400;x+=40)c.lineTo(x,18+i*37+wa*sin((x+dist)*.005));c.stroke()});
   c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=8;c.beginPath();for(let x=-1400;x<=1400;x+=40)c.lineTo(x,3+(t<28?x*x*.00022*K(t,26,1,28,0):0)+(sl?wa*sin((x+dist)*.005):0));c.stroke();
   if(sl)for(let i=0;i<16;i++){let x=(rnd(i)*2800-dist*1.0)%2800;if(x<0)x+=2800;rr(c,x-1400,20+rnd(i+6)*235,90+120*rnd(i+8),7,4,'rgba(255,255,255,.5)')}c.restore()};
  band();
  let x=960,y,sy=1,lean=0,rot=0,eye='happy',mouth='laugh',open=0,lx=0,ly=0,aL=.9,aR=.9,col=null;
  const pop=11.6;let by=K(t,0,1500,6,760,pop,520);
  if(t<pop){y=by;lx=K(t,5.6,0,6.2,-1,7.4,-1,9,1,10.2,1,10.8,0);ly=K(t,5.6,0,6.4,1,10,1,10.8,0);eye=t>6&&t<10.6?'wide':'happy';lean=.06*sin(t*2)}
  else if(t<13.2){const u=t-pop;y=Math.min(ry+4,520+1500*u*u);if(y<ry){eye='wide';mouth='o'}}
  else y=ry+4;
  if(t<26.4){sy-=boing(t,12.05,.3,15,3.5)}
  // passarinho
  if(between(t,6,10.6)){const u=U(t,6,10.6),bx=lerp(-150,2100,u),yy=885+35*sin(t*3);c.save();c.translate(bx,yy);ell(c,0,0,52,40,rg(c,-12,-14,3,0,0,54,0,'#ffe79a',1,'#ffb63c'));c.fillStyle='#ff9a2e';c.save();c.rotate(-.5+.9*sin(t*16));c.beginPath();c.ellipse(-10,-34,20,40,0,0,TAU);c.fill();c.restore();ell(c,24,-12,7,9,'#2a1c33');ell(c,22,-15,2.5,3,'#fff');c.fillStyle='#ff6b4a';c.beginPath();c.moveTo(48,-6);c.lineTo(76,2);c.lineTo(48,10);c.fill();c.restore()}
  if(between(t,12.6,14)){eye='tight';mouth='o'}
  if(between(t,14,16)){eye='wide';mouth='o';ly=1.2;aL=aR=.1}
  const cs=16,ce=23.4,cu=U(t,cs,ce);if(t>cs)col=q=>{const l=ss((q-1+cu*1.35)/.2);return mix(G,RB((q*1.0+ (t>ce?(t-ce)*.25:0))%1),l)};
  if(between(t,16,20)){eye='wide';ly=1;mouth='laugh';aL=aR=.5}if(between(t,20,24.4)){eye='happy';mouth='laugh';aL=aR=.9;lean=.1*sin(t*7)}
  if(between(t,24.4,26.6)){lx=1;ly=.4;eye='wide';mouth='o';lean=K(t,25.2,0,26,-.2,26.5,.1);aL=aR=.4}
  if(sl){const wv=wa*sin(dist*.005);y=ry+4+wv*cos(ang);rot=ang;x=960;lean=-.16+.05*sin(t*6);sy=1+.07*sin(t*9);aL=aR=1;mouth='big';open=.75+.2*sin(t*7);eye=t%7<4?'happy':'wide';
   const jm=[[33,1.1,230],[39,1.2,300],[44.5,1.2,260]];for(const[a,d,hh]of jm)if(between(t,a,a+d)){const u=(t-a)/d;y-=hh*4*u*(1-u);const th=hh==300?TAU*ss(u):0;rot=ang+th;lean=0;x-=250*sin(th);y+=-250+250*cos(th)}
   if(t>51){const u=t-51;x=960+430*u;y+=-560*u+260*u*u;rot=ang+u*.5}}
  pipo(c,{x,y,s:1.42,t,sy,lean,rot,eye,mouth,open,lx,ly,aL,aR,col,sh:t>13?.5:0,gy:t>13&&!sl?ry+4:y,blink:true});
  if(sl)for(let i=0;i<40;i++){const u=(rnd(i)+t*1.4)%1;const px=x-70-u*760,py=y-40-rnd(i+4)*330-u*260;if(i%2)spark(c,px,py,26*(1-u),1-u,RC[i%7]);else ell(c,px,py,11*(1-u),11*(1-u),rgba(RC[i%7],.9*(1-u)))}
  if(t<pop){soap(c,x+10*sin(t*1.7),by-235,375,[200,235,255]);for(let i=0;i<3;i++){c.strokeStyle=rgba(RC[i*2],.35);c.lineWidth=8;c.beginPath();c.arc(x+10*sin(t*1.7),by-235,350,-.9+i*.5,-.5+i*.5);c.stroke()}}
  else if(t<pop+.5)for(let i=0;i<22;i++){const u=(t-pop)/.5,q=i/22*TAU;spark(c,x+(360+190*u)*cos(q),520-235+(360+190*u)*sin(q),30*(1-u),1-u)}
  if(between(t,16,24))for(let i=0;i<14;i++){const p=(t*.8+rnd(i))%1,k=Math.floor(t*.8+rnd(i));ell(c,x+(rnd(i+k)-.5)*430,ry-p*430,13*sin(p*Math.PI),13*sin(p*Math.PI),rgba(RC[(i+k)%7],.85))}
 }};

// ---- 4: de volta, dividir as cores
S.r4={d:34,bg:gbg,cam:t=>gcam(K(t,0,1,5,1.05,9,1.2,20,1.2,22,1,34,1.05),K(t,0,960,6,980,22,960),K(t,0,540,9,620,20,620,22,520)),
 draw(c,t){const X=820,ld=1.5,h=hops(t,[[ld+.05,.5,170],[6.2,.45,80],[22.4,.6,170],[23.6,.6,170],[24.8,.6,170],[26,.6,170]]);let y=t<ld?lerp(-500,PY,(t/ld)**2):PY,sy=1+h.sy-boing(t,ld,.35),eye='happy',mouth='laugh',open=0,lx=0,ly=0,aL=.9,aR=.9,lean=0;
  const giv=ss(U(t,12,15)),cf=u=>RB((u+t*.25)%1);const fade=U(t,24,30);
  // onda de cor nas flores
  const wv=t>ld?(t-ld)*900:0;for(let i=0;i<26;i++){const fx=(i*197+90)%1880,fy=i%2?1030-rnd(i)*20:800+rnd(i)*150,d=Math.hypot(fx-X,fy-PY);if(wv>d){const a=back(U(wv-d,0,500)),r=(i%2?1.5:1)*a;rr(c,fx-3,fy-34*r,6,34*r,3,'#3f9a4c');for(let k=0;k<6;k++){const q=k/6*TAU+sin(t*2+i)*.1;ell(c,fx+16*r*cos(q),fy-44*r+16*r*sin(q),12*r,12*r,rgba(RC[(k+i)%7]))}ell(c,fx,fy-44*r,9*r,9*r,'#fff6c0')}}
  if(between(t,ld,ld+.9)){const u=(t-ld)/.9;RC.forEach((q,i)=>{c.strokeStyle=rgba(q,1-u);c.lineWidth=20;c.beginPath();c.ellipse(X,PY,900*u+i*24,200*u+i*8,0,0,TAU);c.stroke()})}
  if(t<ld){mouth='big';open=.8;eye='wide'}if(between(t,ld,2.6)){eye='tight';mouth='o'}
  const snx=K(t,3.6,2000,8.6,1215);if(t>3.6)snail(c,snx,PY+18-((between(t,22,27)?1:0)*60*Math.abs(sin((t-22.4)*Math.PI/1.2))),1.05,t,{happy:t>15||t%3<1&&t>9,rb:giv});
  if(between(t,5.4,9)){lx=1;ly=.4;eye='open'}if(between(t,9,11)){lx=1;ly=.5;eye='open';mouth='smile';aR=.3}if(between(t,11,15)){lx=1;ly=.5;eye='happy';aR=.45;lean=.14}
  if(between(t,11.4,15))for(let i=0;i<40;i++){const a=11.4+rnd(i)*2.6,u=(t-a)/.9;if(u>0&&u<1)ell(c,lerp(X+150,snx+10,u),lerp(PY-210,PY-45,u)-130*4*u*(1-u)*.6,14,14,rgba(RC[i%7]))}
  if(between(t,14.6,16.4))for(let i=0;i<10;i++){const u=(t-14.6)/1.8,q=i/10*TAU;spark(c,snx+150*ss(u)*cos(q),PY-50+120*ss(u)*sin(q),30*sin(u*Math.PI))}
  if(between(t,16,21.5)){lx=.8;eye=t<18?'wide':'happy';aL=aR=.8;lean=.07*sin(t*6)}
  // arquinho saindo da antena
  const ar=ss(U(t,20.8,23)),R=520;if(ar>0){c.save();c.lineCap='round';RC.forEach((q,i)=>{c.strokeStyle=rgba(q,.9);c.lineWidth=23;c.beginPath();c.arc(1010,PY-60,R+130-i*22,Math.PI,Math.PI+Math.PI*ar);c.stroke()});c.restore();for(const[a,b]of[[1010-R-60,PY-60],[1010+R+60,PY-60]])if(ar>.95||a<1010)cloud(c,a,b,1.05)}
  pipo(c,{x:X,y:y+h.dy,gy:PY,s:PS,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,col:q=>mix(cf(q),G,ss((fade*1.4-1+ (1-q))*2.2)),light:1.2});
  if(t>21)for(let i=0;i<40;i++){const p=(t*.32+rnd(i))%1;c.save();c.translate(rnd(i+3)*W+40*sin(t*2+i),-40+p*1150);c.rotate(t*3+i);rr(c,-9,-6,18,12,3,rgba(RC[i%7],ss(U(t,21,22))));c.restore()}
 }};
