const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');GlobalFonts.registerFromPath('/home/claude/pub/fonts/Montserrat.ttf','Mont');const {spawn}=require('child_process');const fs=require('fs');
const W=1080,H=1920,FPS=30;const cv=createCanvas(W,H);let c=cv.getContext('2d');const C0=c;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},L=(a,b,k)=>a+(b-a)*k;
const rnd=i=>{const v=Math.sin(i*127.1+11.7)*43758.5;return v-Math.floor(v)};
const rg=(x,y,r0,r1,...s)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);s.forEach((q,i)=>g.addColorStop(i/(s.length-1),q));return g};
const lg=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach((q,i)=>g.addColorStop(i/(s.length-1),q));return g};
const circ=(x,y,r,f)=>{c.beginPath();c.arc(x,y,r,0,7);if(f){c.fillStyle=f;c.fill()}};
// adega fixa
const cave=createCanvas(W,H);c=cave.getContext('2d');c.fillStyle='#2a1a10';c.fillRect(0,0,W,H);
for(let y=0,k=0;y<H;y+=64,k++)for(let x=-130+(k%2)*65;x<W;x+=130){const v=rnd(x*.37+k*9.1);c.fillStyle=`rgb(${96+v*42|0},${60+v*28|0},${36+v*16|0})`;c.beginPath();c.roundRect(x+4,y+4,122,56,9);c.fill()}
c.fillStyle='#160c06';c.beginPath();c.moveTo(150,H);c.lineTo(150,760);c.bezierCurveTo(150,180,930,180,930,760);c.lineTo(930,H);c.closePath();c.fill();
c.fillStyle=rg(540,620,20,620,'rgba(255,190,95,.8)','rgba(190,105,40,.42)','rgba(0,0,0,0)');c.fillRect(0,0,W,H);
c.strokeStyle='#6d4529';c.lineWidth=40;c.beginPath();c.moveTo(150,H);c.lineTo(150,760);c.bezierCurveTo(150,180,930,180,930,760);c.lineTo(930,H);c.stroke();
for(const s of[0,1])for(let r=0;r<9;r++)for(let q=0;q<2;q++){const x=s?870-q*92:210+q*92,y=1010+r*100;c.fillStyle='#3b2413';c.fillRect(x-46,y+34,92,10);circ(x,y,38,'#0d1c10');c.fillStyle=rg(x-10,y-12,2,38,'#4f8a4a','#1f4424','#0b1a0e');circ(x,y,34);c.fill();circ(x,y,15,'#0a170c')}
c=C0;
function fundo(z,esc=.25){c.save();c.translate(540,1200);c.scale(z,z);c.translate(-540,-1200);c.drawImage(cave,0,0);c.restore();c.fillStyle=`rgba(0,0,0,${esc})`;c.fillRect(0,0,W,H)}
function gPath(){c.beginPath();c.moveTo(-104,-14);c.lineTo(-104,-300);c.bezierCurveTo(-104,-430,-38,-440,-35,-560);c.lineTo(-35,-640);c.lineTo(35,-640);c.lineTo(35,-560);c.bezierCurveTo(38,-440,104,-430,104,-300);c.lineTo(104,-14);c.quadraticCurveTo(104,0,88,0);c.lineTo(-88,0);c.quadraticCurveTo(-104,0,-104,-14);c.closePath()}
function garrafa(o={}){c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=40;gPath();c.fillStyle='#12301a';c.fill();c.restore();c.save();gPath();c.clip();
 c.fillStyle=lg(-104,0,104,0,'#1c4a26','#5da05a','#8fc46e','#4d9150','#173f20');c.fillRect(-110,-660,220,670);
 if(o.dentro)o.dentro();c.fillStyle=lg(-104,0,104,0,'rgba(0,0,0,.45)','rgba(0,0,0,0)','rgba(0,0,0,0)','rgba(0,0,0,.45)');c.fillRect(-110,-660,220,670);
 c.fillStyle='rgba(255,255,255,.34)';c.beginPath();c.roundRect(-82,-330,17,270,9);c.fill();c.beginPath();c.roundRect(-24,-610,9,120,5);c.fill();c.restore();
 gPath();c.strokeStyle='#0a1c0e';c.lineWidth=9;c.stroke();c.fillStyle='#2f6b35';c.beginPath();c.roundRect(-44,-632,88,24,9);c.fill();c.stroke();
 if(!o.aberta){c.fillStyle=lg(-46,0,46,0,'#8a8f97','#f1f3f5','#7c828a');c.beginPath();c.roundRect(-46,-668,92,40,9);c.fill();c.lineWidth=6;c.strokeStyle='#2c3036';c.stroke();for(let i=-3;i<4;i++){c.beginPath();c.moveTo(i*13,-660);c.lineTo(i*13,-634);c.lineWidth=3;c.stroke()}}}
