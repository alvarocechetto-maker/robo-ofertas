const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');const {spawn}=require('child_process');
GlobalFonts.registerFromPath(__dirname+'/Poppins-Bold.ttf','Pop');
const W=540,H=960,FPS=30,DUR=+(process.env.DUR||31),INK='#1a1c2c';const cv=createCanvas(W*2,H*2),c=cv.getContext('2d');c.scale(2,2);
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

let PAL=['#ffb36b','#ff9a62','#f77f5e','#c9607a','#8c4370','#ffe3c4'],BGX=null;
function sky(cam){c.fillStyle=PAL[0];c.fillRect(-250,-250,W+500,H+500);c.fillStyle=PAL[1];c.fillRect(-250,-250,W+500,450);c.fillStyle=PAL[2];c.fillRect(-250,-250,W+500,320);
 if(BGX)BGX();else{circ(390,410,74,'#fff0b0',null);circ(390,410,92,'rgba(255,240,176,.35)',null)}
 for(let i=0;i<5;i++){const x=((i*190-cam*.06)%950+950)%950-150,y=270+rnd(i)*120;c.fillStyle=PAL[5];c.beginPath();c.ellipse(x,y,58,17,0,0,7);c.ellipse(x+22,y-14,30,20,0,0,7);c.ellipse(x-18,y-9,24,15,0,0,7);c.fill()}
 for(const [f,yy,col,n] of [[.12,600,PAL[3],250],[.28,670,PAL[4],210]]){const o=cam*f,b=Math.floor(o/n)-1;for(let i=b-1;i<b+6;i++){const x=i*n-o,h=130+rnd(i+n)*110;poly([[x-60,1250],[x-10,yy-h*.6],[x+28,yy-h],[x+n*.45,yy-h*.94],[x+n*.62,yy-h*.45],[x+n+60,1250]],col,null)}}}
function wheel(x,y,r,a){circ(x,y,r,'#2b2d42');circ(x,y,r*.52,'#dfe4ee',INK,4);for(let i=0;i<5;i++){const t=a+i*1.2566;circ(x+C(t)*r*.3,y+S(t)*r*.3,2.6,INK,null)}}
// origem: chao, centro do caminhao; frente p/ direita
let INSC=false;
function truck(x,y,rot,wa,t,mood,k=1,bob=0,drv=true){at(x,y,()=>{
 box(-205,-52,390,18,5,'#3b3f58');
 c.save();c.translate(0,bob);
 box(-212,-196,262,146,12,'#f4f6fb');c.save();c.beginPath();c.roundRect(-209,-193,256,140,10);c.clip();c.fillStyle='#e63946';c.fillRect(-212,-110,270,22);c.fillStyle='#ffd43b';c.fillRect(-212,-88,270,10);c.fillStyle='rgba(26,28,44,.10)';c.fillRect(-212,-72,270,30);c.restore();
 at(-82,-146,()=>{if(INSC){txt('INSCREVA-SE',0,10,33,'#e63946',null);txt('NO CANAL!',0,55,21,'#fff',INK,6)}else txt('FRÁGIL',0,14,38,'#e63946',null);txt('TONELADA TRANSPORTES',0,90,16,INK,null)});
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
 const L=s=>s<0?(o.lf||0):(o.rf||0),st=o.st||34,hx=o.hx||0,hy=-104+(o.dip||0);
 [-1,1].forEach(s=>{const fx=s*st,kx=hx*.5+s*(st*.75+6),ky=-54;line([[hx+s*19,hy],[kx,ky],[fx,-16-L(s)]],46,INK);line([[hx+s*19,hy],[kx,ky],[fx,-16-L(s)]],36,'#31528f');box(fx-24+s*6,-24-L(s),48,25,10,'#8a4b24');box(fx-24+s*6,-7-L(s),48,9,4,'#4a2512',INK,4)});
 c.save();c.translate(hx,hy);c.rotate(o.lean||0);const br=S(t*4)*2,sk=o.strain?`rgb(${233+o.strain*12|0},${168-o.strain*58|0},${120-o.strain*30|0})`:'#e9a878';
 if(o.back)o.back();
 c.beginPath();c.moveTo(-36,14);c.quadraticCurveTo(-42,-40,-78,-98+br);c.quadraticCurveTo(-76,-136,-34,-138+br);c.lineTo(34,-138+br);c.quadraticCurveTo(76,-136,78,-98+br);c.quadraticCurveTo(42,-40,36,14);c.closePath();P('#f4f6fb');
 c.save();c.clip();c.fillStyle='#e63946';for(let i=0;i<5;i++)c.fillRect(-100,-112+i*28,200,12);c.fillStyle=sk;c.beginPath();c.ellipse(0,-144+br,36,30,0,0,7);c.fill();c.restore();
 c.beginPath();c.moveTo(-36,14);c.quadraticCurveTo(-42,-40,-78,-98+br);c.quadraticCurveTo(-76,-136,-34,-138+br);c.lineTo(34,-138+br);c.quadraticCurveTo(76,-136,78,-98+br);c.quadraticCurveTo(42,-40,36,14);c.closePath();P(null);
 c.beginPath();c.moveTo(-52,-82);c.quadraticCurveTo(-26,-62,0,-82);c.quadraticCurveTo(26,-62,52,-82);P(null,'rgba(26,28,44,.55)',4);
 box(-38,2,76,16,5,'#6b3a1c');box(-12,0,24,20,4,'#ffd43b',INK,4);
 box(-20,-160+br,40,30,10,sk);
 const A=()=>{arm(-68,-112+br,o.lh[0],o.lh[1],o.lb||1,o.flex||0,sk);arm(68,-112+br,o.rh[0],o.rh[1],o.rb||-1,o.flex||0,sk)};
 if(!o.front)A();at((o.headx||0),-204+br+(o.heady||0),()=>face(o.m,t,o.strain||0),1.02,o.tilt||0);if(o.mid)o.mid();if(o.front)A();if(o.post)o.post();c.restore()},k)}
