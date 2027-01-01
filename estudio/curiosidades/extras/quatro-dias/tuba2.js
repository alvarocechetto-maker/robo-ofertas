let T,DUR,PL;const PT=(w,k=0)=>{const n=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z]/g,'');const r=PL.filter(p=>n(p[0])==n(w))[k];if(!r)throw new Error('palavra '+w);return r[1]};window.pronto=(async()=>{const j=await(await fetch('tuba2.json')).json();T=j.tempos.map(x=>x[0]);DUR=j.duracao;PL=j.palavras;await document.fonts.load('900 50px Mont');prep()})();
const spr={};function prep(){const s=(n,cor)=>{const o=document.createElement('canvas');o.width=o.height=256;const q=o.getContext('2d'),g=q.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,`rgba(${cor},1)`);g.addColorStop(.35,`rgba(${cor},.42)`);g.addColorStop(1,`rgba(${cor},0)`);q.fillStyle=g;q.fillRect(0,0,256,256);spr[n]=o};s('az','40,190,255');s('ci','120,240,255');s('br','210,255,255')}
const luz=(n,x,y,rx,a,ry=rx)=>{c.globalAlpha=cl(a);c.drawImage(spr[n],x-rx,y-ry,2*rx,2*ry);c.globalAlpha=1};
const tag=(s,x,y,tam=50,cor='#ffd600',tx='#000')=>{c.font=`900 ${tam}px Mont`;const w=c.measureText(s).width+56,h=tam*1.6;c.fillStyle=cor;c.strokeStyle='#000';c.lineWidth=7;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,18);c.stroke();c.fill();c.fillStyle=tx;c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y+3)};
const pop=(a,t)=>{const u=cl((t-a)/.35);return u<=0?0:1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2)};
const escala=(x,y,e,f)=>{if(e<=0)return;c.save();c.translate(x,y);c.scale(e,e);f();c.restore()};
// perfil do corpo: u=0 cauda, 1 focinho (L=1000)
const lerpT=(P,u)=>{for(let i=1;i<P.length;i++)if(u<=P[i][0]){const a=P[i-1],b=P[i],k=(u-a[0])/(b[0]-a[0]),s=k*k*(3-2*k);return mix(a[1],b[1],s)}return P[P.length-1][1]};
const TOP=[[0,-5],[.05,-17],[.14,-24],[.3,-54],[.5,-92],[.66,-106],[.8,-98],[.9,-80],[.955,-58],[.985,-34],[1,-4]],BOT=[[0,5],[.05,15],[.14,22],[.3,58],[.5,98],[.66,108],[.8,90],[.9,64],[.955,46],[.985,26],[1,4]];
function tubarao(x,y,L,t,glow,o={}){const rot=o.rot||0,e=L/1000,amp=o.amp??1,nado=o.nado??5;c.save();c.translate(x,y);c.rotate(rot);c.scale(e*(o.flip?-1:1),e);
 const wy=u=>amp*58*Math.pow(1-u,1.9)*Math.sin(t*nado+u*4.2)+amp*5*Math.sin(t*nado+4);
 const X=u=>(u-.5)*1000,pt=(u,v)=>[X(u),v+wy(u)];
 const esc=o.cor||['#1b2730','#3d4f5b','#57707e'];
 // cauda
 const fin=(ps,cor,borda)=>{c.beginPath();ps.forEach((p,i)=>{const[a,b]=pt(...p[0]);if(!i)c.moveTo(a,b);else{const[m,n]=pt(...p[1]);c.quadraticCurveTo(m,n,a,b)}});c.closePath();c.fillStyle=cor;c.fill();if(borda){c.strokeStyle=borda;c.lineWidth=2.5;c.stroke()}};
 const bf=`rgba(120,235,255,${.16+.55*glow})`;
 fin([[[.12,-20]],[[-.1,-170],[.03,-48]],[[-.085,-62],[-.075,-110]],[[-.03,12],[-.055,-16]],[[-.05,104],[-.03,60]],[[.12,18],[.03,44]],[[.12,-20],[.12,0]]],esc[1],bf);
 fin([[[.3,-48]],[[.2,-150],[.25,-118]],[[.185,-30],[.17,-80]],[[.3,-48],[.24,-30]]],esc[1],bf);
 fin([[[.64,-98]],[[.55,-178],[.6,-158]],[[.53,-88],[.535,-125]],[[.64,-98],[.58,-80]]],esc[1],bf);
 fin([[[.35,50]],[[.27,118],[.32,96]],[[.255,40],[.245,80]],[[.35,50],[.3,45]]],esc[1],bf);
 // corpo
 const corpo=()=>{c.beginPath();for(let i=0;i<=50;i++){const u=i/50,[a,b]=pt(u,lerpT(TOP,u));i?c.lineTo(a,b):c.moveTo(a,b)}for(let i=50;i>=0;i--){const u=i/50;c.lineTo(...pt(u,lerpT(BOT,u)))}c.closePath()};
 corpo();const g=c.createLinearGradient(0,-110,0,112);g.addColorStop(0,esc[1]);g.addColorStop(.22,esc[2]);g.addColorStop(.5,esc[1]);g.addColorStop(1,esc[0]);c.fillStyle=g;c.fill();c.save();c.clip();
 // textura
 if(!o.simples){for(let i=0;i<520;i++){const u=rnd(i*3),v=mix(lerpT(TOP,u),lerpT(BOT,u),rnd(i*7)),[a,b]=pt(u,v);c.fillStyle=i%2?'rgba(0,0,0,.2)':'rgba(200,225,235,.10)';c.beginPath();c.ellipse(a,b,4+9*rnd(i),2.2,0,0,7);c.fill()}
  c.strokeStyle='rgba(200,230,240,.25)';c.lineWidth=5;c.beginPath();for(let i=6;i<=48;i++){const u=i/50,[a,b]=pt(u,lerpT(TOP,u)+7);i==6?c.moveTo(a,b):c.lineTo(a,b)}c.stroke()}
 if(glow>0){c.globalCompositeOperation='lighter';for(let i=1;i<30;i++){const u=i/30,[a,b]=pt(u,lerpT(BOT,u)*.86);luz('az',a,b,78,.5*glow,Math.max(26,lerpT(BOT,u)*1.15));luz('ci',a,b+10,46,.42*glow,Math.max(12,lerpT(BOT,u)*.5))}
  const N=o.simples?160:900;for(let i=0;i<N;i++){const u=.03+.95*rnd(i*11),q=Math.pow(rnd(i*5),.55),v=mix(lerpT(TOP,u)*.25,lerpT(BOT,u)*.98,q),[a,b]=pt(u,v),pis=.55+.45*Math.sin(t*4+i*1.7+u*9);c.fillStyle=`rgba(190,255,255,${glow*pis*(.25+.75*q)})`;const r=1.3+2.3*rnd(i*13);c.beginPath();c.arc(a,b,r,0,7);c.fill()}c.globalCompositeOperation='source-over'}
 // guelras
 c.strokeStyle='rgba(0,0,0,.55)';c.lineWidth=4.5;for(let i=0;i<5;i++){const[a,b]=pt(.735+i*.017,6);c.beginPath();c.moveTo(a,b-22);c.quadraticCurveTo(a-9,b,a-2,b+24);c.stroke()}c.restore();
 if(glow>0){corpo();c.strokeStyle=`rgba(150,245,255,${.55*glow})`;c.lineWidth=4;c.stroke()}
 // peitoral
 fin([[[.765,34]],[[.64,140],[.72,112]],[[.625,104],[.615,128]],[[.69,44],[.655,66]],[[.765,34],[.72,30]]],esc[2],bf);
 // boca e olho
 {const[a,b]=pt(.925,34);c.fillStyle='#060b10';c.beginPath();c.moveTo(a-44,b-8);c.quadraticCurveTo(a,b+2,a+38,b-12);c.quadraticCurveTo(a+6,b+17,a-44,b-8);c.fill();c.fillStyle='rgba(225,250,255,.85)';for(let i=0;i<7;i++){const X=a-26+i*9,Y=b+3.5-Math.abs(i-3)*1.3;c.beginPath();c.moveTo(X-4,Y+4);c.lineTo(X,Y-4);c.lineTo(X+4,Y+4);c.fill()}}
 {const[a,b]=pt(.895,-24);c.fillStyle='#071016';c.beginPath();c.ellipse(a,b,25,18,.1,0,7);c.fill();{const q=c.createRadialGradient(a,b,2,a,b,21);q.addColorStop(0,'#0a2a26');q.addColorStop(.55,'#1d8f78');q.addColorStop(1,'#0b3a36');c.fillStyle=q;c.beginPath();c.ellipse(a,b,20,15,.1,0,7);c.fill()}c.fillStyle='#020807';c.beginPath();c.ellipse(a+1,b,11,12,0,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(a+6,b-5,3.6,0,7);c.fill()}
 {const[a,b]=pt(.972,-8);c.fillStyle='#0a0f14';c.beginPath();c.ellipse(a,b,6,3.5,.5,0,7);c.fill()}
 c.restore()}
function fundo(t,a='#020a14',b='#052238'){c.fillStyle=grad([[0,b],[.55,a],[1,'#000308']]);c.fillRect(0,0,1080,1920)}
function neve(t,n=70,vx=-90){for(let i=0;i<n;i++){const d=.3+.7*rnd(i*9),x=((rnd(i)*1300+t*vx*d)%1300+1300)%1300-110,y=(rnd(i*5)*2000+t*26*d)%2000-40;c.fillStyle=`rgba(170,215,235,${.10+.28*d*rnd(i*3)})`;c.beginPath();c.arc(x,y,1.5+4*d*rnd(i*7),0,7);c.fill()}}
function gancho(t){fundo(t);const gl=.86+.14*Math.sin(t*5);const y=(window.CY||0)+505+16*Math.sin(t*2.1),x=545+14*Math.sin(t*1.3);
 luz('az',x,y+50,700,.36*gl,420);luz('ci',x+80,y+70,420,.16*gl,230);neve(t,90,-260);
 // luz no chao
 luz('az',540,1560,760,.22*gl,210);c.save();c.fillStyle='#03131f';c.beginPath();c.moveTo(0,1920);for(let i=0;i<=20;i++)c.lineTo(i*54,1560+46*Math.sin(i*1.7)+26*Math.sin(i*.6+2));c.lineTo(1080,1920);c.fill();c.clip();{const g=c.createRadialGradient(560,1500,10,560,1560,620);g.addColorStop(0,`rgba(60,190,230,${.34*gl})`);g.addColorStop(1,'rgba(20,90,130,0)');c.save();c.globalCompositeOperation='lighter';c.fillStyle=g;c.fillRect(0,1400,1080,520);c.restore()}c.restore();
 tubarao(x-225,y+20,1480,t,gl,{rot:-.04+.02*Math.sin(t*1.7)});vin(.4)}
function mergulhador(x,yTop,H){ // adulto em pe, 1,70 m
 const s=H/100;c.save();c.translate(x,yTop);c.scale(s*.82,s);c.fillStyle='#ffcf4a';const r=(a,b,w,h,q)=>{c.beginPath();c.roundRect(a,b,w,h,q);c.fill()};c.beginPath();c.ellipse(0,7.4,7.4,7.4,0,0,7);c.fill();r(-3.4,11,6.8,8,2);r(-12.5,16,25,20,7.5);r(-10.5,24,21,28,5);r(-17,17,6.5,33,3.2);r(10.5,17,6.5,33,3.2);r(-10.5,46,9.4,53,4);r(1.1,46,9.4,53,4);c.restore()}
// --- cenas novas: o barco, o tanque, o cientista
function barco(t,u){const no=ss(0,.1,Math.sin(u*2.2)+.9);c.fillStyle=grad([[0,'#081a33'],[.3,'#173a5c'],[.44,'#2b5d7d']]);c.fillRect(0,0,1080,1920);for(let i=0;i<120;i++){c.fillStyle=`rgba(255,255,255,${.25+.5*rnd(i*3)*(.6+.4*Math.sin(t*3+i))})`;c.fillRect(rnd(i)*1080,rnd(i*7)*620,3.5,3.5)}c.fillStyle='#f3eccb';c.beginPath();c.arc(880,270,62,0,7);c.fill();c.fillStyle='#10294a';c.beginPath();c.arc(906,256,54,0,7);c.fill();
 const onda=(y,a,v,cor)=>{c.fillStyle=cor;c.beginPath();c.moveTo(0,1920);for(let i=0;i<=40;i++)c.lineTo(i*27,y+a*Math.sin(i*.42+t*v)+a*.5*Math.sin(i*.9-t*v*1.3));c.lineTo(1080,1920);c.fill()};
 onda(770,16,1.6,'#1c4d6d');
 c.save();c.translate(520+10*Math.sin(t*.9),760+16*Math.sin(t*1.9));c.rotate(.045*Math.sin(t*1.5));
 c.lineJoin='round';c.strokeStyle='#07121c';c.lineWidth=8;
 // mastro, guincho, cabo
 c.strokeStyle='#c9a13a';c.lineWidth=16;c.beginPath();c.moveTo(-250,-90);c.lineTo(-250,-330);c.lineTo(-395,-250);c.stroke();c.lineWidth=7;c.strokeStyle='#dfe7ea';c.beginPath();c.moveTo(-250,-330);c.lineTo(160,-330);c.stroke();
 c.fillStyle='#eef3f5';c.strokeStyle='#07121c';c.lineWidth=8;c.beginPath();c.roundRect(20,-260,250,180,12);c.fill();c.stroke();c.beginPath();c.roundRect(70,-360,160,104,12);c.fill();c.stroke();c.fillStyle='#ffe28a';for(const[x,y]of[[45,-225],[110,-225],[175,-225],[86,-336],[154,-336]]){c.beginPath();c.roundRect(x,y,50,46,6);c.fill();c.stroke()}
 c.fillStyle='#b5382c';c.beginPath();c.moveTo(-400,-90);c.lineTo(440,-130);c.quadraticCurveTo(400,20,330,90);c.lineTo(-360,90);c.closePath();c.fill();c.stroke();c.fillStyle='#fff';c.fillRect(-392,-52,790,14);
 c.restore();luz('br',640,500,230,.25);
 const sx=125+10*Math.sin(t*.9),sy=510+16*Math.sin(t*1.9);
 onda(850,18,2.1,'#123f5e');c.fillStyle='#0a2b44';c.beginPath();c.moveTo(0,1920);for(let i=0;i<=40;i++)c.lineTo(i*27,905+14*Math.sin(i*.5-t*2.3));c.lineTo(1080,1920);c.fill();{const g=c.createLinearGradient(0,900,0,1920);g.addColorStop(0,'rgba(10,50,78,0)');g.addColorStop(1,'rgba(0,4,10,.95)');c.fillStyle=g;c.fillRect(0,890,1080,1030)}
 // rede no fundo com tubaroes brilhando
 const ny=1510+14*Math.sin(t*1.4);c.strokeStyle='rgba(220,232,238,.8)';c.lineWidth=5;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(90,1150,330,ny-110);c.moveTo(sx,sy);c.quadraticCurveTo(60,1250,330,ny+110);c.stroke();
 tubarao(690,ny+6,430,t*1.3,.85,{simples:1,flip:1});
 c.save();c.strokeStyle='rgba(225,236,240,.55)';c.lineWidth=3.5;for(let i=0;i<=11;i++){const x=330+i*56,h=110+70*Math.sin(i/11*2.4);c.beginPath();c.ellipse(x,ny,16,h,0,0,7);c.stroke()}for(let q=-4;q<=4;q++){c.beginPath();for(let i=0;i<=11;i++){const x=330+i*56,h=110+70*Math.sin(i/11*2.4);c.lineTo(x,ny+q/4*h)}c.stroke()}c.restore();
 const d=Math.min(30,Math.max(1,Math.round(30*ss(.3,2.1,u))));escala(230,302,.8,()=>{c.fillStyle='#fff';c.strokeStyle='#000';c.lineWidth=8;c.beginPath();c.roundRect(-150,-100,300,250,24);c.fill();c.stroke();c.fillStyle='#e5322d';c.beginPath();c.roundRect(-150,-100,300,76,[24,24,0,0]);c.fill();c.stroke();texto(d==30?'1 MÊS':'DIA',0,-60,50,'#fff','center',0);texto(d,0,66,140,'#111','center',0)})}
function tanque(t,u,off){const k=ss(off,off+.12,u),g=ss(off+.45,off+1.25,u);c.fillStyle='#02060b';c.fillRect(0,0,1080,1920);
 // laboratorio aceso
 c.globalAlpha=1-k;c.fillStyle=grad([[0,'#dfe7ea'],[.68,'#b9c8ce'],[.681,'#7f9199'],[1,'#56666e']]);c.fillRect(0,0,1080,1920);c.fillStyle='rgba(90,110,120,.25)';for(let i=1;i<6;i++)c.fillRect(i*180,0,5,1305);for(let i=1;i<7;i++)c.fillRect(0,i*190,1080,5);c.globalAlpha=1;
 // lampada
 c.strokeStyle='#39444a';c.lineWidth=8;c.beginPath();c.moveTo(540,0);c.lineTo(540,225);c.stroke();c.fillStyle='#39444a';c.beginPath();c.moveTo(440,262);c.quadraticCurveTo(540,180,640,262);c.fill();c.fillStyle=k>.5?'#26313a':'#fff3b8';c.beginPath();c.arc(540,268,34,0,7);c.fill();if(k<1)luz('br',540,290,420,.55*(1-k));
 // tanque
 const x0=70,x1=1010,y0=440,y1=1390;c.fillStyle=k<.5?'rgba(96,170,196,.75)':'rgba(5,24,38,1)';c.fillRect(x0,y0+60,x1-x0,y1-y0-60);if(g>0){luz('az',540,760,700,.5*g,430)}
 tubarao(560,720+14*Math.sin(t*2),790,t,g*(.88+.12*Math.sin(t*5)),{rot:-.02+.02*Math.sin(t*1.3),amp:.6,nado:3.4});
 for(let i=0;i<22;i++){const p=(t*.5+rnd(i))%1;c.strokeStyle=`rgba(210,240,255,${.5*(1-p)})`;c.lineWidth=3;c.beginPath();c.arc(930+30*Math.sin(t*2+i),y1-40-(y1-y0-110)*p,4+6*rnd(i*3),0,7);c.stroke()}
 c.strokeStyle=k<.5?'#37505c':`rgba(90,170,200,${.35+.4*g})`;c.lineWidth=14;c.strokeRect(x0,y0,x1-x0,y1-y0);c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=6;c.beginPath();c.moveTo(x0+12,y0+62);for(let i=0;i<=20;i++)c.lineTo(x0+12+i*45.8,y0+62+5*Math.sin(t*3+i));c.stroke();c.globalAlpha=.12;c.fillStyle='#fff';c.beginPath();c.moveTo(150,y0+70);c.lineTo(250,y0+70);c.lineTo(160,y1);c.lineTo(80,y1);c.fill();c.globalAlpha=1;
 c.fillStyle=k<.5?'#4b5a62':'#08141d';c.fillRect(40,y1,1000,60);c.fillRect(110,y1+60,60,500);c.fillRect(910,y1+60,60,500);
 escala(540,1640,u<off?pop(.25,u):0,()=>tag('LUZ ACESA',0,0,60,'#fff'));escala(540,1640,u>=off&&g<.3?pop(off,u):0,()=>tag('APAGA TUDO',0,0,60,'#ff3b30','#fff'));escala(540,1640,g>=.3?pop(off+.65,u):0,()=>tag('ACENDEU!',0,0,78,'#7df0ff'))}
function cientista(t,u){c.fillStyle=grad([[0,'#04101b'],[.5,'#06243a'],[1,'#01060b']]);c.fillRect(0,0,1080,1920);luz('az',540,1900,900,.5,620);luz('az',540,560,640,.28);
 const z=1+.07*ss(0,1.6,u);c.save();c.translate(540,520);c.scale(z*.94,z*.94);c.translate(0,6*Math.sin(t*5));c.lineJoin='round';c.strokeStyle='#04121c';c.lineWidth=9;
 // jaleco
 c.fillStyle='#b9d9e6';c.beginPath();c.moveTo(-430,1350);c.quadraticCurveTo(-420,560,-150,440);c.lineTo(150,440);c.quadraticCurveTo(420,560,430,1350);c.fill();c.stroke();c.fillStyle='#2b6a86';c.beginPath();c.moveTo(-100,430);c.lineTo(0,620);c.lineTo(100,430);c.fill();c.stroke();c.fillStyle='#c48f74';c.fillRect(-76,300,152,160);
 // cabeca
 c.fillStyle='#dca588';c.beginPath();c.ellipse(-252,40,38,62,0,0,7);c.ellipse(252,40,38,62,0,0,7);c.fill();c.stroke();c.beginPath();c.moveTo(-245,-60);c.quadraticCurveTo(-250,360,0,385);c.quadraticCurveTo(250,360,245,-60);c.quadraticCurveTo(230,-280,0,-285);c.quadraticCurveTo(-230,-280,-245,-60);c.fill();c.stroke();
 c.fillStyle='#4a3527';c.beginPath();c.moveTo(-262,-20);c.quadraticCurveTo(-300,-330,0,-345);c.quadraticCurveTo(300,-330,262,-20);c.quadraticCurveTo(235,-170,120,-195);c.quadraticCurveTo(-60,-165,-170,-200);c.quadraticCurveTo(-235,-150,-262,-20);c.fill();c.stroke();
 // sobrancelhas erguidas
 c.strokeStyle='#4a3527';c.lineWidth=20;c.lineCap='round';c.beginPath();c.moveTo(-180,-82);c.quadraticCurveTo(-110,-132,-50,-112);c.moveTo(180,-82);c.quadraticCurveTo(110,-132,50,-112);c.stroke();
 for(const s of[-1,1]){c.fillStyle='#fff';c.strokeStyle='#04121c';c.lineWidth=8;c.beginPath();c.ellipse(s*112,10,78,70,0,0,7);c.fill();c.stroke();c.save();c.clip();c.fillStyle='#123a4d';c.beginPath();c.arc(s*112,20,52,0,7);c.fill();tubarao(s*112,22,112,t*1.2,1,{simples:1});c.fillStyle='rgba(150,225,255,.75)';c.beginPath();c.ellipse(s*112,78,84,26,0,0,7);c.fill();c.restore();c.strokeStyle='#0d2230';c.lineWidth=13;c.beginPath();c.ellipse(s*112,10,92,84,0,0,7);c.stroke()}c.beginPath();c.moveTo(-22,6);c.quadraticCurveTo(0,-8,22,6);c.stroke();
 c.strokeStyle='#a86f55';c.lineWidth=9;c.beginPath();c.moveTo(-4,90);c.quadraticCurveTo(34,150,-12,160);c.stroke();
 c.fillStyle='#5a2020';c.strokeStyle='#04121c';c.lineWidth=8;c.beginPath();c.moveTo(-88,232);c.quadraticCurveTo(0,214,88,232);c.quadraticCurveTo(66,316+8*Math.sin(t*9),0,318);c.quadraticCurveTo(-66,316,-88,232);c.fill();c.stroke();
 // lagrima
 const p=ss(.25,1.25,u);if(p>0){const y=mix(88,138,p),x=-146;c.strokeStyle='rgba(190,240,255,.75)';c.lineWidth=14;c.beginPath();c.moveTo(-142,92);c.lineTo(x,y);c.stroke();c.fillStyle='#c6f2ff';c.strokeStyle='#1c6e92';c.lineWidth=5;c.beginPath();c.moveTo(x,y-44);c.quadraticCurveTo(x+38,y+12,x,y+32);c.quadraticCurveTo(x-38,y+12,x,y-44);c.fill();c.stroke()}
 c.restore();vin(.35)}
async function quadro(t){const fl=(a,d=.14)=>{if(t>=a&&t<a+d){c.fillStyle=`rgba(190,245,255,${.4*(1-(t-a)/d)})`;c.fillRect(0,0,1080,1920)}};const A=T.map(x=>x-.08);
 if(t<A[1])return gancho(t);if(t>=A[7])return gancho(t-DUR);
 if(t<A[2]){const u=t-A[1];fundo(t,'#04131f','#0a3a56');neve(t,50,-30);const k=ss(0,.8,u);
  // tubarao na vertical ao lado do adulto: 1,80 m = 1180 px ; adulto 1,70 m
  const y0=330,y1=1510,H=y1-y0;c.strokeStyle='#ffd600';c.lineWidth=8;const h=H*ss(.35,1.3,u);c.beginPath();c.moveTo(540,y1);c.lineTo(540,y1-h);c.stroke();for(let i=0;i<=18;i++){const y=y1-i*H/18;if(y>=y1-h-1){c.beginPath();c.moveTo(540-(i%5?16:30),y);c.lineTo(540+(i%5?16:30),y);c.stroke()}}
  luz('az',290,920,430,.35,760);tubarao(290,(y0+y1)/2+30,H*.94,t,.95,{rot:-Math.PI/2,amp:.55});
  const e=pop(.25,u);if(e>0){c.save();c.translate(800,y1);c.scale(e,e);mergulhador(0,-H*1.7/1.8,H*1.7/1.8);c.restore()}
  escala(540,262,pop(1.1,u),()=>tag('QUASE 1,80 m',0,0,58));escala(800,1590,pop(.5,u),()=>tag('ADULTO',0,0,46,'#fff'));escala(290,1590,pop(.5,u),()=>tag('TUBARÃO',0,0,46,'#7df0ff'));vin(.35);fl(A[1]);return}
 if(t<A[3]){ // pele em close
  const u=t-A[2];c.fillStyle='#071a26';c.fillRect(0,0,1080,1920);const z=mix(1,1.7,ss(0,3.6,u));c.save();c.translate(540,760);c.scale(z,z);c.rotate(.05*u);c.translate(-540,-760);
  const on=(x,y)=>{const d=Math.hypot(x-540,y-700)/900;return ss(d*.9+.1,d*.9+.45,u)};
  const s=78;for(let r=-4;r<46;r++)for(let q=-4;q<18;q++){const x=q*s+(r%2?s/2:0),y=r*s*.72,i=r*40+q;c.fillStyle=['#1d3644','#234050','#193040'][(i%3+3)%3];c.strokeStyle='#0b1c26';c.lineWidth=4;c.beginPath();c.moveTo(x-s*.5,y);c.quadraticCurveTo(x-s*.42,y+s*.62,x,y+s*.86);c.quadraticCurveTo(x+s*.42,y+s*.62,x+s*.5,y);c.quadraticCurveTo(x,y-s*.34,x-s*.5,y);c.fill();c.stroke();c.strokeStyle='rgba(150,190,205,.22)';c.lineWidth=3;for(const w of[-.2,0,.2]){c.beginPath();c.moveTo(x+w*s,y-s*.05);c.lineTo(x+w*s*.8,y+s*.55);c.stroke()}}
  c.globalCompositeOperation='lighter';for(let i=0;i<560;i++){const x=rnd(i*3)*1500-210,y=rnd(i*7)*2300-240,k=on(x,y)*(.65+.35*Math.sin(t*6+i*2));if(k<.02)continue;const R=14+13*rnd(i*5);luz('az',x,y,R*4.2,.55*k);luz('br',x,y,R*1.5,.95*k)}c.globalCompositeOperation='source-over';c.restore();
  for(let i=0;i<300;i++){}
  escala(540,1480,pop(.9,u),()=>tag('CÉLULAS QUE FAZEM LUZ',0,0,52,'#7df0ff'));vin(.55);fl(A[2]);return}
 if(t<A[4]){barco(t,t-A[3]);escala(540,1775,pop(.5,t-A[3]),()=>tag('NOVA ZELÂNDIA, 2020',0,0,52,'#7df0ff'));vin(.3);fl(A[3]);return}
 if(t<A[5]){tanque(t,t-A[4],PT('apagaram')+.15-A[4]);vin(.3);fl(A[4]);return}
 if(t<A[6]){cientista(t,t-A[5]);fl(A[5]);return}
 { // visto de baixo
  const u=t-A[6];const k=ss(PT('acesa')-.35-A[6],PT('acesa')+.55-A[6],u);c.fillStyle=grad([[0,'#9fe9ff'],[.25,'#3fb5de'],[.55,'#136a95'],[1,'#02141f']]);c.fillRect(0,0,1080,1920);
  c.save();c.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const a=-.5+i*.125+.03*Math.sin(t*.9+i);c.fillStyle=`rgba(190,245,255,${.07+.04*Math.sin(t*1.3+i*2)})`;c.beginPath();c.moveTo(540-40,-60);c.lineTo(540+40,-60);c.lineTo(540+Math.sin(a)*2300+130,1920);c.lineTo(540+Math.sin(a)*2300-130,1920);c.fill()}c.restore();luz('br',540,-20,720,.55,420);
  const X=540+30*Math.sin(t*1.1),Y=500+12*Math.sin(t*2);
  // silhueta escura que se dissolve na claridade
  c.globalAlpha=1-.93*k;tubarao(X,Y,900,t,0,{cor:['#01070c','#03101a','#06202f'],simples:1});c.globalAlpha=1;
  if(k>0&&k<1){luz('br',X,Y+30,560,.7*Math.sin(k*3.14),190)}
  if(k>.5){c.save();c.setLineDash([26,20]);c.lineDashOffset=-t*60;c.strokeStyle=`rgba(255,255,255,${.75*ss(.6,1,k)})`;c.lineWidth=6;c.beginPath();c.ellipse(X,Y,500,150,0,0,7);c.stroke();c.restore()}
  // predador embaixo olhando para cima
  c.save();c.translate(540,1560+10*Math.sin(t*1.7));c.globalAlpha=1;tubarao(-130,80,1250,t*.7,0,{rot:-.5,cor:['#01060a','#04121c','#0b2a3c'],amp:.5,simples:1});c.restore();
  escala(540,285,k<.3?pop(.3,u):0,()=>tag('BARRIGA APAGADA: DÁ PRA VER',0,0,46,'#fff'));escala(540,285,k>=.3?pop(PT('acesa')-.05-A[6],u):0,()=>tag('BARRIGA ACESA: SUMIU!',0,0,52,'#7df0ff'));escala(300,1800,pop(.6,u),()=>tag('QUEM CAÇA',0,0,44,'#ff5b4d','#fff'));
  vin(.25);fl(A[6]);return}
}
