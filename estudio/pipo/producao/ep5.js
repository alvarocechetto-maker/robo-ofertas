// Ep. 5: Pipo e a Estrela de Natal. Cenas n0-n4 (+ fim)
const L=require('./lib'),S=require('./scenes');const{createCanvas,W,H,TAU,sin,cos,clamp,lerp,ss,U,K,boing,back,mix,rgba,WHT,hsv,COL,rnd,ell,rr,glow,lg,rg,shadow,pipo,spark}=L;
const{hops,between,blur,arc}=S._;const G=COL.green,GY=945;const cam=(z,x,y)=>({z,cx:x,cy:y});
const OC=[[240,70,90],[255,196,60],[90,150,250],[190,110,240],[255,130,60],[240,70,90],[90,150,250],[255,196,60],[255,110,170]];
// ---- objetos
function orn(c,x,y,r,col,a=0){c.save();c.translate(x,y);c.rotate(a);rr(c,-r*.24,-r*1.22,r*.48,r*.34,r*.08,'#e9b94a');c.strokeStyle='#e9b94a';c.lineWidth=r*.1;c.beginPath();c.arc(0,-r*1.32,r*.16,0,TAU);c.stroke();ell(c,0,0,r,r,rg(c,-r*.35,-r*.4,r*.05,0,0,r*1.1,0,rgba(mix(col,WHT,.75)),.4,rgba(col),1,rgba(mix(col,[40,10,70],.38))));c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=r*.13;c.beginPath();for(let i=-10;i<=10;i++)c.lineTo(i*r/10,r*.22+r*.1*(i%2?1:-1));c.stroke();c.restore();ell(c,-r*.38,-r*.42,r*.24,r*.15,'rgba(255,255,255,.85)',-.7);c.restore()}
function star(c,x,y,r,a=0,li=1){if(li>0)glow(c,x,y,r*3.2,[255,226,110],.6*li);c.save();c.translate(x,y);c.rotate(a);const p=k=>{c.beginPath();for(let i=0;i<10;i++){const q=i/10*TAU-Math.PI/2,w=(i%2?.52:1)*r*k;c.lineTo(w*cos(q),w*sin(q))}c.closePath()};c.lineJoin='round';const m=u=>rgba(mix([205,184,150],u,.25+.75*li));p(.86);c.strokeStyle=m([255,190,50]);c.lineWidth=r*.3;c.stroke();c.fillStyle=rg(c,-r*.2,-r*.25,r*.05,0,0,r,0,m([255,252,205]),.6,m([255,218,80]),1,m([255,190,50]));c.fill();ell(c,-r*.24,-r*.3,r*.16,r*.09,'rgba(255,255,255,.8)',-.6);c.restore()}
function bow(c,x,y,s,col){c.save();c.translate(x,y);c.scale(s,s);for(const d of[-1,1]){c.fillStyle=lg(c,0,-50,0,10,0,rgba(mix(col,WHT,.35)),1,rgba(col));c.beginPath();c.moveTo(0,-8);c.bezierCurveTo(d*20,-62,d*86,-62,d*78,-22);c.bezierCurveTo(d*72,10,d*22,6,0,-8);c.fill();ell(c,d*46,-26,17,9,rgba(mix(col,[60,10,60],.3),.5),d*.25)}ell(c,0,-12,16,15,rgba(mix(col,WHT,.2)));c.restore()}
function box(c,x,y,w,h,col,rib){rr(c,x-w/2,y-h,w,h,14,lg(c,x-w/2,0,x+w/2,0,0,rgba(mix(col,WHT,.2)),1,rgba(mix(col,[70,10,60],.15))));for(let i=0;i<12;i++)ell(c,x-w/2+w*(.09+.27*(i%4)+(i>3&&i<8?.04:0)),y-h*(.2+.3*Math.floor(i/4)),w*.02,w*.02,'rgba(255,255,255,.4)');c.fillStyle=rgba(rib);c.fillRect(x-w*.075,y-h,w*.15,h)}
function lid(c,x,y,w,col,rib,a=0){c.save();c.translate(x,y);c.rotate(a);rr(c,-w/2-12,-w*.16,w+24,w*.17,12,lg(c,0,-w*.16,0,0,0,rgba(mix(col,WHT,.3)),1,rgba(col)));c.fillStyle=rgba(rib);c.fillRect(-w*.075,-w*.16,w*.15,w*.17);bow(c,0,-w*.15,w/330,rib);c.restore()}
function gift(c,x,y,w,h,col,rib){shadow(c,x,y+3,w*.62,w*.09,.28);box(c,x,y,w,h,col,rib);lid(c,x,y-h+w*.08,w,col,rib)}
// festao: pontos -> tufos
function tinsel(c,pts,w,col,t=0){c.lineCap='round';for(let i=0;i<pts.length;i++){const[x,y]=pts[i];for(let k=0;k<4;k++){const a=rnd(i*5+k)*TAU+.12*sin(t*4+i),r=w*(.65+.5*rnd(i*3+k));c.strokeStyle=rgba(mix(col,k%2?WHT:[200,110,20],k%2?.5*rnd(i+k):.22));c.lineWidth=w*.2;c.beginPath();c.moveTo(x,y);c.lineTo(x+r*cos(a),y+r*sin(a));c.stroke()}}}
const GOLD=[255,200,70];
// arvore (base em x,y; ponta em y-760s)
const TB=[[-165,-165],[20,-150],[190,-175],[-95,-315],[110,-325],[-20,-400],[-60,-480],[80,-500],[5,-610]];
const TL=[];for(let i=0;i<4;i++)for(let k=0;k<6-i;k++){const w=[270,220,165,105][i];TL.push([-w+2*w*(k+.5)/(6-i)+10*sin(i*3+k),-205-i*148+20*sin(k*2.1+i)])}
function tree(c,x,y,s,t,o={}){const{balls=9,rot=0,tin=0,lit=0,st=0,bx=null}=o;shadow(c,x,y+4,270*s,34*s,.3);c.save();c.translate(x,y);c.scale(s,s);
 rr(c,-26,-170,52,120,8,'#a8693f');c.fillStyle=lg(c,-80,0,80,0,0,'#ff8a72',1,'#d9435a');c.beginPath();c.moveTo(-92,-88);c.lineTo(92,-88);c.lineTo(70,0);c.lineTo(-70,0);c.fill();rr(c,-102,-104,204,30,14,'#ffe3b0');
 c.translate(0,-90);c.rotate(rot*.35);c.translate(0,90);if(lit>0)glow(c,0,-400,620,[255,220,130],.35*lit);
 const bend=yy=>rot*130*Math.pow(clamp(-yy/760),2);
 for(let i=0;i<4;i++){const yb=-110-i*150,w=[300,246,190,134][i],h=[275,255,235,200][i],ox=bend(yb-h/2),tx=bend(yb-h);c.beginPath();c.moveTo(tx,yb-h);c.bezierCurveTo(ox+w*.2,yb-h*.62,ox+w*.6,yb-h*.3,ox+w,yb-12);const n=7-i;for(let k=0;k<n;k++){const a=ox+w-2*w*k/n,b=ox+w-2*w*(k+1)/n;c.quadraticCurveTo((a+b)/2,yb+46,b,yb-12*(k==n-1?1:0))}c.bezierCurveTo(ox-w*.6,yb-h*.3,ox-w*.2,yb-h*.62,tx,yb-h);c.closePath();c.fillStyle=lg(c,0,yb-h,0,yb+30,0,'#4fb777',.55,'#2c9061',1,'#1c6f52');c.fill();c.strokeStyle='rgba(150,235,170,.35)';c.lineWidth=5;c.beginPath();c.moveTo(tx-8,yb-h+26);c.quadraticCurveTo(ox-w*.26,yb-h*.5,ox-w*.72,yb-34);c.stroke();
  if(i<3&&tin>0){const n2=Math.round(34*clamp(tin*3-i)),pts=[];for(let k=0;k<n2;k++){const u=k/33;const ww=w*.74;pts.push([ox-ww+2*ww*u,yb-84+66*sin(u*Math.PI)-40*u])}tinsel(c,pts,15,GOLD,t)}}
 for(let i=0;i<9;i++){const q=bx?bx(i):(i<balls?1:0);if(q>0){const[a,b]=TB[i];orn(c,a+bend(b),b+4,30*q,OC[i],.12*sin(t*2+i)+rot*1.5)}}
 if(lit>0)TL.forEach(([a,b],i)=>{const u=clamp(lit*1.6-(b+760)/760*.6);if(u>0){const f=u*(.72+.28*sin(t*4+i*1.9)),col=[[255,236,130],[255,170,190],[150,220,255],[190,255,170]][i%4];glow(c,a,b,62,col,.85*f);ell(c,a,b,10,10,rgba(mix(col,WHT,.6),u))}});
 if(st)star(c,bend(-760),-790,64,.08*sin(t*2),st);c.restore()}