function duck(x,y,k,t){at(x,y,()=>{const b=S(t*9)*2;ell(0,2,36,7,'rgba(0,0,0,.25)',null);ell(-10,-5,9,5,'#ff9f1c',INK,4);ell(12,-5,9,5,'#ff9f1c',INK,4);ell(0,-27,33,24,'#ffe14d');ell(-12,-27,15,10,'#ffc933',INK,4,S(t*9)*.25);circ(13,-60+b,23,'#ffe14d');line([[8,-83+b],[4,-92+b]],4);line([[13,-83+b],[15,-93+b]],4);circ(8,-64+b,7,INK,null);circ(10,-67+b,2.6,'#fff',null);circ(26,-64+b,6,INK,null);circ(28,-67+b,2.3,'#fff',null);ell(20,-53+b,11,S(t*7)>.4?8:5,'#ff9f1c',INK,4)},k)}
function bar(T){box(26,44,W-52,10,5,'rgba(26,28,44,.35)',null);box(26,44,Math.max(10,(W-52)*T/DUR),10,5,'#ffd43b',null)}
function count(T){const left=Math.max(0,8-Math.floor(T)),fr=T%1,k=1+.22*Math.pow(1-fr,4),hot=left<=3;at(W-82,310,()=>{circ(0,0,50,hot?'#e63946':'#fff',INK,6);c.beginPath();c.arc(0,0,39,-1.57,-1.57+6.283*(1-cl(T/8)));P(null,hot?'#ffd43b':'#e63946',7);txt(''+left,0,18,50,hot?'#fff':INK,null)},k)}

const CL=720; // nivel da pista
function cliff(x0,x1,side){poly([[x0,CL],[x1,CL],[side>0?x1-26:x1,CL+90],[side>0?x1-10:x1,CL+190],[side>0?x1-46:x1,H+260],[side>0?x0:x0+44,H+260],[side>0?x0:x0+12,CL+170],[side>0?x0:x0+30,CL+80]],'#a24a3d');c.fillStyle='#6b6f86';c.fillRect(x0,CL,x1-x0,20);line([[x0,CL],[x1,CL]],6);line([[x0,CL+20],[x1,CL+20]],4);
 for(let x=Math.ceil(x0/90)*90;x<x1-40;x+=90){line([[x+20,CL+60+rnd(x)*60],[x+62,CL+66+rnd(x)*60]],4,'#7d3430');line([[x,CL+140+rnd(x+3)*60],[x+38,CL+144+rnd(x+3)*60]],4,'#7d3430')}}
