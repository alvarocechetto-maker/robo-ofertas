// EPISODIO 5 — MUNDO GIGANTE: O QUINTAL (30/12/2026)
// pecas novas: quintal (cenario em miniatura), bigode (gato vilao fixo, cabeca de frente), pata, formiga gigante,
// mangueira, gota, poca, joaninha (mae e bebe), patoB (patinho de borracha), margarida
const PQ=['#cfeeff','#b4e3fb','#9fd6f5','#8fcf73','#6bb35c','#ffffff'],PEND=['#d6f1ff','#bfe6fb','#a6d8f2','#8fcf73','#5fa850','#ffffff'];
const GR='#5fb35a',GR2='#3f8f45',GR3='#74c768',DIRT='#c8935a',DIRT2='#a8743f',OR='#f29a3e',OR2='#cf6f1c';
const LWk=k=>Math.min(12,5/k);
function lamina(x,y,h,w,b,col,lw=4){c.beginPath();c.moveTo(x-w,y);c.quadraticCurveTo(x-w*.5+b*.3,y-h*.55,x+b,y-h);c.quadraticCurveTo(x+w*.5+b*.3,y-h*.5,x+w,y);c.closePath();P(col,INK,lw);
 c.beginPath();c.moveTo(x,y-6);c.quadraticCurveTo(x+b*.2,y-h*.5,x+b*.8,y-h*.88);P(null,'rgba(255,255,255,.22)',3)}
function margarida(x,y,h,k,T,sw=0){const tx=x+S(T*1.3+x)*6*sw,ty=y-h;line([[x,y],[(x+tx)/2+8,(y+ty)/2],[tx,ty]],14*k+6,INK);line([[x,y],[(x+tx)/2+8,(y+ty)/2],[tx,ty]],14*k,GR2);
 at(x+6,y-h*.4,()=>{c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(50,-40,96,-10);c.quadraticCurveTo(50,10,0,0);P(GR,INK,4)},k);
 at(tx,ty,()=>{for(let i=0;i<12;i++){const a=i*.5236;ell(C(a)*58,S(a)*58,40,16,'#fff',INK,4,a)}circ(0,0,38,'#ffc933',INK,5);circ(-8,-8,12,'rgba(255,255,255,.4)',null)},k)}
// cenario: quintal visto do chao. o.back(): atras da grama (ex.: Bigode espiando), o.mid(): na frente da grama, atras da estrada
function quintal(cam,T,o={}){const FY=CL-62;
 c.fillStyle=PQ[0];c.fillRect(-300,-300,W+600,H+600);c.fillStyle=PQ[1];c.fillRect(-300,-300,W+600,330);c.fillStyle=PQ[2];c.fillRect(-300,-300,W+600,190);
 for(let i=0;i<4;i++){const x=((i*230-cam*.03)%920+920)%920-170,y=95+rnd(i)*60;c.fillStyle='#fff';c.beginPath();c.ellipse(x,y,70,20,0,0,7);c.ellipse(x+26,y-16,36,24,0,0,7);c.ellipse(x-22,y-10,28,18,0,0,7);c.fill()}
 // cerca de madeira gigante ao longe
 const fo=cam*.08,f0=Math.floor(fo/150)-1;for(let i=f0;i<f0+6;i++){const x=i*150-fo;poly([[x+8,FY],[x+8,180],[x+75,130],[x+142,180],[x+142,FY]],'#e6b884',INK,4);line([[x+40,220],[x+44,FY-40]],3,'#c99560');line([[x+104,260],[x+100,FY-60]],3,'#c99560');circ(x+75,250,5,'#a47344',null);circ(x+75,470,5,'#a47344',null)}
 c.fillStyle='rgba(120,90,60,.12)';c.fillRect(-300,180,W+600,FY-180);
 if(o.back)o.back();
 // flores e trevos gigantes (fundo)
 const fl=cam*.25;if(o.flores!==false)for(let i=Math.floor(fl/420)-1;i<Math.floor(fl/420)+3;i++){const x=i*420-fl+120+rnd(i+7)*90;margarida(x,FY+10,330+rnd(i)*120,.8+rnd(i+2)*.3,T,1)}
 // grama gigante do meio
 const gm=cam*.45,g0=Math.floor(gm/62)-2;for(let i=g0;i<g0+14;i++){const x=i*62-gm,h=250+rnd(i)*230,b=(rnd(i+3)-.5)*130,w=20+rnd(i+5)*14;lamina(x,FY+14,h,w,b,[GR,GR3,GR2][((i%3)+3)%3])}
 c.fillStyle='#7cc35f';c.fillRect(-300,FY,W+600,H+400);line([[-300,FY],[W+300,FY]],5);
 for(let i=Math.floor(cam*.6/48)-2;i<Math.floor(cam*.6/48)+14;i++){const x=i*48-cam*.6;lamina(x,FY+30,26+rnd(i+9)*24,7,(rnd(i)-.5)*16,GR3,3)}
 if(o.mid)o.mid();
 // estrada de terra
 c.fillStyle=DIRT;c.beginPath();c.moveTo(-300,CL-6);for(let x=-300;x<=W+300;x+=30)c.lineTo(x,CL-8+S((x+cam)*.07)*3);c.lineTo(W+300,CL+56);c.lineTo(-300,CL+56);c.closePath();P(DIRT,null);
 line([[-300,CL-8],[W+300,CL-8]],5);line([[-300,CL+56],[W+300,CL+56]],5);
 const po=cam,p0=Math.floor(po/70)-2;for(let i=p0;i<p0+12;i++){const x=i*70-po+rnd(i)*30,y=CL+4+rnd(i+1)*40;ell(x,y,6+rnd(i+2)*10,4+rnd(i+2)*5,i%2?'#b9ada0':'#d8cbb9',INK,3)}
 for(let i=p0;i<p0+12;i++){const x=i*70-po+rnd(i+30)*50;line([[x,CL+22+rnd(i+4)*20],[x+18,CL+22+rnd(i+4)*20]],3,DIRT2)}
 // frente
 c.fillStyle='#6dbb55';c.fillRect(-300,CL+56,W+600,H+300);
 const ff=cam*1.35,q0=Math.floor(ff/40)-3;for(let i=q0;i<q0+20;i++){const x=i*40-ff,h=120+rnd(i+11)*100,b=(rnd(i+13)-.5)*60;lamina(x,H+40,h,16+rnd(i)*8,b,[GR2,GR,GR3][((i%3)+3)%3])}
 for(let i=q0;i<q0+20;i+=4){const x=i*40-ff+10;line([[x,CL+70],[x+12,CL+64]],3,'rgba(26,28,44,.25)')}}