function estouro(x,y,t,s=1,seed=0){if(t<0||t>1.7)return;c.save();if(t<.35){c.globalCompositeOperation='screen';c.fillStyle=rg(x,y,5,460*s,`rgba(255,250,220,${1-t/.35})`,`rgba(255,190,80,${.6*(1-t/.35)})`,'rgba(255,120,20,0)');c.fillRect(x-470*s,y-470*s,940*s,940*s);c.globalCompositeOperation='source-over'}
 for(let i=0;i<60;i++){const a=rnd(i+seed)*6.283,v=(380+rnd(i+seed+7)*1000)*s,px=x+Math.cos(a)*v*t*(1-.25*t),py=y+Math.sin(a)*v*t*(1-.25*t)+620*t*t,o=cl(1.7-t);
  if(i%2){c.save();c.translate(px,py);c.rotate(a+t*(rnd(i)*14-7));const r=(16+rnd(i+3)*34)*s;c.globalAlpha=o;c.fillStyle=['#69b565','#3e8a45','#b5e3a0'][i%3];c.strokeStyle='#143a1b';c.lineWidth=4;c.beginPath();c.moveTo(-r,-r*.5);c.lineTo(r,-r*.2);c.lineTo(r*.1,r*.8);c.closePath();c.fill();c.stroke();c.restore()}
  else{c.globalAlpha=o;circ(px,py,(8+rnd(i+5)*18)*s,i%4?'#fff6d8':'#ffe08a')}}c.restore()}
function chacoalha(t,am){c.translate(Math.sin(t*61)*am,Math.cos(t*53)*am)}
const EV=[-.16,2.75,3.45,4.2,5.0];
function mascara(t){const dt=Math.min(...EV.map(e=>t-e>=0?t-e:9));c.save();chacoalha(t,14*cl(1-dt/.4));if(!SEMF)fundo(1.03+t*.012,0);
 const X=540,Y=1345+Math.sin(t*2)*5,rec=-26*cl(1-dt/.45);c.save();c.translate(X+rec,Y);
 // corpo
 c.fillStyle=lg(-380,0,380,0,'#29405c','#4b6c93','#22364e');c.beginPath();c.moveTo(-470,620);c.bezierCurveTo(-450,330,-250,290,-120,270);c.lineTo(120,270);c.bezierCurveTo(250,290,450,330,470,620);c.closePath();c.fill();
 c.fillStyle='#8a5a34';c.beginPath();c.moveTo(-190,620);c.lineTo(-165,330);c.lineTo(165,330);c.lineTo(190,620);c.fill();c.strokeStyle='#5d3a1f';c.lineWidth=14;for(const s of[-1,1]){c.beginPath();c.moveTo(s*160,340);c.lineTo(s*120,268);c.stroke()}
 c.fillStyle='#d99d74';c.fillRect(-85,190,170,110);
 // cabeca
 c.fillStyle=rg(-60,-60,30,330,'#f5c79d','#e0a176','#a8683f');c.beginPath();c.ellipse(0,0,225,262,0,0,7);c.fill();
 const sus=cl(1-dt/.9),pisca=(t%2.3)>2.18?.1:1;for(const s of[-1,1]){c.save();c.translate(s*84,-28);c.scale(1,pisca);c.beginPath();c.ellipse(0,0,50+8*sus,56+14*sus,0,0,7);c.fillStyle='#fff';c.fill();c.strokeStyle='#4a2a18';c.lineWidth=6;c.stroke();circ(16*cl(1-dt/1)+6,4,21-6*sus,'#26160d');circ(16*cl(1-dt/1)+13,-5,7,'#fff');c.restore();c.strokeStyle='#4b2a14';c.lineWidth=20;c.lineCap='round';c.beginPath();c.moveTo(s*34,-112-22*sus);c.lineTo(s*134,-126+(8-26*sus));c.stroke()}
 c.fillStyle='#d58b5f';c.beginPath();c.ellipse(0,44,30,38,0,0,7);c.fill();c.fillStyle='#4b2a14';for(const s of[-1,1]){c.beginPath();c.moveTo(0,88);c.bezierCurveTo(s*50,66,s*105,82,s*136,124);c.bezierCurveTo(s*90,126,s*40,126,0,104);c.fill()}
 c.fillStyle='#5a1f16';c.beginPath();c.ellipse(0,158,40+12*sus,14+34*sus,0,0,7);c.fill();
 // mascara de ferro: tela + aro
 c.save();c.beginPath();c.ellipse(0,4,252,290,0,0,7);c.clip();c.fillStyle='rgba(30,34,40,.22)';c.fillRect(-260,-300,520,620);c.lineWidth=7;
 for(let k=0;k<2;k++){c.strokeStyle=k?'#b9c1ca':'#22272d';const d=k?0:4;for(let i=-5;i<=5;i++){c.lineWidth=k?5:8;c.beginPath();c.moveTo(i*30+d,-300);c.quadraticCurveTo(i*56+d,0,i*30+d,310);c.stroke()}for(let i=-5;i<=5;i++){c.beginPath();c.moveTo(-260,i*54+d);c.quadraticCurveTo(0,i*54+26+d,260,i*54+d);c.stroke()}}c.restore();
 c.beginPath();c.ellipse(0,4,256,294,0,0,7);c.strokeStyle='#1b1f24';c.lineWidth=50;c.stroke();c.strokeStyle=lg(-256,-290,256,290,'#eef2f5','#7d868f','#c9d0d6','#4f575f');c.lineWidth=36;c.stroke();
 for(let i=0;i<14;i++){const a=i/14*6.283+.2;circ(Math.cos(a)*256,4+Math.sin(a)*294,10,'#2a2f35');circ(Math.cos(a)*256-3,1+Math.sin(a)*294,5,'#dfe5ea')}
 // boina
 c.fillStyle=lg(0,-400,0,-240,'#5a4a3a','#33281d');c.beginPath();c.moveTo(-262,-196);c.bezierCurveTo(-310,-400,300,-440,268,-196);c.bezierCurveTo(120,-262,-120,-262,-262,-196);c.fill();
 // faiscas batendo na mascara
 if(dt<.35){for(let i=0;i<14;i++){const a=-1+rnd(i)*2,r=30+dt*600*rnd(i+2);c.strokeStyle=`rgba(255,225,130,${1-dt/.35})`;c.lineWidth=7;c.beginPath();c.moveTo(195+Math.cos(a)*r*.5,60+Math.sin(a)*r*.5);c.lineTo(195+Math.cos(a)*r,60+Math.sin(a)*r);c.stroke()}}
 c.restore();
 // garrafa na mao direita, antes de cada estouro
 const pos=[[880,1400],[880,1400],[205,1440],[880,1380],[215,1430]];
 if(!SEMF)[1,3].forEach(i=>{const a=i==1?.9:3.75;if(t>a&&t<EV[i]){const q=cl((t-a)/.25);c.save();c.translate(880+Math.sin(t*70)*(t>EV[i]-.7?7:1),1660+(1-q)*400);c.rotate(.1);c.scale(.8,.8);garrafa({dentro(){bolhas(t,40,.9)}});c.restore();c.fillStyle='#e0a176';c.strokeStyle='#8a5330';c.lineWidth=6;for(let k=0;k<4;k++){c.beginPath();c.roundRect(800,1540+k*42+(1-q)*400,120,38,19);c.fill();c.stroke()}}});
 if(!SEMF)EV.forEach((e,i)=>estouro(pos[i][0],pos[i][1],t-e,1,i*31));c.restore()}

