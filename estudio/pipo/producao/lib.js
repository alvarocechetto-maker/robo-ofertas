const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath('node_modules/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2','Baloo');
const W=1920,H=1080,TAU=Math.PI*2,sin=Math.sin,cos=Math.cos;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,u)=>a+(b-a)*u;
const ss=u=>{u=clamp(u);return u*u*(3-2*u)};
const U=(t,a,b)=>clamp((t-a)/(b-a));
function K(t,...k){if(t<=k[0])return k[1];for(let i=2;i<k.length;i+=2)if(t<k[i])return lerp(k[i-1],k[i+1],ss((t-k[i-2])/(k[i]-k[i-2])));return k[k.length-1]}
const boing=(t,t0,a=.2,f=17,d=4.5)=>t<t0?0:a*Math.exp(-d*(t-t0))*sin(f*(t-t0));
const back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const mix=(a,b,u)=>[0,1,2].map(i=>lerp(a[i],b[i],u));
const rgba=(c,a=1)=>`rgba(${c.map(v=>Math.round(clamp(v,0,255))).join(',')},${a})`;
const WHT=[255,255,255];
const hsv=(h,s,v)=>{h=((h%1)+1)%1*6;const f=n=>{const k=(n+h)%6;return 255*(v-v*s*Math.max(0,Math.min(k,4-k,1)))};return[f(5),f(3),f(1)]};
const COL={green:[84,222,168],red:[248,72,88],yellow:[255,208,50],blue:[72,118,240],orange:[255,146,40]};
const rnd=n=>{const x=sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
function ell(c,x,y,a,b,f,r=0){c.beginPath();c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,TAU);if(f){c.fillStyle=f;c.fill()}}
function rr(c,x,y,w,h,r,f){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}}
function glow(c,x,y,r,col,a){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,rgba(col,a));g.addColorStop(.4,rgba(col,a*.4));g.addColorStop(1,rgba(col,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
function lg(c,x0,y0,x1,y1,...s){const g=c.createLinearGradient(x0,y0,x1,y1);for(let i=0;i<s.length;i+=2)g.addColorStop(s[i],s[i+1]);return g}
function rg(c,x,y,r0,x1,y1,r1,...s){const g=c.createRadialGradient(x,y,r0,x1,y1,r1);for(let i=0;i<s.length;i+=2)g.addColorStop(s[i],s[i+1]);return g}
function shadow(c,x,y,a,b,al=.25){c.save();c.translate(x,y);c.scale(1,b/a);c.fillStyle=rg(c,0,0,0,0,0,a,0,`rgba(50,25,80,${al})`,.6,`rgba(50,25,80,${al*.6})`,1,'rgba(50,25,80,0)');c.fillRect(-a,-a,2*a,2*a);c.restore()}

function bodyPath(c,wb){const a=wb[0],b=wb[1];c.beginPath();c.moveTo(0,-302);
 c.bezierCurveTo(74+b,-302,112+a,-232,122+a,-160);c.bezierCurveTo(130+b,-96,146,-62,160+a,-28);
 c.bezierCurveTo(170+a,-4,140,4,112,3);c.bezierCurveTo(60,8+b*.4,-60,8-b*.4,-112,3);
 c.bezierCurveTo(-140,4,-170+a,-4,-160+a,-28);c.bezierCurveTo(-146,-62,-130+b,-96,-122+a,-160);c.bezierCurveTo(-112+a,-232,-74+b,-302,0,-302);c.closePath()}
// P: x,y,s,sy,lean,rot,col(u)->rgb,eye,lx,ly,mouth,puff,aL,aR,light,t,inside(fn),mud,fat
function pipo(c,P){P=Object.assign({s:1.6,sy:1,lean:0,rot:0,eye:'open',lx:0,ly:0,mouth:'smile',puff:0,aL:.25,aR:.25,light:1,t:0,mud:0,fat:1,open:0,blink:true,sh:1,gy:null},P);
 const t=P.t,sy=P.sy+.014*sin(t*3.1),sx=P.fat/Math.pow(Math.max(.3,sy),.65),col=P.col||(()=>COL.green);
 const wb=[4*sin(t*4.1)+30*(sy-1)*sin(t*9),5*sin(t*3.3+1)];
 const gy=P.gy??P.y,hgt=Math.max(0,gy-P.y);
 if(P.sh){shadow(c,P.x,gy+4,215*P.s*sx*(1-clamp(hgt/900,0,.6)),38*P.s*(1-clamp(hgt/900,0,.6)),.34*P.sh*(1-clamp(hgt/700,0,.7)));
  c.save();c.translate(P.x,gy);c.scale(1,.22);glow(c,0,0,260*P.s,mix(col(.9),WHT,.3),.4*P.sh*(1-clamp(hgt/400)));c.restore()}
 c.save();c.translate(P.x,P.y);c.rotate(P.rot);c.transform(1,0,-P.lean,1,0,0);c.scale(P.s*sx,P.s*sy);
 // antena
 const ax=16+14*sin(t*2.6)-P.lean*60+P.lx*6,ay=-352+4*sin(t*3.7);
 c.lineCap='round';c.strokeStyle=rgba(mix(col(0),WHT,.2));c.lineWidth=13;c.beginPath();c.moveTo(0,-292);c.quadraticCurveTo(-6,-330,ax,ay);c.stroke();
 c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=3.5;c.beginPath();c.moveTo(-4,-300);c.quadraticCurveTo(-10,-330,ax-4,ay);c.stroke();
 const L=P.light*(.88+.12*sin(t*5));glow(c,ax,ay,95,[255,226,110],.85*L);
 ell(c,ax,ay,21,21,rg(c,ax-6,ay-7,1,ax,ay,22,0,'#fffef0',.5,rgba(mix([190,190,150],[255,238,130],L)),1,rgba(mix([130,150,120],[250,196,60],L))));
 const arm=(sd,an,front)=>{c.save();c.translate(sd*112,-128);c.rotate(sd*(2.2-an*1.85+.06*sin(t*3+sd)));
  // an 0 baixo .. 1 alto
  const cc=col(.55);c.beginPath();c.moveTo(-28,8);c.bezierCurveTo(-30,-40,-25,-74,-8*1,-92);c.bezierCurveTo(6,-104,24,-92,24,-70);c.bezierCurveTo(26,-40,30,-20,28,8);c.closePath();
  c.fillStyle=lg(c,-26,0,26,0,0,rgba(mix(cc,WHT,.42),.97),.5,rgba(mix(cc,WHT,.16),.97),1,rgba(mix(cc,[0,60,90],.1),.97));c.fill();c.strokeStyle=rgba(mix(cc,WHT,.6),.6);c.lineWidth=3;c.stroke();
  ell(c,-8,-72,5,11,'rgba(255,255,255,.65)',.25);c.restore()};
 arm(-1,P.aL);arm(1,P.aR);
 // corpo
 bodyPath(c,wb);const g=c.createLinearGradient(0,-302,0,6),gd=c.createLinearGradient(0,-302,0,6);
 for(let i=0;i<=12;i++){const u=i/12,b=col(u);g.addColorStop(u,rgba(mix(b,WHT,.30-.26*ss(u/.45)+.30*ss((u-.62)/.38)),.965));gd.addColorStop(u,rgba(mix(b,[10,60,110],.3),.1))}
 c.fillStyle=g;c.fill();
 c.save();bodyPath(c,wb);c.clip();
 c.strokeStyle=gd;for(const w of[110,86,66,48,34,22,12]){c.lineWidth=w;bodyPath(c,wb);c.stroke()}
 glow(c,0,-42,165,mix(col(.85),WHT,.72),.75);glow(c,0,-255,80,WHT,.28);
 if(P.inside)P.inside(c);
 for(let i=0;i<22;i++){const p=(rnd(i)+t*.035*(.5+rnd(i+50)))%1,bx=(rnd(i+9)-.5)*230*(1-.4*p)+5*sin(t*1.5+i),by=-8-p*275,r=2+4.5*rnd(i+20);ell(c,bx,by,r,r,`rgba(255,255,255,${.17*sin(p*Math.PI)})`);c.strokeStyle=`rgba(255,255,255,${.5*sin(p*Math.PI)})`;c.lineWidth=1.3;c.stroke()}
 if(P.mud>0)for(let i=0;i<9;i++){const bx=(rnd(i+70)-.5)*250,by=-25-rnd(i+80)*215,r=(13+20*rnd(i+90))*P.mud;if(Math.abs(bx)<75&&by<-120&&by>-215)continue;c.fillStyle='rgba(112,72,42,.92)';c.beginPath();for(let k=0;k<=44;k++){const a=k/44*TAU,q=r*(1+.2*sin(a*3+i)+.12*sin(a*5+i*2));c.lineTo(bx+q*cos(a),by+q*sin(a)*.85)}c.fill();ell(c,bx-r*.3,by-r*.35,r*.25,r*.14,'rgba(255,255,255,.3)',-.4)}
 c.restore();
 c.strokeStyle=rgba(mix(col(.4),WHT,.65),.75);c.lineWidth=3.5;bodyPath(c,wb);c.stroke();
 // brilhos
 c.save();c.translate(-68,-226);c.rotate(.52);ell(c,0,0,15,42,lg(c,0,-42,0,42,0,'rgba(255,255,255,.9)',1,'rgba(255,255,255,.12)'));c.restore();ell(c,-99,-160,6.5,13,'rgba(255,255,255,.55)',.15);
 c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=7;c.beginPath();c.moveTo(134,-36);c.quadraticCurveTo(121,-70,113,-112);c.stroke();
 // rosto
 c.translate(P.lx*11,P.ly*9);const pf=P.puff;
 for(const sd of[-1,1]){const px=sd*(86+pf*8),r=25+pf*14;if(pf>.05){ell(c,px,-141,r*1.15,r,rgba(mix(col(.5),WHT,.22),.6*Math.min(1,pf*2)))}
  c.fillStyle=rg(c,px,-141,0,px,-141,r,0,'rgba(255,120,150,.85)',.5,'rgba(255,130,155,.5)',1,'rgba(255,140,160,0)');c.fillRect(px-r,-141-r,2*r,2*r)}
 let e=P.eye;const bl=P.blink&&(e=='open')&&((t*1+.4)%3.3<.13);
 for(const sd of[-1,1]){const x=sd*50,y=-172;c.lineCap='round';c.strokeStyle='#1d1d33';c.lineWidth=7.5;
  if(e=='happy'){c.beginPath();c.arc(x,y+9,18,Math.PI*1.12,Math.PI*1.88);c.stroke()}
  else if(e=='closed'||bl){c.beginPath();c.arc(x,y-7,18,Math.PI*.15,Math.PI*.85);c.stroke()}
  else if(e=='tight'){c.beginPath();c.moveTo(x-sd*-13,y-11);c.lineTo(x-sd*13,y);c.lineTo(x+sd*13,y+11);c.stroke()}
  else{const k=e=='wide'?1.28:1,h=e=='sleepy'?.5:1;ell(c,x,y,18*k,23*k*h,rg(c,x,y+10,2,x,y,24*k,0,'#4a3a68',.55,'#221c3a',1,'#131225'));
   ell(c,x-5*k+P.lx*4,y-8*k*h+P.ly*3,7*k,8*k*h,'#fff');ell(c,x+7*k+P.lx*2,y+8*k*h,3.4*k,3.8*k*h,'rgba(255,255,255,.85)');
   if(e=='sleepy'){c.strokeStyle=rgba(mix(col(.4),[10,60,90],.45));c.lineWidth=6;c.beginPath();c.moveTo(x-21,y-11);c.lineTo(x+21,y-11);c.stroke()}}}
 const m=P.mouth,my=-135;c.strokeStyle='#4d2036';c.lineWidth=6;
 if(m=='smile'){c.beginPath();c.arc(0,my-9,15,Math.PI*.15,Math.PI*.85);c.stroke()}
 else if(m=='sad'){c.beginPath();c.arc(0,my+12,13,Math.PI*1.2,Math.PI*1.8);c.stroke()}
 else if(m=='o')ell(c,0,my,9,11,'#6d2440');
 else if(m=='chew'){c.beginPath();for(let i=-14;i<=14;i+=2)c.lineTo(i,my+5*sin(i*.22+t*13));c.stroke()}
 else if(m=='laugh'){c.save();c.beginPath();c.moveTo(-27,my-11);c.quadraticCurveTo(0,my-4,27,my-11);c.bezierCurveTo(26,my+27,-26,my+27,-27,my-11);c.closePath();c.fillStyle='#6d2440';c.fill();c.clip();ell(c,0,my+20,20,13,'#ff8097');c.restore()}
 else if(m=='big'){const o=P.open;c.save();ell(c,0,my+6*o,13+32*o,10+38*o,'#6d2440');c.clip();ell(c,0,my+6*o+32*o,24*o+6,16*o,'#ff8097');c.restore()}
 c.restore();}

const fruit={
 strawberry(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.beginPath();c.moveTo(0,62);c.bezierCurveTo(-40,44,-68,-8,-50,-36);c.bezierCurveTo(-36,-58,-12,-48,0,-42);c.bezierCurveTo(12,-48,36,-58,50,-36);c.bezierCurveTo(68,-8,40,44,0,62);c.fillStyle=rg(c,-18,-20,4,0,0,75,0,'#ff8a8a',.4,'#f4364c',1,'#b8132f');c.fill();
  for(const[a,b]of[[-30,-18],[0,-20],[30,-18],[-18,4],[16,4],[-33,8],[34,6],[0,24],[-16,30],[16,28],[0,46]])ell(c,a,b,3.2,5,'#ffe28a');ell(c,-28,-28,11,6,'rgba(255,255,255,.6)',-.6);
  c.fillStyle='#4cb84a';c.beginPath();for(let i=0;i<14;i++){const a=i/14*TAU,q=i%2?14:38;c.lineTo(q*cos(a),-46+q*.5*sin(a))}c.closePath();c.fill();c.strokeStyle='#3c9a3e';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(0,-48);c.quadraticCurveTo(2,-62,10,-70);c.stroke();c.restore()},
 banana(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.beginPath();c.moveTo(-86,-34);c.bezierCurveTo(-60,44,40,62,92,-26);c.bezierCurveTo(98,-38,84,-44,78,-34);c.bezierCurveTo(40,10,-30,8,-66,-44);c.bezierCurveTo(-74,-54,-90,-48,-86,-34);c.fillStyle=lg(c,0,-40,0,45,0,'#fff08a',.5,'#ffd531',1,'#eba91a');c.fill();c.strokeStyle='rgba(200,140,20,.5)';c.lineWidth=3;c.beginPath();c.moveTo(-74,-36);c.bezierCurveTo(-40,28,36,34,84,-30);c.stroke();ell(c,88,-35,8,7,'#8a5a22');ell(c,-78,-43,10,8,'#9a7a2a',.6);c.strokeStyle='rgba(255,255,255,.65)';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(-50,-14);c.quadraticCurveTo(-28,8,0,12);c.stroke();c.restore()},
 blueberry(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);ell(c,0,0,42,40,rg(c,-12,-14,3,0,0,46,0,'#8fa8ff',.45,'#4660d4',1,'#26318e'));c.fillStyle='#27307f';c.beginPath();for(let i=0;i<10;i++){const a=i/10*TAU,q=i%2?7:16;c.lineTo(6+q*cos(a),-22+q*.6*sin(a))}c.fill();ell(c,-18,-12,9,6,'rgba(255,255,255,.65)',-.6);c.restore()},
 orange(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);ell(c,0,0,64,62,rg(c,-20,-22,5,0,0,70,0,'#ffcf7a',.45,'#ff9a26',1,'#dd6a0c'));for(let i=0;i<22;i++)ell(c,(rnd(i)-.5)*96,(rnd(i+30)-.5)*92,1.9,1.9,'rgba(200,90,0,.4)');c.fillStyle='#4cb84a';c.beginPath();c.moveTo(2,-58);c.quadraticCurveTo(22,-92,54,-76);c.quadraticCurveTo(36,-52,2,-58);c.fill();ell(c,0,-59,6,4,'#6b4a20');ell(c,-28,-26,13,8,'rgba(255,255,255,.6)',-.6);c.restore()}};