// gato BIGODE (vilao fixo do Mundo Gigante): cabeca de frente; origem = centro da cabeca (~400 x 340 em k=1)
// m: curioso, preguica, susto, tonto, esperto. o.lx (-1..1) direcao do olhar, o.body (desenha peito)
function bigode(x,y,k,T,m='curioso',o={},r=0){at(x,y,()=>{const lw=LWk(k),lx=(o.lx||0)*12,bl=(T+(o.ph||0))%3.1<.12&&m!='tonto'&&m!='susto';
 if(o.body){ell(0,300,270,220,OR,INK,lw);ell(0,300,130,170,'#fff4e3',INK,lw*.8);[-1,1].forEach(s=>line([[s*230,230],[s*190,250]],lw*2,OR2))}
 [-1,1].forEach(s=>{poly([[s*190,-60],[s*175,-245],[s*60,-150]],OR,INK,lw);poly([[s*165,-90],[s*160,-200],[s*90,-145]],'#ffb3c1',null)});
 [-1,1].forEach(s=>poly([[s*180,10],[s*226,40],[s*192,52],[s*222,84],[s*170,90]],OR,INK,lw));
 ell(0,0,205,168,OR,INK,lw);
 [[0,-166,0,-118],[-42,-160,-32,-120],[42,-160,32,-120]].forEach(q=>line([[q[0],q[1]],[q[2],q[3]]],16,OR2));
 [-1,1].forEach(s=>{line([[s*200,-20],[s*160,-12]],10,OR2);line([[s*196,22],[s*164,24]],10,OR2)});
 ell(-40,62,50,38,'#fff4e3',null);ell(40,62,50,38,'#fff4e3',null);ell(0,98,36,22,'#fff4e3',null);
 c.beginPath();c.ellipse(-40,62,50,38,0,.2,3.4);P(null,'rgba(26,28,44,.15)',3);c.beginPath();c.ellipse(40,62,50,38,0,-.26,2.94);P(null,'rgba(26,28,44,.15)',3);
 // olhos
 [-80,80].forEach((ex,j)=>{const ey=-28;
  if(m=='tonto'){c.beginPath();for(let a=0;a<12;a+=.35){const rr=a*2.6;c.lineTo(ex+C(a+T*9)*rr,ey+S(a+T*9)*rr)}P(null,INK,5);return}
  if(bl){c.beginPath();c.arc(ex,ey+6,34,Math.PI+.3,-.3);P(null,INK,6);return}
  const R=m=='susto'?50:44;ell(ex,ey,R,R-4,'#d9ef6a',INK,lw);
  c.save();c.beginPath();c.ellipse(ex,ey,R,R-4,0,0,7);c.clip();
  if(m=='susto'){ell(ex+lx,ey,7,9,INK,null)}else if(m=='curioso'){ell(ex+lx,ey+2,22,28,INK,null);circ(ex+lx-8,ey-9,8,'#fff',null)}else{ell(ex+lx,ey+4,9,30,INK,null);circ(ex+lx-5,ey-6,5,'#fff',null)}
  if(m=='preguica'||m=='esperto'){const t=m=='esperto'?(j?-.25:.25):0;c.save();c.translate(ex,ey);c.rotate(t);c.fillStyle=OR;c.fillRect(-60,-70,120,m=='esperto'?66:62);c.restore()}
  c.restore();ell(ex,ey,R,R-4,null,INK,lw);
  if(m=='preguica'||m=='esperto'){const t=m=='esperto'?(j?-.25:.25):0;at(ex,ey,()=>line([[-44,-6],[44,-6]],lw*1.3),1,t)}
  if(m=='susto')line([[ex-30,ey-62],[ex+30,ey-66]],lw*1.6)});
 // nariz e boca
 poly([[-18,30],[18,30],[0,48]],'#ff8fa3',INK,lw*.8);line([[0,48],[0,60]],lw*.8);
 if(m=='susto')ell(0,92,22,26,'#7a1f2b',INK,lw*.8);
 else if(m=='esperto'){c.beginPath();c.moveTo(-34,66);c.quadraticCurveTo(0,82,40,56);P(null,INK,lw*.9)}
 else{c.beginPath();c.arc(-15,60,15,.1,Math.PI-.3);P(null,INK,lw*.8);c.beginPath();c.arc(15,60,15,.3,Math.PI-.1);P(null,INK,lw*.8)}
 [-1,1].forEach(s=>[[-6,0],[10,2],[26,4]].forEach(([dy,dd])=>line([[s*70,58+dy],[s*(250+dd*3),30+dy*2.2+S(T*3+dy)*3]],lw*.55)));
 if(m=='tonto')for(let i=0;i<3;i++){const a=T*4+i*2.09;at(C(a)*150,-200+S(a)*26,()=>poly([[0,-14],[5,-5],[14,0],[5,5],[0,14],[-5,5],[-14,0],[-5,-5]],'#ffd43b',INK,4))}},k,r)}