const tip=(x,y,s)=>[x,y-790*s];
// vaga-lume
function fly(c,x,y,s,t,o={}){const{lit=0,eye='open',mouth='smile',dir=1,wing=1,hat=0,ly=0}=o;c.save();c.translate(x,y);if(lit>0)glow(c,-26*s*dir,20*s,190*s,[255,236,110],.85*lit);c.scale(s*dir,s);
 for(const d of[-1,1]){c.save();c.translate(-8,-22);c.rotate(-.5+d*.42+wing*.45*sin(t*38)*d);ell(c,-8,-40,19,42,'rgba(225,240,255,.72)');c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=3;c.beginPath();c.ellipse(-8,-40,19,42,0,0,TAU);c.stroke();c.restore()}
 ell(c,-32,18,36,29,rg(c,-38,12,3,-32,18,38,0,rgba(mix([150,140,170],[255,255,215],lit)),1,rgba(mix([112,98,145],[255,214,60],lit))),.5);c.strokeStyle=rgba(mix([88,74,120],[235,170,40],lit),.6);c.lineWidth=4;for(const q of[-44,-30]){c.beginPath();c.moveTo(q+10,-6);c.quadraticCurveTo(q-2,18,q-10,40);c.stroke()}
 ell(c,8,0,40,37,rg(c,-4,-14,4,8,0,42,0,'#a98cf0',1,'#6a4fc0'));c.strokeStyle='#6a4fc0';c.lineWidth=5;c.lineCap='round';for(const d of[-1,1]){c.beginPath();c.moveTo(8+d*14,-30);c.quadraticCurveTo(8+d*18,-56,8+d*30,-60);c.stroke();ell(c,8+d*30,-60,6.5,6.5,'#ffb0cc')}
 for(const d of[-1,1]){const ex=12+d*15;c.strokeStyle='#22163c';c.lineWidth=4.5;if(eye=='happy'){c.beginPath();c.arc(ex,0,8,Math.PI*1.1,Math.PI*1.9);c.stroke()}else if(eye=='tight'||(t%3.1)<.12){c.beginPath();c.moveTo(ex-8,-3);c.lineTo(ex+8,-3);c.stroke()}else{ell(c,ex,-4+ly*2,9,11.5,'#22163c');ell(c,ex-3,-8+ly*3,3.6,4.2,'#fff')}ell(c,12+d*27,9,7,5,'rgba(255,130,165,.75)')}
 c.lineWidth=4;c.strokeStyle='#3a1838';c.beginPath();if(mouth=='smile')c.arc(12,7,8,.2*Math.PI,.8*Math.PI);else if(mouth=='sad')c.arc(12,18,7,1.2*Math.PI,1.8*Math.PI);if(mouth=='laugh'){c.arc(12,8,9,0,Math.PI);c.closePath();c.fillStyle='#7b2244';c.fill()}else c.stroke();
 if(hat){c.save();c.translate(8,-30);c.rotate(-.12);c.scale(hat,hat);c.fillStyle=lg(c,0,-60,0,0,0,'#ff7d8b',1,'#e23c57');c.beginPath();c.moveTo(-30,0);c.quadraticCurveTo(-18,-58,22,-56);c.quadraticCurveTo(44,-50,44,-30);c.quadraticCurveTo(28,-40,30,0);c.fill();rr(c,-36,-9,72,18,9,'#fff');ell(c,45,-26,11,11,'#fff');c.restore()}
 c.restore()}
function heart(c,x,y,r,a=1,col=[255,90,130]){if(r<=0)return;c.save();c.translate(x,y);c.scale(r/30,r/30);c.fillStyle=rgba(col,clamp(a));c.beginPath();c.moveTo(0,28);c.bezierCurveTo(-46,-4,-28,-38,0,-14);c.bezierCurveTo(28,-38,46,-4,0,28);c.fill();c.restore()}
// ---- sala
const WX=170,WY=120,WW=440,WH=430;
function sala(c){c.fillStyle=lg(c,0,0,0,800,0,'#ffc9a8',1,'#ffe6cc');c.fillRect(0,0,W,H);for(let i=0;i<13;i++){c.fillStyle='rgba(255,255,255,.17)';c.fillRect(i*160-10,0,80,800)}
 rr(c,-10,772,W+20,34,6,'#fff6ea');c.fillStyle=lg(c,0,800,0,H,0,'#d99a72',1,'#b8744f');c.fillRect(0,802,W,H);for(let i=0;i<14;i++){c.strokeStyle='rgba(110,50,30,.16)';c.lineWidth=4;c.beginPath();c.moveTo(960+(i-6.5)*130,802);c.lineTo(960+(i-6.5)*280,H);c.stroke()}
 rr(c,WX-26,WY-26,WW+52,WH+52,30,'#fffaf2');c.save();c.beginPath();c.roundRect(WX,WY,WW,WH,16);c.clip();c.fillStyle=lg(c,0,WY,0,WY+WH,0,'#16205c',.7,'#3d4a9c',1,'#6a66b8');c.fillRect(WX,WY,WW,WH);for(let i=0;i<30;i++)spark(c,WX+rnd(i)*WW,WY+rnd(i+40)*WH*.75,4+7*rnd(i+80),.9);glow(c,WX+330,WY+100,150,[255,244,190],.6);ell(c,WX+330,WY+100,46,46,'#fff3c0');ell(c,WX+90,WY+WH+50,220,130,'#2b5a68');ell(c,WX+350,WY+WH+70,240,140,'#234c60');c.restore();c.fillStyle='#fffaf2';c.fillRect(WX+WW/2-8,WY,16,WH);c.fillRect(WX,WY+WH/2-8,WW,16);rr(c,WX-46,WY+WH+18,WW+92,30,12,'#fff');
 for(const d of[0,1]){const x=d?WX+WW-30:WX-90;c.fillStyle=lg(c,x,0,x+120,0,0,'#e8566a',.5,'#ff8b92',1,'#e8566a');c.beginPath();c.moveTo(x,WY-56);c.lineTo(x+120,WY-56);c.quadraticCurveTo(x+(d?80:50),WY+190,x+(d?124:-4),WY+WH+10);c.lineTo(x+(d?46:74),WY+WH+10);c.quadraticCurveTo(x+(d?10:110),WY+190,x,WY-56);c.fill()}rr(c,WX-110,WY-72,WW+220,20,10,'#ffd98a');
 // sofa
 rr(c,690,470,520,250,60,lg(c,0,470,0,720,0,'#8fb6f2',1,'#6a90da'));rr(c,650,580,600,210,50,lg(c,0,580,0,790,0,'#a6c6f8',1,'#7499e0'));rr(c,625,540,96,250,44,'#8fb3f0');rr(c,1180,540,96,250,44,'#8fb3f0');c.save();c.translate(800,580);c.rotate(-.18);rr(c,-62,-62,124,124,28,'#ffd36b');heart(c,0,0,34,1,[255,130,110]);c.restore();c.save();c.translate(1105,585);c.rotate(.15);rr(c,-58,-58,116,116,28,'#ff9bb0');c.restore();for(const x of[700,1190])rr(c,x,786,24,36,8,'#8a5a3c');
 // quadros
 [[745,170,150,190,[120,205,150]],[930,130,180,150,[255,178,90]],[1140,190,130,160,[150,180,255]]].forEach(([x,y,w,h,k],i)=>{rr(c,x-12,y-12,w+24,h+24,14,'#f0bd74');rr(c,x,y,w,h,8,'#fffdf4');if(i==0){ell(c,x+w/2,y+h*.62,46,44,rgba(k));ell(c,x+w/2-15,y+h*.6,5,7,'#223');ell(c,x+w/2+15,y+h*.6,5,7,'#223')}else if(i==1){for(let q=0;q<6;q++){const a=q/6*TAU;ell(c,x+w/2+30*cos(a),y+h/2+30*sin(a),18,18,rgba(k))}ell(c,x+w/2,y+h/2,18,18,'#fff0a0')}else heart(c,x+w/2,y+h/2,42,1,k)});
 // guirlanda de bandeirinhas
 c.strokeStyle='#fff';c.lineWidth=5;c.beginPath();c.moveTo(640,40);c.quadraticCurveTo(1280,150,1930,30);c.stroke();for(let i=0;i<13;i++){const u=(i+.5)/13,x=(1-u)*(1-u)*640+2*u*(1-u)*1280+u*u*1930,y=(1-u)*(1-u)*40+2*u*(1-u)*150+u*u*30;c.fillStyle=rgba(mix(OC[i%5],WHT,.2));c.beginPath();c.moveTo(x-26,y);c.lineTo(x+26,y);c.lineTo(x,y+46);c.fill()}
 ell(c,960,950,860,120,'#f7e3ff');ell(c,960,950,790,104,'#c8a4ea');ell(c,960,950,690,86,'#f7e3ff')}
