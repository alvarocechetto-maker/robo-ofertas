// EPISODIO 3 — TORNADO NO TRIGAL (23/12/2026)
// pecas novas: tornado (vilao com cara), celeiro, fardo, ovelha, nuvem, campo de trigo
const PT=['#cfdcb4','#a9c29c','#748f86','#7f9a5a','#5e7d44','#eef1dc'];
const TWI=()=>{const T=TT;for(let i=0;i<8;i++){const x=((i*112-T*34)%896+896)%896-150;ell(x,214+rnd(i)*30,98,38,'#4f6b6a',null);ell(x+48,197+rnd(i+2)*26,72,30,'#5f7c77',null)}};
function wheat(x,y,T,i,wind){const sw=S(T*7+i*1.7)*8*wind+9*wind;for(let j=-1;j<=1;j++){line([[x+j*10,y],[x+j*10+sw,y-48]],4,'#8f6a22');ell(x+j*10+sw*1.08,y-55,6,15,'#f2c14e',INK,3,sw*.02)}}
// fundo do campo (atras), depois mid(), depois estrada e trigo da frente
function campo(cam,T,wind=1,mid=null,front=true){const FY=CL-62;c.fillStyle='#d9a441';c.fillRect(-300,FY,W+600,H+400);line([[-300,FY],[W+300,FY]],5);
 for(let i=0;i<18;i++){const x=((i*44-cam*.5)%792+792)%792-110,sw=S(T*6+i)*5*wind+4*wind;line([[x,FY+30],[x+sw,FY+6]],4,'#b9862c');line([[x+20,FY+52],[x+20+sw,FY+28]],4,'#b9862c')}
 if(mid)mid();
 c.fillStyle='#7a7f96';c.fillRect(-300,CL-8,W+600,62);line([[-300,CL-8],[W+300,CL-8]],5);line([[-300,CL+54],[W+300,CL+54]],5);
 c.fillStyle='#ffd43b';const o=((cam%110)+110)%110;for(let x=-o-40;x<W+120;x+=110)c.fillRect(x,CL+20,56,7);
 c.fillStyle='#d9a441';c.fillRect(-300,CL+56,W+600,H);}
