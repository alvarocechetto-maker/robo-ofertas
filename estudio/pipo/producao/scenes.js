const L=require('./lib');const{createCanvas,W,H,TAU,sin,cos,clamp,lerp,ss,U,K,boing,back,mix,rgba,WHT,hsv,COL,rnd,ell,rr,glow,lg,rg,shadow,pipo,fruit,soap,spark,teddy}=L;
const S={},G=COL.green;
const between=(t,a,b)=>t>=a&&t<b;
// pulo: lista de [inicio,duracao,altura] -> {dy,sy}
function hops(t,list){let dy=0,sy=0;for(const[a,d,h]of list){if(t>a-.16&&t<a)sy-=.2*ss((t-a+.16)/.16);if(t>=a&&t<a+d){const u=(t-a)/d;dy-=h*4*u*(1-u);sy+=.14*sin(u*Math.PI)-.2*(1-ss(u*6))}sy-=boing(t,a+d,.2,16,6)}return{dy,sy}}
const pick=(t,def,...l)=>{let v=def;for(const[a,b,x]of l)if(t>=a&&t<b)v=x;return v};
function wood(c,x,y,w,h,a,b){rr(c,x,y,w,h,14,lg(c,0,y,0,y+h,0,a,1,b))}
function blur(c,f,px){const o=createCanvas(W,H),k=o.getContext('2d');f(k);c.drawImage(o,0,0);c.save();c.filter=`blur(${px}px)`;c.drawImage(o,0,0);c.restore()}
function block(c,x,y,s,col,r=0){c.save();c.translate(x,y);c.rotate(r);rr(c,-s,-2*s,2*s,2*s,s*.25,lg(c,-s,-2*s,s,0,0,rgba(mix(col,WHT,.45)),1,rgba(col)));rr(c,-s*.6,-1.6*s,1.2*s,1.2*s,s*.15,'rgba(255,255,255,.28)');c.restore()}

// ---------- quarto
function room(c,night){
 c.fillStyle=lg(c,0,0,0,760,0,night?'#4b3f86':'#c3a8e2',1,night?'#6d5aa6':'#dcc8f2');c.fillRect(0,0,W,H);
 for(let i=0;i<60;i++){const x=(i%12)*170+(Math.floor(i/12)%2)*85+30,y=Math.floor(i/12)*150+60;ell(c,x,y,7,7,'rgba(255,255,255,.14)')}
 c.fillStyle=lg(c,0,740,0,H,0,night?'#6b5590':'#e9c9a8',1,night?'#4c3c70':'#d3a680');c.fillRect(0,750,W,H-750);for(let i=0;i<14;i++){c.strokeStyle='rgba(120,70,60,.13)';c.lineWidth=4;c.beginPath();c.moveTo(960+(i-6.5)*130,750);c.lineTo(960+(i-6.5)*290,H);c.stroke()}
 rr(c,-10,726,W+20,30,6,night?'#8d7cc0':'#fff6ff');
 // janela
 const wx=190,wy=110,ww=470,wh=430;rr(c,wx-26,wy-26,ww+52,wh+52,34,night?'#a99bd6':'#fffaff');c.save();c.beginPath();c.roundRect(wx,wy,ww,wh,18);c.clip();
 if(night){c.fillStyle=lg(c,0,wy,0,wy+wh,0,'#141a4e',1,'#3c3c8c');c.fillRect(wx,wy,ww,wh);for(let i=0;i<34;i++)spark(c,wx+rnd(i)*ww,wy+rnd(i+40)*wh*.9,4+7*rnd(i+80),.9);glow(c,wx+340,wy+120,170,[255,244,190],.6);ell(c,wx+340,wy+120,58,58,'#fff3c0');ell(c,wx+362,wy+106,50,50,'#222663')}
 else{c.fillStyle=lg(c,0,wy,0,wy+wh,0,'#7fd0ff',.7,'#ffe9c4',1,'#ffd9a8');c.fillRect(wx,wy,ww,wh);glow(c,wx+320,wy+250,260,[255,236,150],.95);ell(c,wx+320,wy+250,56,56,'#fff6c4');ell(c,wx+120,wy+wh+60,240,150,'#8ed48a');ell(c,wx+400,wy+wh+80,250,150,'#74c67c');for(const[a,b]of[[90,110],[240,70]]){ell(c,wx+a,wy+b,48,24,'#fff');ell(c,wx+a+36,wy+b+6,36,18,'#fff');ell(c,wx+a-34,wy+b+8,32,16,'#fff')}}
 c.restore();c.fillStyle=night?'#a99bd6':'#fffaff';c.fillRect(wx+ww/2-9,wy,18,wh);c.fillRect(wx,wy+wh/2-9,ww,18);
 for(const sd of[0,1]){const x=sd?wx+ww-60:wx-70;c.fillStyle=lg(c,x,0,x+130,0,0,night?'#7a4f9c':'#ff9dc0',.5,night?'#9a68b8':'#ffc3d8',1,night?'#7a4f9c':'#ff9dc0');c.beginPath();c.moveTo(x,wy-50);c.lineTo(x+130,wy-50);c.quadraticCurveTo(x+(sd?70:60),wy+200,x+(sd?130:0)+(sd?10:-10),wy+wh+70);c.lineTo(x+(sd?40:90),wy+wh+70);c.quadraticCurveTo(x+(sd?20:110),wy+200,x,wy-50);c.fill()}
 rr(c,wx-100,wy-66,ww+200,20,10,night?'#c8a35c':'#ffd98a');
 // quadro
 rr(c,880,130,230,190,14,night?'#a5824e':'#f2c87c');rr(c,900,150,190,150,8,night?'#8a83b8':'#fffdf2');c.globalAlpha=night?.6:1;ell(c,995,225,36,36,'#ffd23e');for(let i=0;i<10;i++){c.save();c.translate(995,225);c.rotate(i/10*TAU);rr(c,44,-4,16,8,4,'#ffb52e');c.restore()}c.globalAlpha=1;
 // berco
 const bx=1280,by=390;rr(c,bx,by-40,24,440,12,night?'#b9aee0':'#fff');rr(c,bx+540,by-40,24,440,12,night?'#b9aee0':'#fff');
 rr(c,bx+20,by+270,530,90,16,night?'#6f86c0':'#a9dcff');if(!night)teddy(c,bx+400,by+200,1.25);
 for(let i=0;i<10;i++)rr(c,bx+50+i*50,by+20,13,310,7,night?'#b9aee0':'#fffdff');rr(c,bx-6,by,576,26,13,night?'#c9bff0':'#fff');rr(c,bx-6,by+330,576,30,13,night?'#b9aee0':'#f7efff');
 // tapete
 ell(c,960,925,700,125,night?'#7e6cb4':'#fff2fa');ell(c,960,925,620,106,night?'#8d7cc4':'#ffd9ea');ell(c,960,925,500,84,night?'#7e6cb4':'#fff2fa');
 block(c,250,930,44,[255,170,90],-.08);block(c,345,950,40,[110,190,255]);block(c,300,852,36,[255,120,150],.1);block(c,1690,960,46,[130,215,130],.1);
}
function cushion(c,night){shadow(c,960,950,360,44,.3);ell(c,960,918,330,62,lg(c,0,860,0,980,0,night?'#7a9ae0':'#a6d4ff',1,night?'#4a62ac':'#6fa4ea'));ell(c,960,900,270,40,night?'#93aff0':'#c9e6ff')}
S.s1={d:25,bg:c=>blur(c,k=>room(k,false),1.5),cam:t=>({z:K(t,0,1.12,4,1.3,8.6,1.3,9.4,1.04,14,1.08,17,1.3,20.5,1.3,22,1.04),cx:960,cy:K(t,0,620,8.6,680,9.4,540,14,600,17,640,20,640,22,600)}),
 draw(c,t,p){cushion(c,false);
  const wake=9.2,h=hops(t,[[9.25,.65,210],[21.6,.5,120],[22.2,.55,130],[22.85,.55,130],[23.5,.6,130]]);
  const slp=t<wake;let sy=K(t,0,.72,8.9,.72,9.3,1,14,1,14.8,.86,15.7,1.26,16.7,1.24,17.1,1)+(slp?.05*sin(t*2.1):0)+h.sy-boing(t,17.1,.12);
  const rum=between(t,17.9,19.4)?sin(t*46)*.035:0;
  const x=K(t,21.6,960,22.1,1120,22.2,1120,22.75,1330,22.85,1330,23.4,1600,23.5,1600,24.1,1980);
  const eye=pick(t,'open',[0,wake,'closed'],[wake,11,'wide'],[12.6,14,'happy'],[14.4,17,'closed'],[17.9,19.4,'wide'],[20.4,26,'happy']);
  const mouth=pick(t,'smile',[0,wake,'o'],[wake,11,'o'],[12.6,14,'laugh'],[14.6,16.8,'big'],[17.9,19.6,'o'],[20.4,26,'laugh']);
  pipo(c,{x,y:896+h.dy+(x>1100?30:0),gy:896+(x>1100?30:0),s:1.45,t,sy,lean:rum+(slp?.05*sin(t*1.05):0),eye,mouth,open:K(t,14.6,0,15.4,.75,16.3,.75,16.8,.1),light:K(t,0,.35,9.2,.35,9.5,1.1),lx:K(t,11,0,11.4,-1,12.4,-1,12.8,0,20.4,0,20.8,1),ly:K(t,11,0,11.4,-.8,12.4,-.8,12.8,0,17.7,0,18,1.2,19.3,1.2,19.6,0),aL:K(t,0,.05,9.2,.05,9.4,1,10.4,.4,14.5,.4,15.5,1.1,16.6,1.1,17,.3,17.6,.3,18,0,19.4,0,20.4,.3,20.8,.95),aR:K(t,0,.05,9.2,.05,9.4,1,10.4,.4,14.5,.4,15.5,1.1,16.6,1.1,17,.3,17.6,.3,18,0,19.4,0,20.4,.3,20.8,.95)});
  if(t<8.9){const r=t<2.5?30*Math.abs(sin(t*1.05)):t<5?38*Math.abs(sin(t*1.05)):K(t,5,36,8.9,125);soap(c,960+30+r*.8,896-190-r*.75,r,[190,230,255])}
  else if(t<9.3)for(let i=0;i<14;i++){const u=(t-8.9)/.4,a=i/14*TAU,q=110+120*u;ell(c,1090+q*cos(a),610+q*sin(a),9*(1-u),9*(1-u),'rgba(255,255,255,.9)')}
  // pensamento com fruta
  if(between(t,18.6,21.6)){const a=back(U(t,18.6,19.2))*(1-ss(U(t,21.2,21.6)));c.save();c.translate(1270,390);c.scale(a,a);for(const[q,w,r]of[[0,0,100],[-80,24,66],[80,22,70],[-34,-58,66],[46,-54,66]])ell(c,q,w,r,r*.85,'#fff');fruit.strawberry(c,0,0,1.05,.1*sin(t*4));c.restore();ell(c,1165,500,22*a,18*a,'#fff');ell(c,1120,545,13*a,11*a,'#fff')}
 },over(c,t){const d=K(t,0,.5,9,.18,10,0);if(d>0){c.fillStyle=`rgba(40,30,100,${d})`;c.fillRect(0,0,W,H)}const r=K(t,4,0,8,.28,13,.12);c.save();c.globalAlpha=r;c.fillStyle=lg(c,300,100,1200,900,0,'rgba(255,240,170,1)',1,'rgba(255,240,170,0)');c.beginPath();c.moveTo(320,100);c.lineTo(640,160);c.lineTo(1500,1080);c.lineTo(640,1080);c.fill();c.restore()}};