const bg=c=>blur(c,sala,2);
const dim=(c,a)=>{if(a>0){c.fillStyle=`rgba(22,18,78,${a})`;c.fillRect(0,0,W,H)}};
const PR=[[1150,120,96,[120,170,255],[255,235,150]],[1660,150,120,[255,140,170],[255,255,255]],[1790,105,150,[140,210,130],[255,120,120]]];
const TX=1420,TY=905,TS=.95;const[PXT,PYT]=tip(TX,TY,TS);
const presents=c=>{gift(c,1655,965,150,118,[255,140,170],WHT);gift(c,1795,985,118,150,[130,170,255],[255,225,120])};
const RED=[238,74,92],RB=[255,226,130],BX=620,BW=440,BH=290;
// peruca de festao na cabeca
function wig(c,x,y,s,t,lean){const p=[];for(let i=0;i<46;i++){const u=i/45,a=Math.PI*(1.02+.96*u);p.push([x+lean*240*s+118*s*cos(a),y-195*s+92*s*sin(a)*1.15+(u<.08||u>.92?16:0)])}for(let i=0;i<22;i++)p.push([x+lean*280*s+(rnd(i)-.5)*130*s,y-(290+26*rnd(i+3))*s]);tinsel(c,p,32*s,GOLD,t)}

// ==== n0: a caixa surpresa (24 s)
S.n0={d:24,bg,cam:t=>cam(K(t,0,1.75,2.2,1.6,3.2,1.5,5.4,1.5,6.6,1.06,8.6,1.06,9.6,1.35,13.4,1.35,14,1.5,19,1.5,20.5,1.08),K(t,0,BX,2.2,BX,3.2,1000,5.4,1000,6.6,1060,8.6,1060,9.6,BX,19,BX,20.5,960),K(t,0,740,5.4,700,6.6,540,8.6,540,9.6,690,14,640,19,640,20.5,540)),
 draw(c,t){tree(c,TX,TY,TS,t,{balls:0});presents(c);
  const inA=t<2.45,inB=between(t,9.1,18.9),jmp=between(t,2.45,3.25),h=hops(t,[[5.4,.4,60],[7.9,.4,110],[19.6,.5,110],[20.6,.5,130],[21.6,.5,130],[22.6,.5,130]]);
  let x=1000,y=GY+h.dy,s=1.45,sy=1+h.sy,eye='open',mouth='smile',open=0,lx=0,ly=0,aL=.25,aR=.25,lean=0,gy=GY;
  const shk=t<.4?4*sin(t*50):inB&&t<13.2?7*sin(t*34):0;
  let up=0;if(inA)up=K(t,0,.4,.3,.4,.6,.85,1.95,.85,2.2,.35,2.45,.35);
  if(inB)up=K(t,9.1,1,9.8,.95,10.2,0,13.1,0,13.5,1.0);
  if(inA||inB){x=BX;s=1.16;y=GY+lerp(330,-190,up)+h.dy*.5;gy=y}
  if(inA){eye=t<.5?'wide':'open';lx=K(t,.7,0,.9,-1,1.25,-1,1.4,1,1.9,1);aL=aR=.1}
  if(jmp){const u=(t-2.45)/.8,[a,b]=arc(t,2.45,3.25,BX,GY+148,1000,GY,420);x=a;y=b;s=lerp(1.16,1.45,u);eye='happy';mouth='laugh';aL=aR=1;sy=1+.16*sin(u*Math.PI)}
  if(t>3.25&&t<5.6){sy-=boing(t,3.25,.25);eye=t<4.2?'tight':'open';mouth=t<4.2?'laugh':'o';ly=-1;lean=t>4.5?.1*sin(t*26)*(1-U(t,5.1,5.4)):.04*sin(t*6);aL=aR=.8}
  if(between(t,5.6,8.3)){lx=1;ly=-.5;eye=t<7.6?'wide':'happy';mouth=t<6.4?'o':'laugh';aR=.85;aL=t>6.4?.85:.25}
  if(between(t,8.3,9.1)){const[a,b]=arc(t,8.3,9.1,1000,GY,BX,GY-190,260);x=a;y=b;s=lerp(1.45,1.16,U(t,8.3,9.1));eye='happy';mouth='laugh';aL=aR=1}
  if(inB&&t>13.1){sy=1+boing(t,13.4,.25);eye=t<14.6?'wide':'happy';mouth=t<14.6?'o':'laugh';ly=t<14.6?-1:0;lean=t>15?.12*sin(t*6):0;aL=t>15?.6+.4*sin(t*6):.2;aR=t>15?.6-.4*sin(t*6):.2}
  if(between(t,18.9,19.6)){const[a,b]=arc(t,18.9,19.6,BX,GY-190,900,GY,220);x=a;y=b;s=lerp(1.16,1.45,U(t,18.9,19.6));eye='happy';mouth='laugh';aL=aR=1}
  if(t>=19.6){x=K(t,20.6,900,21.1,1040,21.6,1040,22.1,1180,22.6,1180,23.1,1260);eye='happy';mouth='laugh';aL=aR=.9;lx=.6;sy-=boing(t,19.6,.2)}
  const P={x,y,gy,s,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,sh:inA||inB?0:1};
  shadow(c,BX,GY+30,270,34,.3);rr(c,BX-BW/2+shk+8,GY+20-BH-16,BW-16,60,10,'#8c2440');
  const boxF=()=>{box(c,BX+shk,GY+25,BW,BH,RED,RB)};const wg=inB&&t>13.1||t>=18.9;
  if(inA||inB){c.save();c.beginPath();c.rect(BX-BW/2+shk+(up>.7?-200:4),-200,BW+(up>.7?400:-8),GY+205);c.clip();pipo(c,P);if(wg)wig(c,x,y,s*1,t,lean);c.restore();
   if(inA)lid(c,x+shk,Math.min(GY+25-BH+8,y-302*s*sy+14),BW,RED,RB,.05*sin(t*9)*(up>.5?1:.2));boxF()}
  else{const bh=between(t,2.45,2.66)||between(t,8.8,9.1)||between(t,18.9,19.12);if(bh){c.save();c.beginPath();c.rect(0,-300,W,GY+305);c.clip();pipo(c,{...P,sh:0});if(wg)wig(c,x,y,s,t,lean);if(t<3)lid(c,x,y-302*s*sy+20,BW,RED,RB,0);c.restore()}boxF();P.hid=bh}
  // enfeites que voam da caixa
  const fl=[[10.2,290,0],[10.7,380,1],[11.2,980,2],[11.7,200,3],[12.2,900,4],[12.6,1080,8]];fl.forEach(([a,xx,k])=>{if(t>a){const u=Math.min(1,(t-a)/.85),b2=t>a+.85?-Math.abs(sin((t-a-.85)*8))*60*Math.exp(-(t-a-.85)*3):0,X=lerp(BX,xx,u),Y=lerp(GY-BH,GY+45,u)-330*4*u*(1-u)*(.7+.3*rnd(k))+b2;if(u>=1)shadow(c,X,GY+80,36,8,.25);orn(c,X,Y,36,OC[k],u<1?(t-a)*9:rnd(k)*1.2-.6)}});
  if(!(inA||inB)&&!P.hid){pipo(c,P);if(wg)wig(c,x,y,s,t,lean);
   if(t<5.4){const u=U(t,2.45,3.25);lid(c,x+lean*300,y-302*s*sy+26+(t<3.25?-60*sin(u*Math.PI):0),BW*.8,RED,RB,.1+lean)}
   else if(t<7){const u=t-5.4;lid(c,x-430*u,GY-450-300*u+1300*u*u>GY+20?GY+20:GY-450-300*u+1300*u*u,BW*.8,RED,RB,-u*3*(u<.75?1:.75/u))}}
  if(t>=7&&t<99)0;
  if(between(t,2.4,4.6))for(let i=0;i<60;i++){const u=t-2.4,a=-Math.PI*(.1+.8*rnd(i)),v=600+800*rnd(i+7),px=BX+v*cos(a)*Math.min(u,1)*.8+60*sin(u*4+i),py=GY-BH+v*sin(a)*Math.min(u,.6)+260*u*u;c.save();c.translate(px,py);c.rotate(u*6+i);rr(c,-9,-5,18,10,3,rgba(OC[i%9],1-ss(U(u,1.5,2.2))));c.restore()}
  if(between(t,6.2,8.4))for(let i=0;i<5;i++){const u=((t-6.2)*.8+i*.2)%1;spark(c,TX+(rnd(i)-.5)*420,TY-200-rnd(i+4)*480,30*sin(u*Math.PI),1,[255,245,190])}
 }};