function campoFrente(cam,T,wind=1){for(let i=0;i<13;i++){const x=((i*58-cam*1.4)%754+754)%754-100,y=CL+120+rnd(i)*170;wheat(x,y,T,i,wind)}}
function vento(T,n=14,dir=1,a=.5){for(let i=0;i<n;i++){const q=(T*1.6+rnd(i+70))%1,y=260+rnd(i+80)*620,x=dir>0?-160+q*(W+320):W+160-q*(W+320);line([[x,y],[x-dir*(60+rnd(i)*60),y+4]],4,`rgba(255,255,255,${a})`)}}
function palha(T,n=10){for(let i=0;i<n;i++){const q=(T*1.1+rnd(i+30))%1,x=-60+q*(W+120),y=300+rnd(i+31)*420+S(T*5+i)*30,r=T*8+i;at(x,y,()=>line([[-9,0],[9,0]],4,'#f2c14e'),1,r)}}
// tornado: origem = ponta no chao; altura 620*k. m: bravo, susto, tonto, feliz
function tornado(x,gy,k,T,m='bravo',spin=1){at(x,gy,()=>{const Hh=620,n=28,cxf=s=>S(T*2.4+s*3.4)*38*s+S(T*1.1)*12*(1-s),wf=s=>lerp(205,18,Math.pow(s,.7));
 ell(cxf(1),0,120,20,'rgba(90,70,50,.35)',null);
 const pts=[];for(let i=0;i<=n;i++){const s=i/n;pts.push([cxf(s)-wf(s),-Hh+s*Hh])}for(let i=n;i>=0;i--){const s=i/n;pts.push([cxf(s)+wf(s),-Hh+s*Hh])}
 const path=()=>{c.beginPath();pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()};
 path();P('#aea9c4',null);c.save();path();c.clip();
 for(let j=0;j<15;j++){const s=((j/15)+T*.4*spin)%1,y=-Hh+s*Hh,w=wf(s),cx=cxf(s);c.beginPath();c.ellipse(cx,y,w*1.03,8+w*.07,0,.12,Math.PI-.12);P(null,'#7f7a9c',6)}
 c.beginPath();for(let i=0;i<=n;i++){const s=i/n;c.lineTo(cxf(s)-wf(s)*.55,-Hh+s*Hh)}P(null,'rgba(255,255,255,.28)',12);c.restore();path();P(null,INK,6);
 const fy=-Hh+128,fx=cxf(.2);
 if(m=='tonto'){[-44,44].forEach(s=>{c.beginPath();for(let a=0;a<12.5;a+=.3){const r=a*1.6;c.lineTo(fx+s+C(a+T*9)*r,fy+S(a+T*9)*r)}P(null,INK,5)});c.beginPath();for(let i=0;i<=8;i++)c.lineTo(fx-30+i*7.5,fy+52+(i%2?7:-3));P(null,INK,5);
  for(let i=0;i<3;i++){const a=T*4+i*2.09;at(fx+C(a)*95,fy-70+S(a)*22,()=>poly([[0,-13],[4,-4],[13,0],[4,4],[0,13],[-4,4],[-13,0],[-4,-4]],'#ffd43b',INK,3))}}
 else if(m=='feliz'){[-44,44].forEach(s=>{c.beginPath();c.arc(fx+s,fy+6,14,Math.PI+.2,-.2);P(null,INK,6)});c.beginPath();c.arc(fx,fy+34,26,.2,Math.PI-.2);P(null,INK,6);ell(fx-70,fy+30,14,8,'rgba(255,130,150,.6)',null);ell(fx+70,fy+30,14,8,'rgba(255,130,150,.6)',null)}
 else{const R=m=='susto'?27:22;[-44,44].forEach(s=>{ell(fx+s,fy,R,R+3,'#fff',INK,5);circ(fx+s+(m=='bravo'?-s*.12:0),fy+(m=='susto'?0:4),m=='susto'?6:10,INK,null)});
  if(m=='bravo'){line([[fx-76,fy-36],[fx-20,fy-16]],12);line([[fx+76,fy-36],[fx+20,fy-16]],12);c.beginPath();c.moveTo(fx-38,fy+60);c.quadraticCurveTo(fx,fy+30,fx+38,fy+60);c.quadraticCurveTo(fx,fy+48,fx-38,fy+60);P('#4c1f3a',INK,5)}
  else{line([[fx-64,fy-48],[fx-26,fy-46]],9);line([[fx+64,fy-48],[fx+26,fy-46]],9);ell(fx,fy+52,15,19,'#4c1f3a',INK,5)}}
 for(let i=0;i<12;i++){const s=.3+rnd(i)*.62,a=T*4.5*spin+i*1.9,y=-Hh+s*Hh+S(a)*12,x=cxf(s)+C(a)*(wf(s)+24);at(x,y,()=>{if(i%3)line([[-10,0],[10,0]],4,'#f2c14e');else ell(0,0,8,5,'#6da34d',INK,3)},1,a*1.3)}
},k)}
function celeiro(x,y,k,r=0){at(x,y,()=>{ // origem no centro; vai de y=-196 (teto) a y=90 (base)
 box(-125,-80,250,170,6,'#c8423a');c.save();c.beginPath();c.rect(-122,-77,244,164);c.clip();for(let i=-100;i<130;i+=28)line([[i,-80],[i,90]],3,'rgba(26,28,44,.22)');c.restore();
 poly([[-150,-72],[0,-196],[150,-72]],'#8f2d27');line([[-146,-74],[0,-190],[146,-74]],8,'#f4f6fb');poly([[-150,-72],[0,-196],[150,-72]],null);
 box(-52,2,104,88,4,'#f4f6fb');box(-43,11,86,79,2,'#c8423a',INK,4);line([[-43,11],[43,90]],7,'#f4f6fb');line([[43,11],[-43,90]],7,'#f4f6fb');
 box(-26,-152,52,42,6,'#f4f6fb');box(-19,-145,38,30,4,'#3a2437');for(let i=0;i<5;i++)line([[-14+i*7,-118],[-20+i*9,-104]],3,'#f2c14e')},k,r)}