let SEMF=0;const CAD=[];{const ord=[4,12,9,1,16,7,14,0,11,5,17,2,8,13,3,10,15,6];ord.forEach((k,i)=>{const s=k%2,col=(k>>1)%3,pr=k/6|0;CAD.push({e:.12+i*.27,x:s?828+col*92:68+col*92,y:1270+pr*255})})}
function cadeia(t){const dt=Math.min(...CAD.map(q=>t>=q.e?t-q.e:9));c.save();chacoalha(t,9*cl(1-dt/.3));fundo(1.06+t*.01,0);
 for(const s of[0,1])for(let p=0;p<3;p++){c.fillStyle=lg(0,1270+p*255,0,1300+p*255,'#a06a3a','#5a3719');c.fillRect(s?775:-20,1270+p*255,325,30)}
 for(const q of CAD)if(t<q.e){const k=q.e-t<.45?6:1;c.save();c.translate(q.x+Math.sin(t*66+q.e*9)*k,q.y);c.scale(.35,.35);garrafa({dentro(){bolhas(t,12,1.4)}});c.restore()}
 const ev=EV.slice();for(let i=0;i<5;i++)EV[i]=-99;EV[1]=dt<9?t-dt:-99;SEMF=1;c.save();c.translate(540,1920);c.scale(.8,.8);c.translate(-540,-1920);mascara(t);c.restore();SEMF=0;for(let i=0;i<5;i++)EV[i]=ev[i];
 CAD.forEach((q,i)=>estouro(q.x,q.y-110,t-q.e,.75,i*17));c.restore()}
function bolhas(t,n,v=1){for(let i=0;i<n;i++){const y=-((t*(60+rnd(i)*130)*v+rnd(i+4)*600)%600),lim=y>-330?92:y>-440?60:26,x=(rnd(i+8)*2-1)*lim*.9+Math.sin(t*3+i)*4;circ(x,y,3+rnd(i+1)*8,'rgba(255,255,225,.62)')}}
function fermento(x,y,r,t,i){c.save();c.translate(x,y);c.rotate(Math.sin(t*3+i)*.25);c.scale(1+.07*Math.sin(t*9+i),1-.07*Math.sin(t*9+i));c.fillStyle=rg(-r*.3,-r*.3,1,r*1.2,'#fff3c4','#f0c763','#b98124');c.strokeStyle='#6b430e';c.lineWidth=4;c.beginPath();c.ellipse(0,0,r,r*.86,0,0,7);c.fill();c.stroke();for(const s of[-1,1]){circ(s*r*.33,-r*.12,r*.2,'#fff');circ(s*r*.33+1,-r*.1,r*.11,'#1d1206')}c.beginPath();c.arc(0,r*.2,r*.28,.1,3.04);c.strokeStyle='#6b1f10';c.lineWidth=4;c.stroke();c.restore()}
function ferment(t){fundo(1.12+t*.01,.2);c.fillStyle=rg(540,1450,50,620,'rgba(255,205,90,.42)','rgba(0,0,0,0)');c.fillRect(0,0,W,H);c.save();c.translate(540,1840);const z=1.14+t*.01;c.scale(z,z);
 garrafa({dentro(){c.fillStyle=lg(0,-600,0,0,'#f8e69a','#eec14c');c.globalAlpha=.8;c.fillRect(-110,-575,220,580);c.globalAlpha=1;bolhas(t,Math.min(110,20+t*22|0));for(let i=0;i<9;i++){const x=(rnd(i+3)*2-1)*66+Math.sin(t*1.5+i*2)*10,y=-45-i*31+Math.cos(t*1.8+i)*12;fermento(x,y,19+rnd(i)*8,t,i)}}});c.restore()}