// pata do Bigode; origem = centro da pata, perna sobe (-y). sola: mostra as almofadinhas
function pata(x,y,k,r=0,sola=true){at(x,y,()=>{const lw=LWk(k);box(-66,-900,132,900,60,OR,INK,lw);for(let i=1;i<6;i++)line([[-40,-i*130],[10,-i*130-14]],12,OR2);
 ell(0,0,96,70,OR,INK,lw);[[-56,40],[0,52],[56,40]].forEach(q=>ell(q[0],q[1],32,26,OR,INK,lw));
 if(sola){ell(0,6,36,26,'#ff9fb0',null);[[-56,44],[0,56],[56,44]].forEach(q=>ell(q[0],q[1]+2,13,10,'#ff9fb0',null))}},k,r)}
// formiga gigante de lado, frente p/ esquerda; origem = chao. m: bravo, feliz, susto. o.walk (fase), o.leg (agita as pernas)
function formiga(x,y,k,T,m='bravo',o={},r=0){at(x,y,()=>{const A='#b8452f',A2='#8a2f1f',lw=LWk(k),wk=o.walk||0,fl=o.leg||0;
 const legs=far=>{for(let i=0;i<3;i++){const bx=-20+i*22,ph=wk*14+i*2.1+(far?3.14:0)+fl*T*20,lift=Math.max(0,S(ph))*16,sw=C(ph)*18;const kx=bx+(i-1)*44+sw*.4,ky=-158-lift*.3,fx=bx+(i-1)*82+sw,fy=-lift-(fl?40+S(T*25+i)*20:0);
  line([[bx,-104],[kx,ky],[fx,fy]],16,INK);line([[bx,-104],[kx,ky],[fx,fy]],8,far?A2:A)}};
 legs(true);
 ell(120,-112,98,70,A,INK,lw);c.save();c.beginPath();c.ellipse(120,-112,98,70,0,0,7);c.clip();[60,105,150].forEach(xx=>line([[xx,-190],[xx-10,-40]],5,A2));ell(140,-140,40,18,'rgba(255,255,255,.25)',null);c.restore();
 circ(34,-108,16,A,INK,lw);ell(-24,-112,46,30,A,INK,lw,.15);
 // antenas
 [-1,1].forEach(s=>{const sw=S(T*5+s)*10;line([[-118,-172],[-128+s*14,-232+sw*.3],[-188+s*10,-246+sw]],10,INK);line([[-118,-172],[-128+s*14,-232+sw*.3],[-188+s*10,-246+sw]],4,A2);circ(-188+s*10,-246+sw,8,A2,INK,3)});
 // mandibulas
 const mo=m=='bravo'?S(T*14)*.3+.2:0;[-1,1].forEach(s=>at(-170,-102,()=>{c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(-34,-6,-40,16);c.quadraticCurveTo(-20,8,0,12);c.closePath();P('#6b2418',INK,lw*.7)},1,s*mo));
 circ(-122,-122,56,A,INK,lw);
 const ex=-138,ey=-140;
 if(m=='feliz'){c.beginPath();c.arc(ex,ey+6,15,Math.PI+.3,-.3);P(null,INK,6);c.beginPath();c.arc(-150,-104,16,.3,2.6);P(null,INK,5);ell(-108,-112,10,6,'#ff9fb0',null)}
 else{ell(ex,ey,m=='susto'?24:20,m=='susto'?26:22,'#fff',INK,4);circ(ex-5,ey+2,m=='susto'?5:9,INK,null);circ(ex-8,ey-3,3,'#fff',null);
  if(m=='bravo')line([[ex-26,ey-30],[ex+20,ey-18]],8);else{line([[ex-22,ey-38],[ex+16,ey-40]],6);ell(-150,-100,8,10,'#5a1414',INK,3)}}
 legs(false)},k,r)}
