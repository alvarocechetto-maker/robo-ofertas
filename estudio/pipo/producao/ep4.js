const L=require('./lib'),S=require('./scenes');const{createCanvas,W,H,TAU,sin,cos,clamp,lerp,ss,U,K,boing,back,mix,rgba,WHT,hsv,COL,rnd,ell,rr,glow,lg,rg,shadow,pipo,fruit,soap,spark}=L;
const{hops,pick,between,blur,card,arc}=S._;const G=COL.green;const g0=(z,x,y)=>({z,cx:x,cy:y});
S.m0=card('PIPO',[-335,-115,95,355],'no Supermercado');
const PAL=[[255,120,140],[255,190,80],[120,200,255],[140,215,140],[190,150,255],[255,150,205],[110,215,205]];
function milk(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-44,-70,88,140,10,lg(c,-44,0,44,0,0,'#fff',1,'#d8e8fb'));c.fillStyle='#5fa8ee';c.beginPath();c.moveTo(-44,-64);c.lineTo(-18,-112);c.lineTo(18,-112);c.lineTo(44,-64);c.fill();rr(c,-20,-124,40,16,4,'#3f86d0');rr(c,-44,18,88,38,0,'#5fa8ee');ell(c,0,-22,26,22,'#fff');c.fillStyle='#b9dcff';c.beginPath();c.moveTo(0,-50);c.bezierCurveTo(30,-12,18,6,0,6);c.bezierCurveTo(-18,6,-30,-12,0,-50);c.fill();ell(c,-8,-14,5,9,'#fff',.3);c.restore()}
function egg(c,x,y,s=1,r=0,crack=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);const f=rg(c,-14,-22,4,0,0,66,0,'#fffaf0',.6,'#fbe3c4',1,'#e3b98c');c.beginPath();c.moveTo(0,-60);c.bezierCurveTo(32,-60,48,-12,46,12);c.bezierCurveTo(42,44,-42,44,-46,12);c.bezierCurveTo(-48,-12,-32,-60,0,-60);c.fillStyle=f;c.fill();ell(c,-16,-28,8,13,'rgba(255,255,255,.8)',.4);if(crack>0){c.strokeStyle='#8a5c3a';c.lineWidth=4;c.lineJoin='round';c.beginPath();const n=9;for(let i=0;i<=n*crack;i++)c.lineTo(-46+i*92/n,-6+(i%2?-11:9));c.stroke()}c.restore()}
function eggbox(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);for(let i=0;i<3;i++)egg(c,-58+i*58,-18,.62);c.fillStyle=lg(c,0,-14,0,46,0,'#b9a7d8',1,'#8f7cb8');c.beginPath();c.moveTo(-100,-10);for(let i=0;i<3;i++)c.quadraticCurveTo(-58+i*58,20,-29+i*58+(i==2?13:0),-10);c.lineTo(88,44);c.lineTo(-88,44);c.closePath();c.fill();c.restore()}
function can(c,x,y,s,r,col){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-40,-50,80,100,10,lg(c,-40,0,40,0,0,'#e9eef5',.3,'#fff',1,'#aab4c4'));rr(c,-40,-32,80,64,2,lg(c,-40,0,40,0,0,rgba(col),.35,rgba(mix(col,WHT,.45)),1,rgba(mix(col,[40,20,80],.25))));ell(c,0,0,18,18,'rgba(255,255,255,.75)');ell(c,0,-50,40,9,'#dfe6ef');ell(c,0,-50,31,6,'#c2ccd9');c.restore()}
function roll(c,x,y,s,r){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-46,-42,92,84,16,lg(c,0,-42,0,42,0,'#fff',1,'#dfe6f4'));ell(c,46,0,17,42,'#f5f8ff');ell(c,46,0,7,16,'#c5a27c');c.strokeStyle='rgba(150,165,200,.35)';c.lineWidth=3;for(const q of[-24,0,22]){c.beginPath();c.moveTo(q,-40);c.lineTo(q,40);c.stroke()}c.restore()}
function chick(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s*(o.dir||1),s);c.rotate(o.r||0);if(o.sh!==0)shadow(c,0,2,62,11,.22);c.strokeStyle='#ff9838';c.lineWidth=7;c.lineCap='round';for(const d of[-14,14]){c.beginPath();c.moveTo(d,-12);c.lineTo(d,-1);c.lineTo(d+9,0);c.stroke()}ell(c,0,-54,50,46,rg(c,-14,-72,4,0,-54,54,0,'#fff6a8',1,'#ffcb35'));const f=sin(t*14)*(o.flap||0);ell(c,-38,-50,15,24,'#ffc02a',.5+f*.7);ell(c,38,-50,15,24,'#ffc02a',-.5-f*.7);for(const d of[-1,1]){if((t%2.7)<.12){c.strokeStyle='#2a1c33';c.lineWidth=4;c.beginPath();c.moveTo(d*17-6,-64);c.lineTo(d*17+6,-64);c.stroke()}else{ell(c,d*17,-65,7.5,9.5,'#2a1c33');ell(c,d*17-2.5,-69,3,3.6,'#fff')}ell(c,d*31,-52,8,6,'rgba(255,120,140,.6)')}c.fillStyle='#ff8a2b';const b=o.beak||0;c.beginPath();c.moveTo(-10,-55);c.lineTo(10,-55);c.lineTo(0,-46-b*3);c.fill();if(b>0){c.beginPath();c.moveTo(-8,-50);c.lineTo(8,-50);c.lineTo(0,-40+b*4);c.fill()}if(o.hat){c.fillStyle='#fbe9d2';c.beginPath();c.moveTo(-34,-84);c.bezierCurveTo(-30,-128,30,-128,34,-84);for(let i=0;i<=6;i++)c.lineTo(34-i*68/6,-84+(i%2?-12:2));c.fill();ell(c,-10,-106,5,8,'#fff',.4)}c.restore()}
function heart(c,x,y,r,a=1,col=[255,90,130]){c.save();c.translate(x,y);c.scale(r/30,r/30);c.fillStyle=rgba(col,a);c.beginPath();c.moveTo(0,28);c.bezierCurveTo(-46,-4,-28,-38,0,-14);c.bezierCurveTo(28,-38,46,-4,0,28);c.fill();c.restore()}
const icon=[(c,x,y,s)=>milk(c,x,y+12*s,s*.62),(c,x,y,s)=>egg(c,x,y+6*s,s*.95),(c,x,y,s)=>fruit.strawberry(c,x,y+4*s,s*.82)];
function tickmark(c,x,y,s){c.strokeStyle='#2fb35a';c.lineWidth=17*s;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(x-28*s,y);c.lineTo(x-6*s,y+22*s);c.lineTo(x+34*s,y-30*s);c.stroke()}
// lista no canto: n itens prontos, anima o ultimo em t0
function list(c,x,y,s,done,t,t0){c.save();c.translate(x,y);c.scale(s,s);c.rotate(-.03);rr(c,-112,-212,236,440,20,'rgba(60,40,90,.2)');rr(c,-120,-220,236,440,20,'#fffdf4');rr(c,-60,-240,116,40,14,'#ff9bb6');[0,1,2].forEach(i=>{const yy=-132+i*132;rr(c,-100,yy-58,196,116,18,'#f3eefc');icon[i](c,-38,yy,.82);if(done[i]){const a=t0&&done[i]>1?back(U(t,t0,t0+.4)):1;if(a>0)tickmark(c,52,yy,.95*a)}});c.restore()}
const popList=(c,t,a,done)=>{if(between(t,a-1,a+2.6)){const u=back(U(t,a-1,a-.5))*(1-ss(U(t,a+2.1,a+2.6)));if(u>.01)list(c,1660,330,1.05*u,done,t,a)}};
// prateleiras
function shelf(c,x,y,w,h,seed,rows=3){rr(c,x-14,y-14,w+28,h+28,18,lg(c,x,0,x+w,0,0,'#f4ecff',1,'#dccdf2'));const rh=h/rows;for(let r=0;r<rows;r++){const by=y+(r+1)*rh-14;c.fillStyle='rgba(120,90,170,.16)';c.fillRect(x,y+r*rh,w,rh-14);let q=x+16,i=0;while(q<x+w-60){const k=Math.floor(rnd(seed+r*31+i)*4),col=PAL[Math.floor(rnd(seed+r*17+i*3)*7)],ww=52+rnd(seed+i*7+r)*34,hh=(rh-44)*(.62+.36*rnd(seed+i*5+r*2));const n=1+Math.floor(rnd(seed+i+r*9)*2);for(let m=0;m<n&&q<x+w-ww;m++){if(k==0)rr(c,q,by-hh,ww,hh,9,lg(c,q,0,q+ww,0,0,rgba(mix(col,WHT,.35)),1,rgba(col))),rr(c,q+8,by-hh*.66,ww-16,hh*.34,6,'rgba(255,255,255,.7)');else if(k==1){rr(c,q+8,by-hh*.74,ww-16,hh*.74,14,rgba(mix(col,WHT,.2)));rr(c,q+ww/2-9,by-hh,18,hh*.32,5,rgba(mix(col,WHT,.1)));rr(c,q+ww/2-12,by-hh-4,24,13,5,'#fff');ell(c,q+ww/2,by-hh*.36,12,15,'rgba(255,255,255,.65)')}else if(k==2)can(c,q+ww/2,by-hh*.42,hh*.84/100,0,col);else{ell(c,q+ww/2,by-hh*.4,ww*.46,hh*.4,rgba(mix(col,WHT,.18)));rr(c,q+ww*.16,by-hh*.92,ww*.68,hh*.2,7,rgba(mix(col,[60,30,90],.12)))}q+=ww+7;i++}q+=12;i++}rr(c,x-8,by,w+16,15,7,'#b79fdc');for(let z=0;z<w/190;z++)rr(c,x+50+z*190,by+2,54,11,4,'#ffe27a')}}
function floor(c,y,o=0){c.fillStyle=lg(c,0,y,0,H,0,'#f7f2ff',1,'#d5c9ee');c.fillRect(0,y,W,H-y);c.strokeStyle='rgba(150,125,200,.25)';c.lineWidth=4;for(const q of[.1,.28,.55]){c.beginPath();c.moveTo(0,y+(H-y)*q);c.lineTo(W,y+(H-y)*q);c.stroke()}for(let i=-9;i<10;i++){c.beginPath();c.moveTo(960+i*130,y);c.lineTo(960+i*330,H);c.stroke()}}
function storeTop(c){c.fillStyle=lg(c,0,0,0,800,0,'#fff0d4',1,'#ffe1ec');c.fillRect(0,0,W,H);for(let i=0;i<5;i++){const x=190+i*390;c.strokeStyle='#b9a8d6';c.lineWidth=6;c.beginPath();c.moveTo(x,0);c.lineTo(x,56);c.stroke();c.fillStyle='#ff9bb6';c.beginPath();c.moveTo(x-64,112);c.quadraticCurveTo(x,26,x+64,112);c.fill();glow(c,x,118,150,[255,244,180],.6);ell(c,x,113,42,12,'#fffbe0')}}
function store(seed){return c=>blur(c,k=>{storeTop(k);shelf(k,60,210,560,560,seed);shelf(k,690,210,540,560,seed+50);shelf(k,1300,210,560,560,seed+90);floor(k,800)},3)}
function cartBack(c,x,y,s){c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,230,26,.3);c.strokeStyle='#8fa2c4';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(-205,-262);c.lineTo(205,-262);c.stroke();for(let i=0;i<9;i++){c.lineWidth=4;c.beginPath();c.moveTo(-200+i*50,-262);c.lineTo(-155+i*40,-100);c.stroke()}c.restore()}
function cartFront(c,x,y,s,rt){c.save();c.translate(x,y);c.scale(s,s);c.lineCap='round';c.fillStyle='rgba(214,228,250,.35)';c.beginPath();c.moveTo(-215,-240);c.lineTo(215,-240);c.lineTo(170,-84);c.lineTo(-165,-84);c.fill();c.strokeStyle='#c7d4ec';c.lineWidth=7;for(let i=0;i<9;i++){c.beginPath();c.moveTo(-207+i*52,-240);c.lineTo(-160+i*41,-84);c.stroke()}for(const q of[.33,.66]){c.beginPath();c.moveTo(lerp(-215,-165,q),lerp(-240,-84,q));c.lineTo(lerp(215,170,q),lerp(-240,-84,q));c.stroke()}c.strokeStyle='#8fa2c4';c.lineWidth=13;c.beginPath();c.moveTo(-218,-240);c.lineTo(218,-240);c.lineTo(172,-84);c.lineTo(-168,-84);c.closePath();c.stroke();c.beginPath();c.moveTo(-218,-240);c.lineTo(-262,-318);c.stroke();c.strokeStyle='#ff7f9f';c.lineWidth=22;c.beginPath();c.moveTo(-290,-322);c.lineTo(-240,-316);c.stroke();c.strokeStyle='#8fa2c4';c.lineWidth=11;c.beginPath();c.moveTo(-150,-84);c.lineTo(-130,-44);c.lineTo(150,-44);c.stroke();for(const q of[-128,140]){ell(c,q,-22,24,24,'#5b5478');ell(c,q,-22,11,11,'#d9d3ee');c.strokeStyle='#5b5478';c.lineWidth=4;c.beginPath();c.moveTo(q-11*cos(rt),-22-11*sin(rt));c.lineTo(q+11*cos(rt),-22+11*sin(rt));c.stroke()}c.restore()}