// ---------- cozinha
function kitchen(c){c.fillStyle=lg(c,0,0,0,800,0,'#ffe9b8',1,'#fff6dc');c.fillRect(0,0,W,H);
 for(let y=0;y<7;y++)for(let x=0;x<17;x++){rr(c,x*120-30,y*110+20,112,102,12,(x+y)%2?'rgba(255,255,255,.55)':'rgba(255,214,140,.22)')}
 rr(c,90,120,420,250,26,'#7ed3c4');rr(c,108,138,186,214,16,'#a5e6da');rr(c,306,138,186,214,16,'#a5e6da');ell(c,276,250,9,9,'#fff');ell(c,324,250,9,9,'#fff');
 rr(c,1440,60,360,660,40,lg(c,1440,0,1800,0,0,'#ffb3c7',.5,'#ffd0dd',1,'#ff9bb6'));rr(c,1440,300,360,10,4,'#ee86a5');rr(c,1476,200,20,80,10,'#fff');rr(c,1476,340,20,150,10,'#fff');
 rr(c,700,110,480,330,28,'#fff');c.save();c.beginPath();c.roundRect(724,134,432,282,14);c.clip();c.fillStyle=lg(c,0,134,0,416,0,'#8fdcff',1,'#e2f8ff');c.fillRect(700,110,480,330);ell(c,820,470,210,120,'#97dc8c');ell(c,1080,480,220,130,'#7fd07e');ell(c,860,200,50,24,'#fff');ell(c,900,208,36,18,'#fff');c.restore();rr(c,930,134,20,282,0,'#fff');
 rr(c,560,480,64,110,20,'#ff8f6b');ell(c,592,480,34,12,'#ffb499');for(const a of[-.5,0,.5]){c.save();c.translate(592,470);c.rotate(a);rr(c,-6,-90,12,90,6,'#5cbf6a');ell(c,0,-100,24,24,['#ff7aa8','#ffd34d','#b18cff'][Math.round(a*2+1)]);ell(c,0,-100,8,8,'#fff');c.restore()}}