function pressao(t){const p=ez(t/2.6);c.save();chacoalha(t,2+6*p);fundo(1.14,.2);c.fillStyle=rg(330,1480,40,560,`rgba(255,${200-120*p|0},60,${.35+.3*p})`,'rgba(0,0,0,0)');c.fillRect(0,0,W,H);
 c.save();c.translate(300+Math.sin(t*50)*7*p,1820);const z=1.18*(1+.022*p*Math.sin(t*24));c.scale(z,z);garrafa({dentro(){c.globalAlpha=.8;c.fillStyle=lg(0,-600,0,0,'#f8e69a','#eec14c');c.fillRect(-110,-575,220,580);c.globalAlpha=1;bolhas(t,110,2)}});c.restore();
 // manometro
 const X=755,Y=1350,R=215;c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=40;circ(X,Y,R+26,'#b48a3a');c.restore();circ(X,Y,R+26,lg(X-R,Y-R,X+R,Y+R,'#ffe6a3','#a87523','#f0c869'));circ(X,Y,R,'#fbf6ea');
 const an=v=>2.45+v/7*4.52;c.lineCap='butt';for(const[a,b,f]of[[0,2.6,'#49a35a'],[2.6,4.6,'#f0b429'],[4.6,7,'#d93a2b']]){c.beginPath();c.arc(X,Y,R-32,an(a),an(b));c.strokeStyle=f;c.lineWidth=34;c.stroke()}
 c.lineCap='round';for(let i=0;i<=7;i++){const a=an(i);c.strokeStyle='#2a2018';c.lineWidth=6;c.beginPath();c.moveTo(X+Math.cos(a)*(R-64),Y+Math.sin(a)*(R-64));c.lineTo(X+Math.cos(a)*(R-14),Y+Math.sin(a)*(R-14));c.stroke()}
 const a=an(6*p+(p>.95?Math.sin(t*40)*.09:0));c.strokeStyle='#1c1410';c.lineWidth=15;c.beginPath();c.moveTo(X-Math.cos(a)*40,Y-Math.sin(a)*40);c.lineTo(X+Math.cos(a)*(R-52),Y+Math.sin(a)*(R-52));c.stroke();circ(X,Y,24,'#1c1410');circ(X,Y,10,'#e6b84f');
 // pneu na marca dele
 const txt=(q,x,y,f,z)=>{c.font='800 '+z+'px Mont';c.textAlign='center';c.lineJoin='round';c.strokeStyle='#000';c.lineWidth=12;c.strokeText(q,x,y);c.fillStyle=f;c.fillText(q,x,y)};
 const m=an(2.2),mx=X+Math.cos(m)*(R+62),my=Y+Math.sin(m)*(R+62);c.save();c.translate(mx,my);circ(0,0,62,'#15161a');for(let i=0;i<16;i++){c.save();c.rotate(i/16*6.283);c.fillStyle='#33363e';c.fillRect(-5,-65,10,14);c.restore()}circ(0,0,38,'#c9ced6');circ(0,0,32,'#7e858f');for(let i=0;i<5;i++){c.save();c.rotate(i/5*6.283);c.fillStyle='#dfe3e8';c.fillRect(-6,-34,12,34);c.restore()}circ(0,0,10,'#4a5058');c.restore();txt('PNEU',mx+8,my-82,'#fff',46);
 if(p>.9){const k=1+.06*Math.sin(t*12);c.save();c.translate(X,1672);c.scale(k,k);txt('CHAMPANHE',0,0,'#ff5a45',66);c.restore()}
 c.restore()}
function degola(t){const g=ez((t-.1)/1.0),f=ez((t-1.1)/.9),vir=ez((t-2.15)/.45),tp=t-2.75;c.save();chacoalha(t,tp>0?10*cl(1-tp/.5):0);fundo(1.1,.2);c.fillStyle=rg(540,1400,60,640,`rgba(${L(255,120,f)|0},${L(205,200,f)|0},${L(90,255,f)|0},.36)`,'rgba(0,0,0,0)');c.fillRect(0,0,W,H);
 const A=L(Math.PI,.62,vir),s=1.22,cx=L(540,430,vir),cy=L(1365,1480,vir);c.save();c.translate(cx,cy);c.rotate(A);c.scale(s,s);c.translate(0,320);
 const sai=tp>0;garrafa({aberta:sai,dentro(){c.globalAlpha=.8;c.fillStyle=lg(0,-600,0,0,'#f8e69a','#eec14c');c.fillRect(-110,-640,220,645);c.globalAlpha=1;bolhas(t,40,sai?3:.4);
  if(!sai)for(let i=0;i<46;i++){const x0=(rnd(i+3)*2-1)*88,y0=-40-rnd(i+5)*290,x1=(rnd(i+6)*2-1)*24,y1=-632+rnd(i+9)*58,k=ez(g*1.5-rnd(i)*.5);const yy=L(y0,y1,k),mxx=yy<-440?27:88;circ(cl(L(x0,x1,k),-mxx,mxx),yy,8+rnd(i+2)*8,i%2?'#a8752c':'#7d5218')}
  if(f>0&&!sai){c.fillStyle=`rgba(190,232,255,${.72*f})`;c.fillRect(-40,-645,80,130)}}});
 if(f>0&&tp<.9){const o=f*cl(1-tp/.9);c.globalAlpha=o;for(let i=0;i<34;i++){const y=-665+rnd(i)*150,x=(i%2?1:-1)*(36+rnd(i+1)*12);c.save();c.translate(x,y);c.rotate(rnd(i+2)*3);c.strokeStyle=i%3?'#e9f8ff':'#8fd3ff';c.lineWidth=5;for(let k=0;k<3;k++){c.rotate(1.047);c.beginPath();c.moveTo(-13,0);c.lineTo(13,0);c.stroke()}c.restore()}c.globalAlpha=1}
 if(sai){const al=cl(tp/.25);for(let i=0;i<150;i++){const v=((tp*1.9+rnd(i))%1),y=-640-v*560*al,x=(rnd(i+2)*2-1)*(22+v*120);c.globalAlpha=cl(1.15-v);circ(x,y+v*v*70,(10+rnd(i+4)*20)*(1+v*.5),i%3?'#fffbe9':'#ffe9a6')}c.globalAlpha=1;
  const d=tp*900;c.save();c.translate(0,-680-d*.75);c.rotate(tp*7);c.fillStyle='#cfeeff';c.strokeStyle='#4f9cc9';c.lineWidth=6;c.beginPath();c.roundRect(-34,-52,68,104,14);c.fill();c.stroke();for(let i=0;i<12;i++)circ(-20+rnd(i)*40,-32+rnd(i+4)*64,9,i%2?'#a8752c':'#7d5218');c.restore();
  c.save();c.translate(70+d*.3,-700-d*.62);c.rotate(tp*13);c.fillStyle='#dfe3e7';c.strokeStyle='#2c3036';c.lineWidth=6;c.beginPath();c.roundRect(-42,-16,84,32,8);c.fill();c.stroke();c.restore()}
 c.restore();c.restore()}