// ---- 1: porta automatica
S.m1={d:20,bg:c=>blur(c,k=>{k.fillStyle=lg(k,0,0,0,800,0,'#7fd0ff',1,'#dff6ff');k.fillRect(0,0,W,H);for(const[x,y,s]of[[190,120,1],[1720,150,1.1]]){ell(k,x,y,90*s,38*s,'#fff');ell(k,x+50*s,y-22*s,55*s,38*s,'#fff')}
  rr(k,230,190,1460,700,30,lg(k,0,190,0,890,0,'#ffd7a0',1,'#ffc07a'));rr(k,500,60,920,130,40,'#ff7f9f');rr(k,516,76,888,98,30,'#fff3f7');fruit.strawberry(k,640,126,.62);fruit.banana(k,790,124,.62);milk(k,930,140,.5);fruit.orange(k,1050,128,.62);fruit.blueberry(k,1160,126,.8);egg(k,1275,130,.75);
  for(let i=0;i<15;i++){k.fillStyle=i%2?'#fff':'#ff7f9f';k.beginPath();k.roundRect(230+i*97.3,200,97.3,96,[0,0,46,46]);k.fill()}
  for(const x of[290,1290]){rr(k,x,400,350,320,24,'#fff');rr(k,x+16,416,318,288,16,'#c8ecff');for(let i=0;i<3;i++)rr(k,x+30,490+i*75,290,10,4,'#b79fdc');for(let i=0;i<9;i++)ell(k,x+60+(i%3)*110,470+Math.floor(i/3)*75,26,24,rgba(PAL[(i*3+(x>900?2:0))%7]))}
  k.fillStyle=lg(k,0,880,0,H,0,'#e6dff5',1,'#c3b8de');k.fillRect(0,880,W,200);for(let i=0;i<10;i++){k.strokeStyle='rgba(120,100,170,.25)';k.lineWidth=5;k.beginPath();k.moveTo(960+(i-4.5)*200,880);k.lineTo(960+(i-4.5)*330,H);k.stroke()}},1.5),
 cam:t=>g0(K(t,0,1,10.5,1.04,12.2,1.3,15,1.3,15.8,1.05,20,1.2),K(t,0,900,10.5,920,12.2,960),K(t,0,540,12.2,640,15,640,16,560,20,640)),
 draw(c,t){const DY=890,h=hops(t,[[.4,.5,110],[1,.5,110],[3,.45,80],[5.2,.4,60],[6.9,.4,60],[8.4,.35,50],[9.5,.35,50],[11.3,.8,190],[16.4,.4,70],[17.2,.4,70],[18,.4,70]]);
  let x=K(t,.4,60,.9,300,1,300,1.5,520,3,520,3.45,700,5.2,700,5.6,520,6.9,520,7.3,700,8.4,700,8.75,520,9.5,520,9.85,690,10.3,690,10.6,560,11.3,560,12.1,960),s=1.4,sy=1+h.sy,fat=1,eye='open',mouth='smile',lx=.6,ly=0,aL=.25,aR=.25,open=0,puff=0,lean=0,y=930+h.dy;
  const op=Math.max(K(t,3.3,0,3.7,1,5.5,1,6,0),K(t,7.2,0,7.5,1,8.6,1,9,0),K(t,9.8,0,10,1,10.4,1,10.7,0),K(t,11.4,0,11.7,1,12,1,12.25,.48,15,.48,15.15,.95,15.6,.95,16.1,0));
  rr(c,715,330,490,562,20,'#fff');c.save();c.beginPath();c.rect(735,350,450,540);c.clip();c.fillStyle=lg(c,0,350,0,890,0,'#fff2d2',1,'#f3e6ff');c.fillRect(735,350,450,540);shelf(c,760,400,400,300,7,2);
  const inside=t>15.15;if(between(t,3.5,5.2)){eye='wide';mouth='o';aL=aR=.8}if(between(t,5.6,6.9)){eye='open';mouth='o'}if(between(t,7.3,8.4)){eye='happy';mouth='laugh';aL=aR=.8}if(between(t,8.7,10.6)){mouth='laugh'}if(between(t,10.6,11.3)){eye='tight';mouth='smile';lean=-.12}if(between(t,11.3,12.2)){eye='happy';mouth='laugh';aL=aR=1}
  if(between(t,12.2,15.1)){const q=ss(U(t,12.2,12.35));sy=1+.3*q+.03*sin(t*30)*(t>13.4?1:0);fat=1-.36*q;eye=t<13.3?'wide':'tight';mouth=t<13.3?'o':'chew';puff=t>13.4?.7:0;aL=aR=t<13.4?.95:.1+.1*sin(t*20);lx=t<13.3?sin(t*6):0}
  if(inside){const u=ss(U(t,15.15,15.8));s=lerp(1.4,.98,u);y=lerp(930,868,u)+h.dy*.7;x=960;sy-=boing(t,15.5,.25);lx=0;eye='happy';mouth='laugh';aL=.9;aR=.6+.35*sin(t*12)}
  const P={x,y,gy:inside?lerp(930,868,ss(U(t,15.15,15.8))):930,s,t,sy,fat,lean,eye,mouth,open,puff,lx,ly,aL,aR};
  if(inside)pipo(c,P);c.restore();
  for(const d of[-1,1]){const w=225*(1-op);if(w>2){const x0=d<0?735:1185-w;rr(c,x0,350,w,540,0,'rgba(170,224,255,.45)');c.strokeStyle='#fff';c.lineWidth=12;c.strokeRect(x0+6,356,Math.max(2,w-12),528);if(w>90){c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=9;c.beginPath();c.moveTo(x0+w*.3,600);c.lineTo(x0+w*.65,460);c.stroke()}}}
  if(!inside)pipo(c,P);
  if(between(t,15.15,15.9))for(let i=0;i<12;i++){const u=(t-15.15)/.75,q=i/12*TAU;spark(c,960+(160+200*u)*cos(q),640+(160+200*u)*sin(q),34*(1-u),1-u,[255,240,160])}
 }};

