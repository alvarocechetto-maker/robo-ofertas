// EPISODIO 6 — A CIDADE E O ROBO GIGANTE (02/01/2027)
// pecas novas: cidade (ruas e predios), predios (fileira que pula), robo (gigante atras dos predios, cara de tela),
// roboBraco (braco telescopico com garra, em coordenadas do mundo), roboBebe (a carga), viga (viga de aco), fumaca
const PCI=['#d4f0fb','#b8e4f7','#9bd5f1','#a9c4e0','#8eaad0','#ffffff'],PEND=['#ffe1c2','#ffc9a8','#ffb08f','#c9a3c9','#9d86b8','#fff4ea'];
const SUN=()=>{circ(96,300,52,'#fff3b0',null);circ(96,300,68,'rgba(255,243,176,.35)',null)};
const RM='#a9bdd4',RD='#7189a8',RL='#d3e0ee',SCR='#1d2b3a',CY='#7ff7ff';
const PCOL=[['#f4a261','#d9823f'],['#8ecae6','#5fa3c4'],['#e76f51','#c2533a'],['#ffd166','#e0ae3c'],['#90be6d','#6c9c4c'],['#cdb4db','#a88dbb'],['#f28482','#d0605f']];
const FYc=CL-62;
const BLD=[[-170,150,500],[-10,140,540],[140,130,512],[280,120,556],[410,150,520],[570,130,548],[710,140,506]];
// fileira de predios da frente; jump = pulo (impacto), sh = tremor
function predios(jump=0,sh=0){BLD.forEach(([x,w,top],i)=>{const j=jump*(.5+rnd(i+3)*.9),y0=top-j,[col,dk]=PCOL[i%PCOL.length];x+=sh*S(i*2.3);
 box(x,y0,w,FYc+20-y0,6,col);c.save();c.beginPath();c.rect(x,y0,w,FYc+20-y0);c.clip();c.fillStyle='rgba(26,28,44,.10)';c.fillRect(x+w*.72,y0,w*.3,FYc);c.restore();
 for(let yy=y0+26;yy<FYc-54;yy+=40)for(let xx=x+16;xx<x+w-26;xx+=34)box(xx,yy,18,24,3,rnd(i*31+xx*.7+yy*.3)>.62?'#fff3b0':'#5d6e91',INK,3);
 box(x+w/2-20,FYc-40,40,52,6,dk,INK,4);box(x-6,y0-10,w+12,16,4,dk,INK,4);
 if(i%3==1){box(x+20,y0-46,34,36,6,'#c96b4f',INK,4);line([[x+24,y0-10],[x+24,y0-2]],4);line([[x+50,y0-10],[x+50,y0-2]],4)}
 if(i%3==2){line([[x+w-30,y0-10],[x+w-30,y0-60]],4);circ(x+w-30,y0-64,6,'#e63946',INK,3)}})}