// mangueira: P0 (alto) -> curva -> G1 (chao) -> Hk (pega) -> N (bico, aponta p/ esquerda)
function mangueira(P0,G1,Hk,N,kink){const pth=()=>{c.beginPath();c.moveTo(P0[0],P0[1]);c.quadraticCurveTo(G1[0]+60,G1[1]-10,G1[0],G1[1]);c.lineTo(Hk[0],Hk[1]);c.lineTo(N[0],N[1])};
 c.lineJoin='round';c.lineCap='round';pth();c.strokeStyle=INK;c.lineWidth=50;c.stroke();pth();c.strokeStyle='#ff8c2b';c.lineWidth=38;c.stroke();
 c.setLineDash([6,22]);pth();c.strokeStyle='#c9601a';c.lineWidth=30;c.stroke();c.setLineDash([]);c.save();c.translate(-5,-8);pth();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=7;c.stroke();c.restore();
 if(kink>.5){ell(Hk[0]+40,Hk[1]+60,28,36,'#ff8c2b',INK,5,-.4);[-1,1].forEach(s=>line([[Hk[0]+s*10-6,Hk[1]-4],[Hk[0]+s*18,Hk[1]+14]],4))}
 const a=Math.atan2(N[1]-Hk[1],N[0]-Hk[0]);at(N[0],N[1],()=>{box(-6,-26,40,52,8,'#5d6b80');box(26,-22,34,44,6,'#e0b040');box(54,-16,26,32,5,'#c99a2e')},1,a+Math.PI)}
function jato(x,y,wf,T){if(wf<=.02)return;for(const [L,up,w,ph] of [[210,70,30,0],[170,40,20,1.7],[240,95,14,3.1]]){const pts=[];for(let i=0;i<=12;i++){const s=i/12;pts.push([x-s*L*(.6+.4*wf),y-s*up*wf+s*s*(up*wf+CL+20-y)+S(T*26+s*9+ph)*3*wf])}
  line(pts,w*wf+8);line(pts,w*wf,'#7fd0f5');line(pts.map(p=>[p[0]+2,p[1]-w*.25*wf]),4*wf,'rgba(255,255,255,.8)')}
 for(let i=0;i<14;i++){const q=(T*2.2+i/14)%1;circ(x-60-q*220*wf+rnd(i)*40,y-40*wf-S(q*3.14)*70*wf+q*40,(6+rnd(i+3)*7)*wf,'#bde9fb',INK,3)}
 for(let i=0;i<6;i++){const q=(T*3+i/6)%1;circ(x-200*wf+rnd(i+9)*60,CL+10-q*50,(9*(1-q)+3)*wf,'#e6f7fd',INK,2.5)}}
function poca(x0,x1,T,a=1){if(x1-x0<4||a<=0)return;c.globalAlpha=a;c.beginPath();c.moveTo(x0,CL+24);for(let x=x0;x<=x1;x+=10)c.lineTo(x,CL-6+S(x*.06+T*7)*3);c.quadraticCurveTo(x1+20,CL+30,x1,CL+50);c.lineTo(x0+10,CL+50);c.quadraticCurveTo(x0-24,CL+40,x0,CL+30);c.closePath();P('#7fd0f5',INK,5);
 for(let i=0;i<5;i++){const x=x0+((rnd(i)*(x1-x0)+T*40)%(x1-x0));line([[x,CL+18+rnd(i+2)*20],[x+26,CL+18+rnd(i+2)*20]],4,'rgba(255,255,255,.7)')}c.globalAlpha=1}
function gota(x,y,k){at(x,y,()=>{c.beginPath();c.moveTo(0,-70);c.quadraticCurveTo(44,0,40,22);c.arc(0,22,40,0,Math.PI);c.quadraticCurveTo(-44,0,0,-70);P('#8fd8f7',INK,6);ell(-14,10,9,16,'rgba(255,255,255,.75)',null)},k)}
// joaninha de frente; origem = chao. o.bebe, o.voa (asas), o.casco (abre o casco 0..1)
function joaninha(x,y,k,T,m='feliz',o={}){at(x,y,()=>{const lw=LWk(k),bb=o.bebe,cs=o.voa?.6+S(T*40)*.08:(o.casco||0);
 [-1,1].forEach(s=>{line([[s*20,-14],[s*30,0]],7,INK)});
 if(o.voa)[-1,1].forEach(s=>ell(s*62,-74,58,24,'rgba(225,245,255,.8)',INK,3,s*(.5+S(T*60)*.35)));
 [-1,1].forEach(s=>at(s*2,-56,()=>{c.beginPath();c.moveTo(0,-46);c.arc(0,0,48,-1.5708,1.5708,s<0);c.closePath();P('#e63946',INK,lw);[[20,-20,9],[30,12,8],[12,28,7]].forEach(q=>circ(s*q[0],q[1],q[2],INK,null));ell(s*18,-30,9,5,'rgba(255,255,255,.5)',null)},1,s*cs));
 circ(0,-104,bb?32:28,'#2b2d42',INK,lw);
 [-1,1].forEach(s=>{line([[s*12,-128],[s*24,-150]],4);circ(s*24,-152,5,INK,null)});
 [-12,12].forEach(ex=>{if(m=='feliz'&&!bb){c.beginPath();c.arc(ex,-104,7,Math.PI+.3,-.3);P(null,'#fff',4)}else{circ(ex,-106,bb?11:8,'#fff',null);circ(ex+1,-104,bb?6:4,INK,null);circ(ex-2,-108,2,'#fff',null)}});
 if(bb){ell(-20,-90,6,4,'#ff9fb0',null);ell(20,-90,6,4,'#ff9fb0',null)}c.beginPath();c.arc(0,-94,6,.3,2.8);P(null,'#fff',3)},k)}