// ---- 2: a lista e o carrinho
S.m2={d:24,bg:store(11),cam:t=>g0(K(t,0,1,3,1.04,4.5,1.16,9.5,1.16,11,1,24,1.02),K(t,0,960,4.5,1010,9.5,1010,11,960),K(t,0,540,4.5,560,9.5,560,11,540)),
 draw(c,t){const h=hops(t,[[.4,.5,120],[1,.5,120],[9.4,.45,90],[14,.8,360]]);let x=K(t,.4,-250,.9,200,1,200,1.5,640,14,640,14.8,1150),s=K(t,14,1.5,14.8,1.25),sy=1+h.sy,eye='open',mouth='smile',lx=0,ly=0,aL=.25,aR=.25,lean=0;const gy=K(t,14,930,14.8,772);let y=gy+h.dy;
  if(between(t,1.6,3.4)){eye='wide';mouth='o';lx=sin(t*3);ly=-.5;aL=aR=.8}if(between(t,3.4,9.4)){lx=1;ly=-.2+.3*sin(t);aR=.75;mouth=t>6?'laugh':'smile';eye=t%2<1.5?'open':'happy'}if(between(t,9.4,10.6)){eye='happy';mouth='laugh';aL=aR=.9}
  if(between(t,10.6,14)){lx=1;eye=t<12.4?'wide':'happy';mouth=t<12.4?'o':'laugh';aL=aR=t<12.4?.2:.8}
  const go=K(t,18.6,0,20,60,23.6,1500),cx=K(t,10.8,2250,12.6,1150)+go,bob=t>14.8?6*sin(t*9)*(t>19?1:0):0;x+=go;
  if(t>=14.8){eye=t<17?'happy':t<19.2?'open':'wide';mouth=t<17?'laugh':t<19.2?'smile':'laugh';lx=t>17&&t<19?1:.3;aL=aR=t>19?1:.5;lean=t>17&&t<19?.09*sin((t-17)*8):t>19?-.1:0;sy-=boing(t,14.8,.2)}
  if(between(t,3.2,10)){const a=back(U(t,3.2,3.7))*(1-ss(U(t,9.5,10)));c.save();c.translate(1290,480);c.rotate(.05*sin(t*2));c.scale(1.35*a,1.35*a);list(c,0,0,1,[0,0,0],t);c.restore();for(let i=0;i<3;i++)if(between(t,4.6+i*1.3,5.8+i*1.3)){const u=(t-4.6-i*1.3)/1.2;for(let k=0;k<6;k++){const q=k/6*TAU;spark(c,1235+110*cos(q),302+i*178+90*sin(q),26*sin(u*Math.PI),1,[255,205,80])}}}
  if(t>10.8)cartBack(c,cx,958,1.15);pipo(c,{x,y:y+bob,gy:t>14.8?y:gy,s,t,sy,lean,eye,mouth,lx,ly,aL,aR,sh:t>14.6?0:1});if(t>10.8)cartFront(c,cx,958,1.15,cx/24);
  if(t>19.6)for(let i=0;i<7;i++){const u=(t*2+i/7)%1;ell(c,cx-280-u*220,945-u*40,26*(1-u),18*(1-u),'rgba(255,255,255,.7)')}
 }};

// ---- 3: carrinho maluco
let _aisle;function aisle(){if(_aisle)return _aisle;_aisle=createCanvas(2400,700);const k=_aisle.getContext('2d');for(let i=0;i<4;i++)shelf(k,30+i*600,90,540,570,200+i*37);return _aisle}
const dist3=t=>{// distancia percorrida
 let d=0;const v=q=>K(q,0,500,4,1300,17.6,1600,18.4,250,21,250,23,1500,33,1900,33.5,0);const n=60;for(let i=0;i<n;i++)d+=v((i+.5)/n*t)*t/n;return d};