// cenario: cidade vista da rua. o.back(): atras dos predios (robo), o.jump/o.sh: predios pulando
function cidade(cam,T,o={}){c.fillStyle=PAL[0];c.fillRect(-400,-400,W+800,H+800);c.fillStyle=PAL[1];c.fillRect(-400,-400,W+800,520);c.fillStyle=PAL[2];c.fillRect(-400,-400,W+800,380);
 SUN();for(let i=0;i<4;i++){const x=((i*230-cam*.05-T*8)%920+920)%920-200,y=170+rnd(i)*120;c.fillStyle='#fff';c.beginPath();c.ellipse(x,y,64,18,0,0,7);c.ellipse(x+24,y-15,32,22,0,0,7);c.ellipse(x-20,y-9,26,16,0,0,7);c.fill()}
 const fo=cam*.15;for(let i=-3;i<9;i++){const x=i*110-fo%110,h=150+rnd(i+Math.floor(fo/110)+20)*170;box(x,FYc-h-60,96,h+80,6,'#bcd2e6',null);for(let yy=FYc-h-40;yy<FYc-70;yy+=34)for(let xx=x+14;xx<x+80;xx+=26)c.fillRect(xx,yy,12,16)}
 c.fillStyle='rgba(255,255,255,.18)';c.fillRect(-400,300,W+800,FYc-300);
 if(o.back)o.back();
 predios(o.jump||0,o.sh||0);
 // calcada de tras
 c.fillStyle='#ddd6cc';c.fillRect(-400,FYc,W+800,56);line([[-400,FYc],[W+400,FYc]],5);for(let x=-400;x<W+400;x+=60)line([[x,FYc+4],[x-14,FYc+52]],3,'rgba(26,28,44,.18)');
 if(o.mid)o.mid();
 // rua
 c.fillStyle='#5d6178';c.fillRect(-400,CL-8,W+800,64);line([[-400,CL-8],[W+400,CL-8]],5);line([[-400,CL+56],[W+400,CL+56]],5);
 c.fillStyle='#ffd43b';const q=((cam%110)+110)%110;for(let x=-q-400;x<W+400;x+=110)c.fillRect(x,CL+20,56,7);
 // calcada da frente
 c.fillStyle='#cfc7bb';c.fillRect(-400,CL+56,W+800,H+400);c.fillStyle='#b9b0a3';c.fillRect(-400,CL+56,W+800,16);line([[-400,CL+72],[W+400,CL+72]],4);
 for(let x=-400-(cam%80);x<W+400;x+=80)line([[x,CL+76],[x-30,H+300]],3,'rgba(26,28,44,.15)');
 for(let i=-2;i<6;i++){const x=i*230-cam*1.2%230+60;[[-30,-8,30],[0,-22,36],[32,-6,28]].forEach(q=>circ(x+q[0],CL+168+q[1],q[2],'#6dbb55',INK,5));[[-30,-8,30],[0,-22,36],[32,-6,28]].forEach(q=>circ(x+q[0],CL+168+q[1],q[2]-5,'#7cc35f',null));circ(x-8,CL+140,6,'#ff7f93',INK,3);circ(x+24,CL+156,6,'#ffd43b',INK,3);box(x-62,CL+170,124,50,8,'#b5714a');box(x-68,CL+164,136,14,5,'#8f5333',INK,4)}}
// viga de aco; origem = centro
function viga(x,y,L,r=0,k=1){at(x,y,()=>{box(-L/2,-18,L,36,4,'#e8743b');box(-L/2,-18,L,9,3,'#c95b26',INK,4);box(-L/2,9,L,9,3,'#c95b26',INK,4);
 for(let xx=-L/2+26;xx<L/2-14;xx+=34)circ(xx,0,5,'#9b4219',INK,2.5);line([[-L/2+8,-4],[-L/2+20,-4]],3,'rgba(255,255,255,.5)')},k,r)}
// rosto de tela do robo. m: curioso, susto, bravo, tonto, triste, feliz, amor. lx: olhar (-1..1)
function roboCara(m,T,lx=0){box(-80,-60,160,120,28,SCR,INK,6);const g=(f)=>{c.save();c.shadowColor=CY;c.shadowBlur=10;f();c.restore()};
 const ex=[-36,36],ey=-12,dx=lx*12;
 g(()=>{if(m=='tonto')ex.forEach(x=>{c.beginPath();for(let a=0;a<12;a+=.35){const r=a*1.4;c.lineTo(x+C(a+T*9)*r,ey+S(a+T*9)*r)}P(null,CY,4)});
 else if(m=='feliz')ex.forEach(x=>{c.beginPath();c.arc(x,ey+8,14,Math.PI+.25,-.25);P(null,CY,7)});
 else if(m=='amor')ex.forEach(x=>at(x,ey,()=>{c.beginPath();c.moveTo(0,14);c.bezierCurveTo(-30,-8,-14,-30,0,-11);c.bezierCurveTo(14,-30,30,-8,0,14);P('#ff7fa8',null)},1+S(T*8)*.08));
 else if(m=='triste')ex.forEach((x,i)=>{box(x-12+dx*.3,ey-4,24,22,8,CY,null);line([[x-18,ey-18+(i?6:-6)*-1],[x+18,ey-18+(i?-6:6)*-1]],5,CY)});
 else if(m=='bravo')ex.forEach((x,i)=>{poly([[x-18+dx,ey-6+(i?6:-4)],[x+18+dx,ey-6+(i?-4:6)],[x+16+dx,ey+14],[x-16+dx,ey+14]],CY,null)});
 else{const R=m=='susto'?22:17;ex.forEach(x=>{circ(x,ey,R,CY,null);circ(x+dx,ey+(m=='susto'?0:2),m=='susto'?6:9,SCR,null)})}
 if(m=='susto')ell(0,34,12,13,null,CY,5);else if(m=='feliz'||m=='amor'){c.beginPath();c.arc(0,22,20,.25,Math.PI-.25);P(null,CY,6)}else if(m=='triste'){c.beginPath();c.arc(0,44,18,Math.PI+.4,-.4);P(null,CY,5)}else if(m=='tonto'){c.beginPath();for(let x=-26;x<=26;x+=4)c.lineTo(x,32+S(x*.3+T*12)*5);P(null,CY,5)}else line([[-24,30],[24,30]],5,CY)});
 if(m=='triste')[-36,36].forEach((x,i)=>{const q=(T*1.3+i*.5)%1;ell(x+10,ey+20+q*70,6,9,'#9be1ff',INK,3)});
 if(m=='amor'||m=='feliz'){ell(-60,30,10,6,'rgba(255,127,168,.6)',null);ell(60,30,10,6,'rgba(255,127,168,.6)',null)}}