function fardo(x,y,R,a){at(x,y,()=>{circ(0,0,R,'#f2c14e',INK,6);c.save();c.beginPath();c.arc(0,0,R-3,0,7);c.clip();c.beginPath();for(let th=0;th<24;th+=.2){const r=th/24*R;c.lineTo(C(th+a)*r,S(th+a)*r)}P(null,'#c9962e',4);c.restore();for(let i=0;i<9;i++){const t=a+i*.698;line([[C(t)*R*.97,S(t)*R*.97],[C(t)*(R+10),S(t)*(R+10)]],3,'#b8862a')}})}
function ovelha(x,y,k,T,m='feliz'){at(x,y,()=>{const b=S(T*5)*2;
 [-30,-11,11,30].forEach(lx=>box(lx-6,-30,12,30,5,'#4a3f4f',INK,4));
 const B=[[0,-66,44],[-36,-58,30],[36,-58,30],[-26,-94,28],[26,-94,28],[0,-104,28],[-46,-84,22],[46,-84,22],[0,-40,30]];
 B.forEach(q=>circ(q[0],q[1]+b,q[2],null,INK,10));B.forEach(q=>circ(q[0],q[1]+b,q[2],'#fbfbff',null));
 ell(-31,-74+b,14,7,'#4a3f4f',INK,4,-.5);ell(31,-74+b,14,7,'#4a3f4f',INK,4,.5);ell(0,-62+b,25,29,'#4a3f4f',INK,5);
 [[-11,-90,12],[9,-92,13],[0,-84,11]].forEach(q=>circ(q[0],q[1]+b,q[2],'#fbfbff',INK,4));
 if(m=='dorme'){[-10,10].forEach(s=>{c.beginPath();c.arc(s,-66+b,6,.2,Math.PI-.2);P(null,'#fff',3)})}
 else{[-10,10].forEach(s=>{circ(s,-66+b,m=='susto'?9:8,'#fff',INK,3);circ(s+1,-65+b,m=='susto'?3:5,INK,null);circ(s+3,-68+b,2,'#fff',null)})}
 ell(-17,-50+b,5,3,'#ff9fb0',null);ell(17,-50+b,5,3,'#ff9fb0',null);
 if(m=='susto')ell(0,-45+b,4,5,'#7a1f2b',null);else{c.beginPath();c.arc(0,-50+b,6,.4,Math.PI-.4);P(null,'#fff',3)}},k)}
function nuvem(x,y,k,T,m='feliz'){at(x,y,()=>{const B=[[0,0,38],[-36,10,28],[36,10,30],[-16,-22,28],[20,-24,26]];
 c.beginPath();for(let a=0;a<9;a+=.3){const r=4+a*2;c.lineTo(C(a+T*8)*r*.8,34+a*4)}P(null,INK,6);c.beginPath();for(let a=0;a<9;a+=.3){const r=4+a*2;c.lineTo(C(a+T*8)*r*.8,34+a*4)}P(null,'#d9d5ea',3);
 B.forEach(q=>circ(q[0],q[1],q[2],null,INK,10));B.forEach(q=>circ(q[0],q[1],q[2],'#e8e5f4',null));
 if(m=='tonto')[-14,14].forEach(s=>{c.beginPath();for(let a=0;a<10;a+=.3){const r=a*.9;c.lineTo(s+C(a+T*9)*r,2+S(a+T*9)*r)}P(null,INK,3)});
 else[-14,14].forEach(s=>{circ(s,2,5.5,INK,null);circ(s+2,0,1.8,'#fff',null)});
 ell(-26,14,6,4,'#ff9fb0',null);ell(26,14,6,4,'#ff9fb0',null);c.beginPath();c.arc(0,12,6,.3,Math.PI-.3);P(null,INK,3)},k)}