S.m3={d:43,bg:c=>blur(c,k=>{storeTop(k);floor(k,800)},2),cam:t=>g0(K(t,0,1.02,17,1.02,18.2,1.14,21.5,1.14,23,1,33,1,35.4,1.2,40,1.24,43,1.1),K(t,0,960,33,960,35.4,1000),K(t,0,540,18.2,590,23,540,35.4,600)),
 draw(c,t){const d=dist3(t),A=aisle();let o=-(d%2400);c.drawImage(A,o,130);c.drawImage(A,o+2400,130);for(let i=0;i<16;i++){const x=((i*260-d)%4160+4160)%4160-400;c.fillStyle='rgba(150,125,200,.18)';c.beginPath();c.moveTo(x,800);c.lineTo(x+120,800);c.lineTo(x+60,1080);c.lineTo(x-140,1080);c.fill()}
  const CX=820,shake=t<33.4?5*sin(t*31):0;let spin=K(t,25,0,28.2,TAU*2),fx=cos(spin);if(Math.abs(fx)<.12)fx=.12*(fx<0?-1:1);
  let x=CX,s=1.25,sy=1+.035*sin(t*13),lean=-.12,eye='happy',mouth='big',open=.6+.2*sin(t*6),lx=.6,ly=0,aL=1,aR=1,puff=0;
  if(between(t,0,3)){eye='wide';mouth='o'}if(between(t,7.4,9.6)){lx=.8;ly=-1;eye='wide';mouth='o'}if(between(t,9.8,12.4)){eye='happy';mouth='laugh';lean=.06*sin(t*6)}
  // leite
  const ma=8.2,mb=9.4;if(between(t,ma-1,ma)){const q=lerp(2100,1500,U(t,ma-1,ma));milk(c,q,470,1.05)}
  // latas
  const crash=17.7,px=1120+Math.max(0,(crash-t))*1500;const cans=[];for(let r=0;r<4;r++)for(let k=0;k<4-r;k++)cans.push([(k-(3-r)/2)*104,-64-r*124,r*5+k]);
  if(between(t,15.2,crash)){shadow(c,px+80,950,240,24,.3);cans.forEach(([a,b,i])=>can(c,px+80+a,945+b,1.24,0,PAL[i%7]))}
  if(between(t,14.8,crash)){eye='wide';mouth='big';open=1;ly=0;lx=1;aL=aR=.6}
  if(between(t,crash,crash+.8)){eye='tight';mouth='o'}if(between(t,crash+.8,21.2)){eye=t<19.6?'wide':'open';mouth='o';lx=sin(t*7);lean=.12*sin(t*5);ly=-1;aL=aR=.1}if(between(t,21.2,23)){eye='happy';mouth='laugh'}
  if(between(t,25,28.4)){eye='tight';mouth='big';open=.8}if(between(t,28.4,30.6)){eye='wide';mouth='o';lx=cos(t*9);ly=sin(t*9);lean=.15*sin(t*4)}
  if(between(t,31,33.4)){eye='wide';mouth='big';open=1.1;lx=1}
  const stop=33.4,wx=1330+Math.max(0,stop-t)*1900;const rolls=[];for(let r=0;r<6;r++)for(let k=0;k<5;k++)rolls.push([k*104,-48-r*88,r*7+k]);
  if(between(t,31.5,stop)){rolls.forEach(([a,b,i])=>roll(c,wx+a-130,958+b,1.12,0))}
  const buried=between(t,stop+.5,36.2),up=ss(U(t,36.2,36.7));
  const cy=958+shake*.4,by=772+shake;if(t<stop+.05||t>=0){c.save();c.translate(CX,0);c.scale(fx,1);c.translate(-CX,0);cartBack(c,CX,cy,1.15);
   if(t>mb)milk(c,CX-120,by-90,.95,-.15);
   let yy=by;if(t>stop){eye='tight';mouth='o';lean=.1;aL=aR=.2;if(t>36.2){sy=1+.3*sin(up*Math.PI)-boing(t,36.7,.22);eye=t<37.6?'wide':'happy';mouth=t<37.6?'o':'laugh';lean=t>40?.1*sin(t*30)*(1-U(t,41,41.6)):.05*sin(t*4);aL=aR=t>38?.9:.4}else if(t>stop+.5){sy=.8;yy+=26}}
   pipo(c,{x,y:yy,s,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,puff,sh:0});
   // chapeu de lata / fita de papel
   if(between(t,18.9,24.6)){const u=U(t,18.4,18.9);can(c,CX+lean*-330+8,yy-s*300*sy-34,.9,lean*.8,PAL[2])}
   if(t>36.6&&t<41.4){const k=1-ss(U(t,40.2,41.3));c.save();c.globalAlpha=k;c.strokeStyle='#fff';c.lineCap='round';c.lineWidth=32;for(const[a,b,e]of[[-128,-262,-228],[150,-104,-118],[-176,-62,-30]]){c.beginPath();c.moveTo(x+a*.95,yy+b*s*.95);c.quadraticCurveTo(x,yy+(b+e)/2*s+30,x-a*.95,yy+e*s*.95);c.stroke()}c.restore()}
   cartFront(c,CX,cy,1.15,d/24);c.restore()}
  if(between(t,ma,mb)){const[a,b]=arc(t,ma,mb,1500,470,CX-120,by-90,190);milk(c,a,b,1.05,(t-ma)*5)}
  if(between(t,18.1,18.9)){const[a,b]=arc(t,18.1,18.9,CX+260,300,CX+8,by-s*300-34,120);can(c,a,b,.9,t*9,PAL[2])}
  if(between(t,24.6,25.6)){const u=t-24.6;can(c,CX-600*u,by-s*320-200*u+900*u*u,.9,-u*9,PAL[2])}
  if(between(t,crash,crash+1.7))cans.forEach(([a,b,i])=>{const u=t-crash,v=420+700*rnd(i),q=-Math.PI*(.12+.7*rnd(i+5));can(c,px+80+a+v*cos(q)*u-260*u,945+b+v*1.2*sin(q)*u+1500*u*u,1.24,u*(6-12*rnd(i+8)),PAL[i%7])});
  if(t>=stop){rolls.forEach(([a,b,i])=>{const u=Math.min(t-stop,1.3+.5*rnd(i)),vx=-(220+900*rnd(i+2)),vy=-(300+520*rnd(i+6));let X=1200+a+vx*u*.9,Y=958+b+vy*u+1300*u*u;const heap=i%7<5&&i%3!=0;if(heap){const tx=CX-230+rnd(i+21)*460,ty=870-rnd(i+23)*430;X=lerp(X,tx,ss(u/.55));Y=lerp(Y,ty,ss(u/.55))}const gl=heap?2000:985+55*rnd(i+11);Y=Math.min(Y,gl);const k=up;if(k>0&&heap){const w=t-36.2;X+=(X<CX?-1:1)*(420+500*rnd(i+30))*Math.min(w,1.1);Y=Math.min(1000+40*rnd(i),Y-520*w+1500*w*w)}roll(c,X,Y,1.12,(u*5+i)*(Y<gl-2?1:.6))})}
  if(between(t,24.9,28.4))for(let i=0;i<9;i++){const q=i/9*TAU+t*9;c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=9;c.beginPath();c.ellipse(CX,by-120,330+i*4,80,0,q,q+.35);c.stroke()}
  if((t>3&&t<17)||(t>23&&t<33))for(let i=0;i<12;i++){const u=(t*1.7+rnd(i))%1;c.strokeStyle=`rgba(255,255,255,${.6*(1-u)})`;c.lineWidth=7;c.lineCap='round';const yy=260+rnd(i+4)*640,xx=lerp(1900,-200,u);c.beginPath();c.moveTo(xx,yy);c.lineTo(xx+170,yy);c.stroke()}
  for(const a of[18.2,28.6])if(between(t,a,a+2.4))for(let i=0;i<5;i++){const q=t*5+i/5*TAU;spark(c,CX+150*cos(q),by-470+34*sin(q),24,1,[255,220,90])}
  popList(c,t,10.6,[2,0,0]);
 }};

// ---- 4: balanca
const SX=930,TY=800;
function stand(c){store(400)(c);blurless(c)}
function blurless(c){rr(c,60,560,520,300,22,lg(c,0,560,0,860,0,'#d99a5c',1,'#b87540'));for(let i=0;i<4;i++)rr(c,60,590+i*66,520,8,4,'rgba(90,50,20,.25)');for(let i=0;i<17;i++)fruit.strawberry(c,105+(i<7?i*72:i<13?36+(i-7)*72:72+(i-13)*72),548-(i<7?0:i<13?1:2)*50,.66,(rnd(i)-.5)*.9);
 rr(c,1400,560,460,300,22,lg(c,0,560,0,860,0,'#d99a5c',1,'#b87540'));for(let i=0;i<4;i++)rr(c,1400,590+i*66,460,8,4,'rgba(90,50,20,.25)');for(let i=0;i<11;i++)fruit[i%2?'orange':'blueberry'](c,1450+(i%6)*74+(i>5?38:0),545-(i>5?56:0),i%2?.7:1,0);
 for(let i=0;i<9;i++){c.fillStyle=i%2?'#fff':'#7ccf78';c.beginPath();c.roundRect(60+i*57.8,400,57.8,62,[0,0,28,28]);c.fill();c.fillStyle=i%2?'#fff':'#ffb347';c.beginPath();c.roundRect(1400+i*51.1,400,51.1,62,[0,0,24,24]);c.fill()}}