// robo gigante (so o corpo e a cabeca); origem = cintura. Os bracos vem a parte: roboBraco com roboOmbro
function robo(x,y,k,T,m='curioso',o={},r=0){at(x,y,()=>{
 box(-150,-250,300,300,30,RM);c.save();c.beginPath();c.roundRect(-150,-250,300,300,30);c.clip();c.fillStyle='rgba(26,28,44,.12)';c.fillRect(70,-260,90,320);c.fillStyle=RL;c.fillRect(-150,-250,300,14);c.restore();
 box(-80,-205,160,104,16,'#34465f');const hb=.6+.4*S(T*5);circ(0,-153,30,o.coracao?`rgba(255,${100+60*hb|0},150,1)`:`rgba(255,${180+50*hb|0},80,1)`,INK,5);circ(-8,-162,8,'rgba(255,255,255,.6)',null);
 [[-126,-226],[126,-226],[-126,24],[126,24]].forEach(q=>circ(q[0],q[1],7,RD,INK,3));for(let i=0;i<4;i++)line([[-60+i*40,-80],[-60+i*40,-40]],5,RD);
 [-1,1].forEach(s=>circ(s*152,-212,40,RD));
 box(-34,-290,68,50,10,RD);line([[-34,-275],[34,-275]],4);line([[-34,-260],[34,-260]],4);
 at(0,-390,()=>{box(-110,-100,220,200,44,RM);c.save();c.beginPath();c.roundRect(-110,-100,220,200,44);c.clip();c.fillStyle=RL;c.fillRect(-110,-100,220,16);c.fillStyle='rgba(26,28,44,.12)';c.fillRect(60,-100,60,220);c.restore();
  [-1,1].forEach(s=>{box(s*112-14,-40,28,80,10,RD);circ(s*128,0,12,'#ffd43b',INK,4)});line([[0,-100],[0,-150]],7);const bl=(T*2)%1<.5;circ(0,-160,15,bl?'#ff5d73':'#ffd43b',INK,5);
  roboCara(m,T,o.lx||0)},1,o.cab||0)},k,r)}
function roboOmbro(x,y,k,r,s){const lx=s*152,ly=-212;return [x+k*(lx*C(r)-ly*S(r)),y+k*(lx*S(r)+ly*C(r))]}
// braco telescopico do mundo: ombro (sx,sy) -> mao (hx,hy). op: abertura da garra 0..1. hr: angulo da mao (padrao: direcao do braco)
function roboBraco(sx,sy,hx,hy,k,op=.5,hr=null,hs=1){const a=Math.atan2(hy-sy,hx-sx),d=Math.hypot(hx-sx,hy-sy);
 line([[sx,sy],[hx,hy]],52*k,INK);line([[sx,sy],[hx,hy]],38*k,RM);line([[sx,sy],[hx,hy]],10*k,'rgba(255,255,255,.35)');
 for(let t=46*k;t<d-30*k;t+=40*k){const px=sx+C(a)*t,py=sy+S(a)*t;line([[px-S(a)*20*k,py+C(a)*20*k],[px+S(a)*20*k,py-C(a)*20*k]],5,RD)}
 circ(sx,sy,30*k,RD,INK,5);const b=hr??a;
 at(hx,hy,()=>{[-1,0,1].forEach(i=>{const fa=i*(.45+op*.75);if(op>1.2&&!i)return;c.save();c.rotate(fa);box(18,-12,60,24,10,RD);at(78,0,()=>{c.rotate(-i*.5-(i?0:0));poly([[0,-12],[42,-4],[46,4],[0,12]],RL)});c.restore()});
  circ(0,0,40,RM,INK,5);circ(0,0,20,RD,INK,4);circ(-6,-8,7,'rgba(255,255,255,.5)',null)},k*hs,b)}