function table(c){c.fillStyle=lg(c,0,760,0,H,0,'#ffd6a3',.25,'#f3b878',1,'#d48f52');c.beginPath();c.roundRect(-60,770,W+120,500,40);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.fillRect(-60,782,W+120,9);for(let i=0;i<7;i++){c.strokeStyle='rgba(170,100,50,.16)';c.lineWidth=4;c.beginPath();c.moveTo(-60,830+i*40);c.bezierCurveTo(500,815+i*42,1300,850+i*38,2000,826+i*41);c.stroke()}}
const KX=880,KY=940,KS=1.62;// rosto: y = KY-135*KS
const arc=(t,a,b,x0,y0,x1,y1,h)=>{const u=U(t,a,b);return[lerp(x0,x1,u),lerp(y0,y1,u)-h*4*u*(1-u)]};
const mealCol=[[16,'green','red'],[31,'red','yellow'],[47,'yellow','blue'],[63,'blue','orange']];
const riseT=[[8.2,10.6],[24.6,27],[0,0],[58.2,60.2]];
function kcol(t){ // devolve funcao u->cor
 const lev=(a,b)=>U(t,a,b);
 if(t>=80.2){const u=ss(U(t,80.2,82.5));return q=>mix(hsv(q*.9-t*.55,.68,1),G,u)}
 if(t>=70){const m=ss(U(t,70,73.5));return q=>mix(COL.orange,hsv(q*.9-t*.55,.68,1),ss((q+m*1.5-1)*2.5))}
 const r=(A,B,l)=>q=>mix(A,B,ss((q-1+l*1.35)/.3));
 if(t<24)return r(G,COL.red,lev(8.4,11));
 if(t<36)return r(COL.red,COL.yellow,lev(25,27.4));
 if(t<56){const l=K(t,38.4,0,39.2,.36,40.6,.36,41.4,.7,42.8,.7,43.8,1);return r(COL.yellow,COL.blue,l)}
 return r(COL.blue,COL.orange,lev(59,61.2))}