function scale(c,x,y,n,pl){// n 0..1 ponteiro, pl afundamento
 shadow(c,x,y+4,230,26,.3);rr(c,x-170,y-150,340,150,34,lg(c,0,y-150,0,y,0,'#ff8fae',1,'#e0567f'));ell(c,x,y-76,66,66,'#fff');ell(c,x,y-76,58,58,'#fffdf4');for(let i=0;i<=8;i++){const q=Math.PI*(.8+1.4*i/8);c.strokeStyle=hsv2(i/8);c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(x+44*cos(q),y-76+44*sin(q));c.lineTo(x+53*cos(q),y-76+53*sin(q));c.stroke()}const q=Math.PI*(.8+1.4*n);c.strokeStyle='#4a3a68';c.lineWidth=8;c.beginPath();c.moveTo(x,y-76);c.lineTo(x+40*cos(q),y-76+40*sin(q));c.stroke();ell(c,x,y-76,9,9,'#4a3a68');
 rr(c,x-16,y-192+pl,32,60-pl*.5,8,'#b9c4da');rr(c,x-190,y-212+pl,380,28,14,lg(c,0,y-212,0,y-184,0,'#f4f8ff',1,'#b4c2dc'))}
const hsv2=u=>rgba(mix([90,200,120],[255,80,90],u));
S.m4={d:45,bg:stand,cam:t=>g0(K(t,0,1,5,1.04,8,1.16,10.5,1.16,12,1.04,14,1.18,24,1.18,26,1,32,1,34,1.2,38,1.2,40,1.02),K(t,0,960,24,940,32,960,34,900,40,960),K(t,0,540,8,620,10.5,620,12,540,14,600,24,600,26,540,34,600,38,600,40,540)),
 draw(c,t){const top=TY+100-212,GY=945;const h=hops(t,[[.4,.5,120],[1,.5,120],[11,.7,300],[22.2,.55,120],[23.4,.6,190],[24.7,.65,280],[33.2,.5,70],[41,.45,90],[41.8,.45,90],[42.6,.5,90]]);
  let x=K(t,.4,-250,.9,180,1,180,1.5,520,11,520,11.7,SX,29.4,SX,29.5,560,41,560,41.4,900,41.8,900,42.2,1350,42.6,1350,43.1,2100),s=1.45,sy=1+h.sy,fat=1,lean=0,eye='open',mouth='smile',open=0,lx=.5,ly=0,aL=.25,aR=.25,puff=0;let pl=0,n=0;
  const on=between(t,11.7,26.05);let gy=on?top:GY;
  if(t>=11&&t<11.7)gy=lerp(GY,top,ss(U(t,11,11.6)));
  // morango na balanca
  if(between(t,2,4)){lx=-1;ly=-.5;eye='wide';mouth='o';aL=.7}if(between(t,4,5.4)){lx=0;ly=-.8;mouth='laugh';aL=K(t,4,.6,4.4,.95,5.2,.3)}
  let st=null;if(between(t,4,5)){const[a,b]=arc(t,4,5,330,470,SX,top-52,240);st=[a,b,(t-4)*TAU]}else if(between(t,5,10))st=[SX,top-52+4*boing(t,5,3),0];else if(between(t,10,10.8)){const[a,b]=arc(t,10,10.8,SX,top-52,620,GY-150,200);st=[a,b,-t*6]}
  if(between(t,5,10)){n=.12+.1*boing(t,5,1,14,2.5);pl=5;lx=1;ly=.3;eye=t<6.4?'wide':'open';mouth=t<6.4?'o':'laugh'}if(between(t,10.2,11)){lx=.7;mouth='laugh';eye='happy'}
  if(on){pl=26+18*boing(t,11.7,1);n=.62+.34*boing(t,11.7,1,12,2);sy-=boing(t,11.7,.25);ly=.6;lx=0;eye='wide';mouth='o';
   if(between(t,13.6,17)){const u=K(t,13.6,0,14.6,1,16.4,1,17,0);fat=1+.32*u;puff=u;n=.62+.38*u+.015*sin(t*40)*u;pl=26+26*u;eye='tight';mouth='chew'}
   if(between(t,17,21)){const u=K(t,17.2,0,18.2,1,20.2,1,20.8,0);sy+=.36*u;fat=1-.2*u;n=lerp(.62,.1,u)+.01*sin(t*20);pl=26-20*u;eye=t<19?'wide':'happy';mouth=t<19?'o':'laugh';aL=aR=.25+.7*u;ly=.6*(1-u);lean=.06*sin(t*4)*u}
   if(t>21.6){eye='happy';mouth='laugh';aL=aR=1;for(const[a,d]of[[22.2,.55],[23.4,.6],[24.7,.65]]){if(between(t,a,a+d)){pl=-14;n=.05}if(t>a+d)n=.62+.38*Math.abs(boing(t,a+d,1.4,12,2))}if(t>25.35)pl=26+60*ss(U(t,25.35,25.8)),sy-=.35*ss(U(t,25.4,25.9))}
   }
  let y=(on?top+pl:gy)+h.dy;let show=true;
  if(between(t,26.05,29.5)){const u=t-26.05;y=top-1900*u+600*u*u;gy=GY;show=u<.8;pl=-30*Math.cos(u*22)*Math.exp(-u*3);n=.5+.5*sin(u*25)*Math.exp(-u*1.5);eye='wide';mouth='big';open=1;aL=aR=0;
   if(t>28.9){const v=(t-28.9)/.6;y=lerp(-400,GY,v*v);x=560;show=true;gy=GY}}
  if(t>=29.5){y=GY+h.dy;gy=GY;sy-=boing(t,29.5,.45,14,3.2);if(t<30.6){eye='tight';mouth='o'}else if(t<32){eye='wide';ly=-1;lx=0;mouth='o'}else if(t<37.6){eye='happy';mouth='laugh';lean=.07*sin(t*5);aL=aR=.8}else if(t<41){lx=1;ly=.4;mouth='laugh';aR=.8}else{eye='happy';mouth='laugh';aL=aR=.8}if(between(t,30,32)&&0)n=0}
  // carrinho
  const cx=K(t,0,1640,.1,1640,41,1640,42.6,1640,43.6,2500);cartBack(c,cx,1000,.85);milk(c,cx-70,855,.72,-.1);if(t>39.2)fruit.strawberry(c,cx+50,850,.9,.3);cartFront(c,cx,1000,.85,cx/20);
  scale(c,SX,TY+100,clamp(n,0,1),pl);
  if(st)fruit.strawberry(c,st[0],st[1],1.05,st[2]);
  if(between(t,10.8,38.2)){const X=t<26?620:700;shadow(c,X,GY+6,56,10,.25);fruit.strawberry(c,X,GY-58,1.05,0)}
  if(show)pipo(c,{x,y,gy,s,t,sy,fat,lean,eye,mouth,open,lx,ly,aL,aR,puff,sh:on?0:1});
  // coroa de abacaxi
  const crown=(X,Y,S,R)=>{c.save();c.translate(X,Y);c.rotate(R);c.scale(S,S);for(const[a,l]of[[-.95,80],[.95,80],[-.55,115],[.55,115],[0,140]]){c.save();c.rotate(a);c.fillStyle=lg(c,0,0,0,-l,0,'#3f9a4c',1,'#8fe07a');c.beginPath();c.moveTo(-20,0);c.quadraticCurveTo(-26,-l*.6,0,-l);c.quadraticCurveTo(26,-l*.6,20,0);c.fill();c.restore()}rr(c,-46,-8,92,26,12,'#ffc83d');c.restore()};
  if(t>29.2){const u=U(t,29.9,30.5);if(t<29.9)0;else if(t<30.5)crown(560,lerp(-200,GY-s*300,u*u),1.1,t*6);else crown(x+lean*-430,y-s*298*sy,1.1,lean)}
  if(between(t,32,35))for(let i=0;i<9;i++){const u=(t-32)/3,q=i/9*TAU+t*.5;spark(c,560+330*cos(q),GY-330+290*sin(q),32*sin(u*Math.PI),1,[255,220,90])}
  if(between(t,38.2,39.2)){const[a,b]=arc(t,38.2,39.2,700,GY-58,cx+50,850,330);fruit.strawberry(c,a,b,1.05,(t-38.2)*TAU)}
  popList(c,t,39.4,[1,0,2]);
 }};