// robo bebe (a carga); origem = chao. m: susto, feliz, amor
function roboBebe(x,y,k,T,m='feliz'){at(x,y,()=>{const b=S(T*7)*3;
 [-1,1].forEach(s=>{circ(s*24,-10,12,'#2b2d42');circ(s*24,-10,5,RD,null)});
 box(-34,-62,68,52,16,RL);box(-14,-52,28,22,6,'#34465f',INK,3);heart1(0,-41,.5);
 [-1,1].forEach(s=>{const up=m=='feliz'||m=='amor',e=[s*54,up?-70+S(T*10+s)*6:-30];line([[s*30,-46],e],12,INK);line([[s*30,-46],e],7,RM);circ(e[0],e[1],6,RL,INK,3)});
 at(0,-92+b,()=>{box(-44,-34,88,64,22,RM);box(-34,-24,68,44,14,SCR,INK,4);
  c.save();c.shadowColor=CY;c.shadowBlur=6;if(m=='susto')[-14,14].forEach(s=>{circ(s,-4,9,CY,null);circ(s,-4,3,SCR,null)});else if(m=='amor')[-14,14].forEach(s=>heart1(s,-4,.55));else[-14,14].forEach(s=>{circ(s,-4,9,CY,null);circ(s+2,-7,3,'#fff',null)});
  if(m=='susto')ell(0,10,4,5,null,CY,3);else{c.beginPath();c.arc(0,6,7,.3,Math.PI-.3);P(null,CY,3)}c.restore();
  ell(-24,10,5,3,'rgba(255,127,168,.7)',null);ell(24,10,5,3,'rgba(255,127,168,.7)',null);
  line([[0,-34],[0,-52]],4);heart1(0,-58,.55+.1*S(T*6))})},k)}