// patinho de BORRACHA (3 escondidos por episodio do Mundo Gigante); frente p/ direita
function patoB(x,y,k,T){at(x,y,()=>{c.rotate(S(T*4+x)*.07);ell(0,2,44,8,'rgba(0,0,0,.2)',null);
 c.beginPath();c.moveTo(-44,-24);c.quadraticCurveTo(-50,2,-18,2);c.lineTo(26,2);c.quadraticCurveTo(50,-2,44,-30);c.quadraticCurveTo(28,-38,10,-32);c.quadraticCurveTo(-22,-46,-44,-24);c.closePath();P('#ffd43b');
 poly([[-44,-24],[-58,-40],[-38,-34]],'#ffd43b');c.beginPath();c.moveTo(-20,-22);c.quadraticCurveTo(0,-6,16,-20);P(null,INK,4);
 circ(22,-56,24,'#ffd43b');ell(48,-50,15,8,'#ff8c2b',INK,4);circ(28,-62,5,INK,null);circ(29,-64,1.8,'#fff',null);ell(-14,-26,11,5,'rgba(255,255,255,.7)',null,0,-.3);ell(12,-66,7,4,'rgba(255,255,255,.7)',null)},k)}
function peso(x,y,s,k,T){at(x,y,()=>{c.rotate(S(T*20)*.03);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-52,-42],[52,-42],[74,48],[-74,48]],'#3b3f58',INK,6);txt(s,0,20,40,'#ffd43b',null)},k)}
const star=(x,y,k)=>at(x,y,()=>poly([[0,-12],[4,-4],[12,0],[4,4],[0,12],[-4,4],[-12,0],[-4,-4]],'#fff',INK,3),k);
function poeira(x,y,u,n=8){if(u<0||u>1)return;for(let i=0;i<n;i++){const a=3.14+i/(n-1)*3.14,r=30+u*110*(.7+rnd(i)*.5);circ(x+C(a)*r*1.4,y+S(a)*r*.4,(18+rnd(i)*12)*(1-u*.6),`rgba(240,220,190,${.9*(1-u)})`,INK,3*(1-u))}}