// ---------- versao explicada: um filme so, guiado pelas palavras da narracao ----------
const J=JSON.parse(fs.readFileSync('/home/claude/pub/estudio/curiosidades/saida/2026-12-31-champanhe-explicado.json'));
const DUR=J.duracao,F=J.tempos.map(x=>x[0]),P=J.palavras;
const pw=(q,n=1)=>{let k=0;for(const[w,t]of P)if(w.toLowerCase().replace(/[.,!]/g,'')===q&&++k===n)return t;throw Error('palavra '+q+n)};
const K={expl:pw('explodiam'),fech:pw('fechado'),acu:pw('açúcar'),fer:pw('fermento'),come:pw('come'),solta:pw('solta'),preso:pw('preso'),quase:pw('quase'),pneu:pw('pneu'),vidro:pw('vidro'),ag:pw('aguentava'),morto:pw('morto'),desce:pw('desce'),gar:pw('gargalo'),cong:pw('congelado'),cospe:pw('cospe'),est:pw('estourar')};
function T(q,x,y,f,z,k=1,al='center'){if(k<=0)return;c.save();c.translate(x,y);c.scale(k,k);c.font='800 '+z+'px Mont';c.textAlign=al;c.lineJoin='round';c.strokeStyle='#140a04';c.lineWidth=z*.24;c.strokeText(q,0,0);c.fillStyle=f;c.fillText(q,0,0);c.restore()}
const pop=(t,a,d=.28)=>{const u=cl((t-a)/d);return u<=0?0:1+.35*Math.sin(u*Math.PI)*(1-u)-(1-u)*(1-u)};
function etapa(n,q,t,a){const k=pop(t,a);if(k<=0)return;c.save();c.translate(540,470);c.scale(k,k);c.font='800 74px Mont';const w=c.measureText(q).width,tot=w+150;c.fillStyle='rgba(20,10,4,.82)';c.beginPath();c.roundRect(-tot/2-28,-72,tot+56,144,72);c.fill();c.strokeStyle='#f0be50';c.lineWidth=7;c.stroke();circ(-tot/2+44,0,56,'#f0be50');c.font='800 78px Mont';c.textAlign='center';c.fillStyle='#24130a';c.fillText(n,-tot/2+44,28);c.font='800 74px Mont';c.textAlign='left';c.fillStyle='#fff';c.fillText(q,-tot/2+122,27);c.restore()}
function seta(x0,y0,x1,y1,k,f='#fff'){if(k<=0)return;const x=L(x0,x1,k),y=L(y0,y1,k),a=Math.atan2(y1-y0,x1-x0);for(const[w,cor]of[[26,'#140a04'],[14,f]]){c.strokeStyle=cor;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(x0,y0);c.lineTo(x,y);c.moveTo(x+Math.cos(a+2.5)*38,y+Math.sin(a+2.5)*38);c.lineTo(x,y);c.lineTo(x+Math.cos(a-2.5)*38,y+Math.sin(a-2.5)*38);c.stroke()}}
const cubo=(x,y,r,a)=>{c.save();c.translate(x,y);c.rotate(a);c.fillStyle='#fff';c.strokeStyle='#8fa3b8';c.lineWidth=3;c.beginPath();c.roundRect(-r,-r,2*r,2*r,r*.3);c.fill();c.stroke();c.fillStyle='rgba(150,180,210,.45)';c.fillRect(-r+3,r*.3,2*r-6,r*.6);c.restore()};
const liquido=()=>{c.globalAlpha=.8;c.fillStyle=lg(0,-600,0,0,'#f8e69a','#eec14c');c.fillRect(-110,-645,220,650);c.globalAlpha=1};
// 1: entra acucar e fermento, tampa fecha, o fermento come e solta gas
function et1(t){const t0=F[2];fundo(1.12+(t-t0)*.008,.2);c.fillStyle=rg(540,1450,50,620,'rgba(255,205,90,.42)','rgba(0,0,0,0)');c.fillRect(0,0,W,H);
 const gas=cl((t-K.come)/(K.solta-K.come+.5)),tampa=cl((t-K.come+.45)/.22);c.save();c.translate(540,1850);const z=1.14;c.scale(z,z);
 const ap=(i,tp)=>cl((t-tp-.04*i)/.6);
 garrafa({aberta:tampa<1,dentro(){liquido();bolhas(t,gas*110|0,1);
  for(let i=0;i<14;i++){const k=ap(i,K.acu-.45),co=cl((t-K.come-i*.13)/.25);if(k<1||co>=1)continue;const x=(rnd(i+40)*2-1)*80;cubo(x,-28-(i/5|0)*27-rnd(i)*8,13*(1-co),rnd(i+2)*3)}
  for(let i=0;i<8;i++){const k=ap(i,K.fer-.4);if(k<1)continue;const viva=cl((t-K.come)/.4),x=(rnd(i+3)*2-1)*64+Math.sin(t*2+i*2)*14,y=-60-i*(20+14*viva)+Math.cos(t*2.4+i)*12;fermento(x,y,(17+rnd(i)*6)*(1+.28*gas),t*(1+viva),i)}}});
 for(let i=0;i<14;i++){const k=ap(i,K.acu-.45);if(k>0&&k<1)cubo(L(-260+rnd(i)*60,0,Math.min(1,k*1.5)),L(-860,-640,k*k)+ (k>.7?(k-.7)*900:0),15,t*6+i)}
 for(let i=0;i<8;i++){const k=ap(i,K.fer-.4);if(k>0&&k<1)fermento(L(260-rnd(i)*60,0,Math.min(1,k*1.5)),L(-860,-640,k*k)+(k>.7?(k-.7)*900:0),18,t,i)}
 if(tampa>0&&tampa<1){c.save();c.translate(0,-260*(1-tampa));c.fillStyle='#e4e7ea';c.strokeStyle='#2c3036';c.lineWidth=6;c.beginPath();c.roundRect(-46,-668,92,40,9);c.fill();c.stroke();c.restore()}
 c.restore();
 const some=1-cl((t-K.come)/.25);T('AÇÚCAR',200,1190,'#fff',60,pop(t,K.acu)*some);T('FERMENTO',868,1190,'#f5cf6b',60,pop(t,K.fer)*some);
 const kg=pop(t,K.solta);if(kg>0){T('GÁS!',860,1480,'#bfe9ff',96,kg*(1+.05*Math.sin(t*10)));seta(780,1520,672,1600,cl((t-K.solta-.1)/.25),'#bfe9ff')}
 if(t>K.come+.1&&t<K.solta+1.4){T('NHAC!',225,1500,'#f5cf6b',70,pop(t,K.come+.1));seta(290,1535,412,1640,cl((t-K.come-.2)/.25),'#f5cf6b')}
 etapa('1','FERMENTA',t,F[2]+.05)}