function fumaca(x,y,u,n=10,w=1){if(u<0||u>1)return;for(let i=0;i<n;i++){const a=3.14+i/(n-1)*3.14,r=(40+u*160*(.7+rnd(i)*.5))*w;circ(x+C(a)*r*1.5,y+S(a)*r*.55,(30+rnd(i)*20)*(1-u*.5)*w,`rgba(230,226,236,${.95*(1-u)})`,INK,4*(1-u))}}
function peso(x,y,s,k,T){at(x,y,()=>{c.rotate(S(T*20)*.03);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-52,-42],[52,-42],[74,48],[-74,48]],'#3b3f58',INK,6);txt(s,0,20,s.length>3?34:40,'#ffd43b',null)},k)}
const star=(x,y,k)=>at(x,y,()=>poly([[0,-12],[4,-4],[12,0],[4,4],[0,12],[-4,4],[-12,0],[-4,-4]],'#fff',INK,3),k);
const SYc=830,Z=.78,RX=440,RY=650,RK=1.3,X0=400,X1=150,Kh=.8,Y0=CL+44,TK=.8;
function camera(z,px,py,sx,sy,shx=0,shy=0){zoom(z,px,py,sx-px+shx,sy-py+shy)}
// ===== A: viga, a mao do robo (ponte), a mao de 80 t — plano continuo =====
function shA(u){PAL=PCI;BGX=null;TT=u;start();
 const land=1.55,lift0=1.9,lift1=2.45,thr=4.6,run=5.0,catchT=5.75;
 const pan=ez((u-3.9)/1.5),cx=lerp(300,220,pan),cz=ez((u-7.0)/.5)*(1-ez((u-8.9)/.5));
 const im=(u>land&&u<land+.3?S(u*90)*7*(1-(u-land)/.3):0)+(u>catchT&&u<catchT+.35?S(u*90)*9*(1-(u-catchT)/.35):0);
 camera(lerp(Z,1.55,cz),lerp(cx,X1,cz),lerp(760,520,cz),270,lerp(SYc,560,cz),im,0);
 const rm=u<1.0?'curioso':u<1.6?'susto':u<3.4?'curioso':u<catchT?'bravo':'susto',rlx=u<1.0?S(u*2.2):u<3.4?-.8:-.6;
 const rb=S(u*2)*4,lean=u>3.4&&u<catchT?-.08*ez((u-3.4)/.6):u>=catchT?-.08:0;
 cidade(0,u,{back:()=>robo(RX,RY+rb,RK,u,rm,{lx:rlx,cab:u<1?S(u*2.2)*.08:0},lean)});
 // caminhao
 const tx=u<1.1?lerp(-280,110,1-Math.pow(1-u/1.1,2)):110;truck(tx,CL+40,u<1.1?S(u*20)*.01:0,tx*.05,u,true,TK,u<1.1?Math.abs(S(u*16))*-3:0,u<land);
 if(u<1.1)puff(tx-200-((u*300)%80),CL+20,14+((u*300)%80)/6,.6,'235,232,240');
 duck(30,CL+120,.5,u);
 // heroi
 const dip=u>=lift0&&u<lift1?30*S(Math.PI*(u-lift0)/(lift1-lift0)):u>=catchT&&u<catchT+.4?34*S(Math.PI*(u-catchT)/.4):0;
 let ly=u<lift0?40:u<lift0+.12?40:u<lift1?lerp(40,-238,ez((u-lift0-.12)/(lift1-lift0-.12))):-238+S(u*8)*3;
 let hx=X0,hy=Y0,p=null;
 if(u<land){}
 else if(u<lift0){const q=ez((u-land)/(lift0-land)),L=leap(q,230,X0,Y0,110);hx=L[0];hy=L[1];p={m:'bravo',lh:[-84,-150],rh:[84,-150],lb:1,rb:-1,flex:.6,st:40}}
 else if(u<thr)p={m:u<lift1?'forca':u<3.9?'forca':'susto',lh:[-62,ly],rh:[62,ly],lb:-1,rb:1,flex:1,strain:u<3.9?.6:.3,dip,st:50,front:true,heady:lerp(0,30,ez((u-lift0-.1)/.4)),tilt:u>3.9?-.12:0};
 else if(u<run)p={m:'bravo',lh:[-70,-250],rh:[90,-262],lb:-1,rb:1,flex:1,st:48,front:true,lean:.1};
 else if(u<catchT){const q=ez((u-run)/(catchT-run)),L=leap(q,X0,X1,Y0,90);hx=L[0];hy=L[1];p={m:'bravo',lh:[-62,-236],rh:[62,-236],lb:-1,rb:1,flex:.8,st:44,front:true,heady:30}}
 else{hx=X1;p={m:'forca',lh:[-62,-238+S(u*8)*3],rh:[62,-238+S(u*8)*3],lb:-1,rb:1,flex:1,strain:.95,dip,st:52,front:true,heady:30}}
 const handY=hy+Kh*(-104+(p?.dip||0)+(p?.lh[1]??0));
 // viga
 const RS=roboOmbro(RX,RY+rb,RK,lean,1),LS=roboOmbro(RX,RY+rb,RK,lean,-1);
 const RH=[480+S(u*3)*8,330];let vx,vy,vr;
 if(u<1.0){vx=RH[0];vy=RH[1]+70;vr=.04*S(u*3)}else if(u<land){const q=cl((u-1.0)/(land-1.0));vx=lerp(RH[0],X0,q);vy=lerp(RH[1]+70,CL+22,q*q);vr=lerp(.12,0,q)+S(q*3.14)*.5}
 else if(u<lift0){vx=X0;vy=CL+22+(u<land+.25?-Math.abs(S((u-land)*12))*8*(1-(u-land)/.25):0);vr=0}
 else if(u<thr){vx=X0;vy=handY+4;vr=0}
 else{const q=ez((u-thr)/.5);vx=lerp(X0,820,q);vy=lerp(handY+4,120,q)-S(q*3.14)*120;vr=q*5}
 if(u<thr+.6)viga(vx,vy,270,vr,Kh);
 if(u>=land&&u<land+.6)fumaca(X0,CL+40,(u-land)/.6,10,.6);
 // bracos do robo
 roboBraco(RS[0],RS[1],u<1.0?RH[0]:lerp(RH[0],RS[0]+10,ez((u-1)/.6)),u<1.0?RH[1]:lerp(RH[1],RS[1]+150,ez((u-1)/.6)),RK*.8,u<1?.15:.9,u<1?Math.PI/2:null);
 let LH;const restH=[LS[0]-30,LS[1]+120];
 if(u<3.4)LH=restH;else if(u<4.6){const q=ez((u-3.4)/1.2);LH=[lerp(restH[0],X1-10,q),lerp(restH[1],200,q)-S(q*3.14)*60]}
 else if(u<catchT-.15){const q=ez((u-4.6)/(catchT-.15-4.6));LH=[X1-10+S(u*6)*10,lerp(200,300,q)]}
 else if(u<catchT){const q=(u-catchT+.15)/.15;LH=[X1,lerp(300,handY-52,q*q)]}
 else LH=[X1,handY-52];
 roboBraco(LS[0],LS[1],LH[0],LH[1],RK*.8,u<3.4?.3:u<5.0?1:1.4,u<3.4?null:Math.PI/2,u<3.4?1:lerp(1,1.3,ez((u-3.4)/1.2)));
 if(p)hero(hx,hy,Kh,p,u);
 if(u>=catchT&&u<catchT+.55)for(let i=0;i<7;i++){const t=-2.9+i*.36,rr=120+(u-catchT)*120;line([[X1+C(t)*rr,handY-40+S(t)*rr*.6],[X1+C(t)*(rr+30),handY-40+S(t)*(rr+30)*.6]],7,'#fff')}
 if(u>=catchT&&u<catchT+.6)fumaca(X1,Y0,(u-catchT)/.6,10,.7);
 if(u>3.4&&u<4.0)for(let i=0;i<3;i++){const q=(u*2+i/3)%1;txt('!',RX+60+i*30,300-q*40,40,'#ffd43b',INK,8)}
 c.restore();
 if(u>lift1&&u<3.9)peso(80,340,'5 t',pop((u-lift1)/.4),u);
 if(u>catchT+.3)peso(80,340,'80 t',pop((u-catchT-.3)/.4),u);
 if(u<1.0)cap(['Um ROBÔ GIGANTE','na cidade?!'],u<.05?1:pop(u/.3));
 else if(u<lift0+.3)cap(['Ele DERRUBOU','uma VIGA!'],pop((u-1.0)/.3));
 else if(u<3.9)cap(['Viga de 5 t?','Só no braço!'],pop((u-lift0-.3)/.35));
 else if(u<catchT)cap(['E AGORA?!','A MÃO do robô!'],pop((u-3.9)/.3));
 else cap(['Uma MÃO de 80 t?!','Só no braço!'],pop((u-catchT)/.35))}