S.s2={d:88,bg:c=>blur(c,kitchen,4),cam:t=>({z:K(t,0,1.02,3,1.05,5.6,1.2,8.2,1.36,11.2,1.34,12.1,1.06,15.5,1.06,23.4,1.06,25,1.3,26.9,1.3,27.8,1.04,31,1.06,36.5,1.06,38,1.28,45,1.28,47.5,1.02,57,1.02,58.6,1.24,62.5,1.12,65,1.02,70,1.04,75,1.36,78.4,1.42,78.9,1,88,1.12),cx:K(t,0,960,5,920,64,920,66,960),cy:K(t,0,560,6,640,11.2,620,12.1,540,24,640,26.9,640,27.8,540,31,560,38,640,47,580,58,630,64,570,75,640,78.9,560,88,610)}),
 draw(c,t){table(c);
  const h=hops(t,[[.5,.55,130],[1.15,.55,130],[12.2,.5,110],[12.8,.5,110],[29.0,.5,90],[44.2,.35,60],[45.1,.35,70],[46,.35,60],[61.6,.6,150],[84,.5,120],[84.6,.5,120],[85.2,.5,100]]);
  const x=K(t,.45,-200,1.05,330,1.15,330,1.7,KX);
  let sy=1+h.sy,lean=0,fat=1,eye='open',mouth='smile',open=0,puff=0,lx=0,ly=0,aL=.2,aR=.2,inside=null,front=[];
  const chew=(a,b)=>{if(between(t,a,b)){mouth='chew';puff=.75+.25*sin(t*13);sy+=.045*sin(t*13);eye='happy'}};
  const eat=(a)=>{if(between(t,a-.45,a+.12)){mouth='big';open=ss((t-a+.45)/.3)*(1-ss((t-a)/.12))}};
  const inF=(a,b,fn)=>{if(between(t,a,b)){const u=U(t,a,b),pr=inside;inside=k=>{pr&&pr(k);k.save();k.globalAlpha=.85*(1-ss((u-.6)/.4));fn(k,14*sin(t*3),lerp(-92,-42,ss(u)),.75*(1-.5*u),u*2);k.restore()}}};
  const FY=KY-135*KS+6;
  // A morango
  if(t<8.1){const bx=K(t,2.6,2050,4.2,1130,4.5,1180),r=(bx-1180)/75;if(between(t,2.6,6.9)){shadow(c,bx,KY+4,95,18,.3);fruit.strawberry(c,bx,KY-68,1.25,t<4.5?r:.12*sin(t*5))}
   if(between(t,6.9,7.9)){const[a,b]=arc(t,6.9,7.9,1180,KY-68,x+6,FY,330);front.push(()=>fruit.strawberry(c,a,b,1.25*(1-.35*U(t,7.3,7.9)),(t-6.9)*5))}
   lx=K(t,2.4,0,2.9,1);ly=K(t,4.4,0,4.9,.5,6.8,.5,7.2,-.9,7.9,0);lean=K(t,4.9,0,5.4,.16,6,.16,6.4,0);aR=K(t,6.3,.35,6.8,0,7,.95,7.8,.3);sy-=boing(t,4.2,.12);if(between(t,4.2,4.9)){eye='wide';mouth='o'}if(between(t,5.4,6.6))mouth='laugh'}
  eat(7.9);chew(8,9.5);inF(8.4,11,(k,a,b,s,r)=>fruit.strawberry(k,a,b,s,r));
  if(between(t,9.5,11.4)){eye='wide';mouth='o';ly=1.1;aL=aR=K(t,9.5,.35,9.9,0,10.8,0,11.2,.8)}
  if(between(t,11.4,15.4)){eye='happy';mouth='laugh';aL=aR=.95;lean=.07*sin(t*8)}
  // B banana
  if(between(t,16.2,23.9)){lx=0;if(t<17.5){const y=lerp(-150,KY-KS*318,U(t,16.6,17.5)**2);front.push(()=>fruit.banana(c,x+10,y,1.35,.3))}
   else if(t<20.6){const w=boing(t,17.5,60,10,2);front.push(()=>fruit.banana(c,x+14,KY+h.dy-KS*(306*(sy-boing(t,17.5,.26)))-18,1.35,.08*sin(t*6)+w*.003))}
   else if(t<21.4){const[a,b]=arc(t,20.6,21.4,x+14,KY-KS*306,1190,KY-62,60);front.push(()=>fruit.banana(c,a,b,1.35,(t-20.6)*2.5*.0+U(t,20.6,21.4)*TAU))}
   else if(t<23.1){shadow(c,1190,KY+4,130,18,.3);fruit.banana(c,1190,KY-52+Math.abs(boing(t,21.4,24)),1.35,0)}
   else{const[a,b]=arc(t,23.1,23.9,1190,KY-62,x+4,FY,260);front.push(()=>fruit.banana(c,a,b,1.35*(1-.45*U(t,23.4,23.9)),(t-23.1)*6))}
   sy-=boing(t,17.5,.26);if(between(t,17.5,19)){eye='tight';mouth='o'}if(between(t,19,20.6)){ly=-1.2;lx=.3*sin(t*4);mouth='o'}if(between(t,20,20.6))lean=.12*sin((t-20)*10);if(between(t,21.2,23)){lx=1;ly=.4;mouth='laugh'}if(t>22.8)aR=K(t,22.8,.35,23.1,.95,23.8,.3)}
  eat(23.9);chew(24,25.6);inF(24.6,27.4,(k,a,b,s,r)=>fruit.banana(k,a,b,s*.85,r));
  if(between(t,25.6,27.4)){eye='wide';mouth='o';ly=.9;aL=aR=.05}
  if(between(t,27.2,32.4)){sy+=K(t,27.2,0,27.9,.34,30.6,.34,31.2,0)-boing(t,31.2,.12);fat=K(t,27.2,1,27.9,.93,30.6,.93,31.2,1);lean+=K(t,27.4,0,28,.2,30.4,.2,31,0)*sin(t*5);if(t>27.6){eye='happy';mouth='laugh';aL=aR=1}}
  // C mirtilos
  const bb=[38.2,40.4,42.6];bb.forEach((b,i)=>{const x1=1150+i*105,u0=33.4+i*.35;if(between(t,u0,b-.7)){const q=K(t,u0,2100,u0+1.3,x1);shadow(c,q,KY+4,60,13,.3);fruit.blueberry(c,q,KY-46-Math.abs(boing(t,u0+1.3,26)),1.18,(q-x1)/50)}
   else if(between(t,b-.7,b)){const[a,e]=arc(t,b-.7,b,x1,KY-46,x+4,FY,280);front.push(()=>fruit.blueberry(c,a,e,1.18*(1-.3*U(t,b-.3,b)),t*8))}eat(b);if(between(t,b+.05,b+1.1)){puff=.5+.25*i+.1*sin(t*13);mouth='chew';sy+=.04*sin(t*13)}inF(b+.3,b+2.2,(k,a,e,s,r)=>fruit.blueberry(k,a,e,s,r))});
  if(between(t,33.4,37.6)){lx=1;ly=.35;eye=t>35?'wide':'open';mouth=t>35.6?'laugh':'o';aL=aR=t>35.6?.9:.35}
  for(const a of[44.2,45.1,46])if(between(t,a-.1,a+.45)){mouth='o';eye='wide'}for(const[i,a]of[44.3,45.2,46.1].entries())if(between(t,a,a+3)){const u=(t-a);front.push(()=>soap(c,x+60+50*u+22*sin(u*4),FY-40-190*u,26+12*i,COL.blue,1-ss((u-2.4)/.6)))}
  if(between(t,46.6,49)){eye='happy';mouth='laugh';aL=aR=.8}
  // D laranja gigante
  if(between(t,49.2,58.2)){const X=K(t,49.2,2200,51,1290,52.4,1290,53.2,1480,54.4,1235,55.6,1235,55.9,1250);const R=2.25,push=K(t,52,0,52.4,1,53.2,0);lx=1;ly=t<52?.2:0;
   if(t<57.2){shadow(c,X,KY+6,165,26,.34);fruit.orange(c,X,KY-R*62+Math.abs(boing(t,51,10))*-1,R,(X-1290)/140)}
   if(between(t,50.4,52)){eye='wide';mouth='o'}lean=.2*push+K(t,54.3,0,54.5,-.22,55.3,0);aR=K(t,51.8,.35,52.2,.55,53.2,.35);if(between(t,52,53.1)){eye='tight'}if(between(t,54.3,55.2)){eye='tight';mouth='o'}sy-=boing(t,54.4,.14);
   if(between(t,55.4,56.8)){eye='open';mouth='laugh';ly=0;lx=between(t,55.9,56.4)?0:1}
   if(t>=56.8){mouth='big';open=ss((t-56.8)/.4)*1.5*(1-ss((t-58)/.2));eye='wide';sy+=.1*ss((t-56.8)/.4)}
   if(t>=57.2){const[a,b]=arc(t,57.2,58.1,1250,KY-140,x+4,FY+10,230);front.push(()=>fruit.orange(c,a,b,R*(1-.62*ss(U(t,57.35,58.1))),(t-57.2)*4))}}
  chew(58.2,59.4);fat*=K(t,58.1,1,58.5,1.22,61,1.3,63.4,1.3,64.2,1);sy-=K(t,58.1,0,58.5,.06,61,.08,63.4,.08,64.2,0);inF(58.6,61.2,(k,a,b,s,r)=>fruit.orange(k,a,b+8,s*1.15,r));
  if(between(t,59.4,61.2)){eye='wide';mouth='o';ly=1;aL=aR=.6}if(between(t,61.2,65)){eye='happy';mouth='laugh';aL=aR=.9;lean=.14*sin(t*6)}
  // E todas
  if(between(t,65.6,74)){const X=K(t,65.6,2250,67.2,1400);shadow(c,X,KY+12,260,32,.34);const left=1-U(t,69.4,73);
   const names=['strawberry','banana','blueberry','orange'];for(let i=0;i<13;i++)if(i/13<left){const row=i<6?0:i<11?1:2,n=i<6?i:i<11?i-6:i-11,w=[6,5,2][row];fruit[names[i%4]](c,X+(n-(w-1)/2)*62,KY-138-row*56,.82,(rnd(i)-.5)*.8)}
   c.beginPath();c.moveTo(X-230,KY-130);c.bezierCurveTo(X-200,KY+30,X+200,KY+30,X+230,KY-130);c.closePath();c.fillStyle=lg(c,X-230,0,X+230,0,0,'#8fd2ff',.4,'#d5f0ff',1,'#5fa9ea');c.fill();ell(c,X,KY-130,230,16,'rgba(255,255,255,.55)');
   if(between(t,69.4,73.6))for(let i=0;i<13;i++){const a=69.4+(12-i)*.28,u=U(t,a,a+.6);if(u>0&&u<1){const[q,w]=arc(t,a,a+.6,X,KY-190,x+4,FY,240);front.push(()=>fruit[names[i%4]](c,q,w,.95*(1-.3*u),t*9+i))}}
   lx=1;if(between(t,66.8,68.6)){eye='wide';mouth='o';aL=aR=.9}if(between(t,68.6,69.3)){eye='happy';mouth='laugh'}if(between(t,69.3,73.7)){mouth='big';open=.8+.2*sin(t*22);eye='happy';sy+=.03*sin(t*22);aL=aR=.8;lx=.5}}
  fat*=K(t,69.4,1,73.5,1.2,78.3,1.26,78.7,1);
  if(between(t,73.7,78.4)){const a=U(t,75,78.3);puff=.4+.6*a;mouth=t<75?'chew':'sad';eye=t<75?'happy':t<76.8?'wide':'tight';lean=.05*a*sin(t*60);sy+=.04*a*sin(t*31);aL=aR=K(t,75,.4,76,0);if(t>75&&t<76.6)ly=1}
  if(between(t,78.4,80.4)){mouth='big';open=1.25*(1-ss(U(t,79.8,80.4)));eye='tight';aL=aR=.75;sy+=.1-boing(t,78.4,.2);}
  if(t>=80.4){eye=t<83?'open':'happy';mouth=t<82.4?'o':'laugh';lx=K(t,80.4,0,81,-.9,82,.9,82.6,0);ly=K(t,80.4,0,81,-1,82.4,-1,82.8,0);if(t>82.6)aL=aR=.95}
  if(between(t,31.5,33.4)){eye='open';mouth='smile'}
  pipo(c,{x,y:KY+h.dy,gy:KY,s:KS,t,sy,lean,fat,eye,mouth,open,puff,lx,ly,aL,aR,inside,col:kcol(t)});front.forEach(f=>f());
  if(t>78.4)for(let i=0;i<70;i++){const a=78.4+rnd(i)*1.5,u=t-a;if(u<0)continue;const an=-Math.PI/2+(rnd(i+9)-.5)*3,v=(260+520*rnd(i+19))*(1-Math.exp(-u*1.6))/1.0,r=(16+46*rnd(i+33))*back(u*3),px=x+v*cos(an)*1.5+20*sin(u*2+i),py=FY+v*sin(an)*.75-u*42+60*Math.max(0,1-u);const life=4.2+rnd(i+60)*4;if(u<life)soap(c,px,py,r,hsv(i*.137,.75,1));else if(u<life+.2)spark(c,px,py,r*1.2,1-(u-life)/.2)}
  for(const a of[11.2,27.4,46.7,61.3,82.6])if(between(t,a,a+1.3))for(let i=0;i<9;i++){const u=(t-a)/1.3,q=i/9*TAU+.3;spark(c,x+(250+170*ss(u*1.4))*cos(q),KY-250+(230+120*ss(u*1.4))*sin(q),30*sin(u*Math.PI),1,[255,246,190])}
 }};