function soap(c,x,y,r,col=[180,220,255],a=1){if(r<1)return;ell(c,x,y,r,r,rg(c,x,y,r*.5,x,y,r,0,rgba(col,.1*a),.8,rgba(col,.28*a),1,rgba(mix(col,WHT,.5),.75*a)));ell(c,x-r*.38,y-r*.42,r*.2,r*.12,`rgba(255,255,255,${.95*a})`,-.7);ell(c,x+r*.4,y+r*.42,r*.09,r*.06,`rgba(255,255,255,${.7*a})`,-.7)}
function spark(c,x,y,r,a=1,col=WHT){c.save();c.translate(x,y);c.fillStyle=rgba(col,a);c.beginPath();for(let i=0;i<8;i++){const q=i%2?r*.2:r,b=i/8*TAU-Math.PI/2;c.lineTo(q*cos(b),q*sin(b))}c.fill();c.restore()}
function teddy(c,x,y,s=1,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);const f=(a,b,q,w)=>ell(c,a,b,q,w,rg(c,a-q*.3,b-w*.4,2,a,b,Math.max(q,w)*1.1,0,'#f0d3ae',1,'#c99a6c'));f(-34,62,20,17);f(34,62,20,17);f(0,28,43,46);ell(c,0,34,25,28,'#f9e6cb');f(-44,14,15,25);f(44,14,15,25);f(-30,-64,17,17);f(30,-64,17,17);ell(c,-30,-64,9,9,'#f2b9a8');ell(c,30,-64,9,9,'#f2b9a8');f(0,-34,44,39);ell(c,0,-22,19,15,'#f9e6cb');ell(c,0,-28,7,5,'#4a2c20');ell(c,-17,-40,5,6,'#2c1c18');ell(c,17,-40,5,6,'#2c1c18');c.strokeStyle='#4a2c20';c.lineWidth=2.6;c.beginPath();c.arc(0,-24,7,.4,2.7);c.stroke();c.restore()}
module.exports={createCanvas,W,H,TAU,sin,cos,clamp,lerp,ss,U,K,boing,back,mix,rgba,WHT,hsv,COL,rnd,ell,rr,glow,lg,rg,shadow,pipo,fruit,soap,spark,teddy};