function boulder(x,y,R,a,crack){at(x,y,()=>{c.beginPath();for(let i=0;i<14;i++){const t=i/14*6.283,r=R*(.93+rnd(i+40)*.12);c.lineTo(C(t)*r,S(t)*r)}c.closePath();P('#8d6a6a',INK,7);c.save();c.clip();circ(R*.28,R*.3,R*.95,'rgba(60,30,50,.22)',null);[[-.4,-.35,.2],[.35,-.45,.14],[.1,.25,.24],[-.5,.35,.12],[.6,.2,.11]].forEach(q=>ell(q[0]*R,q[1]*R,q[2]*R,q[2]*R*.8,'#6f5056',INK,4));c.restore();
 if(crack)for(let i=0;i<7;i++){const t=i*.9;line([[0,0],[C(t)*R*.4,S(t)*R*.4],[C(t+.25)*R*.65,S(t+.25)*R*.65],[C(t+.05)*R*.93,S(t+.05)*R*.93]],7,'#ffe9a8')}},1,a)}
let TT=0;
function lava(x0,x1,y,T,front){c.beginPath();c.moveTo(x0,H+260);for(let x=x0;x<=x1;x+=12)c.lineTo(x,y+S(x*.035+T*4)*7+S(x*.013-T*2)*6);if(front){c.quadraticCurveTo(x1+55,y+10,x1+48,y+70);c.quadraticCurveTo(x1+75,CL+8,x1+62,CL+16);c.lineTo(x1,CL+16)}c.lineTo(x1,front?CL+16:H+260);if(front)c.lineTo(x0,CL+16);c.closePath();P('#ff5a1f');c.save();c.clip();for(let i=0;i<30;i++){const X=x0+((rnd(i)*(x1-x0)+T*60)%(x1-x0)),Y=y+26+rnd(i+9)*(front?70:170);ell(X,Y,34,7,i%3?'#ffa32b':'#ffd43b',null)}c.restore();
 for(let i=0;i<6;i++){const q=(T*1.3+i/6)%1;circ(x0+rnd(i+20)*(x1-x0),y-q*46,9*(1-q)+2,'#ffb52e',INK,3)}}
// ===== pecas do episodio 2 (reutilizaveis) =====
const PS=['#a9dfd2','#72bcc2','#3c7f9c','#3f7391','#2a4d70','#d9efe8'],P0=PAL.slice(),WL=CL-34;
const STORM=()=>{const T=TT;for(let i=0;i<7;i++){const x=((i*120-T*20)%840+840)%840-130;ell(x,205+rnd(i)*34,92,36,'#2b5672',null);ell(x+50,190+rnd(i+2)*30,70,30,'#336580',null)}
 const f=(T*.55)%1;if(f<.07){poly([[410,225],[372,318],[402,318],[376,400],[446,296],[412,296],[440,225]],'#fff6b0',INK,4)}};
function rain(T){for(let i=0;i<34;i++){const q=(T*2.1+rnd(i))%1,x=rnd(i+50)*(W+200)-20-q*90,y=-40+q*(H+80);line([[x,y],[x-7,y+34]],3,'rgba(225,245,250,.45)')}}
// agua: superficie com espuma
function sea(x0,x1,y,T,sp=1,a=.8,col='31,111,139',bot=H+400){const f=x=>y+S(x*.022+T*5*sp)*7+S(x*.051-T*3)*4;c.beginPath();c.moveTo(x0,bot);for(let x=x0;x<=x1;x+=12)c.lineTo(x,f(x));c.lineTo(x1,bot);c.closePath();P(`rgba(${col},${a})`,null);
 c.beginPath();for(let x=x0;x<=x1;x+=12)c.lineTo(x,f(x));P(null,INK,10);c.beginPath();for(let x=x0;x<=x1;x+=12)c.lineTo(x,f(x)+3);P(null,'#eafaf7',6)}