// ===== A: formiga, gota (ponte) e mangueira, plano continuo com a camera deslizando =====
const AL=9.6;
function shA(u){PAL=PQ;BGX=null;TT=u;start();const camX=330*ez((u-4.0)/1.4),K=.9,Y0=CL+44,TK=.72,AK=.72;
 const lift=2.0,hold=2.55,down=4.4,run=4.9,grab=5.9,kk=6.4,kd=7.0;
 const im=(u>lift&&u<lift+.3?S(u*90)*7*(1-(u-lift)/.3):0)+(u>3.9&&u<4.2?S(u*80)*5:0);
 zoom(.9,W/2,CL,im,0);
 const sink=ez((u-4.6)/.9),drop2=ez((u-8.3)/1.0);
 quintal(camX,u,{back:()=>{if(sink<1)bigode(392-camX*.2,385+sink*260,.42,u,'curioso',{lx:u<1.6?-.6:u<4?-.2:.5,ph:.7});
  if(u>8.3)bigode(300,lerp(-260,250,drop2),1.0,u,u<9.0?'curioso':'esperto',{lx:-.4})}});
 c.save();c.translate(-camX,0);
 // agua: poca que avanca para a esquerda (para o caminhao)
 const N=[560,CL+4],wf=u<4.15?0:u<kk?ez((u-4.15)/.4):1-ez((u-kk)/.5);
 const pf=u<4.3?500:u<kd?lerp(500,230,ez((u-4.3)/2.5)):lerp(lerp(500,230,ez((kd-4.3)/2.5)),500,ez((u-kd)/1.4));poca(pf,N[0]-70,u,u<kd+1.2?1:1-ez((u-kd-1.2)/.4));
 // caminhao
 const tx=u<.8?lerp(20,90,1-Math.pow(1-u/.8,2)):90;truck(tx,CL+40,u<.8?S(u*20)*.01:0,tx*.05,u,true,TK,u<.8?Math.abs(S(u*16))*-3:0,u<1.0);
 if(u<.8)puff(tx-170-((u*300)%80),CL+20,14+((u*300)%80)/6,.6,'240,220,190');
 patoB(36,CL+196,.56,u);
 // heroi e formiga
 const HX=250,dip=u>=lift&&u<hold?26*Math.sin(Math.PI*(u-lift)/(hold-lift)):0;
 let ly=u<lift?-20:u<hold?lerp(-20,-238,ez((u-lift)/(hold-lift))):u<down?-238+S(u*8)*3:u<run?lerp(-238,-40,ez((u-down)/(run-down))):-20;
 const handY=Y0+K*(-104+dip+ly);
 // formiga
 let ax,ay,ar=0,am='bravo',ao={};
 if(u<1.5){ax=400;ay=CL+40;ao={walk:u<.3?u:0};ar=u>.2&&u<.9?-.18*S(Math.PI*(u-.2)/.7):0}
 else if(u<lift){const q=ez((u-1.5)/.5);ax=lerp(400,340,q);ay=CL+40;ao={walk:u};ar=-.06*q}
 else if(u<down){const q=ez((u-lift)/(hold-lift));ax=lerp(340,HX+6,q);ay=lerp(CL+40,handY+22,q);am=u<3.2?'susto':'feliz';ao={leg:1};ar=0}
 else if(u<run){const q=ez((u-down)/(run-down));ax=lerp(HX+6,150,q);ay=lerp(handY+22,CL+40,q)-S(q*3.14)*30;am='feliz';ao={leg:1-q}}
 else{ax=150-(u-run)*170;ay=CL+40;am='feliz';ao={walk:u*1.4}}
 // gota gigante (ponte para o 2o perigo)
 if(u>3.35&&u<3.95){const q=(u-3.35)/.6;gota(470,lerp(-140,CL-20,q*q),1.05)}
 splash(470,CL+10,(u-3.95)/.7,14,.75);
 // mangueira
 const pk=u<grab?0:u<kk?ez((u-grab)/(kk-grab)):1,HX2=640,crouch=u>=grab-.35&&u<grab+.2?1:0;
 let hx=HX,hy=Y0,p;
 if(u>=run){const q=ez((u-run)/(grab-.35-run));hx=lerp(HX,HX2,q);hy=Y0-(q>0&&q<1?Math.abs(S(q*9.4))*16:0)}
 const dp2=u>=grab-.35&&u<grab+.15?34*ez((u-grab+.35)/.3):u>=grab+.15&&u<kk?34*(1-ez((u-grab-.15)/(kk-grab-.15))):0;
 const ly2=u<grab?30:lerp(30,-232,pk),hand2=[hx,hy+K*(-104+dp2+ly2)];
 const Hk=[lerp(HX2,hand2[0],u<grab?0:1),u<grab?CL+8:hand2[1]];
 mangueira([930,-200],[800,CL+8],Hk,[N[0],N[1]],pk);
 jato(N[0]-62,N[1],wf,u);
 if(u<1.0){}else if(u<1.45){const L=leap(ez((u-1.0)/.45),150,HX,Y0,120);hx=L[0];hy=L[1]}
 if(u>=1.0){
  if(u<1.45)p={m:'bravo',lh:[-84,-150],rh:[84,-150],lb:1,rb:-1,flex:.6,st:40};
  else if(u<lift)p={m:'bravo',lh:[-70,-40],rh:[70,-40],lb:1,rb:-1,flex:.8,st:46};
  else if(u<run)p={m:u<3.3?'forca':u<3.7?'feliz':'susto',lh:[-62,ly],rh:[62,ly],lb:-1,rb:1,flex:1,strain:u<3.3?.6:0,dip,st:50,front:true,heady:u<down?lerp(0,30,ez((u-lift)/(hold-lift))):lerp(30,0,ez((u-down)/.3)),tilt:u>3.7&&u<down?-.1:0};
  else if(u<grab-.35)p={m:'bravo',lh:[-60,-120],rh:[90,-60],lb:1,rb:-1,flex:.7,st:44,lean:.08};
  else if(u<8.3)p={m:u<kd?'forca':'feliz',lh:[-44,ly2],rh:[44,ly2],lb:-1,rb:1,flex:1,strain:u<kd?.7:0,dip:dp2,st:50,front:true,heady:pk*30};
  else p={m:'susto',lh:[-44,ly2],rh:[44,ly2],lb:-1,rb:1,flex:1,dip:0,st:50,front:true,heady:30,tilt:.06};
  if(u<run)formiga(ax,ay,AK,u,am,ao,ar);
  hero(hx,hy,K,p,u)}
 if(u<1.0||u>=run)formiga(ax,ay,AK,u,am,ao,ar);
 if(u>lift&&u<lift+.45)for(let i=0;i<6;i++){const t=-2.9+i*.42,rr=120+(u-lift)*160;line([[HX+C(t)*rr,handY-40+S(t)*rr*.7],[HX+C(t)*(rr+26),handY-40+S(t)*(rr+26)*.7]],6,'#fff')}
 if(u>kk&&u<kk+.45)for(let i=0;i<6;i++){const t=-2.9+i*.42,rr=120+(u-kk)*160;line([[HX2+C(t)*rr,hand2[1]-30+S(t)*rr*.7],[HX2+C(t)*(rr+26),hand2[1]-30+S(t)*(rr+26)*.7]],6,'#fff')}
 c.restore();
 if(u>8.3){c.fillStyle=`rgba(20,30,70,${.32*drop2})`;c.fillRect(-300,-300,W+600,H+600)}
 c.restore();
 if(u>lift+.3&&u<3.6)peso(452,600,'3 t',pop((u-lift-.3)/.4),u);
 if(u>kk+.2&&u<8.2)peso(86,400,'8 t',pop((u-kk-.2)/.4),u);
 if(u<1.0)cap(['MUNDO GIGANTE!','Uma FORMIGA na pista!'],u<.05?1:pop(u/.3));
 else if(u<lift)cap(['Ela quer','o caminhão!'],pop((u-1.0)/.3));
 else if(u<3.65)cap(['Formiga de 3 t?','Só no braço!'],pop((u-lift)/.35));
 else if(u<5.0)cap(['E AGORA?!'],pop((u-3.65)/.3));
 else if(u<kk)cap(['A MANGUEIRA','vai ALAGAR tudo!'],pop((u-5.0)/.35));
 else if(u<8.3)cap(['Mangueira de 8 t?','Só no braço!'],pop((u-kk)/.35));
 else cap(['Que SOMBRA','é essa?!'],pop((u-8.3)/.35))}