// ---------- quintal
function garden(c){c.fillStyle=lg(c,0,0,0,720,0,'#63c3ff',1,'#d4f4ff');c.fillRect(0,0,W,H);glow(c,1620,150,330,[255,244,170],.9);ell(c,1620,150,78,78,'#fff3ae');
 for(const[x,y,s]of[[280,150,1.2],[900,110,.9],[1280,230,.8]]){ell(c,x,y,90*s,42*s,'#fff');ell(c,x+70*s,y+14*s,64*s,32*s,'#fff');ell(c,x-70*s,y+16*s,60*s,28*s,'#fff');ell(c,x+12*s,y-26*s,52*s,40*s,'#fff')}
 ell(c,350,860,760,300,'#a6e38f');ell(c,1500,880,820,300,'#8fd884');ell(c,950,900,700,240,'#7ccf78');
 rr(c,285,360,62,360,20,lg(c,285,0,347,0,0,'#a9744a',1,'#80532f'));for(const[x,y,r]of[[316,270,150],[200,330,105],[430,330,110],[250,200,105],[390,200,100]])ell(c,x,y,r,r*.9,rg(c,x-r*.3,y-r*.4,5,x,y,r,0,'#a5e887',1,'#4fb45c'));for(let i=0;i<9;i++)ell(c,190+rnd(i)*260,180+rnd(i+5)*200,17,17,'#ff6b6b');
 for(let i=0;i<15;i++){rr(c,620+i*92,560,56,150,22,'#fffaf0')}rr(c,600,600,1400,20,8,'#fff3dc');rr(c,600,660,1400,20,8,'#fff3dc');
 c.fillStyle=lg(c,0,690,0,H,0,'#8ddb74',1,'#4daa50');c.beginPath();c.moveTo(0,710);c.bezierCurveTo(600,670,1300,720,W,690);c.lineTo(W,H);c.lineTo(0,H);c.fill()}
function gfront(c){for(let i=0;i<120;i++){const x=rnd(i)*W,y=750+rnd(i+200)*320;c.strokeStyle=i%2?'rgba(50,140,60,.5)':'rgba(190,240,140,.6)';c.lineWidth=5;c.lineCap='round';for(const a of[-9,0,9]){c.beginPath();c.moveTo(x,y);c.lineTo(x+a,y-20);c.stroke()}}
 for(let i=0;i<17;i++){const x=(i*271+60)%1900,y=i%3?1035+rnd(i)*25:760+rnd(i)*20,r=i%3?1.2:.75;rr(c,x-3,y-34*r,6,34*r,3,'#3f9a4c');for(let k=0;k<5;k++){const a=k/5*TAU;ell(c,x+14*r*cos(a),y-42*r+14*r*sin(a),11*r,11*r,['#ff8fb6','#fff','#c9a2ff','#ffb45c'][i%4])}ell(c,x,y-42*r,9*r,9*r,'#ffd93d')}}