function peso(x,y,s,k,T){at(x,y,()=>{c.rotate(S(T*20)*.03);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-52,-42],[52,-42],[74,48],[-74,48]],'#3b3f58',INK,6);txt(s,0,20,40,'#ffd43b',null)},k)}
// mundo <-> local do heroi (bracos ficam no quadro do quadril girado por lean)
function fromHero(X,Y,K,lean,dip,lx,ly){return [X+K*(C(lean)*lx-S(lean)*ly),Y+K*(-104+(dip||0)+S(lean)*lx+C(lean)*ly)]}
function poeira(x,y,u,n=8){if(u<0||u>1)return;for(let i=0;i<n;i++){const a=3.14+i/(n-1)*3.14,r=30+u*110*(.7+rnd(i)*.5);circ(x+C(a)*r*1.4,y+S(a)*r*.4,(18+rnd(i)*12)*(1-u*.6),`rgba(240,220,170,${.85*(1-u)})`,INK,3*(1-u))}}

// A: FLASH do climax (mesma cena do climax, mais perto)
function shA(u){shE(3.0+u*.3,true)}
// B: a perseguicao
function shB(u){PAL=PT;BGX=TWI;TT=u+1;start();zoom(.9,W/2,CL,S(u*41)*2,0);const cam=u*760;sky(cam*.4);
 campo(cam,u,1.4,()=>tornado(40+S(u*1.3)*25,CL+16,.86,u,'bravo'));
 const tx=360;truck(tx,CL+40,S(u*19)*.012,u*14,u,true,.92,Math.abs(S(u*16))*-4,true);
 for(let i=0;i<4;i++){const q=(u*1.2+i*.27)%1;fardo(lerp(-60,640,q),CL-260+S(q*3.14)*-120+i*40,22,u*9+i)}
 puff(tx-230-((u*300)%80),CL+20,16+((u*300)%80)/6,.6);
 campoFrente(cam,u,1.4);duck(470,CL+205,.65,u);c.restore();vento(u,14,1);palha(u);
 if(u<.85)cap(['Pouco antes...'],pop(u/.3));else cap(['TORNADO','na estrada!'],pop((u-.85)/.4))}