// ==== n1: enfeitando (38 s)
const THR=[[2,0],[3.3,1],[4.6,2]],HEAD=[[10,3],[10.8,4],[11.6,5],[12.4,6],[13.2,7],[14,8]];
const ballAt=i=>{const[a,b]=TB[i];return[TX+a*TS,TY+b*TS]};
S.n1={d:38,bg,cam:t=>cam(K(t,0,1.04,5.4,1.06,6.6,1.25,8.8,1.25,9.8,1.05,15,1.05,22.6,1.08,23.6,1.45,29,1.5,31,1.05,34,1.05,35.4,1.25,38,1.25),K(t,0,960,5.4,1000,6.6,900,8.8,900,9.8,1060,23,1080,23.6,900,29,900,31,1000,34,960,35.4,820),K(t,0,540,6.6,620,8.8,600,9.8,540,22.6,540,23.6,690,29,690,31,540,34,540,35.4,640)),
 draw(c,t){const hit=THR.map(([a])=>a+.75).concat(HEAD.map(([a])=>a+.6),[6.35]);let rot=0;hit.forEach(a=>{rot+=boing(t,a,.09,15,5)});if(between(t,16.3,22.4))rot+=.03*sin(t*9);rot+=boing(t,31.8,.1,13,3);
  const bx=i=>{const a=i<3?THR[i][0]+.75:HEAD[i-3][0]+.6;return t<a?0:back(U(t,a,a+.3))};
  const h=hops(t,[[.5,.45,90],[1.9,.4,70],[3.2,.4,70],[4.5,.4,70],...HEAD.map(([a])=>[a-.25,.5,90]),[29.8,.4,60],[32.6,.45,110],[33.4,.45,110]]);
  let x=K(t,.5,620,.95,780,14.6,780,16.2,1000),y=GY+h.dy,s=1.45,sy=1+h.sy,eye='open',mouth='smile',open=0,lx=.8,ly=-.2,aL=.3,aR=.3,lean=0,behind=false,fat=1;
  THR.forEach(([a])=>{if(between(t,a-.5,a))aR=K(t,a-.5,.3,a-.1,1.1),lean=-.12*U(t,a-.4,a);if(between(t,a,a+.8)){aR=.5;lean=.1*(1-U(t,a,a+.5));eye='happy';mouth='laugh'}});
  // 4a bola: quica na arvore e cai na cabeca
  if(between(t,5.2,5.85)){lean=-.2*U(t,5.2,5.8);aR=1.1;eye='tight';mouth='big';open=.3}if(between(t,5.85,6.35)){lean=.12;aR=.5;mouth='laugh'}
  if(between(t,6.35,7)){eye='wide';mouth='o';ly=-1}if(between(t,7,7.7)){eye='tight';mouth='o';sy-=boing(t,7,.25)}if(between(t,7.7,9.6)){eye=t<8.6?'wide':'happy';mouth=t<8.6?'o':'laugh';ly=-1;lx=0;aL=aR=.7}
  if(between(t,9.6,14.8)){eye='happy';mouth='laugh';ly=-.8;lx=.2;aL=aR=.8;HEAD.forEach(([a])=>{sy-=boing(t,a,.12)})}
  // festao: voltas na arvore
  const lap=t<16.2?0:t<22.2?K(t,16.2,0,18.6,1,20.4,2.1,22.2,3.75):3.75;
  if(between(t,16.2,22.2)){const q=lap*TAU;x=TX-420*cos(q);behind=sin(q)<0;const dp=sin(q);y=GY-10+26*dp-Math.abs(sin(t*9))*36;s=1.45*(.94+.06*dp);lx=sin(q)>0?1:-1;eye='happy';mouth='laugh';aL=aR=.8+.2*sin(t*14);lean=.1*(sin(q)>0?1:-1)}
  else if(t>=22.2){x=K(t,22.2,TX,23.2,900,36,900,37.4,860);y=GY+h.dy;eye='tight';mouth='o';lean=K(t,22.2,-.15,23.4,0)+(t<25?.1*sin(t*7)*(1-U(t,24,25)):0);lx=sin(t*8);aL=aR=.05}
  const wrapped=between(t,22.2,30.9);
  if(between(t,24.6,26.2)){eye='wide';mouth='o';lx=t<25.4?-1:1;ly=.8}if(between(t,26.2,29.4)){eye=t<28.6?'closed':'open';lx=t>28.6?1:0;mouth='smile';aL=aR=.02;sy+=.05}if(between(t,29.4,30.9)){eye='tight';mouth='laugh';lean=.14*sin(t*40)*U(t,29.4,30);aL=aR=.3}
  if(between(t,30.9,34)){eye='happy';mouth='laugh';aL=aR=1;lx=1;sy-=boing(t,30.9,.2)}
  if(t>=34){lx=t<35.6?1:-.9;ly=t<35.6?-1:.2;eye=t<37?'wide':'happy';mouth=t<37?'o':'laugh';aL=aR=.4}
  // bolas no chao
  const pile=[280,370,455,200,120,330,240,160,410];pile.forEach((q,i)=>{const gone=i<3?t>THR[i][0]-.45:i==3?t>5.1:t>HEAD[i-3][0]-.9;if(!gone){shadow(c,q,GY+62+(i%2)*18,34,8,.25);orn(c,q,GY+28+(i%2)*18,34,OC[i],(rnd(i)-.5)*1.2)}});
  if(t<14.7){const p=[];for(let i=0;i<40;i++)p.push([110+(rnd(i)-.5)*190,GY+40-rnd(i+9)*60*(1-Math.abs(rnd(i)-.5)*1.4)]);shadow(c,110,GY+60,130,18,.25);tinsel(c,p,30,GOLD,0)}
  // caixa com a estrela
  const BXX=250,bxa=ss(U(t,33.2,34));if(t>33.2){const X=lerp(-300,470,bxa);shadow(c,X,GY+30,230,30,.3);const pu=back(U(t,36,36.5));rr(c,X-182,GY-240,364,60,10,'#8c2440');if(t>34.6){glow(c,X,GY-230,260,[255,230,120],.5*U(t,34.6,35.2)*(.8+.2*sin(t*7)));if(t>35.8)star(c,X,GY-150-190*pu,74,.15*sin(t*4),1)}box(c,X,GY+25,370,245,RED,RB)}
  const P={x,y,gy:behind?GY-30:GY,s,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,fat};
  const draws=()=>{pipo(c,P);if(wrapped){const p=[];for(let r=0;r<3;r++)for(let i=0;i<24;i++){const u=i/23,w=[148,128,98][r]*s;p.push([x-w+2*w*u+lean*[60,140,235][r]*s,y-([50,108,232][r]*s)*sy+34*sin(u*Math.PI)-18*u])}tinsel(c,p,26,GOLD,t);[[-.72,-64,0],[.66,-58,2],[-.5,-250,3],[.48,-246,4],[.05,-44,8]].forEach(([a,b,k])=>orn(c,x+a*130*s-lean*b*s,y+b*s*sy,27,OC[k],lean*3+.1*sin(t*3+k)))}};
  const tin=t<30.9?clamp((lap-.2)/3.75*.8):1;
  if(behind)draws();tree(c,TX,TY,TS,t,{rot,bx,tin:t<22.2?tin*.9:t<31.6?.72:1});presents(c);
  // ponta do festao ligada a ele
  if(between(t,16.2,22.2)){const p=[];const ax=TX+(behind?260:-200),ay=TY-250;for(let i=0;i<26;i++){const u=i/25;p.push([lerp(t<16.2?x:ax,x,u),lerp(t<16.2?y-200:ay,y-190,u)+60*sin(u*Math.PI)])}if(!behind||t<16.2)tinsel(c,p,20,GOLD,t)}
  if(!behind)draws();
  if(between(t,14.7,15.4)){const[p,q]=arc(t,14.7,15.4,110,GY+130,x,y,420);wig(c,p,q,s,t,0)}if(between(t,15.4,16.2))wig(c,x,y,s,t,lean);
  // bolas voando
  THR.forEach(([a],i)=>{const[bx1,by1]=ballAt(i);if(between(t,a-.45,a)){const u=U(t,a-.45,a-.1);orn(c,lerp(pile[i],x+190,u),lerp(GY+28,y-330,u),34,OC[i],t*3)}if(between(t,a,a+.75)){const[p,q]=arc(t,a,a+.75,x+190,y-330,bx1,by1,170);orn(c,p,q,lerp(34,29,U(t,a,a+.75)),OC[i],t*9)}if(between(t,a+.75,a+1.3)){const u=(t-a-.75)/.55;for(let k=0;k<7;k++){const q=k/7*TAU;spark(c,bx1+90*u*cos(q),by1+90*u*sin(q),24*(1-u),1,[255,240,160])}}});
  if(between(t,5.1,5.85)){const u=U(t,5.1,5.4);orn(c,lerp(pile[3],x+170,u),lerp(GY+28,y-320,u),34,OC[3],t*3)}
  if(between(t,5.85,6.35)){const[p,q]=arc(t,5.85,6.35,x+170,GY-320,TX-190,TY-330,90);orn(c,p,q,34,OC[3],t*12)}
  if(between(t,6.35,7)){const[p,q]=arc(t,6.35,7,TX-190,TY-330,x,GY-302*s-30,230);orn(c,p,q,34,OC[3],-t*12)}
  if(between(t,7,9.75)){const u=((t-7)%.55)/.55,hh=t<8.6?90*Math.exp(-(t-7)*.6):70;orn(c,x+(t<8.6?10*sin(t*5):0),GY-302*s*sy-30-hh*4*u*(1-u),34,OC[3],.2*sin(t*8))}
  HEAD.forEach(([a,k],i)=>{const[bx1,by1]=ballAt(k);if(i>0&&between(t,a-.9,a)){const[p,q]=arc(t,a-.9,a,pile[k],GY+20,x,GY-302*s-120,260);orn(c,p,q,34,OC[k],t*6)}if(i==0&&between(t,9.75,a)){orn(c,x,GY-302*s-30-400*(t-9.75)*(1-(t-9.75)/.5),34,OC[3],0)}if(between(t,a,a+.6)){const[p,q]=arc(t,a,a+.6,x,GY-302*s-110,bx1,by1,130);orn(c,p,q,30,OC[k],t*10)}if(between(t,a+.6,a+1.1)){const u=(t-a-.6)/.5;for(let m=0;m<7;m++){const q=m/7*TAU;spark(c,bx1+90*u*cos(q),by1+90*u*sin(q),24*(1-u),1,[255,240,160])}}});
  // festao salta para a arvore
  if(between(t,30.9,31.7)){const u=U(t,30.9,31.7),p=[];for(let i=0;i<60;i++){const q=i/60*TAU*2;p.push([lerp(x,TX,u)+190*cos(q+t*8)*(1-.3*u),lerp(GY-200,TY-380,u)-200*sin(u*Math.PI)+70*sin(q)])}tinsel(c,p,24,GOLD,t)}
  if(between(t,31.7,33.4))for(let i=0;i<10;i++){const u=((t-31.7)*.9+i*.1)%1;spark(c,TX+(rnd(i)-.5)*480,TY-150-rnd(i+4)*520,32*sin(u*Math.PI),1,[255,245,190])}
  if(between(t,23.2,25.6))for(let i=0;i<5;i++){const q=t*5+i/5*TAU;spark(c,x+150*cos(q),GY-302*s-60+34*sin(q),24,1,[255,220,90])}
 }};