function ball(c,x,y,r,a){c.save();c.translate(x,y);c.rotate(a);ell(c,0,0,r,r,'#fff');c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();['#ff5d73','#ffd23f','#4aa8ff'].forEach((k,i)=>{c.fillStyle=k;c.beginPath();c.moveTo(0,0);c.arc(0,0,r*1.2,i*TAU/3,i*TAU/3+TAU/6);c.fill()});c.restore();ell(c,0,0,r*.2,r*.2,'#fff');c.restore();ell(c,x,y,r,r,rg(c,x-r*.35,y-r*.4,r*.1,x,y,r,0,'rgba(255,255,255,.55)',.5,'rgba(255,255,255,0)',1,'rgba(40,20,90,.3)'))}
function butterfly(c,x,y,s,t){const f=.25+.75*Math.abs(sin(t*11));c.save();c.translate(x,y);c.scale(s,s);c.rotate(.15*sin(t*2));for(const d of[-1,1]){ell(c,d*20*f,-13,23*f,20,'#ff8ad0',d*.4);ell(c,d*16*f,12,16*f,14,'#b98cff',-d*.4);ell(c,d*21*f,-14,9*f,8,'#ffe27a')}rr(c,-4,-20,8,42,4,'#5a3a70');c.restore()}
const PX=870,PY=930,PS=1.5,PU=1480;
S.s3={d:42,bg:c=>{blur(c,garden,3);gfront(c);ell(c,PU,958,255,52,'#8a5a38');ell(c,PU,952,235,43,'#a8744a');ell(c,PU-70,944,70,9,'rgba(255,255,255,.35)')},
 cam:t=>({z:K(t,0,1,3,1.05,9,1.02,12.6,1.02,13.4,1.3,16.8,1.3,17.4,1,22,1.1,24,1.32,27.5,1.32,29.5,1,33.4,1.06,35,1.3,42,1.35),cx:K(t,0,960,12,920,23,900,28,900,30,1060,33,1200,35,1400),cy:K(t,0,540,12.6,540,13.6,660,17,640,17.6,540,24,560,28,560,30,560,35,690)}),
 draw(c,t){const hit=[4.6,6.2,8.0,10.1],h=hops(t,[[.3,.5,120],[.9,.5,120],[1.5,.5,110],[18.6,.45,90],[28.2,.55,130],[28.9,.55,130],[29.9,.95,330],[37.9,.4,60]]);
  let x=K(t,.3,-250,.8,120,.9,120,1.4,520,1.5,520,2,PX,28.2,PX,28.75,1020,28.9,1020,29.45,1170,29.9,1170,30.85,PU),sy=1+h.sy,lean=0,eye='open',mouth='smile',lx=0,ly=0,aL=.35,aR=.35,inside=null,puff=0;
  const gy=K(t,30,PY,30.8,PY+14),top=PY-PS*300;let bx,by,ba=t*3,show=true,r=74;const pk=[[2.4,4.6,230],[4.6,6.2,320],[6.2,8,400],[8,10.1,620],[10.1,12.6,900]];
  if(t<2.4)show=false;else if(t<12.6){for(const[i,[a,b,hh]]of pk.entries())if(between(t,a,b)){const u=(t-a)/(b-a);bx=i?PX+10*sin(i*2)*(1-Math.abs(2*u-1)):lerp(2000,PX,u);by=(i?top-r:lerp(top-300,top-r,u*u))-hh*4*u*(1-u)*(i?1:.6);if(i==4&&u>.9){/*entra*/}}
   lx=clamp((bx-PX)/400,-1,1);ly=-clamp((top-by)/260,.2,1.3);if(t>4.6)mouth='laugh';if(t>10.3){mouth='o';eye='wide'}for(const k of hit)sy-=boing(t,k,.2);aL=aR=.8}
  else if(t<17){show=false;const u=t-12.6;inside=k=>{k.save();ball(k,12*sin(t*3)*(u>.8?1:0),-70-Math.max(0,1-u*2)*120+6*sin(t*2.5),52,t*.8);k.fillStyle='rgba(84,222,168,.22)';k.fillRect(-200,-320,400,330);k.restore()};sy-=boing(t,12.6,.3);eye=t<15?'wide':'tight';mouth=t<15?'o':'chew';ly=between(t,13.2,15)?1.3:0;aL=aR=K(t,13,.3,13.6,0,15,0,15.4,.5);if(t>15){puff=ss((t-15)/1.4);lean=.06*sin(t*40)*ss((t-15)/1.5);sy-=.12*ss((t-15)/1.8)}}
  else if(t<19.5){const u=t-17;bx=PX+u*260;by=top+180-u*900+u*u*60;sy+=.25*(1-ss(u*3))-boing(t,17.1,.22);eye='wide';mouth='o';lx=.5;ly=-1.3}else show=false;
  if(between(t,18.3,21.4)){eye='happy';mouth='laugh';aL=aR=.95;lean=.08*sin(t*8)}
  // borboleta
  const ant=[x+PS*(16+14*sin(t*2.6)),gy-PS*372];let bf=null;if(between(t,21.2,29.6)){const u=ss(U(t,21.2,24.3)),o=ss(U(t,27,29.4));bf=[lerp(lerp(-150,ant[0],u),2050,o)+70*sin(t*3)*(1-u+o),lerp(lerp(300,ant[1]-10,u),180,o)+60*cos(t*4)*(1-u+o)];lx=clamp((bf[0]-x)/300,-1,1);ly=-1;if(t>24.4&&t<27){lx=.25*sin(t*2);eye=t>25.6?'happy':'wide';mouth=t>25.4?'laugh':'o';aL=aR=.15}if(t>27)aR=.95}
  if(between(t,28.2,30.9)){eye='happy';mouth='laugh';aL=aR=1}
  const sp=30.85,mud=t>sp?K(t,sp,0,sp+.15,1):0;if(t>sp){eye='wide';mouth='o';aL=aR=.6;if(t>32.6){ly=K(t,32.6,0,33,1.2,34.4,1.2,34.8,0);aL=aR=.05}if(t>34.8){eye='open';mouth='smile';lx=0}if(t>36.2){eye='happy';mouth='laugh';lean=.06*sin(t*9);aL=aR=.8}if(t>40){eye='open';mouth='o';lx=1;aL=aR=.4}}
  pipo(c,{x,y:gy+h.dy,gy,s:PS,t,sy,lean,eye,mouth,lx,ly,aL,aR,inside,puff,mud,light:bf&&t>24&&t<27?1.25:1});
  if(t>sp){c.save();c.beginPath();c.rect(0,944,W,200);c.clip();ell(c,PU,958,252,48,'rgba(168,116,74,.96)');ell(c,PU,948,180,9,'rgba(255,255,255,.14)');c.restore()}
  if(show&&bx!==undefined){if(by>0||1){shadow(c,bx,PY+8,70*(1-clamp((PY-by)/1400,0,.7)),14,.2*(1-clamp((PY-by)/1200)));ball(c,bx,by,r,ba)}}
  if(bf)butterfly(c,bf[0],bf[1]-14,1.25,between(t,24.4,27)?t*.25:t);
  if(between(t,sp,sp+1.1))for(let i=0;i<46;i++){const u=t-sp,a=-Math.PI*(.08+.84*rnd(i)),v=500+700*rnd(i+7);const px=PU+v*u*cos(a),py=950+v*u*sin(a)+1500*u*u;if(py<980)ell(c,px,py,(8+20*rnd(i+3)),(8+18*rnd(i+3)),'#8f5f3b')}
 }};

// ---------- banho
function bath(c){c.fillStyle='#c8eefb';c.fillRect(0,0,W,H);for(let y=0;y<10;y++)for(let x=0;x<17;x++)rr(c,x*118-20,y*112-20,110,104,14,lg(c,0,y*112,0,y*112+104,0,(x*3+y*5)%7==0?'#ffd9ec':'#e9fbff',1,(x*3+y*5)%7==0?'#ffc2df':'#cdf0fb'));
 rr(c,1330,120,330,300,40,'#fff');rr(c,1352,142,286,256,28,lg(c,1352,142,1638,398,0,'#bfe6ff',.5,'#eefaff',1,'#a7d8fa'));rr(c,180,250,420,26,13,'#ffcf8a');rr(c,220,120,66,132,18,'#ff9bb6');rr(c,236,96,34,30,8,'#fff');rr(c,320,150,60,102,18,'#8fd6a8');rr(c,334,128,32,26,8,'#fff');ell(c,490,214,60,40,'#ffd75e');ell(c,470,200,8,8,'#e8b63a');ell(c,510,220,7,7,'#e8b63a');
 c.fillStyle=lg(c,0,860,0,H,0,'#9adcf0',1,'#6fbfe0');c.fillRect(0,880,W,200)}