// C: o fardo de 2 t
function shC(u){PAL=PT;BGX=TWI;TT=u+3;start();const ct=.85,d=u-ct,im=d>0&&d<.35?S(u*90)*9*(1-d/.35):0;zoom(.86,W/2,CL,im,0);sky(1500);
 const TX=430+S(u*1.4)*14;campo(1300,u,1.3,()=>tornado(TX,CL-20,.66,u,u>ct+.1&&u<2.2?'susto':'bravo'));
 truck(110,CL+40,0,0,u,true,.82,0,true);
 const X0=330,Y0=CL+44,K=.95,R=62,dip=d>0?16*Math.exp(-d*5):0,hold=u>=ct&&u<2.45,tos=u>=2.45;
 const hy=Y0+K*(-104+dip-238)-R+10;
 let bx,by,ba;if(u<ct){const q=ez(u/ct);bx=lerp(TX-30,X0,q);by=lerp(CL-330,hy,q)-S(q*3.14)*150;ba=u*12}else if(hold){bx=X0;by=hy+S(u*9)*2;ba=ct*12}else{const q=cl((u-2.45)/.6);bx=lerp(X0,TX-10,q);by=lerp(hy,CL-360,q)-S(q*3.14)*160;ba=ct*12+q*14}
 const p=u<ct?{m:'susto',lh:[-84,-150*ez(u/ct)-20],rh:[84,-150*ez(u/ct)-20],lb:1,rb:-1,flex:.6,front:true,st:44}:hold?{m:u<1.9?'forca':'feliz',lh:[-58,-238+S(u*9)*2],rh:[58,-238+S(u*9)*2],lb:-1,rb:1,flex:1,strain:u<1.9?.7:0,heady:30,st:48,front:true,dip}:{m:'bravo',lh:[-70,lerp(-238,-260,ez((u-2.45)/.2))],rh:[80,lerp(-238,-260,ez((u-2.45)/.2))],lb:-1,rb:1,flex:1,st:48,front:true};
 if(!(u>=3.0&&tos&&bx>TX-40))fardo(bx,by,R,ba);
 hero(X0,Y0,K,p,u);
 if(d>0&&d<.5)for(let i=0;i<6;i++){const t=-2.9+i*.42,rr=110+d*80;line([[X0+C(t)*rr,hy+S(t)*rr*.7],[X0+C(t)*(rr+26),hy+S(t)*(rr+26)*.7]],6,'#fff')}
 poeira(X0,Y0,d/.6);campoFrente(1300,u,1.3);c.restore();vento(u,12,1,.4);palha(u,7);
 if(u>ct+.2&&u<2.45)peso(84,370,'2 t',pop((u-ct-.2)/.4),u);
 if(u<ct)cap(['Lá vem','um FARDO!'],pop(u/.35));else if(u<2.45)cap(['Fardo de 2 t?','Só no braço!'],pop((u-ct)/.35));else cap(['Devolvido!'],pop((u-2.45)/.35))}