// ===== C: o robo inteiro, 300 t (climax) =====
function shC(u){PAL=PCI;BGX=null;TT=u+10;start();const imp=3.0,d=u-imp,cx=lerp(220,300,ez((u-3.4)/1.0));
 const sh=d>0&&d<.6?S(u*95)*14*(1-d/.6):0;camera(Z,cx,760,270,SYc,sh,d>0&&d<.6?S(u*70)*6*(1-d/.6):0);
 const thrust=1.25,tip=1.45,fall0=2.4;
 let ry=0,rr=-.08,rm='susto',lx=-.6;
 if(u<thrust){rr=-.08}else if(u<fall0){const q=(u-thrust)/(fall0-thrust);rr=-.08+.3*ez(q*2)+S(u*9)*.08*(q>.4?1:0);rm='susto';lx=0}
 else if(u<imp){const q=ez((u-fall0)/(imp-fall0));ry=q*q*760;rr=.22+q*.5;rm='susto'}
 else if(u<4.3){ry=760}else{const q=ez((u-4.3)/.9);ry=lerp(760,250,q);rr=lerp(.2,0,q);rm=u<5.4?'tonto':'triste';lx=-.5}
 const jump=d>0?28*Math.abs(S(d*9))*Math.exp(-d*3):0;
 cidade(0,u,{back:()=>{if(ry<740){robo(RX,RY+ry,RK,u,rm,{lx},rr);if(u>=fall0){const LS=roboOmbro(RX,RY+ry,RK,rr,-1),RS=roboOmbro(RX,RY+ry,RK,rr,1),up=u>4.3;
  roboBraco(LS[0],LS[1],up?LS[0]-70:LS[0]-60,up?Math.min(BLD[3][2]-14,LS[1]+120):LS[1]-200,RK*.8,up?.9:1,up?Math.PI/2:null,1.1);roboBraco(RS[0],RS[1],RS[0]+50,up?Math.min(BLD[5][2]-14,RS[1]+120):RS[1]-200,RK*.8,.9,up?Math.PI/2:null,1.1)}}},jump,sh:d>0&&d<.8?6*S(u*60)*(1-d/.8):0});
 duck(345,BLD[3][2]-10-(jump*(.5+rnd(6)*.9)),.42,u);
 truck(110,CL+40,0,0,u,true,TK,0,false);
 // heroi
 const dip=u<.95?0:u<thrust?40*ez((u-.95)/.3):u<1.6?40*(1-ez((u-thrust)/.2)):0,jy=u>=thrust&&u<1.9?-46*S(Math.PI*(u-thrust)/.65):0;
 let p;
 if(u<thrust)p={m:'forca',lh:[-62,-238+S(u*8)*3],rh:[62,-238+S(u*8)*3],lb:-1,rb:1,flex:1,strain:.8+.2*cl(u/.9),dip,st:52,front:true,heady:30};
 else if(u<2.2)p={m:'bravo',lh:[-70,-250],rh:[70,-250],lb:-1,rb:1,flex:1,st:50,front:true,dip};
 else if(u<imp+.6)p={m:u<imp?'olha':'susto',lh:[-84,-60],rh:[84,-60],flex:.6,st:44,tilt:-.1};
 else if(u<5.5)p={m:'feliz',lh:[-110,-200],rh:[110,-200],lb:-1,rb:1,flex:1,st:46};
 else p={m:'olha',lh:[-84,-10],rh:[84,-10],flex:.5,st:42,tilt:-.1};
 const handY=Y0+jy+Kh*(-104+dip-238);
 // braco esquerdo do robo: preso na mao do heroi, depois lancado para cima
 if(u<fall0){const LS=roboOmbro(RX,RY+ry,RK,rr,-1),RS=roboOmbro(RX,RY+ry,RK,rr,1);let LH;
  if(u<thrust)LH=[X1,handY-52];else{const q=ez((u-thrust)/.6);LH=[lerp(X1,LS[0]-60,q),lerp(handY-52,LS[1]-260,q)]}
  roboBraco(RS[0],RS[1],RS[0]+60,RS[1]-200*ez((u-thrust)/.6)+120,RK*.8,.8,null);
  roboBraco(LS[0],LS[1],LH[0],LH[1],RK*.8,u<thrust?1.4:1,u<thrust?Math.PI/2:null,1.3)}
 else if(u>4.3){}
 hero(X1,Y0+jy,Kh,p,u);
 if(d>0&&d<1.1){fumaca(RX-40,BLD[4][2]-20,d/1.1,12,1.2);fumaca(RX+160,BLD[5][2]-10,(d-.1)/1,8,1)}
 if(d>0&&d<.7)for(let i=0;i<8;i++){const a=-2.9+i*.36,r=60+d*300;star(RX+C(a)*r,BLD[4][2]-40+S(a)*r*.5,1.2*(1-d/.7))}
 if(u>=thrust&&u<thrust+.5)for(let i=0;i<7;i++){const t=-2.9+i*.36,rr2=120+(u-thrust)*160;line([[X1+C(t)*rr2,handY-40+S(t)*rr2*.6],[X1+C(t)*(rr2+30),handY-40+S(t)*(rr2+30)*.6]],7,'#fff')}
 
 if(u>4.6&&u<5.6)for(let i=0;i<3;i++){const a=u*4+i*2.09;star(RX+C(a)*150,300+S(a)*30,1)}
 c.restore();
 if(u>5.5){const q=(u*1.5)%1,bx=58,by=610;for(let i=0;i<3;i++){c.beginPath();c.arc(bx,by+40,34+i*16+q*10,-2.5,-.6);P(null,`rgba(255,212,59,${1-i*.3})`,6)}txt('BIP!',bx,by-q*16,32,'#ffd43b',INK,8)}
 if(u>imp+.2&&u<4.6)peso(84,420,'300 t',pop((u-imp-.2)/.4),u);
 if(u<thrust)cap(['E o ROBÔ todo?','300 t?!'],pop(u/.35));
 else if(u<imp)cap(['Lá vai','ELE!'],pop((u-thrust)/.3));
 else if(u<4.6)cap(['Derrubou o ROBÔ!','Só no braço!'],pop((u-imp)/.35));
 else if(u<5.6)cap(['Ué... o robô','tá CHORANDO?'],pop((u-4.6)/.35));
 else cap(['E tem algo','BIPANDO na carga...'],pop((u-5.6)/.35))}