function ripples(x0,w,y0,T,v){for(let i=0;i<16;i++){const x=x0+(((rnd(i)*w-T*v)%w)+w)%w,y=y0+rnd(i+8)*230;line([[x,y],[x+34+rnd(i+3)*40,y]],5,'rgba(190,235,235,.45)')}}
function splash(x,y,d,n=14,k=1){if(d<0||d>1)return;for(let i=0;i<n;i++){const a=-2.75+i/(n-1)*2.36,s=(260+rnd(i+x)*300)*k;circ(x+C(a)*s*d,y+S(a)*s*d+620*k*d*d,(11-8*d)*(.7+rnd(i)*.8)*Math.sqrt(k),i%3?'#d8f3f2':'#8fd3da',INK,3)}}
function fin(x,y,k,T){at(x,y+S(T*6)*3,()=>{c.beginPath();c.moveTo(-40,12);c.quadraticCurveTo(-14,-58,24,-66);c.quadraticCurveTo(14,-26,34,12);c.closePath();P('#5b7c99',INK,5/k+1);line([[-64,14],[-34,9],[30,9],[58,14]],6/k,'#eafaf7')},k)}
// tubarao de lado, frente p/ direita. m: bravo,susto,feliz,bebe ; o=boca 0..1
function shark(x,y,k,r,m,o,T,flip=1,g={}){at(x,y,()=>{c.scale(flip,1);let lw=(g.lw||5)/k*Math.min(1,k+.15),col=g.col||'#6d90ad',w=S(T*10)*9,jw=o>.05?.12+o*.8:-.03,cx=40,cy=12,jx=cx+C(jw)*52,jy=cy+S(jw)*52,up=-o*.22,ux=cx+C(up-.12)*66,uy=cy+S(up-.12)*66-4;if(g.big){jx=ux-2;jy=uy+3}
 // cauda
 c.beginPath();c.moveTo(-84,-8);c.quadraticCurveTo(-112,-14+w*.4,-142,-52+w);c.quadraticCurveTo(-126,-6+w,-138,36+w);c.quadraticCurveTo(-112,12+w*.4,-84,10);c.closePath();P(col,INK,lw);
 // dorsal
 c.beginPath();c.moveTo(-34,-36);c.quadraticCurveTo(-24,-74,4,-84);c.quadraticCurveTo(0,-56,20,-38);c.closePath();P(col,INK,lw);
 if(o>.05){poly([[cx-16,cy-12],[ux,uy],[jx,jy],[cx-10,cy+16]],'#8c2136',null);c.save();c.beginPath();c.moveTo(cx-12,cy);c.lineTo(ux,uy);c.lineTo(jx,jy);c.closePath();c.clip();ell(cx+26,cy+22*o+6,24,10,'#ff7f93',null,0,jw*.6);c.restore()}
 const body=()=>{c.beginPath();c.moveTo(-92,-8);c.bezierCurveTo(-50,-50,34,-64,ux-6,uy-18);c.quadraticCurveTo(ux+12,uy-8,ux,uy+2);c.lineTo(cx,cy);c.lineTo(jx,jy);c.quadraticCurveTo(jx-4,jy+14,jx-24,jy+12);c.quadraticCurveTo(-10,52,-92,10);c.closePath()};
 body();P(col,null);c.save();body();c.clip();c.fillStyle='#f1f7f8';c.beginPath();c.moveTo(-100,14);c.quadraticCurveTo(-20,16,cx,cy);c.lineTo(jx+20,jy-2);c.lineTo(jx+20,90);c.lineTo(-100,90);c.fill();c.restore();body();P(null,INK,lw);
 if(o>.05){const t=(ax,ay,bx,by,s,n)=>{for(let i=0;i<n;i++){const a=(i+.15)/n,b=(i+.95)/n,mx=lerp(ax,bx,(a+b)/2),my=lerp(ay,by,(a+b)/2)+s;poly([[lerp(ax,bx,a),lerp(ay,by,a)],[lerp(ax,bx,b),lerp(ay,by,b)],[mx,my]],'#fff',INK,lw*.5)}};t(cx+10,cy-2,ux-2,uy+1,13,5);t(cx+12,cy+5*o+3,jx-2,jy-1,-12,4)}
 else if(g.big){c.beginPath();c.moveTo(ux,uy+2);c.quadraticCurveTo(cx+30,cy+6,cx-4,cy-8);P(null,INK,lw*1.3)}
 // nadadeira, guelras
 c.beginPath();c.moveTo(-12,20);c.quadraticCurveTo(-24,54,-52,62+S(T*8)*6);c.quadraticCurveTo(-46,32,-42,18);c.closePath();P(col,INK,lw);
 [0,1,2].forEach(i=>line([[4-i*10,-12],[0-i*10,8]],lw*.7));
 const ex=48,ey=-20-o*9;if(m=='bebe'){circ(ex-2,ey+1,11,INK,null);circ(ex+2,ey-3,4.2,'#fff',null);circ(ex-5,ey+5,2,'#fff',null);ell(ex-16,ey+20,8,5,'#ff9fb0',null);c.beginPath();c.arc(74,0,9,.4,2.6);P(null,INK,lw*.8)}
 else if(m=='susto'){circ(ex,ey,12,'#fff',INK,lw*.8);circ(ex+2,ey,3.2,INK,null)}
 else if(m=='feliz'){c.beginPath();c.arc(ex,ey+3,9,Math.PI+.2,-.2);P(null,INK,lw)}
 else{circ(ex,ey,9,'#fff',INK,lw*.8);circ(ex+3,ey+1,4,INK,null);line([[ex-14,ey-13],[ex+11,ey-4]],lw*1.5)}
 if(g.galo){at(18,-52,()=>{box(-13,-5,26,10,4,'#ffc9a3',INK,lw*.7);line([[-3,-3],[3,3]],2);line([[3,-3],[-3,3]],2)},1,.1)}
 if(g.on)g.on()},k,r)}