// D: cabo de guerra
function shD(u){PAL=PT;BGX=TWI;TT=u+7;start();const pullE=4.0,pd=u-pullE,th=pd>.4&&pd<.75?S(u*90)*10*(1-(pd-.4)/.35):0;
 const cu=ez((u-3.0)/.3)*(1-ez((u-4.0)/.25));const X0=105+(u>1.3&&u<pullE?Math.min(26,(u-1.3)*10):u>=pullE?26*(1-ez(pd/.4)):0),Y0=CL+44,K=.86;
 zoom(lerp(.86,1.7,cu),lerp(W/2,X0+40,cu),lerp(CL,Y0-210,cu),cu*(250-X0-40)+th+S(u*37)*2*(u>1.3&&u<pullE),0);sky(2200);
 let L=u<1.3?ez(u/1.2):u<pullE?.9+S(u*5)*.07:.9*(1-ez(pd/.4));if(u>=pullE+.4)L=0;
 const tx=320,ty=CL+40-L*190,rot=-L*.32,TK=.9;
 campo(2100,u,1.6,()=>tornado(505,CL+20,.86,u,u>=pullE+.4?'susto':'bravo',1.4));
 truck(tx,ty,rot,u*(1-L)*0,u,true,TK,0,false);
 const hk=[tx+TK*(C(rot)*-210-S(rot)*-46),ty+TK*(S(rot)*-210+C(rot)*-46)];
 const got=u>=1.3,lean=got?(u<pullE?-.2+S(u*5)*.04:lerp(-.2,-.34,ez(pd/.3))*(u<pullE+.5?1:0)+(u>=pullE+.5?-.05:0)):.0;
 const pr={m:!got?'bravo':u<pullE+.5?'forca':'feliz',lh:[18,-34],rh:[72,-66],lb:1,rb:-1,flex:got?1:.5,strain:got&&u<pullE+.5?.85:0,lean,front:true,st:52,};
 if(!got){pr.m=u<.6?'olha':'susto';pr.lh=[-84,-10];pr.rh=[84,-10];pr.tilt=u>.6?.1:0}
 hero(X0,Y0,K,pr,u);
 if(got){const h1=fromHero(X0,Y0,K,lean,0,72,-66),h0=fromHero(X0,Y0,K,lean,0,18,-34);const sag=u>=pullE+.5?30:4;
  c.beginPath();c.moveTo(h1[0],h1[1]);c.quadraticCurveTo((h1[0]+hk[0])/2,(h1[1]+hk[1])/2+sag,hk[0],hk[1]);P(null,INK,11);c.beginPath();c.moveTo(h1[0],h1[1]);c.quadraticCurveTo((h1[0]+hk[0])/2,(h1[1]+hk[1])/2+sag,hk[0],hk[1]);P(null,'#c98b3a',6);
  c.beginPath();c.moveTo(h0[0],h0[1]);c.quadraticCurveTo(h0[0]-40,h0[1]+60,h0[0]-70,Y0-6);P(null,INK,11);c.beginPath();c.moveTo(h0[0],h0[1]);c.quadraticCurveTo(h0[0]-40,h0[1]+60,h0[0]-70,Y0-6);P(null,'#c98b3a',6);
  [h0,h1].forEach(h=>circ(h[0],h[1],15,'#e9a878',INK,4))}
 else{const e=[hk[0]-20+S(u*8)*14,hk[1]+120];c.beginPath();c.moveTo(hk[0],hk[1]);c.quadraticCurveTo(hk[0]-30,hk[1]+60,e[0],e[1]);P(null,INK,11);c.beginPath();c.moveTo(hk[0],hk[1]);c.quadraticCurveTo(hk[0]-30,hk[1]+60,e[0],e[1]);P(null,'#c98b3a',6)}
 if(got&&u<pullE+.4)for(let i=0;i<5;i++){const q=(u*2+i/5)%1;circ(X0-30-q*70,Y0-4-q*20,10*(1-q)+4,`rgba(240,220,170,${.8*(1-q)})`,null)}
 poeira(tx,CL+40,(pd-.4)/.6,10);campoFrente(2100,u,1.6);duck(62,CL+215,.55,u);c.restore();vento(u,16,1,.45);palha(u,9);
 if(u>pullE+.45)peso(450,380,'15 t',pop((u-pullE-.45)/.4),u);
 if(u<1.3)cap(['Ele quer levar','o CAMINHÃO!'],pop(u/.4));else if(u<3.0)cap(['Cabo de guerra','com um TORNADO?!'],pop((u-1.3)/.4));else if(u<pullE+.4)cap(['Puxa...','PUXA!'],pop((u-3)/.35));else cap(['Puxou 15 t','Só no braço!'],pop((u-pullE-.4)/.35))}