// 2: gas preso, pressao x pneu, vidro antigo racha e explode
function et2(t){const p=ez((t-K.quase+.2)/(K.pneu-K.quase+.1)),rac=cl((t-K.vidro)/(K.ag-K.vidro+.1)),te=t-K.ag-.12;c.save();chacoalha(t,te>0?22*cl(1-te/.6):1+5*p+6*rac);fundo(1.14,.2);
 c.fillStyle=rg(320,1480,40,600,`rgba(255,${200-130*p|0},60,${.35+.3*p})`,'rgba(0,0,0,0)');c.fillRect(0,0,W,H);
 if(te<0){c.save();c.translate(300+Math.sin(t*50)*(6*p+5*rac),1820);const z=1.16*(1+.02*p*Math.sin(t*24));c.scale(z,z);garrafa({dentro(){liquido();bolhas(t,110,1+p*1.4);if(p<.5||1){for(let i=0;i<6;i++){const u=(t*1.5+i/6)%1,y=-120-i*70;c.strokeStyle=`rgba(190,233,255,${.9*(1-u)})`;c.lineWidth=8;for(const s of[-1,1]){const x=s*(20+u*(y>-320?66:26));c.beginPath();c.moveTo(x-s*14,y-14);c.lineTo(x,y);c.lineTo(x-s*14,y+14);c.stroke()}}}}});
  if(rac>0){c.save();gPath();c.clip();c.lineCap='round';for(let j=0;j<7;j++){let x=40-rnd(j)*70,y=-250+rnd(j+1)*60,a=j/7*6.283;const n=1+rac*7|0;for(const[w,f]of[[11,'#0a1c0e'],[5,'#f4ffe9']]){let xx=x,yy=y;c.strokeStyle=f;c.lineWidth=w;c.beginPath();c.moveTo(xx,yy);for(let k=0;k<n;k++){const b=a+(rnd(j*9+k)-.5)*1.5;xx+=Math.cos(b)*30;yy+=Math.sin(b)*30;c.lineTo(xx,yy)}c.stroke()}}c.restore()}c.restore()}
 const X=755,Y=1350,R=215,an=v=>2.45+v/7*4.52;c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=40;circ(X,Y,R+26,'#b48a3a');c.restore();circ(X,Y,R+26,lg(X-R,Y-R,X+R,Y+R,'#ffe6a3','#a87523','#f0c869'));circ(X,Y,R,'#fbf6ea');c.lineCap='butt';for(const[a,b,f]of[[0,2.6,'#49a35a'],[2.6,4.6,'#f0b429'],[4.6,7,'#d93a2b']]){c.beginPath();c.arc(X,Y,R-32,an(a),an(b));c.strokeStyle=f;c.lineWidth=34;c.stroke()}
 c.lineCap='round';const A=an(L(1.1*cl((t-F[3])/.8),6,p)+(p>.95?Math.sin(t*40)*.14:0));c.strokeStyle='#1c1410';c.lineWidth=15;c.beginPath();c.moveTo(X-Math.cos(A)*40,Y-Math.sin(A)*40);c.lineTo(X+Math.cos(A)*(R-52),Y+Math.sin(A)*(R-52));c.stroke();circ(X,Y,24,'#1c1410');circ(X,Y,10,'#e6b84f');
 const m=an(2.2),mx=X+Math.cos(m)*(R+62),my=Y+Math.sin(m)*(R+62),kp=pop(t,K.quase-.1);if(kp>0){c.save();c.translate(mx,my);c.scale(kp,kp);circ(0,0,62,'#15161a');for(let i=0;i<16;i++){c.save();c.rotate(i/16*6.283);c.fillStyle='#33363e';c.fillRect(-5,-65,10,14);c.restore()}circ(0,0,38,'#c9ced6');circ(0,0,32,'#7e858f');for(let i=0;i<5;i++){c.save();c.rotate(i/5*6.283);c.fillStyle='#dfe3e8';c.fillRect(-6,-34,12,34);c.restore()}circ(0,0,10,'#4a5058');c.restore();T('PNEU',mx+8,my-82,'#fff',46,kp)}
 if(p>.85)T('CHAMPANHE',X,1680,'#ff6a50',66,pop(t,K.pneu-.2)*(1+.04*Math.sin(t*12)));
 if(te>=0){for(let i=0;i<3;i++)estouro(300,1560-i*130,te-i*.05,1.25,i*41+3)}
 c.restore();etapa('2','GÁS PRESO',t,F[3]+.05)}