// ===== F: a carga =====
function shF(u){PAL=PCI;BGX=null;TT=u;start();zoom(1+.1*ez((u-.9)/.5),250,600);
 cidade(300,u,{back:()=>robo(470,RY+250,1.0,u,'triste',{lx:-.7},0)});
 const sk=u<.75?S(u*70)*5:0,tx=212+sk,ty=CL+40,o=ez((u-.75)/.3);
 [-84,84].forEach(s=>box(tx+s-22,ty-44,44,44,10,'#2b2d42'));box(tx-134,ty-336,268,300,12,'#e9edf5');box(tx-118,ty-320,236,268,6,'#2c3550');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-318,232,264);c.clip();for(let i=0;i<12;i++){c.save();c.translate(tx,ty-150);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(127,247,255,.18)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
  box(tx-90,ty-76,180,24,8,'#c9a27a',INK,4);
  const pk=pop((u-.95)/.5);roboBebe(tx,ty-74,1.45*Math.max(.01,pk),u,u<2.0?'susto':'feliz');c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-320],[Y,ty-320-e],[Y,ty-52+e],[X,ty-52]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-206],[Y+s*16,ty-166]],8,'#9aa3b8')});
 box(tx-140,ty-56,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-53,26,12,4,'#e63946',INK,4));
 if(u<.9)[0,1].forEach(i=>{const q=(u*1.8+i/2)%1;txt('BIP',tx-40+i*80,ty-350-q*50,24,'#ffd43b',INK,6)});
 hero(415,CL+44,.88,u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08}:u<2.4?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4}:{m:'feliz',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);
 if(u>3.0)hearts(tx,420,u,5,200);c.restore();
 if(u<.95)cap(['A carga tá','BIPANDO...'],pop(u/.4));else if(u<2.6)cap(['Um ROBÔ','BEBÊ?!'],pop((u-.95)/.4));else cap(['O gigante só queria','o FILHOTE de volta!'],pop((u-2.6)/.4))}