// ==== n2: tres tentativas (64 s)
const CU=800;// almofada-trampolim
function puff(c,x,y,q){shadow(c,x,y+34,250,30,.3);rr(c,x-230,y-56+q,460,96-q,48,lg(c,0,y-56,0,y+40,0,'#ff9fc0',1,'#e0618f'));ell(c,x,y-44+q,190,20,'rgba(255,255,255,.28)');for(const d of[-1,1])ell(c,x+d*212,y-6+q/2,15,15,'#ffe08a')}
S.n2={d:64,bg,cam:t=>cam(K(t,0,1.2,4,1.2,5,1.02,15,1.02,15.8,1.3,17.4,1.3,18.2,1.03,26,1.03,27,1.4,30.6,1.4,31.2,1.05,32.2,1.3,35.6,1.3,36.8,1.03,51.5,1.03,55,1.15,58,1.4,64,1.5),K(t,0,900,4,900,5,1040,15,1000,15.8,700,17.4,700,18.2,960,26,900,27,CU,30.6,CU,31.2,CU,35.6,CU,36.8,1060,51.5,1060,55,900,58,900,64,900),K(t,0,620,4,560,5,540,15,540,15.8,660,17.4,660,18.2,540,26,400,27,270,30.6,300,31.2,540,32.2,740,35.6,700,36.8,540,55,600,58,700)),
 draw(c,t){const h=hops(t,[[1.8,.4,60],[6,.6,250],[7.7,.7,360],[13.2,.45,90],[13.9,.45,90],[14.6,.4,70],[36.6,.45,90],[37.3,.45,90],[38,.45,90]]);let rot=boing(t,10.95,.5,11,1.6);if(between(t,10.75,10.95))rot=.4*U(t,10.75,10.95);
  let x=900,y=GY+h.dy,gy=GY,s=1.45,sy=1+h.sy,fat=1,r=0,eye='open',mouth='smile',open=0,lx=0,ly=0,aL=.3,aR=.3,lean=0,st=1,show=true,sh=1,sx2=null;
  x=K(t,4,900,5,1060,10,1060);
  if(t<4){ly=-1;eye=t<1.6?'wide':'happy';mouth=t<1.6?'o':'laugh';aL=aR=.85;lean=.05*sin(t*4)}else if(t<6){lx=1;ly=-1;eye='open';aR=.8}
  else if(t<6.6){eye='happy';mouth='laugh';aL=aR=1;ly=-1}else if(t<7.7){eye='wide';mouth='o';ly=-1;lx=.5}else if(t<8.4){eye='tight';mouth='big';open=.4;aL=aR=1}else if(t<9){eye='wide';ly=-1;mouth='o'}
  if(between(t,9,10.2)){sy=1-.42*ss(U(t,9,10));eye='tight';mouth='chew';aL=aR=.1;x+=3*sin(t*50)*U(t,9.6,10.2)}
  if(between(t,10.2,10.95)){const u=(t-10.2)/.75;x=lerp(1060,TX-130,u);y=GY-640*(1-(1-u)*(1-u));sy=1.3-.2*u;eye='happy';mouth='big';open=.7;aL=aR=1.1;gy=GY}
  if(between(t,10.95,12.2)){const u=(t-10.95);x=TX-130-1900*u;y=GY-640-260*u+900*u*u;r=-u*8;eye='wide';mouth='big';open=1;aL=aR=1}
  if(between(t,12.2,16)){x=K(t,12.2,-300,13.2,-60,13.2,-60,13.65,260,13.9,260,14.35,520,14.6,520,15,680);eye='tight';mouth='chew';lean=.06*sin(t*7);aL=aR=.15;if(t>14.8){eye=t<15.8?'tight':'open';mouth='sad'}}
  if(between(t,16,18.2)){x=680;eye=t<17.2?'open':'wide';mouth=t<17.2?'sad':'laugh';ly=t<17.2?.8:-.2;lx=t>17.2?-1:0;aL=aR=t>17.2?.9:.1}
  // 2: almofada
  let cx=K(t,18.2,-420,20.4,CU-0),q=0;const cuOut=t>36?1500*ss(U(t,36,37)):0;
  if(between(t,18.2,20.8)){x=K(t,18.2,680,18.6,430,18.65,-120,20.4,CU-400);if(t<18.65){lx=-1;eye='happy';mouth='laugh'}else{lx=1;eye='tight';mouth='chew';lean=.12+.04*sin(t*12);aL=aR=.5}}
  const B=[[20.8,21.4,160,CU-400,CU],[21.4,22.2,200,CU,CU],[22.2,23.2,330,CU,CU],[23.2,24.4,520,CU,CU]];const top=GY-62;
  if(between(t,20.8,24.4)){for(const[a,b,hh,x0,x1]of B)if(t>=a&&t<b){const u=(t-a)/(b-a);x=lerp(x0,x1,u);y=lerp(x0==x1?top:GY,top,u)-hh*4*u*(1-u);sy=1+.16*sin(u*Math.PI)-.26*(1-ss(u*7))-.2*ss((u-.9)/.1);q=26*(1-ss(u*7))*(x0==x1?1:0)}gy=top;eye='happy';mouth='laugh';aL=aR=.7+.3*sin(t*5);ly=-.6}
  if(between(t,24.4,24.9)){x=CU;y=top+30;sy=.55;fat=1.05;q=44;eye='tight';mouth='chew';gy=top}
  if(between(t,24.9,25.5)){const u=(t-24.9)/.6;x=CU;y=top-1350*u;sy=1.35;eye='wide';mouth='big';open=1;aL=aR=1.1;gy=top;sh=1}
  if(between(t,25.5,31.05)){// grudado no teto, escorrendo
   x=CU;const d=K(t,27.4,0,30.6,1);r=Math.PI;y=-14;sy=.78-boing(t,25.5,.35)+.95*d;if(t>30.6)sy=1.73;fat=1.12-.2*d;gy=y;sh=0;lean=.05*sin(t*2.4);eye=t<26.6?'tight':t<28.8?'wide':'open';mouth=t<26.6?'o':'sad';lx=t>26.6?sin(t*2.2):0;ly=-.8;aL=aR=.15+.2*d}
  if(between(t,31.05,31.55)){const u=(t-31.05)/.5;x=CU;y=lerp(150,top,u*u);r=Math.PI*(1-ss(u));sy=1.1;eye='wide';mouth='big';open=1;gy=top;sh=1;if(r>1.5)y+=-300*(r/Math.PI)*0}
  if(between(t,31.55,36)){x=CU;gy=top;const u=t-31.55;y=top+K(t,31.55,38,34,38,34.5,0);q=K(t,31.55,44,34,40,34.5,0);sy=K(t,31.55,.34,34.1,.36,34.5,1)-boing(t,34.5,.28);fat=K(t,31.55,.8,34.1,.8,34.5,1);eye=t<32.6?'tight':t<34.2?'open':'happy';mouth=t<32.6?'o':t<34.5?'smile':'laugh';lx=between(t,32.8,34)?sin(t*4):0;aL=aR=t>34.5?.8:.1}
  // 3: esticar
  if(between(t,36,38.6)){x=K(t,36.6,CU,37.05,CU+110,37.3,CU+110,37.75,CU+220,38,CU+220,38.45,1105);eye='open';lx=1;ly=-1;mouth='smile';aL=aR=.6;if(t<36.6)gy=GY}
  if(between(t,38.6,51.2)){x=1105;const u=K(t,39.4,0,41,.35,41.8,.3,43.4,.72,44.2,.66,46.4,1);const wob=U(t,46.4,51.2);sy=1+.66*u-.1*ss(U(t,38.7,39.2))*(1-ss(U(t,39.4,39.8)))+.012*sin(t*33)*wob;fat=1-.04*u;lean=K(t,44.4,0,47,.24,48.4,.20,50,.29)+.018*sin(t*21)*wob+.03*sin(t*2)*(1-wob);eye=t<41.5?'open':between(t,41.8,43)||t>46.6?'tight':'wide';mouth=t>46.6?'chew':t>43.4?'o':'smile';ly=-1;lx=.7;aL=aR=.2+.9*u;open=0}
  if(between(t,51.2,55)){x=K(t,51.2,1105,51.6,1000);sy=K(t,51.2,1.6,51.5,.42,52.2,.42,52.6,1)+(between(t,51.5,52.2)?.06*sin(t*30):0)-boing(t,52.6,.3);fat=K(t,51.2,.96,51.5,.82,52.2,.82,52.6,1);eye=t<52.6?'tight':'wide';mouth='o';lx=t>52.6?-1:0;ly=t>52.6?.3:0;aL=aR=.5}
  if(t>=55){x=1000;sy=K(t,55,1,57.5,.86);eye='open';mouth='sad';lx=-.8;ly=.9;aL=aR=0}
  // almofada
  if(between(t,18.2,37.2))puff(c,(t<20.4?cx:CU)-cuOut,GY,q);
  tree(c,TX,TY,TS,t,{rot,balls:9,tin:1});presents(c);
  const held=t<51.2;const drop=K(t,55,1,57.5,.12);
  const P={x,y,gy,s,t,sy,fat,lean,rot:r,eye,mouth,open,lx,ly,aL,aR,sh};
  if(show)pipo(c,P);
  if(held){const hh=s*sy*302+32,a=r;const lx2=lean*hh;star(c,x+cos(a)*lx2+sin(a)*hh,y+sin(a)*lx2-cos(a)*hh,62,.1*sin(t*3)+a,1)}
  else{let X,Y,a;if(t<52.6){const u=U(t,51.2,52.6);X=lerp(1290,640,u);Y=lerp(220,GY+20,u)-260*4*u*(1-u)*.6;a=-t*9}else{X=K(t,52.6,640,54.4,560);Y=GY+20-Math.abs(sin((t-52.6)*7))*70*Math.exp(-(t-52.6)*2.4);a=-52.6*9-(t<54.4?(640-X)/50:80/50)}const e=Math.round(a/(TAU/5))*(TAU/5);a=lerp(a,e,ss(U(t,52.8,54.4)));shadow(c,X,GY+80,70,12,.28);star(c,X,Y,66,a,drop)}
  if(between(t,10.9,11.9))for(let i=0;i<10;i++){const u=t-10.9,q=i/10*TAU;spark(c,PXT+230*u*cos(q),PYT+230*u*sin(q),36*(1-u),1,[255,240,160])}
  if(between(t,25.5,26.3))for(let i=0;i<10;i++){const u=(t-25.5)/.8,q=Math.PI*i/9;spark(c,CU+380*u*cos(q),30+260*u*sin(q),40*(1-u),1)}
  if(between(t,32,34))for(let i=0;i<5;i++){const q2=t*5+i/5*TAU;spark(c,CU+170*cos(q2),GY-270+30*sin(q2),24,1,[255,220,90])}
  if(between(t,46.8,51.2))for(let i=0;i<6;i++){const u=((t*1.6+i/6)%1);ell(c,x+lean*300+(i%2?1:-1)*(150+120*u),y-560-50*u+60*u*u*2,9*(1-u*.5),13*(1-u*.5),`rgba(150,220,250,${.9*(1-u)})`)}
  dim(c,K(t,55,0,61,.34))}};