// 3: garrafa de cabeca pra baixo, fermento morto desce, congela, abre e o gas cospe
function morto(x,y,r,i){c.save();c.translate(x,y);c.rotate(rnd(i)*2-1);c.fillStyle='#a8752c';c.strokeStyle='#5d3b10';c.lineWidth=4;c.beginPath();c.ellipse(0,0,r,r*.86,0,0,7);c.fill();c.stroke();c.strokeStyle='#2b1905';c.lineWidth=3;for(const s of[-1,1]){const e=s*r*.36,q=r*.16;c.beginPath();c.moveTo(e-q,-q*1.6);c.lineTo(e+q,q*.4);c.moveTo(e+q,-q*1.6);c.lineTo(e-q,q*.4);c.stroke()}c.restore()}
function et3(t){const t0=F[4],gira=ez((t-t0-.15)/.65),g=cl((t-K.desce+.25)/1.15),f=ez((t-K.cong+.1)/.6),tp=t-K.cospe-.05,vir=ez((t-K.cospe+.5)/.45);c.save();chacoalha(t,tp>0?12*cl(1-tp/.5):0);fundo(1.1,.2);c.fillStyle=rg(540,1400,60,640,`rgba(${L(255,120,f)|0},${L(205,200,f)|0},${L(90,255,f)|0},.36)`,'rgba(0,0,0,0)');c.fillRect(0,0,W,H);
 const A=gira*Math.PI-vir*(Math.PI-.62),s=1.14,cx=L(540,430,vir),cy=L(1430,1500,vir),sai=tp>0;c.save();c.translate(cx,cy);c.rotate(A);c.scale(s,s);c.translate(0,320);
 garrafa({aberta:sai,dentro(){liquido();bolhas(t,40,sai?3:.4);if(!sai)for(let i=0;i<24;i++){const x0=(rnd(i+3)*2-1)*80,y0=-24-(i/6|0)*28,x1=(rnd(i+6)*2-1)*16,y1=-622+(i/3|0)*15,k=ez(g*1.5-rnd(i)*.5),yy=L(y0,y1,k),lim=yy<-440?20:80;morto(cl(L(x0,x1,k),-lim,lim),yy,L(17,11,k),i)}
  if(f>0&&!sai){c.fillStyle=`rgba(190,232,255,${.6*f})`;c.fillRect(-40,-645,80,150)}}});
 if(f>0&&tp<.9){c.globalAlpha=f*cl(1-Math.max(0,tp)/.9);for(let i=0;i<38;i++){const y=-665+rnd(i)*170,x=(i%2?1:-1)*(38+rnd(i+1)*14);c.save();c.translate(x,y);c.rotate(rnd(i+2)*3);c.strokeStyle=i%3?'#e9f8ff':'#8fd3ff';c.lineWidth=5;for(let k=0;k<3;k++){c.rotate(1.047);c.beginPath();c.moveTo(-13,0);c.lineTo(13,0);c.stroke()}c.restore()}c.globalAlpha=1}
 if(sai){const al=cl(tp/.25);for(let i=0;i<150;i++){const v=(tp*1.9+rnd(i))%1,y=-640-v*560*al,x=(rnd(i+2)*2-1)*(22+v*120);c.globalAlpha=cl(1.15-v);circ(x,y+v*v*70,(10+rnd(i+4)*20)*(1+v*.5),i%3?'#fffbe9':'#ffe9a6')}c.globalAlpha=1;const d=tp*620;c.save();c.translate(-30,-700-d*.75);c.rotate(tp*5);c.fillStyle='#cfeeff';c.strokeStyle='#4f9cc9';c.lineWidth=7;c.beginPath();c.roundRect(-48,-70,96,140,18);c.fill();c.stroke();for(let i=0;i<8;i++)morto(-24+(i%3)*24,-44+(i/3|0)*38,14,i);c.restore()}
 c.restore();
 if(!sai){const o=1-vir;T('FERMENTO',205,1500,'#f5cf6b',56,pop(t,K.morto-.2)*(t<K.gar?1:0));T('MORTO',205,1562,'#f5cf6b',56,pop(t,K.morto-.2)*(t<K.gar?1:0));if(t>K.desce&&t<K.cong)seta(800,1330,800,1640,cl((t-K.desce)/.5),'#f5cf6b');T('CONGELA!',250,1720,'#bfe9ff',66,pop(t,K.cong)*o)}
 c.restore();etapa('3','LIMPA',t,F[4]+.05)}