// cabeca gigante, frente p/ esquerda; origem = canto da boca. a=abertura cima, b=baixo
function giant(x,y,k,a,b,m,T){at(x,y,()=>{c.scale(-1,1);const col='#567691',wb=S(T*2)*4,sp=(f,s)=>{c.save();c.rotate(s);f();c.restore()};
 // corpo + dorsal
 c.beginPath();c.moveTo(-250,-180);c.quadraticCurveTo(-240,-330,-120,-380);c.quadraticCurveTo(-140,-270,-60,-190);c.closePath();P(col,INK,7);
 c.beginPath();c.moveTo(40,-150);c.quadraticCurveTo(-160,-250,-700,-170);c.lineTo(-700,400);c.lineTo(-40,400);c.lineTo(20,60);c.closePath();P(col,INK,7);
 // interior
 const U=[C(-a)*285,S(-a)*285],L=[C(b)*250,S(b)*250];
 c.beginPath();c.moveTo(-30,-20);c.lineTo(U[0],U[1]);c.lineTo(L[0],L[1]);c.lineTo(-30,40);c.closePath();P('#7a1b30',null);if(a+b>.15){c.save();c.clip();circ(-10,10,95,'#4c0f22',null);sp(()=>ell(120,-6,120,32,'#ff7f93',INK,5),b);c.restore()}
 // mandibula
 sp(()=>{const J=()=>{c.beginPath();c.moveTo(-60,10);c.lineTo(20,0);c.lineTo(250,0);c.quadraticCurveTo(262,44,200,66);c.quadraticCurveTo(80,120,-90,170)};J();c.lineTo(-240,300);c.lineTo(-200,30);c.closePath();P('#e8f1f3',null);J();P(null,INK,7);if(a+b>.12)for(let i=0;i<7;i++)poly([[40+i*30,1],[66+i*30,1],[53+i*30,-27]],'#fff',INK,4)},b);
 // maxila
 sp(()=>{const Q=()=>{c.beginPath();c.moveTo(0,0);c.lineTo(278,0);c.quadraticCurveTo(312,-26,268,-66);c.quadraticCurveTo(170,-150,20,-178);c.quadraticCurveTo(-30,-188,-70,-186)};Q();c.lineTo(-180,-120);c.lineTo(-120,60);c.closePath();P(col,null);c.save();Q();c.lineTo(-100,0);c.closePath();c.clip();c.fillStyle='#e8f1f3';c.beginPath();c.moveTo(-20,-10);c.quadraticCurveTo(140,-34,330,-24);c.lineTo(330,20);c.lineTo(-20,20);c.fill();c.restore();Q();P(null,INK,7);
  if(a+b>.12)for(let i=0;i<8;i++)poly([[28+i*31,-1],[56+i*31,-1],[42+i*31,32]],'#fff',INK,4);else{c.beginPath();c.moveTo(40,4);c.quadraticCurveTo(-10,0,-26,-26);P(null,INK,7)}
  ell(246,-62,8,5,INK,null);const ex=112,ey=-82;
  if(m=='bravo'){circ(ex,ey,25,'#fff',INK,6);circ(ex+8,ey+3,10,INK,null);line([[ex-36,ey-38],[ex+34,ey-13]],13)}
  else if(m=='susto'){circ(ex,ey,31,'#fff',INK,6);circ(ex+4,ey+3,9,INK,null);line([[ex-28,ey-46],[ex+24,ey-50]],9)}
  else{heart1(ex,ey+4,2.4+S(T*8)*.15);ell(ex-44,ey+44,20,11,'rgba(255,130,150,.6)',null)}
 },-a);
 [0,1,2].forEach(i=>line([[-110-i*34,-70],[-122-i*34,40]],7))},k)}