function duck(c,x,y,s,r){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);ell(c,0,0,62,40,rg(c,-14,-18,4,0,0,66,0,'#fff2a0',1,'#ffc928'));c.fillStyle='#ffc928';c.beginPath();c.moveTo(48,-14);c.quadraticCurveTo(84,-36,74,-2);c.quadraticCurveTo(64,14,44,14);c.fill();ell(c,12,-2,26,17,'#ffdb55',.2);ell(c,-34,-46,32,30,rg(c,-42,-56,3,-34,-46,34,0,'#fff2a0',1,'#ffcf35'));ell(c,-66,-40,16,8,'#ff8a3c');ell(c,-42,-52,5,6,'#222');ell(c,-43.5,-54,1.8,2,'#fff');c.restore()}
function foam(c,x,y,w,h,n,seed,t){for(let i=0;i<n;i++){const a=rnd(i+seed),q=x+(a-.5)*w,b=y-(1-Math.pow(Math.abs(a-.5)*2,2))*h*rnd(i+seed+31),r=(22+26*rnd(i+seed+60))*(1+.04*sin(t*2+i));ell(c,q,b,r,r,rg(c,q-r*.3,b-r*.4,2,q,b,r,0,'#fff',.7,'#f4fbff',1,'#cfe6f8'))}}
S.s4={d:34,bg:c=>blur(c,bath,3),cam:t=>({z:K(t,0,1,4,1.02,8,1.22,12,1.22,15,1.3,18.5,1.3,20,1.04,25,1.04,28,1.28,34,1.3),cx:960,cy:K(t,0,540,8,560,19,560,20,520,26,520,28,580)}),
 draw(c,t){const WY=800,X=960,h=hops(t,[[.5,.9,420]]);let dy=h.dy,y=WY+62,x=K(t,.5,300,1.4,X),sy=1+h.sy,eye='open',mouth='smile',lx=0,ly=0,aL=.4,aR=.4,lean=0,puff=0,open=0;
  const mud=K(t,9,1,12.5,.55,21,.5,24.5,0);
  // fundo da banheira
  ell(c,X,WY-6,640,60,'#eef9ff');ell(c,X,WY,600,46,'#8fd8f2');
  if(t<1.4){eye='happy';mouth='laugh';aL=aR=1}
  if(between(t,1.4,3.4)){eye='wide';mouth='o';aL=aR=.8}
  if(between(t,3.4,8)){lx=K(t,3.4,0,4,1,7,-.9,8,0);ly=.4;if(t>5.2)mouth='laugh'}
  if(between(t,8,13)){eye='happy';mouth='laugh';aL=.5+.45*sin(t*9);aR=.5-.45*sin(t*9);lean=.07*sin(t*9)}
  if(between(t,13,15)){eye='wide';mouth='o';ly=-1.2}if(between(t,15,17)){eye='happy';mouth='laugh';aL=aR=.8}
  if(between(t,17,18.2)){eye='tight';mouth='big';open=.35+.2*sin(t*8);aL=aR=.6}
  if(between(t,18.2,20)){eye='wide';mouth='o';sy+=-boing(t,18.3,.35)}
  if(between(t,20,25.4)){eye=t<21.2?'wide':'happy';mouth='laugh';ly=t<21.2?-1.3:0;aL=aR=.95;lean=.06*sin(t*5)}
  if(t>25.4){eye=t<27?'open':'happy';mouth='laugh';aL=K(t,25.4,.6,27,.95);aR=aL;lx=K(t,25.4,0,26,-.7,27,0);lean=.05*sin(t*6)}
  y+=10*sin(t*1.8);
  const drawP=()=>pipo(c,{x,y:y+dy,gy:y,s:1.5,t,sy,lean,eye,mouth,open,puff,lx,ly,aL,aR,mud,sh:0,light:1});
  drawP();
  // chapeu e barba de espuma
  const fo=ss(U(t,9,13))*(1-ss(U(t,18.25,18.5)));if(fo>0&&t<18.5){c.save();c.translate(x,y-1.5*285*sy);c.rotate(lean);c.scale(fo,fo);foam(c,0,10,230,120,26,400,t);c.restore();const bf=ss(U(t,11,13))*(t<18.5?1:0);c.save();c.translate(x+lean*-190,y-1.5*88*sy);c.scale(bf,bf);foam(c,0,30,190,40,18,300,t);c.restore()}
  if(between(t,18.3,20))for(let i=0;i<44;i++){const u=t-18.3,a=rnd(i)*TAU,v=380+620*rnd(i+4);ell(c,x+v*u*cos(a),y-330+v*u*sin(a)+400*u*u,30*rnd(i+2)+8,30*rnd(i+2)+8,`rgba(255,255,255,${.95*(1-ss(u/1.6))})`)}
  // chuveiro
  const sh=ss(U(t,20,20.5))*(1-ss(U(t,24.6,25.2)));const hy=K(t,19.6,-220,20.3,-30,25,-30,25.8,-260);if(t>19.6&&t<25.9){rr(c,X-9,hy-260,18,280,8,'#b9cad8');rr(c,X-110,hy+10,220,44,22,lg(c,0,hy+10,0,hy+54,0,'#f3f9ff',1,'#a9bfd2'))}if(sh>0)for(let i=0;i<90;i++){const u=(rnd(i)+t*1.5)%1,q=X+(rnd(i+5)-.5)*(200+330*u);c.strokeStyle=`rgba(150,215,255,${.75*sh})`;c.lineWidth=6;c.lineCap='round';const yy=hy+60+u*720;if(yy<WY){c.beginPath();c.moveTo(q,yy);c.lineTo(q+(q-X)*.03,yy+34);c.stroke()}}
  // agua
  c.save();c.beginPath();c.ellipse(X,WY,600,46,0,0,Math.PI);c.lineTo(X-560,WY+60);c.lineTo(X+560,WY+60);c.clip();c.fillStyle='rgba(120,208,240,.75)';c.fillRect(0,WY-2,W,300);c.restore();
  const dk=K(t,2.4,1430,6.8,560,25,600,30,690);if(t>1.9)duck(c,t<2.4?1430:dk,WY+6+8*sin(t*2.3),1.35*back(U(t,1.9,2.4)),.06*sin(t*2));
  const ff=K(t,4,0,11,1,21,1,25,.45);foam(c,X,WY+36,1130,70*ff+6,Math.round(80*ff),0,t);
  // borda frontal
  c.beginPath();c.moveTo(X-660,WY+14);c.bezierCurveTo(X-640,H+90,X+640,H+90,X+660,WY+14);c.quadraticCurveTo(X,WY+110,X-660,WY+14);c.fillStyle=lg(c,X-660,0,X+660,0,0,'#ffb4d0',.35,'#ffe1ec',1,'#ff94bb');c.fill();c.strokeStyle='#fff';c.lineWidth=26;c.lineCap='round';c.beginPath();c.moveTo(X-660,WY+14);c.quadraticCurveTo(X,WY+110,X+660,WY+14);c.stroke();
  if(between(t,1.35,2.4))for(let i=0;i<40;i++){const u=t-1.35,a=-Math.PI*(.1+.8*rnd(i)),v=500+600*rnd(i+7);const py=WY+v*u*sin(a)+1500*u*u;if(py<WY+30)ell(c,X+v*u*cos(a)*1.2,py,9+12*rnd(i+3),11+12*rnd(i+3),'rgba(150,220,250,.85)')}
  for(let i=0;i<16;i++){const a=5+i*1.7,u=(t-a);if(u>0&&u<5)soap(c,300+rnd(i)*1320+40*sin(u*2),WY-u*170,(18+34*rnd(i+8))*back(u*2),hsv(i*.17,.4,1),1-ss((u-4.5)/.5))}
  if(t>25.2)for(let i=0;i<10;i++){const p=(t*.7+i*.37)%1,k=Math.floor(t*.7+i*.37);spark(c,x+(rnd(i*7+k)-.5)*620,y-60-rnd(i*3+k+9)*520,38*sin(p*Math.PI),1,[255,252,215])}
 }};