// E: o celeiro (climax)
const EC=2.0;
function shE(u,flash=false){PAL=PT;BGX=TWI;TT=u+12;start();const d=u-EC,im=d>0&&d<.45?S(u*95)*14*(1-d/.45):0;
 const cu=flash?1:ez((d-.35)/.4)*(1-ez((u-3.9)/.3));const X0=190,Y0=CL+44,K=.92;
 const thr=u>=4.3,hit=5.0,tk=u<hit?.9:lerp(.9,.2,ez((u-hit)/1.3)),TX=410,TG=lerp(CL+10,CL-200,ez((u-hit)/1.3));
 const BK=.62,hy=Y0+K*(-104-238)+(d>0?K*14*Math.exp(-d*4):0)-90*BK+8;
 zoom(lerp(.86,flash?1.62:1.5,cu),lerp(W/2,X0+20,cu),lerp(CL,hy+40,cu),im,0);sky(3000);
 const tm=u>=hit+.1?(u>hit+1.5?'feliz':'tonto'):(d>0?'susto':'bravo');
 campo(2900,u,1.5,()=>{if(u<.6)celeiro(480,CL-88,.42);if(u<hit+1.1)tornado(TX,TG,tk,u,tm,u>=hit?3:1.2)});
 if(u>=hit+1.0){const q=ez((u-hit-1.0)/.25);for(let i=0;i<8;i++){const a=i*.785;puff(TX+C(a)*60*q,CL-250+S(a)*40*q,30*(1-q*.6),.8*(1-q))}nuvem(TX,CL-250+S(u*3)*8,1.05*pop((u-hit-1.0)/.4),u,'tonto')}
 if(cu<.3)truck(-40,CL+40,0,0,u,true,.75,0,false);
 // trajetoria do celeiro
 let bx,by,br,bk=BK;if(u<.6){bx=-999}else if(u<1.2){const q=(u-.6)/.6;bx=TX+C(u*11)*70*(1-q*.3);by=lerp(CL-110,CL-380,ez(q));br=u*7;bk=lerp(.42,.5,q)}
 else if(u<EC){const q=ez((u-1.2)/.8);bx=lerp(TX,X0,q);by=lerp(CL-380,hy,q)-S(q*3.14)*120;br=lerp(1.2*7,0,q)+S(q*3.14)*.6;bk=lerp(.5,BK,q)}
 else if(!thr){bx=X0;by=hy+S(u*9)*2*(u>3.6?1:0)+(u>3.9?lerp(0,-20,ez((u-3.9)/.4)):0);br=u>3.9?lerp(0,-.15,ez((u-3.9)/.4)):S(u*30)*.01}
 else{const q=cl((u-4.3)/.7);bx=lerp(X0,TX+10,q);by=lerp(hy-20,TG-620*tk*.75,q)-S(q*3.14)*170;br=-.15+q*6;bk=lerp(BK,.3,q)}
 if(u<hit+.02&&bx>-900)celeiro(bx,by,bk,br);
 const hold=u>=EC&&!thr;let p;
 if(u<EC)p={m:u<1.2?'bravo':'susto',lh:[-84,lerp(-20,-200,ez((u-1.3)/.6))],rh:[84,lerp(-20,-200,ez((u-1.3)/.6))],lb:1,rb:-1,flex:.7,front:true,st:46};
 else if(hold){const s=u<3.6?.95:u<3.9?.5:.8;p={m:u<3.6||u>3.9?'forca':'feliz',lh:[-62,-238+S(u*9)*2],rh:[62,-238+S(u*9)*2],lb:-1,rb:1,flex:1,strain:s,heady:30,st:52,front:true,dip:d>0?14*Math.exp(-d*4):0}}
 else p=u<hit+.3?{m:'bravo',lh:[-60,-150],rh:[130,-200],lb:1,rb:-1,flex:1,lean:.12,st:50}:{m:'feliz',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1,st:44};
 hero(X0,Y0,K,p,u);
 if(d>0&&d<.6)for(let i=0;i<7;i++){const t=-2.95+i*.36,rr=150+d*90;line([[X0+C(t)*rr,hy+S(t)*rr*.6],[X0+C(t)*(rr+30),hy+S(t)*(rr+30)*.6]],7,'#fff')}
 poeira(X0,Y0,d/.7,10);if(u>=hit&&u<hit+.5)for(let i=0;i<8;i++){const a=i*.785,r=40+(u-hit)*260;at(TX+C(a)*r,TG-560*tk+S(a)*r*.6,()=>poly([[0,-12],[4,-4],[12,0],[4,4],[0,12],[-4,4],[-12,0],[-4,-4]],'#fff',INK,3),1.4*(1-(u-hit)/.5))}
 campoFrente(2900,u,u>hit+1?0.5:1.5);c.restore();if(u<hit+.6){vento(u,16,1,.45);palha(u,9)}
 if(flash){cap(['Um CELEIRO de','40 TONELADAS?!'],1);peso(445,760,'40 t',1,u);return}
 if(u>EC+.4&&u<4.3)peso(cu>.3?445:86,cu>.3?760:400,'40 t',pop((u-EC-.4)/.4),u);
 if(u<1.2)cap(['Agora ficou','BRAVO...'],pop(u/.4));else if(u<EC)cap(['Um CELEIRO?!'],pop((u-1.2)/.3));else if(u<4.3)cap(['40 t?','Só no braço!'],pop((u-EC)/.35));else if(u<hit+.5)cap(['Toma de volta!'],pop((u-4.3)/.35));else cap(['Ficou','TONTINHO!'],pop((u-hit-.5)/.35))}