// ==== n3: o vaga-lume (42 s)
const WIN=[WX+WW/2+60,WY+300];const FL=[];for(let i=0;i<13;i++)FL.push({r:rnd(i+3),q:rnd(i+20),a:29.6+i*.42,o:i/13*TAU});
S.n3={d:42,bg,cam:t=>cam(K(t,0,1.3,3,1.2,8,1.28,9.5,1.62,15.6,1.62,17,1.75,20.6,1.75,21.6,1.1,27,1.1,29,1.16,36,1.05,42,1.05),K(t,0,800,3,600,8,680,9.5,800,20.6,800,21.6,900,29,700,36,900),K(t,0,640,3,480,8,660,9.5,760,20.6,700,21.6,560,29,480,36,540)),
 draw(c,t){tree(c,TX,TY,TS,t,{tin:1});presents(c);dim(c,.34);
  const SXx=560,SYy=GY+20,h=hops(t,[[21.2,.45,100],[22.2,.45,100],[24.4,.45,100],[25.4,.45,100],[38,.4,80],[39,.4,80],[40,.4,80]]);
  let x=K(t,0,1000,10.2,1000,11,920,17,920,17.8,850,20.8,850,21.6,960),sy=K(t,0,.86,8.6,.86,9.2,1)+h.sy,eye='open',mouth='sad',lx=-.8,ly=.9,aL=0,aR=0,lean=0,li=1,open=0;
  // voo do vaga-lume
  const P=[[0,WIN[0],WIN[1]-40],[3,WIN[0]-40,WIN[1]-10],[4.2,480,420],[5.2,600,560],[6.2,470,650],[7.2,610,740],[8,SXx,SYy-100],[20.6,SXx,SYy-100],[21.4,640,560],[22.4,960,230],[23.6,1250,520],[24.8,1190,850],[25.8,640,850],[26.8,930,270],[28,560,420],[29.4,420,330],[33,520,400],[36,700,520],[38,760,600],[42,760,620]];
  let k=0;while(k<P.length-2&&t>P[k+1][0])k++;const u=ss(U(t,P[k][0],P[k+1][0]));let fx=lerp(P[k][1],P[k+1][1],u),fy=lerp(P[k][2],P[k+1][2],u)+(between(t,8,20.6)?3*sin(t*3):16*sin(t*5));
  let lit=0,fe='open',fm='sad',dir=1,wing=between(t,8.2,20.6)?.15:1,fl=0;
  for(const[a,b]of[[4.4,.3],[6,.25],[11.4,.35],[11.9,.25],[13.2,.5],[13.8,.2]])if(between(t,a,a+b))lit=.35*Math.abs(sin((t-a)*24));
  if(between(t,11.1,12.4)||between(t,12.9,14.2)){fe='tight';fx+=3*sin(t*50)}
  if(between(t,14.2,17.6))fl=1;if(between(t,17.6,19.4)){fe='open';fl=-1;fm='smile'}
  if(t>=19.4){lit=ss(U(t,19.4,20.2));fe=t<20?'open':'happy';fm='laugh';dir=P[Math.min(k+1,P.length-1)][1]>=P[k][1]||t>36?1:-1}
  // pipo reage
  if(between(t,5.4,8.6)){eye='open';mouth='sad';ly=0;lx=-1}if(between(t,8.6,11)){eye='wide';mouth='o';lx=-1;ly=.5;aL=.3}if(between(t,11,14.4)){eye='open';mouth=t>12.6?'o':'smile';lx=-1;ly=.6}if(between(t,14.4,15.6)){eye='open';mouth='sad';lx=-1;ly=.7}
  if(between(t,15.6,17)){eye='wide';mouth='laugh';lx=0;ly=-1;li=1+.5*sin(t*10);aL=aR=.8}
  if(between(t,17,20.8)){lean=-K(t,17,0,18.2,.62,20,.62,20.7,0);sy=K(t,17,1,18.2,.80,20,.80,20.7,1);eye=t<19.4?'closed':'wide';mouth=t<19.4?'smile':'laugh';lx=-1;ly=.4;li=1+U(t,17.4,18.6);aL=.1;aR=.4}
  if(t>=20.8){const a=Math.atan2(fy-600,fx-x);lx=cos(a);ly=sin(a);eye=t<29.4?'happy':t<37?'wide':'happy';mouth=between(t,29.4,33)?'o':'laugh';aL=aR=t<29.4?.7+.3*sin(t*6):.6}
  const gl=K(t,0,.12,8,.12);shadow(c,SXx,GY+80,70,12,.3);star(c,SXx,SYy,66,0,t>37?.12+.2*U(t,37,40):gl);
  // os amigos
  FL.forEach((f,i)=>{if(t>f.a){const v=ss(U(t,f.a,f.a+3)),tx=900+620*cos(f.o+t*.35)*(.7+.3*f.r),ty=470+250*sin(f.o*1.0+t*.7)*(.6+.4*f.q);const px=lerp(WIN[0]-60+80*f.r,tx,v),py=lerp(WIN[1]-60*f.q,ty,v)+14*sin(t*5+i);fly(c,px,py,lerp(.25,.62,v),t+i,{lit:1,eye:i%3?'open':'happy',mouth:'smile',dir:cos(f.o+t*.35+1.57)>0?1:-1})}});
  pipo(c,{x,y:GY+h.dy,gy:GY,s:1.45,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,light:li});
  // centelha da antena
  if(between(t,18.2,20)){const ax=x+lean*352*1.45*sy,ay=GY-352*1.45*sy;const q=U(t,18.6,19.4);glow(c,ax,ay,170,[255,236,130],.9);for(let i=0;i<8;i++){const v=clamp(q*1.5-i*.07);if(v>0&&v<1)spark(c,lerp(ax,fx-26,v)+20*sin(i*2),lerp(ay,fy+10,v)-70*sin(v*Math.PI),20,1,[255,244,170])}}
  if(between(t,19.4,20.8)){const q=(t-19.4)/1.4;for(let i=0;i<14;i++){const a=i/14*TAU;spark(c,fx+260*q*cos(a),fy+260*q*sin(a),36*(1-q),1,[255,240,150])}}
  if(t>20.8&&t<29)for(let i=1;i<14;i++){const tt=t-i*.05;let m=0;while(m<P.length-2&&tt>P[m+1][0])m++;const v=ss(U(tt,P[m][0],P[m+1][0]));if(tt>20.6)spark(c,lerp(P[m][1],P[m+1][1],v)-20,lerp(P[m][2],P[m+1][2],v)+16*sin(tt*5)+20,16*(1-i/14),.9*(1-i/14),[255,240,150])}
  if(between(t,28.6,30.4)){for(let i=0;i<3;i++){const v=((t-28.6)*1.2+i/3)%1;c.strokeStyle=`rgba(255,240,170,${1-v})`;c.lineWidth=7;c.beginPath();c.arc(fx,fy,60+130*v,Math.PI*.8,Math.PI*1.2);c.stroke()}}
  fly(c,fx,fy,1.02,t,{lit,eye:fe,mouth:fm,dir,wing,ly:fl});
  if(between(t,14.4,16)){for(let i=0;i<2;i++){const v=((t-14.4)*.9+i*.5)%1;ell(c,fx+30,fy+14+50*v,5,8,`rgba(150,210,255,${.9*(1-v)})`)}}
  if(between(t,20.6,23))for(let i=0;i<5;i++){const v=(t-20.6-i*.25)/1.5;if(v>0&&v<1)heart(c,x+(rnd(i)-.5)*320,GY-420-200*v,30*back(v*3),1-v)}
 }};