// ---- 5: o ovo
S.m5={d:45,bg:c=>{store(700)(c);rr(c,1330,600,470,270,24,lg(c,0,600,0,870,0,'#c9b4ec',1,'#a48bd0'));rr(c,1300,580,530,34,16,'#efe6ff');for(let i=0;i<3;i++)eggbox(c,1400+i*165,540,.92)},
 cam:t=>g0(K(t,0,1,10,1,13.4,1.22,20,1.22,22,1.35,28.5,1.35,30,1.5,34,1.4,37,1.02),K(t,0,960,10,930,13.4,860,22,860,29,900,34,900,37,960),K(t,0,540,13.4,600,20,580,22,640,30,680,34,660,37,540)),
 draw(c,t){const GY=945;const h=hops(t,[[.4,.5,120],[1,.5,120],[6,.4,60],[7,.4,60],[8,.4,60],[35,.45,110],[35.9,.45,110],[36.8,.45,110],[42,.45,100],[42.8,.45,100],[43.6,.5,100]]);
  let x=K(t,.4,-250,.9,240,1,240,1.5,900,6,900,6.4,1010,7,1010,7.4,820,8,820,8.4,960,9.6,960,10.4,860,42,860,42.4,1200,42.8,1200,43.2,1600,43.6,1600,44.1,2200),s=1.5,sy=1+h.sy,lean=0,eye='open',mouth='smile',lx=0,ly=0,aL=.2,aR=.2,open=0,inside=null,puff=0;
  // ovo: pula da prateleira, rola, ele corre atras
  let ex,ey,er=0,es=1.15,ew=true,cr=0;
  if(t<4.2){ex=1250;ey=545;ew=t>2.2;er=t>2.2?.12*sin(t*14)*U(t,2.2,4):0;ex=K(t,2.2,1330,4.2,1270);ey=545}
  else if(t<5){const u=(t-4.2)/.8;ex=lerp(1270,1160,u);ey=lerp(545,900,u*u);er=-u*3}
  else if(t<9.6){ex=K(t,5,1160,6.2,620,6.4,600,7.4,1330,7.6,1350,9,700,9.6,690);ey=900;er=(ex-1160)/52}
  else if(t<10.4){const u=(t-9.6)/.8;ex=lerp(690,860,u);ey=lerp(900,GY-s*340,u)-260*4*u*(1-u);er=-u*TAU}
  else if(t<19){const a=.16*sin((t-10.4)*2.6)*(1+.6*U(t,14,19));lean=a;ex=860-a*-1*0-lean*-0-a*s*330*-1*-1;ex=860+(-lean)*-1*0+lean*-s*300;ex=860-lean*s*-300;ey=GY-s*338+6*sin(t*8);er=-a*2}
  else if(t<19.9){const u=(t-19)/.9;ex=lerp(860+.22*300*s,880,u);ey=lerp(GY-s*338,GY-s*150,u*u);er=u*3}
  else ew=false;
  if(between(t,1.6,4.2)){lx=1;ly=-.3;eye=t>2.6?'wide':'open';mouth=t>2.6?'o':'smile'}if(between(t,4.2,5)){eye='wide';mouth='big';open=.8;aL=aR=.9}
  if(between(t,5,9.6)){lx=clamp((ex-x)/260,-1,1);ly=.9;eye='wide';mouth='o';aL=aR=.5+.4*sin(t*14)}if(between(t,9.6,10.4)){eye='wide';ly=-1;mouth='o';aL=aR=.9}
  if(between(t,10.4,19)){ly=-1.1;lx=clamp(lean*8,-1,1);eye=t>15?'wide':'open';mouth=t>15?'o':'smile';aL=.55+lean*2.2;aR=.55-lean*2.2;sy-=boing(t,10.4,.12)}
  if(between(t,19,19.9)){eye='tight';mouth='big';open=.6}
  if(between(t,19.9,26.6)){const u=t-19.9,wig=t>24?.12*sin(t*36)*ss(U(t,24,26.4)):0;sy-=boing(t,19.9,.28);inside=k=>{k.save();k.globalAlpha=.93;egg(k,8*sin(t*2.4)*(u>.5?1:0)+wig*60,lerp(-110,-62,ss(u*2)),.95,wig*2.2,t>25.4?U(t,25.4,26.6):0);k.restore()};eye=t<21?'tight':t<24?'happy':'wide';mouth=t<21?'o':t<24?'laugh':'o';ly=t>24?1.2:t>21&&t<24?.6:0;aL=aR=t<24?.5:.1;if(t>24)lean=wig*.3}
  // sai e choca
  const EX=1200;if(between(t,26.6,27.3)){const[a,b]=arc(t,26.6,27.3,880,GY-120,EX,GY-50,210);ex=a;ey=b;ew=true;er=(t-26.6)*9;cr=1;sy-=boing(t,26.6,.25);eye='wide';mouth='o'}
  else if(between(t,27.3,29.6)){ew=true;ex=EX;ey=GY-50;er=.14*sin(t*30)*(t%1<.5?1:.2);cr=1;lx=1;ly=.7;eye='wide';mouth='o'}
  if(t>=27.3&&t<29.6)lx=1;
  if(t>=29.6){const j=between(t,35,42)?-Math.abs(sin((t-35)*Math.PI/.9))*70:0;const gx=K(t,42.3,EX,44.4,2350);chick(c,gx,GY+12+j+(t>42.3?-Math.abs(sin(t*11))*40:0),lerp(.3,1.35,back(U(t,29.6,30))),t,{hat:t<40||1,flap:t>35||between(t,30,31.6)?1:0,beak:(t>30.4&&t%1.5<.35)?1:0,dir:1});
   if(t<30.5)for(let i=0;i<10;i++){const u=(t-29.6)/.9,q=-Math.PI*i/9;c.save();c.translate(EX+300*u*cos(q),GY-60+260*u*sin(q)+300*u*u);c.rotate(u*8+i);c.fillStyle=`rgba(251,233,210,${1-u*.6})`;c.beginPath();c.moveTo(-16,10);c.lineTo(0,-16);c.lineTo(16,10);c.fill();c.restore()}
   if(t<42){lx=1;ly=.6}eye=t<32?'wide':'happy';mouth=t<30.8?'o':'laugh';aL=aR=t<32?.5:.85;if(t>32&&t<35)lean=.1;
   for(let i=0;i<7;i++){const a=31.6+i*.5,u=(t-a)/1.8;if(u>0&&u<1)heart(c,1000+(rnd(i)-.5)*300+30*sin(u*6),GY-330-240*u,34*back(u*3),1-ss(u*1.1-.1))}}
  if(t>=42){eye='happy';mouth='laugh';aL=aR=.8}
  const ebu=between(t,37.6,38.8);
  const cx=K(t,0,330,42.6,330,44.6,1900);cartBack(c,cx,1000,.85);milk(c,cx-70,855,.72,-.1);fruit.strawberry(c,cx-5,850,.9,.3);if(t>=38.8)eggbox(c,cx+75,850,.68);cartFront(c,cx,1000,.85,cx/20);
  pipo(c,{x,y:GY+h.dy,gy:GY,s,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,puff,inside});
  if(ew&&ex!==undefined){if(ey>880)shadow(c,ex,GY+5,58,11,.28);egg(c,ex,ey,es,er,cr)}
  if(ebu){const[a,b]=arc(t,37.6,38.8,1565,540,cx+75,850,260);eggbox(c,a,b,.9,(t-37.6)*TAU/1.2)}
  popList(c,t,39,[1,2,1]);
 }};

