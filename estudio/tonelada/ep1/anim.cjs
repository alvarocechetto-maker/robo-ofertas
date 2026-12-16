const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');const {spawn}=require('child_process');
GlobalFonts.registerFromPath('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','Pop');
const W=540,H=960,FPS=30,DUR=21,INK='#1a1c2c';const cv=createCanvas(W*2,H*2),c=cv.getContext('2d');c.scale(2,2);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k,S=Math.sin,C=Math.cos;
const pop=x=>{x=cl(x);return x>=1?1:1+Math.pow(2,-9*x)*S((x*9-.75)*2.1)};
const rnd=i=>{const v=S(i*127.1+11.7)*43758.5;return v-Math.floor(v)};
function P(f,s=INK,w=5){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke()}}
function circ(x,y,r,f,s=INK,w=5){c.beginPath();c.arc(x,y,r,0,7);P(f,s,w)}
function ell(x,y,a,b,f,s=INK,w=5,rot=0){c.beginPath();c.ellipse(x,y,a,b,rot,0,7);P(f,s,w)}
function box(x,y,w,h,r,f,s=INK,l=5){c.beginPath();c.roundRect(x,y,w,h,r);P(f,s,l)}
function poly(p,f,s=INK,w=5){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();P(f,s,w)}
function line(p,w,s=INK){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));P(null,s,w)}
function txt(s,x,y,size,f='#fff',st=INK,w=10){c.font=`${size}px Pop`;c.textAlign='center';c.lineJoin='round';if(st){c.strokeStyle=st;c.lineWidth=w;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
function at(x,y,fn,k=1,r=0,ky=k){c.save();c.translate(x,y);c.rotate(r);c.scale(k,ky);fn();c.restore()}
function cap(ls,k){at(W/2,150,()=>ls.forEach((l,i)=>txt(l,0,i*52,43,i==ls.length-1?'#ffd43b':'#fff',INK,13)),k)}

function sky(cam){c.fillStyle='#ffb36b';c.fillRect(-250,-250,W+500,H+500);c.fillStyle='#ff9a62';c.fillRect(-250,-250,W+500,450);c.fillStyle='#f77f5e';c.fillRect(-250,-250,W+500,320);
 circ(390,410,74,'#fff0b0',null);circ(390,410,92,'rgba(255,240,176,.35)',null);
 for(let i=0;i<5;i++){const x=((i*190-cam*.06)%950+950)%950-150,y=270+rnd(i)*120;c.fillStyle='#ffe3c4';c.beginPath();c.ellipse(x,y,58,17,0,0,7);c.ellipse(x+22,y-14,30,20,0,0,7);c.ellipse(x-18,y-9,24,15,0,0,7);c.fill()}
 for(const [f,yy,col,n] of [[.12,600,'#c9607a',250],[.28,670,'#8c4370',210]]){const o=cam*f,b=Math.floor(o/n)-1;for(let i=b-1;i<b+6;i++){const x=i*n-o,h=130+rnd(i+n)*110;poly([[x-60,1250],[x-10,yy-h*.6],[x+28,yy-h],[x+n*.45,yy-h*.94],[x+n*.62,yy-h*.45],[x+n+60,1250]],col,null)}}}
function wheel(x,y,r,a){circ(x,y,r,'#2b2d42');circ(x,y,r*.52,'#dfe4ee',INK,4);for(let i=0;i<5;i++){const t=a+i*1.2566;circ(x+C(t)*r*.3,y+S(t)*r*.3,2.6,INK,null)}}
// origem: chao, centro do caminhao; frente p/ direita
function truck(x,y,rot,wa,t,mood,k=1,bob=0,drv=true){at(x,y,()=>{
 box(-205,-52,390,18,5,'#3b3f58');
 c.save();c.translate(0,bob);
 box(-212,-196,262,146,12,'#f4f6fb');c.save();c.beginPath();c.roundRect(-209,-193,256,140,10);c.clip();c.fillStyle='#e63946';c.fillRect(-212,-110,270,22);c.fillStyle='#ffd43b';c.fillRect(-212,-88,270,10);c.fillStyle='rgba(26,28,44,.10)';c.fillRect(-212,-72,270,30);c.restore();
 at(-82,-146,()=>{txt('FRÁGIL',0,14,38,'#e63946',null)});
 box(62,-222,13,90,5,'#cfd5e3');box(58,-228,21,12,4,'#9aa3b8');
 c.beginPath();c.moveTo(72,-50);c.lineTo(72,-176);c.quadraticCurveTo(74,-190,90,-190);c.lineTo(142,-190);c.quadraticCurveTo(154,-188,160,-172);c.lineTo(174,-118);c.lineTo(202,-110);c.quadraticCurveTo(212,-106,212,-94);c.lineTo(212,-50);c.closePath();P('#e63946');
 c.beginPath();c.moveTo(94,-174);c.lineTo(138,-174);c.lineTo(156,-118);c.lineTo(94,-118);c.closePath();P('#a9def9');
 c.save();c.clip();if(drv)at(119,-128,()=>{circ(0,-10,21,'#e9a878',INK,4);c.beginPath();c.arc(0,-10,21,.1,Math.PI-.1);c.quadraticCurveTo(-4,4,-21,-8);P('#5a2e1a',INK,3);box(-23,-36,42,15,7,'#2176ae',INK,4);line([[10,-22],[29,-21]],6);circ(7,-12,mood?5:3.4,'#fff',INK,2);circ(8.5,-12,1.8,INK,null);});c.restore();
 c.beginPath();c.moveTo(94,-174);c.lineTo(138,-174);c.lineTo(156,-118);c.lineTo(94,-118);c.closePath();P(null);
 line([[84,-112],[84,-60],[160,-60],[160,-108]],3);line([[92,-98],[106,-98]],5);
 circ(203,-84,10,'#fff3b0',INK,4);box(150,-58,70,14,6,'#cfd5e3');c.restore();
 for(const q of [-166,-104,140])wheel(q,-27,27,wa)},k,rot)}
function puff(x,y,r,a,col='255,236,214'){circ(x,y,r,`rgba(${col},${a})`,null)}

// --- heroi grande ---
function face(m,t,strain=0){const sk=strain?`rgb(${233+strain*12|0},${168-strain*58|0},${120-strain*30|0})`:'#e9a878',bl=t%2.4<.1&&m!='susto';
 ell(-45,4,10,14,sk);ell(45,4,10,14,sk);box(-44,-46,88,98,34,sk);
 c.beginPath();c.moveTo(-44,6);c.quadraticCurveTo(-30,22,-22,16);c.quadraticCurveTo(0,6,22,16);c.quadraticCurveTo(30,22,44,6);c.lineTo(44,32);c.quadraticCurveTo(40,70,0,74);c.quadraticCurveTo(-40,70,-44,32);c.closePath();P('#5a2e1a');
 const e=-8;[-18,18].forEach(x=>{if(bl||m=='forca'||m=='amor'){const s=Math.sign(x);if(m=='forca')line([[x-s*-9,e-6],[x-s*6,e+1],[x-s*-9,e+7]],5);else{c.beginPath();c.arc(x,e+4,9,Math.PI+.2,-.2);P(null,INK,5)}}else{const R=m=='susto'?14:11;ell(x,e,R,R+1,'#fff',INK,4);circ(x+(m=='olha'?-4:m=='bravo'?3:0),e+(m=='olha'?3:0),m=='susto'?4:5.5,INK,null)}});
 const b={susto:[-27,-27],bravo:[-25,-15],forca:[-25,-13],amor:[-25,-29],olha:[-26,-26],feliz:[-27,-28]}[m];
 [-1,1].forEach(s=>line([[s*31,b[0]],[s*9,b[1]]],9,'#5a2e1a'));
 ell(0,9,11,8,sk,INK,4);
 if(m=='susto')ell(0,40,11,14,'#7a1f2b',INK,4);
 else if(m=='forca'){box(-19,28,38,18,6,'#fff',INK,4);for(const q of [-9,0,9])line([[q,29],[q,45]],2.5);line([[-18,37],[18,37]],2.5)}
 else if(m=='bravo'){c.beginPath();c.moveTo(-16,38);c.quadraticCurveTo(4,42,18,31);P(null,INK,5)}
 else{c.beginPath();c.moveTo(-18,29);c.quadraticCurveTo(0,33,18,29);c.quadraticCurveTo(14,52,0,52);c.quadraticCurveTo(-14,52,-18,29);c.closePath();P('#7a1f2b',INK,4);c.save();c.clip();c.fillStyle='#fff';c.fillRect(-20,26,40,10);c.restore()}
 c.beginPath();c.moveTo(-48,-32);c.quadraticCurveTo(-46,-78,0,-80);c.quadraticCurveTo(46,-78,48,-32);c.closePath();P('#2176ae');box(-54,-42,108,15,7,'#17587f');circ(0,-58,12,'#ffd43b',INK,4);
 if(strain>.3)[-1,1].forEach(s=>{const q=(t*1.6+(s+1)*.25)%1;ell(s*(58+q*26),-30+q*q*50,5,8,'#9be1ff',INK,3)})
}
// braco 2 segmentos: ombro -> mao
function arm(sx,sy,hx,hy,bend,flex,sk,hand=true){const U=66,F=62,dx=hx-sx,dy=hy-sy,d=Math.min(U+F-1,Math.hypot(dx,dy)),a=Math.atan2(dy,dx),q=Math.acos(cl((U*U+d*d-F*F)/(2*U*d),-1,1))*bend,ex=sx+C(a+q)*U,ey=sy+S(a+q)*U,rx=sx+C(a)*d,ry=sy+S(a)*d;
 const seg=(w,col)=>{line([[sx,sy],[ex,ey]],w+8,col);line([[ex,ey],[rx,ry]],w-2,col)};seg(40,INK);
 const ua=Math.atan2(ey-sy,ex-sx),nx=-S(ua)*bend*-1,ny=C(ua)*bend*-1;ell((sx+ex)/2+nx*7,(sy+ey)/2+ny*7,31,22+flex*11,sk,INK,5,ua);
 seg(30,sk);ell((sx+ex)/2+nx*6,(sy+ey)/2+ny*6,27,19+flex*10,sk,null,0,ua);
 const fa=Math.atan2(ry-ey,rx-ex);c.beginPath();c.arc((sx+ex)/2+nx*2,(sy+ey)/2+ny*2,15+flex*7,ua+(nx*C(ua+1.57)+ny*S(ua+1.57)>0?.5:-2.6),ua+(nx*C(ua+1.57)+ny*S(ua+1.57)>0?2.6:-.5));P(null,'rgba(120,50,30,.45)',4);
 line([[rx-C(fa)*14,ry-S(fa)*14],[rx-C(fa)*8,ry-S(fa)*8]],34,INK);line([[rx-C(fa)*14,ry-S(fa)*14],[rx-C(fa)*8,ry-S(fa)*8]],25,'#ffd43b');
 if(hand){circ(rx,ry,18,sk);line([[rx+C(fa)*4-S(fa)*6,ry+S(fa)*4+C(fa)*6],[rx+C(fa)*14-S(fa)*5,ry+S(fa)*14+C(fa)*5]],3);line([[rx+C(fa)*4+S(fa)*4,ry+S(fa)*4-C(fa)*4],[rx+C(fa)*15+S(fa)*3,ry+S(fa)*15-C(fa)*3]],3)}}
// corpo inteiro; origem = chao. o: m,lh,rh(maos rel. quadril),lean,flex,strain,legs
function hero(x,y,k,o,t){at(x,y,()=>{ell(0,4,84,12,'rgba(40,10,30,.28)',null);
 const st=o.st||34,hx=o.hx||0,hy=-104+(o.dip||0);
 [-1,1].forEach(s=>{const fx=s*st,kx=hx*.5+s*(st*.75+6),ky=-54;line([[hx+s*19,hy],[kx,ky],[fx,-16]],46,INK);line([[hx+s*19,hy],[kx,ky],[fx,-16]],36,'#31528f');box(fx-24+s*6,-24,48,25,10,'#8a4b24');box(fx-24+s*6,-7,48,9,4,'#4a2512',INK,4)});
 c.save();c.translate(hx,hy);c.rotate(o.lean||0);const br=S(t*4)*2,sk=o.strain?`rgb(${233+o.strain*12|0},${168-o.strain*58|0},${120-o.strain*30|0})`:'#e9a878';
 if(o.back)o.back();
 c.beginPath();c.moveTo(-36,14);c.quadraticCurveTo(-42,-40,-78,-98+br);c.quadraticCurveTo(-76,-136,-34,-138+br);c.lineTo(34,-138+br);c.quadraticCurveTo(76,-136,78,-98+br);c.quadraticCurveTo(42,-40,36,14);c.closePath();P('#f4f6fb');
 c.save();c.clip();c.fillStyle='#e63946';for(let i=0;i<5;i++)c.fillRect(-100,-112+i*28,200,12);c.fillStyle=sk;c.beginPath();c.ellipse(0,-144+br,36,30,0,0,7);c.fill();c.restore();
 c.beginPath();c.moveTo(-36,14);c.quadraticCurveTo(-42,-40,-78,-98+br);c.quadraticCurveTo(-76,-136,-34,-138+br);c.lineTo(34,-138+br);c.quadraticCurveTo(76,-136,78,-98+br);c.quadraticCurveTo(42,-40,36,14);c.closePath();P(null);
 c.beginPath();c.moveTo(-52,-82);c.quadraticCurveTo(-26,-62,0,-82);c.quadraticCurveTo(26,-62,52,-82);P(null,'rgba(26,28,44,.55)',4);
 box(-38,2,76,16,5,'#6b3a1c');box(-12,0,24,20,4,'#ffd43b',INK,4);
 box(-20,-160+br,40,30,10,sk);
 const A=()=>{arm(-68,-112+br,o.lh[0],o.lh[1],o.lb||1,o.flex||0,sk);arm(68,-112+br,o.rh[0],o.rh[1],o.rb||-1,o.flex||0,sk)};
 if(!o.front)A();at((o.headx||0),-204+br,()=>face(o.m,t,o.strain||0),1.02,o.tilt||0);if(o.mid)o.mid();if(o.front)A();if(o.post)o.post();c.restore()},k)}
function duck(x,y,k,t){at(x,y,()=>{const b=S(t*9)*2;ell(0,2,36,7,'rgba(0,0,0,.25)',null);ell(-10,-5,9,5,'#ff9f1c',INK,4);ell(12,-5,9,5,'#ff9f1c',INK,4);ell(0,-27,33,24,'#ffe14d');ell(-12,-27,15,10,'#ffc933',INK,4,S(t*9)*.25);circ(13,-60+b,23,'#ffe14d');line([[8,-83+b],[4,-92+b]],4);line([[13,-83+b],[15,-93+b]],4);circ(8,-64+b,7,INK,null);circ(10,-67+b,2.6,'#fff',null);circ(26,-64+b,6,INK,null);circ(28,-67+b,2.3,'#fff',null);ell(20,-53+b,11,S(t*7)>.4?8:5,'#ff9f1c',INK,4)},k)}
function bar(T){box(26,44,W-52,10,5,'rgba(26,28,44,.35)',null);box(26,44,Math.max(10,(W-52)*T/DUR),10,5,'#ffd43b',null)}
function count(T){const left=Math.max(0,8-Math.floor(T)),fr=T%1,k=1+.22*Math.pow(1-fr,4),hot=left<=3;at(W-82,310,()=>{circ(0,0,50,hot?'#e63946':'#fff',INK,6);c.beginPath();c.arc(0,0,39,-1.57,-1.57+6.283*(1-cl(T/8)));P(null,hot?'#ffd43b':'#e63946',7);txt(''+left,0,18,50,hot?'#fff':INK,null)},k)}

const CL=720; // nivel da pista
function cliff(x0,x1,side){poly([[x0,CL],[x1,CL],[side>0?x1-26:x1,CL+90],[side>0?x1-10:x1,CL+190],[side>0?x1-46:x1,H+260],[side>0?x0:x0+44,H+260],[side>0?x0:x0+12,CL+170],[side>0?x0:x0+30,CL+80]],'#a24a3d');c.fillStyle='#6b6f86';c.fillRect(x0,CL,x1-x0,20);line([[x0,CL],[x1,CL]],6);line([[x0,CL+20],[x1,CL+20]],4);
 for(let x=Math.ceil(x0/90)*90;x<x1-40;x+=90){line([[x+20,CL+60+rnd(x)*60],[x+62,CL+66+rnd(x)*60]],4,'#7d3430');line([[x,CL+140+rnd(x+3)*60],[x+38,CL+144+rnd(x+3)*60]],4,'#7d3430')}}
const B0=700,B1=1360;
function bridge(T){const n=15,w=(B1-B0)/n;for(let i=0;i<n;i++){const fall=6.2+i*.135,dt=T-fall,x=B0+i*w;let y=CL,r=0;if(dt<0){if(T>5)y+=S(T*40+i)*1.8}else{y+=700*dt*dt;r=dt*(rnd(i)-.5)*7}if(y<H+80)at(x+w/2,y+9,()=>{box(-w/2+1,-9,w-2,18,3,'#b9773f',INK,4);if(i%3==1)line([[0,-9],[0,-48]],7,INK),line([[0,-9],[0,-48]],3,'#e0b27a')},1,r)}
 const L=x=>CL-46+S((x-B0)/(B1-B0)*Math.PI)*8;const cut=B0+Math.max(0,(T-6.2)/.135)*w;if(cut<B1){c.beginPath();for(let x=Math.max(B0,cut);x<=B1;x+=10)c.lineTo(x,L(x));P(null,'#5a2e1a',4)}}

function frame(T){c.setTransform(2,0,0,2,0,0);c.save();let sh=0;
 if(T<3.0){ // pista, gancho
  const v=620,cam=T*v;const z=1+.05*ez(T/3);c.translate(W/2,H*.6);c.scale(z,z);c.translate(-W/2,-H*.6+S(T*37)*1.5);sky(cam);
  c.fillStyle='#b85a45';c.fillRect(-60,CL+24,W+120,400);c.fillStyle='#5d6178';c.fillRect(-60,CL-26,W+120,74);line([[-60,CL-26],[W+60,CL-26]],6);line([[-60,CL+48],[W+60,CL+48]],6);
  for(let i=0;i<7;i++){const x=((i*120-cam)%840+840)%840-120;box(x,CL+8,62,9,3,'#ffe9a8',null)}
  for(let i=0;i<6;i++){const x=((i*170-cam*1.25)%1020+1020)%1020-160;const y=CL+110+rnd(i)*80;ell(x,y,30,16,'#8e4034');}
  const sx=((900-cam)%1500+1500)%1500-200;if(T<2.4)at(sx,CL-26,()=>{box(-5,-92,10,92,2,'#cfd5e3',INK,4);at(0,-128,()=>{box(-40,-40,80,80,10,'#ffd43b');txt('!',0,23,62,INK,null)},1,Math.PI/4*0)},1.15);
  const tx=lerp(150,285,ez(T/3));for(let i=0;i<9;i++){const q=(T*2.2+i/9)%1;puff(tx-190-q*150,CL-8-q*46+rnd(i)*20,10+q*30,.75*(1-q))}
  truck(tx,CL+16,S(T*21)*.012,T*18,T,T>.6,1.02,S(T*30)*3);
  for(let i=0;i<7;i++){const q=(T*3+rnd(i))%1;line([[W-q*760,430+i*42],[W-q*760+110,430+i*42]],4,'rgba(255,255,255,.55)')}
 }else if(T<5.4){ // cabine
  const u=T-3;c.translate(S(T*43)*3,S(T*51)*3);const z=1+.1*ez(u/2.4);c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);
  c.fillStyle='#742636';c.fillRect(-60,-60,W+120,H+120);box(28,230,W-56,330,44,'#ffb36b',INK,9);c.save();c.beginPath();c.roundRect(32,234,W-64,322,40);c.clip();c.fillStyle='#8c4370';for(let i=0;i<7;i++){const x=((i*130-T*900)%910+910)%910-140;poly([[x-20,560],[x+20,440-rnd(i)*60],[x+80,430-rnd(i)*50],[x+130,560]],'#8c4370',null)}for(let i=0;i<6;i++){const q=(T*3+rnd(i+4))%1;line([[W-q*760,270+i*44],[W-q*760+120,270+i*44]],5,'rgba(255,255,255,.6)')}c.restore();box(28,230,W-56,330,44,null,INK,9);
  const m=u<.75?'susto':'bravo',g=ez((u-.7)/.3);
  const hx=250,hy=770,wh=S(T*11)*.12;c.save();c.translate(hx,hy);c.scale(1.5,1.5);c.translate(0,104);
  hero(0,0,1,{m,lh:[-62,-28+S(T*11)*8],rh:[62,-28-S(T*11)*8],lb:1,rb:-1,flex:.3+g*.7,front:true,tilt:S(T*9)*.04,mid:()=>at(0,-22,()=>{c.beginPath();c.ellipse(0,0,70,56,0,0,7);P(null,INK,24);P(null,'#3b3f58',14);line([[-60,0],[60,0]],18);line([[-60,0],[60,0]],9,'#3b3f58');circ(0,0,17,'#ffd43b')},1,wh)},T);c.restore();
  c.fillStyle='#4a1826';c.fillRect(-60,845,W+120,200);line([[-60,845],[W+60,845]],8);
  const sp=lerp(60,140,ez((u-.5)/1.3));at(432,800,()=>{circ(0,0,82,'#fff',INK,8);for(let i=0;i<9;i++){const a=2.5+i*.53;line([[C(a)*60,S(a)*60],[C(a)*70,S(a)*70]],5,i>6?'#e63946':INK)}const a=2.5+(sp-20)/140*4.24+S(T*60)*.02;line([[0,0],[C(a)*54,S(a)*54]],8,'#e63946');circ(0,0,9,INK,null);txt(Math.round(sp)+'',0,50,32,INK,null);txt('km/h',0,68,14,INK,null)},pop((u-.35)/.45))
 }else if(T<15.0){ // ponte e resgate
  // posicao do caminhao
  let x,y=CL,r=0,wa;const J0=7.0,J1=8.5,XJ=1130,XE=1452;
  if(T<J0){x=lerp(430,XJ,(T-5.4)/(J0-5.4));wa=x/27}else if(T<J1){const q=(T-J0)/(J1-J0);x=lerp(XJ,XE,q);y=CL-4*170*q*(1-q)-0*q;r=lerp(-.16,-.2,q)+S(q*3.14)*-.06;wa=x/27*1.4}
  else{x=XE;const q=T-J1;r=-.36+(.16)*Math.exp(-q*5)+S(q*9)*.05*Math.exp(-q*1.2)+S(T*5)*.012;wa=60+q}
  // pivo na borda
  const pull=T>10.6?(.12*ez((T-10.6)/.5)-.12*ez((T-11.3)/.3)+.0):0, big=ez((T-12.4)/1.3);
  let drag=0;if(T>J1){drag=pull*120+big*205;r=lerp(r,0,ez((T-12.5)/.9))}
  const slow=T>J0&&T<J1;sh=(T>J1&&T<J1+.4)?S(T*95)*11*(1-(T-J1)/.4):(T>13.6&&T<13.9?S(T*95)*6:0);
  const cam=T<J1?x-215:lerp(XE-215,1268,ez((T-8.9)/.7))+big*130;
  let z=T<J0?.92:T<J1?.98:lerp(.98,.8,ez((T-8.9)/.7));c.translate(W/2+sh,CL-60);c.scale(z,z);c.translate(-W/2,-(CL-60)+(slow?S((T-J0)/(J1-J0)*3.14)*40:0));
  sky(cam);c.save();c.translate(-cam,0);
  
  cliff(-200,B0,1);cliff(B1,2600,-1);bridge(T);
  if(T<J0)for(let i=0;i<8;i++){const q=(T*2.4+i/8)%1;puff(x-190-q*120,CL-8-q*36,9+q*22,.7*(1-q))}
  if(T>J1&&T<J1+.8){const q=(T-J1)/.8;for(let i=0;i<10;i++)puff(XE+130+(i-5)*26*(1+q),CL-10-q*50*rnd(i),16+q*26,.85*(1-q))}
  if(T<J1)truck(x,y,r,wa,T,true,.95);
  else{ // gira em torno da borda do penhasco
   const tilt=Math.abs(r)>.02, ex=B1+10;c.save();c.translate(ex,CL);c.rotate(r);const lx=XE+drag-ex;if(T<9.4)truck(lx,0,0,wa,T,true,.95);else truck(lx,0,0,wa+drag/27,T,true,.95,0,false);
   c.restore();
   if(T>8.7&&T<13.4)for(let i=0;i<5;i++){const q=(T*1.1+i/5)%1;at(B1+6+rnd(i)*26,CL+30+q*q*300,()=>poly([[-7,-5],[6,-8],[9,5],[-4,8]],'#a24a3d',INK,3),1,q*5)}
   // corda e heroi
   if(T>9.4){const u=T-9.4,run=ez(u/.6),hx=lerp(B1+255,B1+372,run)+pull*70+big*118,str=T<10.5?0:T<13.7?cl(.45+.55*ez((T-11.6)/.9)):Math.max(0,1-(T-13.7)*2),win=ez((T-13.95)/.3);
    const fx=ex+C(r)*(lx+200),fy=CL+S(r)*(lx+200)-50*C(r);const lean=win>0?lerp(.42,0,win):lerp(0,.36,ez((u-.5)/.4))+S(T*38)*.012*str+big*.06;
    const pose={m:win>.5?'feliz':T<10.4?'bravo':'forca',lean,st:48,hx:win>0?0:10,dip:win?0:16,strain:str*(1-win),flex:win?1:.35+.65*str,tilt:-lean*.5+S(T*40)*.02*str,front:win<=0};
    if(win>0){pose.lh=[-104+ -10*win,-190+S(T*10)*5];pose.rh=[114,-190-S(T*10)*5];pose.lb=-1;pose.rb=1}
    else{pose.lh=[-104,-66];pose.rh=[-40,-62];pose.lb=-1;pose.rb=1}
    const K=.86;const hw=(px,py)=>{const a=lean,qx=px*C(a)-py*S(a)+(pose.hx),qy=px*S(a)+py*C(a)-104+(pose.dip||0);return[hx+qx*K,CL+2+qy*K]};
    if(win<=0&&u>.15){const h=hw(-104,-66);const sag=(1-cl((u-.3)/.7))*40;const rope=w=>{c.beginPath();c.moveTo(fx,fy);c.quadraticCurveTo((fx+h[0])/2,(fy+h[1])/2+sag+S(T*60)*2*str,h[0],h[1])};rope();P(null,INK,15);rope();P(null,'#e0b27a',8)}
    if(win<=0)pose.mid=()=>{line([[-104,-66],[-40,-62],[30,-20]],15);line([[-104,-66],[-40,-62],[30,-20]],8,'#e0b27a')};
    hero(hx,CL+2,K,pose,T);
    if(str>.8&&win<=0)for(let i=0;i<6;i++){const a=-2.8+i*.5,rr=178+S(T*30+i)*8;line([[hx+60+C(a)*rr,CL-210+S(a)*rr*.75],[hx+60+C(a)*(rr+30),CL-210+S(a)*(rr+30)*.75]],7,'#fff')}
   }}
  c.restore();
  if(T>10.2&&T<13.6)at(120,392,()=>{const s=S(T*20)*.03;c.rotate(s);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-50,-42],[50,-42],[72,48],[-72,48]],'#3b3f58',INK,6);txt('12 t',0,20,44,'#ffd43b',null)},pop((T-10.2)/.45))
 }else{ // revelacao
  const u=T-15;sky(300);c.fillStyle='#b85a45';c.fillRect(-60,CL+20,W+120,400);c.fillStyle='#5d6178';c.fillRect(-60,CL-40,W+120,130);line([[-60,CL-40],[W+60,CL-40]],6);line([[-60,CL+90],[W+60,CL+90]],6);
  const z=1+.14*ez((u-1.25)/.5)-.14*ez((u-2.9)/.35);c.translate(205,600);c.scale(z,z);c.translate(-205,-600);
  const tx=190,ty=CL+20,o=ez((u-.75)/.35);
  [-84,84].forEach(s=>box(tx+s-22,ty-38,44,44,10,'#2b2d42'));box(tx-134,ty-330,268,300,12,'#e9edf5');box(tx-118,ty-314,236,268,6,'#3a2437');
  if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-312,232,264);c.clip();c.fillStyle='#55344c';c.fillRect(tx-116,ty-92,232,60);for(let i=0;i<12;i++){c.save();c.translate(tx,ty-120);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.28)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
   box(tx-64,ty-78,128,26,12,'#e63946');if(u<3.2){const dk=pop((u-1.0)/.5);duck(tx,ty-76-Math.abs(S(u*6))*(u>1.6?12:0),1.12*dk,u)}c.restore()}
  const dw=118*(1-o)+.001;[-1,1].forEach(s=>{const e=tx+s*118;const w=o<1?s*-118*C(o*2.5):s*95;const X=e,Y=e+w;poly([[X,ty-314],[Y,ty-314-Math.abs(S(o*2.5))*14],[Y,ty-46+Math.abs(S(o*2.5))*14],[X,ty-46]],'#f4f6fb');if(o<.5)line([[Y-s*-16,ty-200],[Y-s*-16,ty-160]],8,'#9aa3b8')});
  box(tx-140,ty-50,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-47,26,12,4,'#e63946',INK,4));
  const hold=u>3.2;const pose=hold?{m:'amor',lh:[-30,-22],rh:[32,-22],lb:1,rb:-1,flex:.8,front:true,tilt:S(u*5)*.08,lean:S(u*5)*.04,post:()=>duck(0,-36,.95,u)}:u<.8?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08,lb:1,rb:-1}:u<1.5?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4,lb:1,rb:-1}:{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07};
  if(u>1.5)for(let i=0;i<7;i++){const q=(u*.55+i/7)%1,X=(hold?330:400)+(rnd(i)-.5)*260+S(u*3+i)*12,Y=600-q*260;c.globalAlpha=cl((1-q)*2);at(X,Y,()=>{c.beginPath();c.moveTo(0,12);c.bezierCurveTo(-26,-8,-12,-26,0,-10);c.bezierCurveTo(12,-26,26,-8,0,12);P('#ff5d73',INK,4)},.7+rnd(i+5)*.6);c.globalAlpha=1}
  hero(hold?lerp(400,330,ez((u-3.2)/.3)):410,CL+64,hold?1.12:.94,pose,T);
 }
 c.restore();
 if(T<8.5&&T>.0)count(T);
 if(T<3)cap(['A ponte vai cair','em 8 segundos!'],T<.02?1:pop((T+.12)/.4));
 else if(T<5.4)cap(['Frear?','Nem pensar!'],pop((T-3)/.4));
 else if(T<7.0)cap(['Segura que','ela tá caindo!'],pop((T-5.4)/.4));
 else if(T>8.75&&T<10.2)cap(['Quase!','Vai cair tudo!'],pop((T-8.75)/.4));
 else if(T>=10.2&&T<13.7)cap(['12 toneladas.','Só no braço!'],pop((T-10.2)/.4));
 else if(T>=13.9&&T<15)cap(['CONSEGUIU!'],pop((T-13.9)/.4));
 else if(T>=15&&T<16.1)cap(['Tudo isso pra','salvar a carga...'],pop((T-15)/.4));
 else if(T>=16.1&&T<18.3)cap(['Um patinho!'],pop((T-16.1)/.4));
 else if(T>=18.3)cap(['Qual vai ser a','próxima carga?'],pop((T-18.3)/.4));
 bar(T);
 for(const q of [3,5.4,15])if(T>=q&&T<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(T-q)/.1)})`;c.fillRect(0,0,W,H)}
}
(async()=>{const a=process.argv;if(a[2]=='stills'){const ts=a[3].split(',').map(Number),w=270,h=480,n=Math.ceil(ts.length/2);const s=createCanvas(w*n,h*2),q=s.getContext('2d');ts.forEach((t,i)=>{frame(t);q.drawImage(cv,(i%n)*w,Math.floor(i/n)*h,w,h)});fs.writeFileSync(a[4],s.toBuffer('image/jpeg',88));return}
 const f0=+a[2],f1=+a[3],ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',a[4]],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){frame(f/FPS);if(!ff.stdin.write(Buffer.from(cv.data())))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))})();