// ==== n4: a arvore acende (46 s)
S.n4={d:46,bg,cam:t=>cam(K(t,0,1.12,2,1.12,9,1.06,10.4,1.3,12.5,1.3,15,1,20,1.03,21.6,1.36,31.4,1.42,33.6,1.0,46,1.06),K(t,0,760,2,800,9,1100,10.4,1240,12.5,1240,15,960,20,960,21.6,860,31.4,860,33.6,960,46,1000),K(t,0,600,2,600,9,540,10.4,450,12.5,470,15,540,20,560,21.6,680,31.4,660,33.6,540)),
 draw(c,t){const on=ss(U(t,10,12.8));tree(c,TX,TY,TS,t,{tin:1,st:t>=9.8?1:0,lit:on,rot:boing(t,9.8,.06)});presents(c);dim(c,.34*(1-on));if(on>0)glow(c,TX,500,1100,[255,214,130],.22*on);
  const h=hops(t,[[2.2,.4,70],[3.4,.4,70],[4.8,.45,90],[6,.45,90],[12.6,.5,150],[13.5,.5,150],[14.4,.5,150],[15.3,.5,150],[16.2,.5,150],[17.1,.5,150],[18,.5,150],[33.6,.45,90],[34.5,.45,90]]);
  let x=K(t,2.2,960,4.8,960,5.2,880,6,880,6.4,800,12,800,20,800,33.6,800,34,900,34.5,900,35,1000),sy=1+h.sy,eye='wide',mouth='o',lx=0,ly=-1,aL=.5,aR=.5,lean=0,open=0,s=1.45;
  // estrela carregada
  const sx=K(t,.8,560,3,620,6,1120,9,PXT,9.8,PXT),syy=K(t,.8,GY+20,3,560,6,330,8.6,PYT-60,9.8,PYT)+(t<9.6?14*sin(t*4):0);const sl=K(t,0,.3,2,.7,9,1);
  const a=Math.atan2(syy-560,sx-x);if(t<9.8){lx=cos(a);ly=sin(a);eye=t>6.6?'wide':'happy';mouth=t>6.6?'o':'laugh'}else if(t<12.4){lx=.8;ly=-1;aL=aR=.9;mouth='big';open=.5}
  else if(t<20){eye='happy';mouth='laugh';aL=.7+.35*sin(t*7);aR=.7-.35*sin(t*7);lean=.08*sin(t*7);ly=0}
  // amigos
  const n=FL.length;FL.forEach((f,i)=>{const car=i<6;let px,py;const ox=900+620*cos(f.o+(42+t)*.35)*(.7+.3*f.r),oy=470+250*sin(f.o+(42+t)*.7)*(.6+.4*f.q);const qx=sx+[-110,-62,62,110,-30,30][i%6],qy=syy+[0,66,66,0,-84,-84][i%6];const dx=TX+(290+90*f.r)*cos(f.o+t*.5),dy=TY-400+300*sin(f.o+t*.5);const u1=ss(U(t,0,1.2)),u2=ss(U(t,9.9,11.6));if(car){px=lerp(ox,qx,u1);py=lerp(oy,qy,u1)}else{px=ox;py=oy}px=lerp(px,dx,u2);py=lerp(py,dy,u2)+8*sin(t*6+i);f.px=px;f.py=py;f.z=sin(f.o+t*.5)});
  const ff=(f,i)=>fly(c,f.px,f.py,.56,t+i,{lit:1,eye:t>10?'happy':i<6&&t>1&&t<9.6?'tight':'open',mouth:t>10?'laugh':'smile',dir:f.px<sx?1:-1});
  FL.forEach(ff);if(t<9.8){star(c,sx,syy,62,.1*sin(t*3),sl)}
  // presente
  if(between(t,20,33.6)){eye=t<24?'open':'happy';mouth=t<24?'smile':'laugh';lx=-.9;ly=.2;aL=.8;aR=.3;if(between(t,21.6,24)){eye='happy'}if(between(t,29,33)){lean=.07*sin(t*4);aR=.8}}
  if(t>=33.6){eye=t<41?'happy':'closed';mouth=t<41?'laugh':'smile';lx=.3;ly=-.3;aL=aR=t<41?.7+.25*sin(t*4):.2;lean=.05*sin(t*2)}
  pipo(c,{x,y:GY+h.dy,gy:GY,s,t,sy,lean,eye,mouth,open,lx,ly,aL,aR,light:1.2});
  // vaga-lume principal
  const M=[[0,760,620],[2,480,520],[6,980,330],[9,1200,250],[10.4,1130,330],[13,700,330],[16,980,300],[19,600,360],[21,470,690],[33.2,470,690],[34.4,700,300],[35.6,0,0],[46,0,0]];let k=0;while(k<M.length-2&&t>M[k+1][0])k++;const u=ss(U(t,M[k][0],M[k+1][0]));const hd=[x+lean*302*s*sy-4,GY+h.dy-302*s*sy-52];const pt=q=>M[q][1]==0?hd:[M[q][1],M[q][2]];let[ax,ay]=pt(k),[bx,by]=pt(k+1);let fx=lerp(ax,bx,u),fy=lerp(ay,by,u)+(t<35.4?12*sin(t*5):0);
  const opn=25.6,hat=t>26.8?back(U(t,27.4,27.9)):0;
  let fe='happy',fm='laugh';if(between(t,21.6,25.4)){fe='open';fm=t>22.6?'laugh':'smile'}if(between(t,25.6,27.4)){fe='open'}
  if(between(t,20,32.6)){// caixinha
   const gx=K(t,20.4,x-285,22,520),gyy=K(t,20.4,GY-190,21,GY-210,22,GY+40),w=150*back(U(t,20,20.5)),a2=1-ss(U(t,31.6,32.5));c.save();c.globalAlpha=a2;if(w>3){shadow(c,gx,GY+46,90,13,.28);const j=between(t,24.4,opn)?4*sin(t*45):0;box(c,gx+j,gyy,w,w*.78,[120,200,255],[255,240,160]);if(t<opn)lid(c,gx+j,gyy-w*.78+w*.08,w,[120,200,255],[255,240,160]);else{const v=t-opn;if(v<1.2)lid(c,gx+260*v,gyy-150-520*v+900*v*v,w,[120,200,255],[255,240,160],v*5)}}c.restore();
   if(between(t,opn,27.4)){const v=ss(U(t,opn,26.4)),v2=ss(U(t,26.8,27.4)),hx=lerp(gx,fx+8,v2),hy=lerp(lerp(gyy-60,gyy-330,v),fy-32,v2);glow(c,hx,hy,150,[255,240,160],.6);c.save();c.translate(hx,hy);c.rotate(.15*sin(t*6));c.fillStyle=lg(c,0,-60,0,0,0,'#ff7d8b',1,'#e23c57');c.beginPath();c.moveTo(-30,0);c.quadraticCurveTo(-18,-58,22,-56);c.quadraticCurveTo(44,-50,44,-30);c.quadraticCurveTo(28,-40,30,0);c.fill();rr(c,-36,-9,72,18,9,'#fff');ell(c,45,-26,11,11,'#fff');c.restore()}
   if(between(t,opn,27))for(let i=0;i<12;i++){const v=(t-opn)/1.4,q=-Math.PI*i/11;spark(c,gx+320*v*cos(q),gyy-100+320*v*sin(q),34*(1-v),1,[255,240,150])}}
  fly(c,fx,fy,1.08,t,{lit:1,eye:fe,mouth:fm,dir:between(t,20,33.4)||t>35?1:bx>=ax?1:-1,wing:t>35.6?.12:1,hat});
  if(between(t,28,34))for(let i=0;i<9;i++){const v=(t-28-i*.5)/1.9;if(v>0&&v<1)heart(c,600+(rnd(i)-.5)*300+30*sin(v*6),640-300*v,34*back(v*3),1-ss(v*1.1-.1))}
  if(between(t,9.8,11.4)){const v=(t-9.8)/1.6;glow(c,PXT,PYT,700,[255,236,150],.8*(1-v));for(let i=0;i<18;i++){const q=i/18*TAU;spark(c,PXT+520*ss(v)*cos(q),PYT+520*ss(v)*sin(q),46*(1-v),1,[255,240,150])}}
  if(t>12)for(let i=0;i<22;i++){const p=(t*.09+rnd(i))%1;glow(c,rnd(i+4)*W+40*sin(t+i),40+p*1000,24,OC[i%9].map(v=>lerp(v,255,.4)),.55*sin(p*Math.PI)*U(t,12,14))}
 },over(c,t){const a=back(U(t,36.5,37.3));if(t>36.5){c.save();c.translate(600,215+8*sin(t*2));c.rotate(-.03);c.scale(a,a);c.textAlign='center';c.textBaseline='middle';c.font='170px Baloo';c.lineJoin='round';c.strokeStyle='#fff';c.lineWidth=44;c.strokeText('Feliz Natal!',0,0);c.strokeStyle='#b52a4c';c.lineWidth=16;c.strokeText('Feliz Natal!',0,0);c.fillStyle=lg(c,0,-70,0,70,0,'#ffe27a',1,'#ff9f43');c.fillText('Feliz Natal!',0,0);c.restore()}}};
S._e5={tree,star,orn,fly,gift,heart,bg,presents,tinsel,TX,TY,TS};