// ===== C: o gato Bigode e a pata de 50 t (climax, antes da metade) =====
function shC(u){PAL=PQ;BGX=null;TT=u+20;start();const Y0=CL+44,K=.92,HX=205,PK=.85;
 const cat=1.4,push=3.0,fly=3.6,land=4.4;
 const cu=ez((u-1.65)/.35)*(1-ez((u-2.75)/.3));
 const im=(u>cat&&u<cat+.35?S(u*90)*10*(1-(u-cat)/.35):0)+(u>land&&u<land+.4?S(u*95)*12*(1-(u-land)/.4):0);
 const dp=u>cat&&u<push?18*Math.exp(-(u-cat)*4)+S(u*7)*3:0;
 let ly=u<cat?-200:u<push?-238:u<fly?lerp(-238,-262,ez((u-push)/.25)):-250;
 const handY=Y0+K*(-104+dp+ly);
 zoom(lerp(.9,1.6,cu),lerp(W/2,HX,cu),lerp(CL,handY+40,cu),im,0);
 // cabeca do Bigode
 let bx=330,by=300,br=0,bm='curioso',bo={lx:-.5,body:true};
 if(u<.8){by=300+S(u*3)*6;bo.lx=-.7}else if(u<cat){bm='curioso';bo.lx=-.9;by=310}else if(u<push){bm='susto';by=316+S(u*20)*3}
 else if(u<land){const q=(u-push)/(land-push);by=lerp(316,-140,ez(q*1.6))+(q>.62?ez((q-.62)/.38)*512:0);br=lerp(0,Math.PI,ez(q));bm='susto';bo={body:true}}
 else{bx=330;by=372;br=Math.PI;bm='tonto';bo={body:true}}
 quintal(620,u,{flores:false,back:()=>{bigode(bx,by,.95,u,bm,bo,br);
  if(u>=land){const w=S(u*8)*.15;pata(120,200+S(u*8)*8,.8,Math.PI+.3+w,true);pata(540,190-S(u*8)*8,.8,Math.PI-.3-w,true)}}});
 truck(105,CL+40,0,0,u,true,.72,0,false);
 patoB(480,CL+176,.52,u);
 // pata
 let px,py,pr;
 if(u<.8){px=470;py=430-ez(u/.8)*120;pr=.55}else if(u<cat){const q=ez((u-.8)/.6);px=lerp(470,HX,q);py=lerp(310,handY-PK*80,q);pr=lerp(.55,.25,q)}
 else if(u<push){px=HX;py=handY-PK*78;pr=.25+S(u*6)*.03}else if(u<fly){const q=ez((u-push)/(fly-push));px=lerp(HX,700,q);py=lerp(handY-PK*78,-420,q);pr=lerp(.25,.9,q)}
 if(u<fly)pata(px,py,PK,pr,true);
 // heroi
 let hx=380,hy=Y0,p;
 if(u<1.0)p={m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4,st:40,tilt:-.1};
 else if(u<cat){const q=ez((u-1.0)/.4),L=leap(q,380,HX,Y0,110);hx=L[0];hy=L[1];p={m:'bravo',lh:[-60,lerp(-60,ly,q)],rh:[60,lerp(-60,ly,q)],lb:-1,rb:1,flex:.7,st:46,front:true}}
 else if(u<fly){hx=HX;p={m:u<push?'forca':'bravo',lh:[-52,ly],rh:[52,ly],lb:-1,rb:1,flex:1,strain:u<push?.95:.6,dip:dp,st:52,front:true,heady:30}}
 else{hx=HX;p=u<land+.2?{m:'feliz',lh:[-52,-250],rh:[52,-250],lb:-1,rb:1,flex:1,st:50,front:true,heady:30}:{m:'feliz',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1,st:46}}
 hero(hx,hy,K,p,u);
 if(u>cat&&u<cat+.55)for(let i=0;i<7;i++){const t=-2.95+i*.36,rr=140+(u-cat)*120;line([[HX+C(t)*rr,handY-20+S(t)*rr*.6],[HX+C(t)*(rr+28),handY-20+S(t)*(rr+28)*.6]],7,'#fff')}
 if(u>cat-.05)poeira(HX,Y0-6,(u-cat+.05)/.7,10);
 // formiga espantada
 if(u>3.4){const q=ez((u-3.4)/.6);formiga(lerp(620,488,q),CL+40,.42,u,u<land+.6?'susto':'feliz',{walk:u<4?u:0})}
 if(u>=land&&u<land+.5)for(let i=0;i<8;i++){const a=i*.785,r=30+(u-land)*240;star(330+C(a)*r,560+S(a)*r*.5,1.2*(1-(u-land)/.5))}
 c.restore();
 if(u>cat+.3&&u<push)peso(cu>.3?455:440,cu>.3?740:700,'50 t',pop((u-cat-.3)/.4),u);
 if(u<.8)cap(['É o BIGODE,','o gato da casa!'],pop(u/.35));else if(u<cat)cap(['Ele quer pegar','o caminhão!'],pop((u-.8)/.3));
 else if(u<push)cap(['Uma PATA de 50 t?!','Só no braço!'],pop((u-cat)/.35));else if(u<land)cap(['Pra TRÁS,','gatão!'],pop((u-push)/.3));else cap(['Virou o gato','de PERNAS pro ar!'],pop((u-land)/.35))}