// ===== G: de volta para o papai robo =====
function shG(u){PAL=PCI;BGX=null;TT=u+30;start();camera(Z,250,760,270,SYc);const GY=RY+150;
 const rm=u<.9?'triste':u<1.6?'susto':'amor';
 cidade(0,u,{back:()=>robo(RX,GY,RK,u,rm,{lx:u<1.6?-.8:-.3,coracao:u>1.6},0)});
 const tx=60,ty=CL+40;truck(tx,ty,0,0,u,true,TK,0,false);
 const LS=roboOmbro(RX,GY,RK,0,-1),RS=roboOmbro(RX,GY,RK,0,1);
 const P1=[110,500],P2=[200,300];let LH;
 if(u<.6){const q=ez(u/.6);LH=[lerp(LS[0]-20,P1[0],q),lerp(LS[1]+80,P1[1],q)]}else if(u<1.8)LH=[P1[0],P1[1]+(u>1.3&&u<1.5?10*S((u-1.3)*15):0)];else{const q=ez((u-1.8)/1.0);LH=[lerp(P1[0],P2[0],q),lerp(P1[1],P2[1],q)]}
 roboBraco(RS[0],RS[1],RS[0]+40,RS[1]+170,RK*.8,.4,null);
 const B0=[tx-60,ty-196*TK+4];let bx,by;
 if(u<.7){bx=B0[0];by=B0[1]+(u>.3?-Math.abs(S(u*14))*10:0)}else if(u<1.3){const q=ez((u-.7)/.6);bx=lerp(B0[0],LH[0],q);by=lerp(B0[1],LH[1]-40,q)-S(q*3.14)*120}else{bx=LH[0];by=LH[1]-40}
 roboBraco(LS[0],LS[1],LH[0],LH[1],RK*.8,.7,-Math.PI/2,1.1);
 roboBebe(bx,by,.8,u,u<1.3?'feliz':'amor');
 if(u>2.4)hearts(RX-60,330,u,6,260);
 hero(400,Y0,Kh,u<1.3?{m:'olha',lh:[-84,-20],rh:[84,-20],flex:.5,tilt:-.1}:{m:'feliz',lh:[-110,-200],rh:[90,-250+S(u*12)*20],lb:-1,rb:1,flex:.8,st:44},u);
 duck(470,CL+120,.5,u);
 c.restore();
 if(u<3.0)cap(['Entregue com','CARINHO!'],pop(u/.4));else cap(['Achou os 3 patinhos','escondidos?'],pop((u-3.0)/.4))}
// ===== H: inscricao =====
function shH(u){PAL=PEND;BGX=null;TT=u;start();fimInscricao(u);c.restore()}
const SC=[[0,shA],[9.6,shC],[16.4,shF],[21.4,shG],[28.0,shH]],FLASH=[9.6,16.4,28.0];
function frame(t){let i=SC.length-1;while(t<SC[i][0])i--;SC[i][1](t-SC[i][0]);c.setTransform(2,0,0,2,0,0);bar(t);for(const q of FLASH)if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.5*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