// ---------- noite
S.s5={d:33,bg:c=>blur(c,k=>room(k,true),1.5),cam:t=>({z:K(t,0,1.02,5,1.05,10,1.2,16,1.28,27,1.5),cx:960,cy:K(t,0,580,10,650,27,700)}),
 draw(c,t){cushion(c,true);const h=hops(t,[[.5,.55,110],[1.15,.55,110],[1.9,.65,150]]),x=K(t,.5,-260,1.05,260,1.15,260,1.7,600,1.9,600,2.55,960);
  let sy=1+h.sy-K(t,4,0,4.6,.08,5.4,-.16,6.4,-.16,7,0)-K(t,9.6,0,10.6,.08,11.5,-.12,12.4,-.12,13,0)-K(t,13.6,0,15.4,.27)+(t>15?.035*sin(t*1.7):0);
  let eye=pick(t,'open',[0,2.6,'happy'],[4.4,6.8,'closed'],[6.8,10.2,'sleepy'],[10.2,12.8,'closed'],[12.8,14.4,'sleepy'],[14.4,99,'closed']),mouth=pick(t,'smile',[0,2.8,'laugh'],[4.4,6.8,'big'],[10.2,12.8,'big']),open=K(t,4.4,0,5.3,.7,6.2,.7,6.8,.05,10.2,.05,11.4,.8,12.2,.8,12.8,0);
  const gy=K(t,1.9,930,2.5,896),l=K(t,0,1,13,1,18,.3)+(t>14&&t<19?.18*sin(t*4):0);
  pipo(c,{x,y:gy+h.dy,gy,s:1.4,t:t<14?t:14+(t-14)*.5,sy,eye,mouth,open,light:l,ly:t>7&&t<9.6?.8:0,lx:t>7&&t<9.6?-.5:0,aL:K(t,0,.9,2.8,.9,3.4,.15,13,.15),aR:K(t,0,.9,2.8,.9,3.4,.2,4.5,.2,5.3,.95,6.2,.95,7,.1),blink:t<14});
  const tx=x-150,ty=gy+h.dy-85;teddy(c,tx,ty+6*K(t,13.6,0,15.4,1),1.15,-.12+.04*sin(t*(t<3?9:1.7)));
  // bracinho por cima do ursinho
  c.save();c.translate(x-150+42,ty+14);c.rotate(-1.45);rr(c,-24,-78,48,96,24,lg(c,-24,0,24,0,0,'rgba(150,236,205,.97)',1,'rgba(84,212,166,.97)'));c.strokeStyle='rgba(200,255,232,.6)';c.lineWidth=3;c.stroke();c.restore();
  if(t>16.5){const r=34*Math.abs(sin((t-16.5)*.85));soap(c,x+34+r*.8,gy-1.4*112-r*.7,r,[190,220,255])}
  for(let i=0;i<12;i++){const u=((t*.06+rnd(i))%1);glow(c,rnd(i+4)*W,900-u*800,26,[255,240,170],.55*sin(u*Math.PI)*ss(U(t,12,16)))}
 },over(c,t){const d=K(t,0,.12,12,.14,20,.3);c.fillStyle=rg(c,960,600,260,960,600,1250,0,'rgba(22,16,70,0)',1,`rgba(22,16,70,${Math.min(1,d*2.4)})`);c.fillRect(0,0,W,H);
  const a=ss(U(t,23.5,25.5));if(a>0){c.save();c.globalAlpha=a;c.textAlign='center';c.font='150px Baloo';c.lineJoin='round';c.strokeStyle='#4b3f86';c.lineWidth=26;c.strokeText('Fim',960,185+6*sin(t*1.5));c.fillStyle='#fff3c0';c.fillText('Fim',960,185+6*sin(t*1.5));c.restore()}}};

// ---------- abertura
const card=(word,xs,sub)=>({d:6,bg:c=>{c.fillStyle=rg(c,960,520,60,960,540,1150,0,'#f4e6ff',1,'#b896e6');c.fillRect(0,0,W,H);for(let i=0;i<24;i++){c.save();c.translate(960,700);c.rotate(i/24*TAU);c.fillStyle=i%2?'rgba(255,255,255,.18)':'rgba(255,255,255,0)';c.beginPath();c.moveTo(0,0);c.lineTo(1500,-100);c.lineTo(1500,100);c.fill();c.restore()}},cam:()=>({z:1,cx:960,cy:540}),
 draw(c,t){for(let i=0;i<26;i++){const u=(t*.16+rnd(i))%1;soap(c,rnd(i+5)*W+30*sin(t+i),1150-u*1300,16+40*rnd(i+9),hsv(i*.13,.5,1))}
  const h=hops(t,[[.5,.8,220],[3.2,.5,40],[3.8,.5,40]]),x=K(t,.5,300,1.3,960);const tt=t;
  [...word].forEach((ch,i)=>{const u=back(U(t,1.4+i*.18,1.9+i*.18));if(u<=0)return;c.save();c.translate(960+xs[i],300+12*sin(t*3+i*.8));c.rotate((i%2?.06:-.06)+.03*sin(t*2+i));c.scale(u,u);c.font='360px Baloo';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#fff';c.lineWidth=52;c.strokeText(ch,0,30);c.strokeStyle='#5b3d9c';c.lineWidth=20;c.strokeText(ch,0,30);c.fillStyle=lg(c,0,-130,0,150,0,['#ff8fa0','#ffe27a','#8fb4ff','#ffc27a'][i],1,['#f4364c','#ffbf1f','#3f66e6','#ff8416'][i]);c.fillText(ch,0,30);c.restore()});
  const u=back(U(t,2.4,2.9));if(u>0&&sub){c.save();c.translate(960,1010);c.scale(u,u);c.font='84px Baloo';c.textAlign='center';c.textBaseline='middle';rr(c,-470,-62,940,124,62,'#5b3d9c');c.fillStyle='#fff';c.fillText(sub,0,6);c.restore()}
  pipo(c,{x,y:915+h.dy,gy:915,s:1,t,sy:1+h.sy,eye:t>1.5?'happy':'open',mouth:'laugh',aL:.9+.1*sin(t*8),aR:.9-.1*sin(t*8),lean:.05*sin(t*5)})}});
S.s0=card('PIPO',[-335,-115,95,355],'e as Frutas Coloridas');S.i2=card('PIPO',[-335,-115,95,355],'e a Poça de Lama');S.fim=card('FIM',[-235,-20,235],null);
S._={hops,pick,between,blur,block,garden,gfront,ball,butterfly,foam,card,arc};
module.exports=S;require('./ep3');require('./ep4');require('./ep5');