function heart1(x,y,k){at(x,y,()=>{c.beginPath();c.moveTo(0,12);c.bezierCurveTo(-26,-8,-12,-26,0,-10);c.bezierCurveTo(12,-26,26,-8,0,12);P('#ff5d73',INK,4)},k)}
function hearts(X,Y,u,n=8,w=300){for(let i=0;i<n;i++){const q=(u*.5+i/n)%1;c.globalAlpha=cl((1-q)*2);heart1(X+(rnd(i)-.5)*w+S(u*3+i)*12,Y-q*240,.8+rnd(i+5)*.7);c.globalAlpha=1}}
const start=()=>{c.setTransform(2,0,0,2,0,0);c.fillStyle=PAL[2];c.fillRect(0,0,W,H);c.save()},zoom=(z,x,y,dx=0,dy=0)=>{c.translate(x+dx,y+dy);c.scale(z,z);c.translate(-x,-y)};
const leap=(q,x0,x1,y0,h)=>[lerp(x0,x1,q),y0-4*h*q*(1-q)];


// boia gigante listrada: caminhao que precisa andar na agua. y = linha d'agua
function boia(x0,x1,y,h=54){box(x0,y-h/2,x1-x0,h,h/2,'#ffd43b');c.save();c.beginPath();c.roundRect(x0+3,y-h/2+3,x1-x0-6,h-6,h/2);c.clip();for(let x=x0+34;x<x1-20;x+=84)poly([[x,y-h],[x+34,y-h],[x+24,y+h],[x-10,y+h]],'#ff7b1c',null);c.fillStyle='rgba(255,255,255,.45)';c.fillRect(x0,y-h/2+8,x1-x0,7);c.restore();box(x0,y-h/2,x1-x0,h,h/2,null)}
function barco(x,y,r,t,mood,k,drv,motor=true){at(x,y,()=>{if(motor){box(-284,-72,40,50,9,'#e63946');box(-290,-80,52,14,6,'#3b3f58');box(-270,-24,14,60,4,'#9aa3b8',INK,4);line([[-246,-48],[-214,-40]],9)}boia(-246,246,-9,64);truck(0,-39,0,0,t,mood,1,0,drv)},k,r)}