// ---- 6: caixa
const BY=770;
S.m6={d:47,bg:store(1000),cam:t=>g0(K(t,0,1.04,11,1.04,13,1.02,21,1.12,35,1.12,37,1,40,1.02,42,1.2,47,1.14),K(t,0,960,21,1000,35,1000,40,1060,42,1420),K(t,0,560,21,560,42,620)),
 draw(c,t){const SXc=1080,mv=t*210;// esteira
  const item=(a,f,w)=>{const x=-120+(t-a)*330;if(t>a&&x<1500){f(x)}else if(x>=1500&&x<1900){const u=(x-1500)/400;f(1500+150*u,u)}};
  let beep=0,bc=[120,255,160];const B=(a,q)=>{if(t>a&&t<a+.45){beep=1-(t-a)/.45;if(q)bc=q}};[1.2,3.4,5.6].forEach(a=>B(a+1200/330));
  const passes=[[24,[255,110,140]],[26,[110,190,255]],[28,[255,215,90]],[30,[190,130,255]],[32,[120,230,160]]];passes.forEach(([a,q])=>B(a,q));B(36.2,[255,220,90]);
  rr(c,-60,BY,1640,62,30,'#57506f');for(let i=0;i<26;i++){const q=((i*66+mv)%1716+1716)%1716-90;rr(c,q,BY+9,38,15,6,'rgba(255,255,255,.16)')}rr(c,-60,BY+44,1640,300,10,lg(c,0,BY+44,0,H,0,'#9fd6ff',1,'#5fa4e2'));rr(c,-60,BY+44,1640,20,8,'#fff');for(let i=0;i<9;i++)ell(c,90+i*180,BY+170,34,34,['#ffd75e','#ff9bb6','#fff'][i%3]);
  // arco do leitor (fundo)
  rr(c,SXc+262,BY-590,46,610,20,'#b9a8dc');
  // itens
  item(1.2,(x,u=0)=>milk(c,x,BY-80+u*200,1.15,u*2));item(3.4,(x,u=0)=>fruit.strawberry(c,x,BY-72+u*200,1.15,u*2));item(5.6,(x,u=0)=>eggbox(c,x,BY-52+u*200,1.15,u*1.4));
  // pipo
  const h=hops(t,[[10.4,.8,260],[19.6,.5,90],[33.4,.5,120]]);let x=K(t,10.4,-260,11.2,330),s=1.3,sy=1+h.sy,eye='open',mouth='smile',open=0,lx=1,ly=0,aL=.3,aR=.3,lean=0,rot=0,col=null,y=BY+6+h.dy,show=t>10.3,sh=1;
  if(between(t,11.2,20)){x=330+K(t,11.2,0,13.4,330,14.2,250,19.6,250,20.6,400);const run=between(t,13.4,19.6);if(t<13.4){eye='wide';mouth='o'}else if(run){lean=.12;y-=Math.abs(sin(t*11))*26;eye=t<16?'wide':'tight';mouth=t<16?'o':'big';open=.35;aL=.5+.45*sin(t*11);aR=.5-.45*sin(t*11);lx=-1}}
  if(t>=20&&t<38){const P=[[20,620],[22.6,900],[24,SXc],[25,1260],[26,SXc],[27,880],[28,SXc],[29,1260],[30,SXc],[31,880],[32,SXc],[33.2,1230],[38,1240]];x=K(t,...P.flat());if(t<23.4){eye='wide';mouth='o';lx=1}else{eye='happy';mouth='laugh';aL=aR=.9;lean=.1*sin(t*6)}for(const[a,q]of passes)if(t>a){const u=U(t,a,a+.5),w=1-ss(U(t,a+1.5,a+2));col=z=>mix(G,mix(q,WHT,(Math.floor(z*13+t*3)%2)*.55*w),w*u)}if(t>24&&t<24.6){eye='wide';mouth='o'}if(between(t,33.8,38)){lx=-1;col=null;eye=t<37?'open':'happy';mouth='laugh'}}
  // caixa do pintinho
  const ck=K(t,33.6,-120,35.4,820,36.2,SXc,37.2,1180,39.4,1180);
  // sacola
  const BX=1690,bt=BY+30;const fall=39.4;
  if(t>=38&&t<fall){x=K(t,38,1240,39,1520);if(t>39){const u=(t-39)/.4;x=1520+170*u;y=BY-200*4*u*(1-u)*.6+u*60;rot=u*1.2}eye='wide';mouth='o';aL=aR=.8}
  const bag=(f)=>{const w=190,sq=boing(t,fall,14);c.save();c.translate(BX,1040);if(f){c.fillStyle=lg(c,-w,0,w,0,0,'#e8c08a',.5,'#f5d7a8',1,'#d6a86e');c.beginPath();c.moveTo(-w-sq,-330+sq);for(let i=0;i<=10;i++)c.lineTo(-w-sq+(2*w+2*sq)*i/10,-330+sq+(i%2?16:0));c.lineTo(w-12,0);c.lineTo(-w+12,0);c.fill();heart(c,0,-150,74,1,[255,120,150])}else{shadow(c,0,4,230,26,.3);c.fillStyle='#b98a52';c.beginPath();c.ellipse(0,-326+sq,w,28,0,0,TAU);c.fill()}c.restore()};
  bag(false);if(t>8.2)milk(c,BX-95,730,.8,-.12);if(t>10)eggbox(c,BX+80,722,.75,.1);
  if(t>=fall){show=true;x=BX;const up=K(t,40.4,0,40.8,1),yy=1040-up*215;y=yy;s=1.25;rot=0;lean=.05*sin(t*4)*up;sy=t<40.4?.6:1+.2*sin(up*Math.PI)-boing(t,40.8,.2);eye=t<41.6?'wide':'happy';mouth=t<41.6?'o':'laugh';lx=ly=0;aL=aR=t>41.4?.95:.5;col=null;sh=0}
  const pp=()=>{if(!show)return;c.save();if(t>=fall){c.beginPath();c.rect(0,-200,W+400,945);c.clip()}pipo(c,{x,y,gy:BY+6,s,t,sy,lean,rot,eye,mouth,open,lx,ly,aL,aR,col,sh});c.restore()};
  pp();
  if(t>33.6){let a=ck,b=BY+8-(t<36.4?Math.abs(sin(t*9))*20:0),bk=t>36.2&&t<36.9||t%1.6<.3?1:0;if(t>39.2&&t<41.6){const[q,w]=arc(t,39.2,40.4,1180,BY+8,BX,630,160);a=q;b=t<40.4?w:630}if(t>=40.4){a=BX+lean*-330;b=y-s*298*sy+14}chick(c,a,b,1.05,t,{hat:1,flap:t>39.2&&t<41.4?1:0,beak:bk,sh:t>39.2?0:1})}
  bag(true);
  // arco do leitor (frente) e luz
  rr(c,SXc-322,BY-590,46,610,20,'#cfc0ee');rr(c,SXc-340,BY-650,680,84,34,lg(c,0,BY-650,0,BY-566,0,'#e6dbff',1,'#bba9e2'));ell(c,SXc,BY-608,30,30,rgba(mix([255,110,130],[120,255,160],beep)));if(beep>0)glow(c,SXc,BY-608,150,[120,255,160],beep);
  c.fillStyle=beep>0?rgba(bc,.2*beep+.05):'rgba(255,90,110,.07)';c.beginPath();c.moveTo(SXc-60,BY-566);c.lineTo(SXc+60,BY-566);c.lineTo(SXc+190,BY);c.lineTo(SXc-190,BY);c.fill();c.strokeStyle=beep>0?rgba(bc,.9):'rgba(255,70,95,.75)';c.lineWidth=7;const ly2=BY-20-380*(.5+.5*sin(t*5));c.beginPath();c.moveTo(SXc-165,ly2);c.lineTo(SXc+165,ly2);c.stroke();
  for(const[a,q]of passes)if(between(t,a,a+1.1))for(let i=0;i<8;i++){const u=(t-a)/1.1,z=i/8*TAU;spark(c,SXc+(170+210*u)*cos(z),BY-210+(170+190*u)*sin(z),30*sin(u*Math.PI),1,q)}
  if(t>42.4)for(let i=0;i<14;i++){const p=(t*.45+rnd(i))%1;heart(c,1340+rnd(i+3)*640,960-p*820,26*sin(p*Math.PI),.9,PAL[i%7])}
 }};