// final: rolha estoura e fogos
function fim(t){const t0=F[5],te=t-K.est-.1;c.save();chacoalha(t,te>0?12*cl(1-te/.4):0);c.fillStyle=lg(0,0,0,H,'#0a1030','#25204f','#4a2c4c');c.fillRect(0,0,W,H);for(let i=0;i<80;i++)circ(rnd(i)*W,rnd(i+1)*1300,1.5+rnd(i+2)*2.5,`rgba(255,255,255,${.3+.5*rnd(i+3)})`);
 for(let j=0;j<7;j++){const a=te-(j?.15+j*.36:.05),x=[300,800,180,620,900,420,740][j],y=[420,300,640,200,620,260,520][j];if(a<0||a>1.6)continue;const R=360*(1-Math.exp(-a*3.2)),co=['#ffd45e','#ff6a6a','#7fd6ff','#b9ff8a','#ff9be0','#ffd45e','#fff'][j];c.globalAlpha=cl(1.6-a);for(let i=0;i<40;i++){const an=i/40*6.283,r=R*(.55+.45*rnd(i+j*9));c.strokeStyle=co;c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(x+Math.cos(an)*r*.78,y+Math.sin(an)*r*.78+a*a*50);c.lineTo(x+Math.cos(an)*r,y+Math.sin(an)*r+a*a*60);c.stroke()}c.globalAlpha=1}
 c.save();c.translate(540,1890);c.rotate(.1+Math.sin(t*(te<0?30:3))*(te<0?.012:.02));c.scale(1.12,1.12);garrafa({aberta:true,dentro(){liquido();bolhas(t,60,te>0?3:1)}});
 if(te>0){for(let i=0;i<170;i++){const v=(te*1.5+rnd(i))%1,al=cl(te/.25),x=(rnd(i+2)*2-1)*(24+v*230),y=-640-560*al*(v*1.5-v*v*.95);c.globalAlpha=cl(1.2-v);circ(x,y,(10+rnd(i+4)*20)*(1+v*.3),i%3?'#fffbe9':'#ffe9a6')}c.globalAlpha=1}
 const ry=te>0?-690-te*1500:-672;if(ry>-2400){c.save();c.translate(te>0?te*260:0,ry);c.rotate(te>0?te*9:0);c.fillStyle='#d9ab6d';c.strokeStyle='#6b451c';c.lineWidth=7;c.beginPath();c.roundRect(-34,-18,68,64,8);c.fill();c.stroke();c.fillStyle='#e8bf86';c.beginPath();c.ellipse(0,-34,54,36,0,0,7);c.fill();c.stroke();c.restore()}
 c.restore();c.restore()}
// abertura: mascara; "explodiam" dispara a cadeia
function filme(t){const X=.35;const cenas=[[0,u=>{EV[0]=-.16;EV[1]=K.expl-1.75;EV[2]=EV[3]=EV[4]=99;mascara(u)}],[K.expl-.45,u=>cadeia(u-(K.expl-.45))],[F[2]-.1,et1],[F[3]-.1,et2],[F[4]-.1,et3],[F[5]-.1,fim]];let i=cenas.length-1;while(t<cenas[i][0])i--;cenas[i][1](t);const d=t-cenas[i][0];if(i>1&&d<.14){c.setTransform(1,0,0,1,0,0);c.fillStyle=`rgba(255,240,205,${.55*(1-d/.14)})`;c.fillRect(0,0,W,H)}}
const a=process.argv,base={filme,cadeia,mascara,ferment,pressao,degola}[a[2]],fn=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle='#000';c.fillRect(0,0,W,H);base(Math.max(0,t-(a[3]=='fotos'?0:1.5)))};
if(a[3]=='fotos'){const ts=a[4].split(',').map(Number),g=createCanvas(ts.length*300,533),x=g.getContext('2d');ts.forEach((t,i)=>{fn(t);x.drawImage(cv,i*300,0,300,533)});fs.writeFileSync(a[5],g.toBuffer('image/jpeg',88))}
else{const n=Math.round(+a[3]*FPS),q=spawn('ffmpeg',['-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',`${W}x${H}`,'-r',''+FPS,'-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',a[4]],{stdio:['pipe','inherit','inherit']});(async()=>{for(let f=0;f<n;f++){fn(f/FPS);if(!q.stdin.write(Buffer.from(c.getImageData(0,0,W,H).data.buffer)))await new Promise(r=>q.stdin.once('drain',r))}q.stdin.end()})()}