// F: a carga
function shF(u){PAL=['#e9e6c4','#cfe0b4','#a8c8a0','#9bb56a','#7a9a50','#fbfbea'];BGX=null;TT=u;start();zoom(1+.1*ez((u-.9)/.5),250,600);sky(400);campo(400,u,.3);
 const sk=u<.75?S(u*70)*5:0,tx=212+sk,ty=CL+40,o=ez((u-.75)/.3);
 [-84,84].forEach(s=>box(tx+s-22,ty-44,44,44,10,'#2b2d42'));box(tx-134,ty-336,268,300,12,'#e9edf5');box(tx-118,ty-320,236,268,6,'#3a2437');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-318,232,264);c.clip();for(let i=0;i<12;i++){c.save();c.translate(tx,ty-150);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.26)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
  c.fillStyle='#f2c14e';c.beginPath();c.ellipse(tx,ty-52,130,40,0,Math.PI,0);c.fill();for(let i=0;i<14;i++)line([[tx-110+i*16,ty-58],[tx-116+i*17,ty-80-rnd(i)*14]],3,'#c9962e');
  const pk=pop((u-.95)/.5);ovelha(tx,ty-58,1.25*Math.max(.01,pk),u,u<2.0?'susto':'feliz');c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-320],[Y,ty-320-e],[Y,ty-52+e],[X,ty-52]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-206],[Y+s*16,ty-166]],8,'#9aa3b8')});
 box(tx-140,ty-56,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-53,26,12,4,'#e63946',INK,4));
 duck(tx-80,ty-336,.5,u);
 const nq=ez((u-2.2)/.8);if(u>2.2)nuvem(lerp(tx+30,tx+70,nq),lerp(240,ty-250,nq)+S(u*3)*8,1.1,u,'feliz');
 hero(415,CL+44,.88,u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08}:u<2.0?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4}:{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);
 if(u>3.0)hearts(tx+60,420,u,6,220);campoFrente(400,u,.3);c.restore();
 if(u<.95)cap(['A carga tá','se mexendo...'],pop(u/.4));else if(u<2.2)cap(['Uma','OVELHINHA?!'],pop((u-.95)/.4));else cap(['O tornado achou','que era NUVEM!'],pop((u-2.2)/.4))}
// G: fim de tarde
function shG(u){PAL=P0;BGX=null;TT=u;start();zoom(.84,W/2,CL);const cam=u*300+600;sky(cam*.4);campo(cam,u,.2);
 const tx=280,ty=CL+40;truck(tx,ty,S(u*9)*.01,u*8,u,false,.9,Math.abs(S(u*9))*-3,true);
 ovelha(tx-80,ty-178+Math.abs(S(u*9))*-3,.62,u,'feliz');nuvem(tx-70+S(u*2)*14,ty-318+S(u*3)*8,.8,u,'feliz');hearts(tx-70,ty-300,u,4,120);
 campoFrente(cam,u,.2);c.restore();cap(['Achou os 3 patinhos','escondidos?'],pop(u/.4))}
// H: inscricao
function shH(u){PAL=P0;BGX=null;TT=u;start();fimInscricao(u);c.restore()}
const SC=[[0,shA],[1.1,shB],[3.0,shC],[6.4,shD],[12.2,shE],[19.4,shF],[24.6,shG],[27.6,shH]];
function frame(t){let i=SC.length-1;while(t<SC[i][0])i--;SC[i][1](t-SC[i][0]);c.setTransform(2,0,0,2,0,0);bar(t);for(const q of SC.slice(1).map(s=>s[0]))if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