// ---- 7: o bolo
function cake(c,x,y,s,cut=0){c.save();c.translate(x,y);c.scale(s,s);shadow(c,0,4,270,30,.28);ell(c,0,0,255,34,'#fff');ell(c,0,-6,240,28,'#e9e2f8');const lay=(w,y0,h,a,b)=>{c.fillStyle=lg(c,-w,0,w,0,0,a,.45,b,1,a);c.beginPath();c.moveTo(-w,y0-h);c.lineTo(-w,y0);c.bezierCurveTo(-w*.6,y0+32,w*.6,y0+32,w,y0);c.lineTo(w,y0-h);c.fill()};lay(195,-18,62,'#f4c27a','#ffdfa6');lay(195,-76,26,'#ff9db8','#ffc9d8');lay(195,-100,62,'#f4c27a','#ffdfa6');lay(200,-158,46,'#fff0f5','#ffffff');ell(c,0,-204,200,32,'#fff');for(let i=0;i<9;i++){const q=-170+i*42;ell(c,q,-158+18*Math.cos((q/200)*1.4),23,30,'#fff')}for(let i=0;i<14;i++)rr(c,-165+rnd(i)*330,-152+rnd(i+5)*20,15,6,3,rgba(PAL[i%7]));if(!cut){for(const q of[-110,110])fruit.strawberry(c,q,-232,.55,q/400);fruit.strawberry(c,0,-252,1.05,0)}c.restore()}
S.m7={d:32,bg:c=>{S.s2.bg(c);c.fillStyle=lg(c,0,760,0,H,0,'#ffd6a3',.25,'#f3b878',1,'#d48f52');c.beginPath();c.roundRect(-60,770,W+120,500,40);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.fillRect(-60,782,W+120,9)},
 cam:t=>g0(K(t,0,1,6,1.06,9,1.16,13,1.2,17,1.12,20,1,32,1.06),K(t,0,960,9,900,17,900,20,960),K(t,0,540,9,600,17,600,20,540)),
 draw(c,t){const PY=950,X=600,CX=1130,h=hops(t,[[7.6,.45,100],[20.4,.5,130],[21.6,.5,130],[22.8,.5,130],[24,.5,130],[25.2,.5,130]]);let sy=1+h.sy,eye='open',mouth='smile',open=0,lx=1,ly=0,aL=.3,aR=.3,lean=0,puff=0,fat=1,inside=null;
  const poof=5.6;if(t<poof){// tigela
   const wh=between(t,3.4,poof)?1:0;shadow(c,CX,PY+6,240,28,.3);const jx=wh*8*sin(t*40);[[.6,(a,b,r)=>milk(c,a,b,.95,r)],[1.4,(a,b,r)=>eggbox(c,a,b,.85,r)],[2.2,(a,b,r)=>fruit.strawberry(c,a,b,1.1,r)]].forEach(([a,f])=>{if(between(t,a,a+.8)){const[q,w]=arc(t,a,a+.8,X+120,PY-260,CX,PY-160,260);f(q,w,(t-a)*7)}});c.fillStyle='#fff2c9';c.beginPath();c.ellipse(CX+jx,PY-176,205,26,0,0,TAU);c.fill();c.fillStyle=lg(c,CX-210,0,CX+210,0,0,'#8fd2ff',.4,'#d5f0ff',1,'#5fa9ea');c.beginPath();c.moveTo(CX-215+jx,PY-180);c.bezierCurveTo(CX-190,PY+30,CX+190,PY+30,CX+215+jx,PY-180);c.quadraticCurveTo(CX+jx,PY-128,CX-215+jx,PY-180);c.fill();if(wh)for(let i=0;i<9;i++){const u=(t*1.6+rnd(i))%1;ell(c,CX+(rnd(i+4)-.5)*320*(1+u),PY-190-u*210,16*(1-u),16*(1-u),'rgba(255,245,215,.9)')}
   eye=t>3.4?'happy':'open';mouth='laugh';aL=.5+.45*sin(t*8);aR=.95-.3*Math.abs(sin(t*5));ly=.2}
  const eat=[10.6,12.2,13.8];const left=t<14.2;
  if(t>=poof&&left){const k=back(U(t,poof,poof+.5));const ct=t<9.95?-360:t<11.5?-150:t<13.1?82:999;c.save();c.beginPath();c.rect(CX+ct,0,900,PY-28);c.clip();cake(c,CX,PY+6,1.25*Math.max(.01,k),0);c.restore();c.save();c.beginPath();c.rect(0,PY-28,W,200);c.clip();cake(c,CX,PY+6,1.25*Math.max(.01,k),0);c.restore();if(ct>-300&&ct<900){ell(c,CX,PY,280,32,'#e9e2f8');c.save();c.beginPath();c.rect(CX+ct,PY-200,900,260);c.clip();cake(c,CX,PY+6,1.25,0);c.restore()}if(ct>=900){ell(c,CX,PY+6,300,40,'#fff');ell(c,CX,PY,280,32,'#e9e2f8')}}
  if(t>=14.2){shadow(c,CX,PY+6,240,28,.28);ell(c,CX,PY+6,300,40,'#fff');ell(c,CX,PY,280,32,'#e9e2f8');for(let i=0;i<9;i++)ell(c,CX-170+rnd(i)*340,PY-4+rnd(i+3)*14-7,9+6*rnd(i+6),6,'#f4c27a')}
  if(between(t,poof,9.6)){eye=t<7?'wide':'happy';mouth=t<7?'o':'laugh';aL=aR=.9}if(between(t,9.6,10.6)){eye='wide';mouth='laugh';ly=.2;aR=.9}
  const slice=(x,y,r,s)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.fillStyle='#ffd796';c.beginPath();c.moveTo(-70,40);c.lineTo(70,40);c.lineTo(70,-30);c.lineTo(-70,-10);c.fill();rr(c,-70,6,140,12,3,'#ff9db8');c.fillStyle='#fff';c.beginPath();c.moveTo(-74,-6);c.lineTo(74,-28);c.lineTo(74,-52);c.lineTo(-74,-28);c.fill();fruit.strawberry(c,34,-70,.5);c.restore()};
  const FY=PY-135*1.5;const front=[];
  eat.forEach((a,i)=>{if(between(t,a-.7,a)){const[q,w]=arc(t,a-.7,a,CX-100,PY-190,X,FY,170);front.push(()=>slice(q,w,(t-a)*2,1.15*(1-.35*U(t,a-.3,a))))}if(between(t,a-.45,a+.1)){mouth='big';open=ss((t-a+.45)/.3)*(1-ss((t-a)/.1));eye='wide'}if(between(t,a+.1,a+.95)){mouth='chew';puff=.8+.2*sin(t*13);eye='happy';sy+=.04*sin(t*13)}});
  const cc=ss(U(t,15,17))*(1-ss(U(t,26,28)));const LC=u=>u<.26?[255,236,242]:u<.45?[255,206,120]:u<.6?[255,150,180]:u<.82?[255,206,120]:[255,150,180];
  if(between(t,14.9,17.2)){eye='wide';mouth='o';ly=1;lx=0;aL=aR=.5}if(t>17.2){eye='happy';mouth='laugh';aL=aR=.9;lx=0;lean=.08*sin(t*5)}fat=1+.16*K(t,11,0,14.5,1,24,1,27,0);
  // pintinho come a migalha/morango
  const kx=K(t,0,1560,16,1560,18.6,960,30,960),kj=between(t,20.4,25.8)?-Math.abs(sin((t-20.4)*Math.PI/1.2))*90:between(t,16,18.6)?-Math.abs(sin(t*11))*30:0;
  pipo(c,{x:X,y:PY+h.dy,gy:PY,s:1.5,t,sy,fat,lean,eye,mouth,open,lx,ly,aL,aR,puff,inside,col:cc>0?u=>mix(G,LC(u),ss((u-1+cc*1.35)/.3)):null});front.forEach(f=>f());
  if(cc>.5&&t>17)fruit.strawberry(c,X+lean*-470,PY+h.dy-1.5*318*sy,1.05*back(U(t,17,17.5))*(1-U(t,27,27.4)),lean);
  chick(c,kx,PY+16+kj,1.3,t,{hat:1,flap:between(t,20.4,25.8)||between(t,poof,7)?1:0,beak:t%1.7<.35?1:0,dir:t<18.6?-1:1});
  if(between(t,poof,poof+.8)){const u=(t-poof)/.8;for(let i=0;i<14;i++){const q=i/14*TAU;ell(c,CX+(120+260*u)*cos(q),PY-160+(100+200*u)*sin(q),70*(1-u),70*(1-u),'rgba(255,255,255,.9)')}for(let i=0;i<8;i++){const q=i/8*TAU+.3;spark(c,CX+380*u*cos(q),PY-190+300*u*sin(q),44*(1-u),1,[255,220,110])}}
  if(t>19.5)for(let i=0;i<34;i++){const p=(t*.3+rnd(i))%1;if(i%3)heart(c,rnd(i+3)*W+30*sin(t*2+i),1080-p*1150,22*sin(p*Math.PI)+4,.85*ss(U(t,19.5,20.5)),PAL[i%7]);else soap(c,rnd(i+3)*W,1080-p*1150,20+26*rnd(i),PAL[i%7],ss(U(t,19.5,20.5)))}
 }};