// ===== F: a carga =====
function shF(u){PAL=PQ;BGX=null;TT=u;start();zoom(1+.1*ez((u-.9)/.5),250,600);
 quintal(1000,u,{flores:false,back:()=>bigode(430,440,.7,u,u<2.6?'tonto':'preguica',{lx:-.6,body:true},u<2.6?.25:0)});
 const sk=u<.75?S(u*70)*5:0,tx=212+sk,ty=CL+40,o=ez((u-.75)/.3);
 [-84,84].forEach(s=>box(tx+s-22,ty-44,44,44,10,'#2b2d42'));box(tx-134,ty-336,268,300,12,'#e9edf5');box(tx-118,ty-320,236,268,6,'#2f3d2a');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-318,232,264);c.clip();for(let i=0;i<12;i++){c.save();c.translate(tx,ty-150);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.22)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
  c.beginPath();c.moveTo(tx-110,ty-56);c.quadraticCurveTo(tx-20,ty-120,tx+110,ty-70);c.quadraticCurveTo(tx+20,ty-40,tx-110,ty-56);P(GR,INK,4);line([[tx-100,ty-58],[tx+100,ty-72]],3,GR2);
  const pk=pop((u-.95)/.5);joaninha(tx,ty-70,1.15*Math.max(.01,pk),u,u<2.0?'susto':'feliz',{bebe:true});c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-320],[Y,ty-320-e],[Y,ty-52+e],[X,ty-52]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-206],[Y+s*16,ty-166]],8,'#9aa3b8')});
 box(tx-140,ty-56,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-53,26,12,4,'#e63946',INK,4));
 hero(415,CL+44,.88,u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08}:u<2.4?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4}:{m:'feliz',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);
 if(u>3.0)hearts(tx,420,u,5,200);c.restore();
 if(u<.95)cap(['A carga tá','se mexendo...'],pop(u/.4));else if(u<2.6)cap(['Uma JOANINHA','bebê?!'],pop((u-.95)/.4));else cap(['O Bigode queria','brincar com ela!'],pop((u-2.6)/.4))}
// ===== G: de volta para a mamae =====
function shG(u){PAL=PQ;BGX=null;TT=u;start();zoom(.88,W/2,CL);
 quintal(1400,u,{flores:false,mid:()=>{margarida(420,CL-30,380,.95,u,.3);patoB(476,CL-34,.5,u)}});
 const fx=420+S(u*1.3+420)*2,fy=CL-30-380;
 truck(95,CL+40,0,0,u,true,.8,0,false);
 hero(250,CL+44,.86,u<1.6?{m:'olha',lh:[-84,-8],rh:[60,-180],flex:.5,rb:1,tilt:.05}:{m:'feliz',lh:[-100,-180],rh:[100,-180],lb:-1,rb:1,flex:.8},u);
 // mae chega voando
 let mx,my;if(u<1.0){const q=ez(u/1.0);mx=lerp(620,fx+10,q);my=lerp(160,fy-10,q)-S(q*3.14)*60}else{mx=fx+10;my=fy-10}
 // bebe sai do caminhao
 let bx,by;if(u<1.0){bx=60;by=CL-150}else if(u<1.9){const q=ez((u-1.0)/.9);bx=lerp(60,fx-46,q);by=lerp(CL-150,fy-2,q)-S(q*3.14)*120}else{bx=fx-46;by=fy-2}
 joaninha(mx,my,.85,u,'feliz',{voa:u<1.05});
 if(u>.9)joaninha(bx,by,.55,u,'feliz',{bebe:true,voa:u<1.95});
 if(u>1.9){hearts(fx,fy-40,u,6,170);if(u<2.4)for(let i=0;i<6;i++){const a=i*1.05,r=20+(u-1.9)*140;star(fx+C(a)*r,fy-60+S(a)*r,.9)}}
 c.restore();
 if(u<2.1)cap(['De volta','pra MAMÃE!'],pop(u/.35));else cap(['Achou os 3 patinhos','escondidos?'],pop((u-2.1)/.4))}
// ===== K: gancho do vilao fixo =====
function shK(u){PAL=PQ;BGX=null;TT=u;start();zoom(1,W/2,CL);
 quintal(1800,u,{back:()=>bigode(280,470-ez(u/.6)*80,1.05,u,'esperto',{lx:S(u*2.4)*.9,body:true})});
 const tx=lerp(120,330,ez((u-.4)/2.4));truck(tx,CL+40,0,tx*.05,u,true,.7,Math.abs(S(u*16))*-3,true);puff(tx-150-((u*300)%80),CL+20,14+((u*300)%80)/6,.6,'240,220,190');
 c.restore();
 if(u<1.4)cap(['O Bigode','vai VOLTAR...'],pop(u/.35));else cap(['Inscreva-se pra ver','o Bigode de novo!'],pop((u-1.4)/.35))}
// ===== H: inscricao =====
function shH(u){PAL=PEND;BGX=null;TT=u;start();fimInscricao(u);c.restore()}
const SC=[[0,shA],[9.6,shC],[16.4,shF],[21.4,shG],[25.6,shK],[28.6,shH]],FLASH=[9.6,16.4,28.6];
function frame(t){let i=SC.length-1;while(t<SC[i][0])i--;SC[i][1](t-SC[i][0]);c.setTransform(2,0,0,2,0,0);bar(t);for(const q of FLASH)if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.5*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