// --- FIM COM INSCRICAO (pedido do dono 20/12/2026): ultima cena de TODO episodio ---
// Tonelada ergue o caminhao acima da cabeca; o bau mostra "INSCREVA-SE NO CANAL!".
// Uso: na ultima cena, chame fimInscricao(u) (u = tempo desde o inicio da cena, ~3 s).
// Usa a paleta atual (PAL/BGX) do episodio. Legenda de cima: "Jogue grátis!" / "Link no perfil".
// Botao padrao do YouTube em todos os canais (dono, 27/12/2026): vermelho, clique, INSCRITO e sininho. u = tempo desde que apareceu.
function sinoI(x,y,k,cor,a){at(x,y,()=>{c.fillStyle=cor;c.beginPath();c.arc(0,-26,4.5,0,7);c.fill();c.beginPath();c.moveTo(-26,14);c.lineTo(-19,4);c.lineTo(-18,-8);c.arc(0,-8,18,Math.PI,0);c.lineTo(19,4);c.lineTo(26,14);c.closePath();c.fill();c.beginPath();c.arc(0,17,8,0,Math.PI);c.fill()},k,a)}
function maoI(x,y,k){at(x,y,()=>{for(const [cor,g] of [['#0f0f0f',4],['#fff',0]]){c.fillStyle=cor;for(const [X0,Y0,X1,Y1,r] of [[-9,0,9,70,9],[9,32,25,72,8],[25,37,40,74,7],[40,43,53,76,6],[-11,52,53,102,17]]){c.beginPath();c.roundRect(X0-g,Y0-g,X1-X0+2*g,Y1-Y0+2*g,r+g);c.fill()}c.strokeStyle=cor;c.lineCap='round';c.lineWidth=16+2*g;c.beginPath();c.moveTo(-23,54);c.lineTo(-2,82);c.stroke()}},k)}
function botaoInscricao(x,y,k,u){if(u<0)return;const feito=u>=1.15,perto=Math.min(Math.abs(u-1.15),Math.abs(u-1.8)),z=pop(u/.3)*(1-.07*Math.max(0,1-perto/.12));
 at(x,y,()=>{c.fillStyle='rgba(0,0,0,.28)';c.beginPath();c.roundRect(-155,-27,310,66,33);c.fill();c.fillStyle=feito?'#f2f2f2':'#ff0000';c.beginPath();c.roundRect(-155,-33,310,66,33);c.fill();
  if(feito){txt('INSCRITO',-24,11,30,'#0f0f0f',null);sinoI(88,1,.72,u>=1.8?'#0f0f0f':'#606060',u>=1.8?.42*S((u-1.8)*26)*Math.exp(-(u-1.8)*3):0)}else txt('INSCREVER-SE',0,11,31,'#fff',null);},k*z);
 if(u>.5&&u<2.4){const p=ez((u-.5)/.5),q=ez((u-1.3)/.4);maoI(x+k*(lerp(lerp(125,80,p),90,q)),y+k*lerp(70,8,p),.52*k*(1-.12*Math.max(0,1-perto/.12)))}}
function fimInscricao(u,leg=['Jogue grátis!','Link no perfil']){
 c.save();sky(u*30);const GY=860;c.fillStyle='#3b3f58';c.fillRect(-50,GY,W+100,H);c.fillStyle='#ffd43b';for(let x=-40;x<W+60;x+=90)c.fillRect(x-((u*40)%90),GY+40,50,8);
 const up=ez(u/.7),k=.9,hx=W/2,hy=GY+18,shake=u<.7?S(u*60)*2:0;
 const ty=hy+k*(-104-lerp(200,236,up))+14+S(u*3)*3,rot=S(u*2.2)*.04;
 hero(hx,hy,k,{m:u<1.1?'forca':'feliz',lh:[-112,lerp(-200,-236,up)],rh:[112,lerp(-200,-236,up)],lb:-1,rb:1,flex:1,strain:u<1.1?.8:0,st:50},u);
 INSC=true;truck(hx+shake,ty,rot,0,u,true,.84,0,true);INSC=false;
 if(u>.7)for(let i=0;i<6;i++){const t=-2.6+i*.3,rr=250+S(u*20+i)*6;line([[hx+C(t)*rr,ty-90+S(t)*rr*.6],[hx+C(t)*(rr+28),ty-90+S(t)*(rr+28)*.6]],6,'#fff')}
 c.restore();cap(leg,pop(u/.4));botaoInscricao(W/2,268,1.12,u-.45)}
