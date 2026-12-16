// EPISODIO 2
// A: perseguicao
function shA(u){PAL=PS;BGX=STORM;TT=u;start();zoom(.86,W/2,CL,S(u*47)*3,0);const cam=u*620;sky(cam*.5);sea(-250,W+250,WL-34,u+2,1,1,'54,141,160');
 const DK=()=>at(590-u*150,CL+172+S(u*5)*4,()=>{duck(0,0,.62,u);ell(0,-2,30,9,'#e63946',INK,4);ell(0,-5,17,4,'#fff',null)});
 const sx=((820-cam)%1500+1500)%1500-300;at(sx,WL+8,()=>{box(-5,-120,10,130,2,'#cfd5e3',INK,4);at(0,-150,()=>{box(-40,-40,80,80,10,'#ffd43b');txt('!',0,23,62,INK,null)},1,.2)},1);
 const q=cl(.42+u/1.75),a=leap(q,-120,215,WL+90,330);const tx=lerp(410,380,ez(u/3));
 barco(tx,WL+S(u*23)*4,S(u*11)*.035-.03,u,true,.9,true);
 if(q<1)shark(a[0],a[1],1.35,lerp(-.75,.95,q),'bravo',q<.75?1:.4,u);splash(215,WL,(u-1.02)/.9,16,1.1);
 if(u>1.15){const q2=cl((u-1.25)/1.5),b=leap(q2,-190,150,WL+100,290);if(q2>0&&q2<1)shark(b[0],b[1],1.15,lerp(-.8,.95,q2),'bravo',1,u,1,{col:'#7f8fb5'});splash(-110,WL,(u-1.3)/.9,14)}
 for(let i=0;i<12;i++){const w=(u*2.6+i/12)%1;circ(tx-250-w*150,WL+4-S(w*3.1)*(40+rnd(i)*50),13*(1-w)+3,'#d8f3f2',INK,3)}for(let i=0;i<7;i++){const w=(u*3+i/7)%1;circ(tx+215+w*60,WL-S(w*3.1)*(60+rnd(i)*40),11*(1-w)+3,'#d8f3f2',INK,3)}
 sea(-250,W+250,WL,u,1.6);ripples(-120,900,CL+40,u,900);
 DK();fin(90+S(u*2)*30,CL+58,1,u);fin(300+S(u*1.7+1)*40,CL+120,1.35,u+1);fin(480+S(u*2.3+3)*26,CL+40,.8,u+2);c.restore();rain(u);
 cap(u<1.9?['Tem TUBARÃO','na estrada?!']:['E não é só um!'],u<.02?1:u<1.9?pop((u+.12)/.4):pop((u-1.9)/.4))}
// B: cabine
function shB(u){TT=u;start();const T=u+3;c.translate(S(T*43)*2,S(T*31)*3);zoom(1+.08*ez(u/2.6),W/2,H/2);
 c.fillStyle='#742636';c.fillRect(-60,-60,W+120,H+120);box(28,230,W-56,330,44,'#72bcc2',INK,9);c.save();c.beginPath();c.roundRect(32,234,W-64,322,40);c.clip();c.fillStyle='#3c7f9c';c.fillRect(0,230,W,60);
 c.fillStyle='#a9dfd2';c.fillRect(0,290,W,300);poly([[20,600],[60,430],[120,420],[170,600]],'#3f7391',null);poly([[330,600],[380,400],[450,395],[520,600]],'#3f7391',null);const wy=476+S(T*4)*5,AG=a=>{c.beginPath();c.moveTo(0,600);for(let x=0;x<=W;x+=12)c.lineTo(x,wy+S(x*.03+T*6)*6);c.lineTo(W,600);c.closePath();P(`rgba(44,127,155,${a})`,INK,5)};AG(1);for(let i=0;i<14;i++){const q=(T*.7+rnd(i))%1;circ(40+rnd(i+9)*460,560-q*70,5+rnd(i)*6,'rgba(220,245,248,.7)',null)}
 const sx=lerp(760,452,pop((u-.25)/.6))+S(u*4)*5;shark(sx,428+S(u*5)*6,1.75,S(u*5)*.05,u<1.5?'bravo':'susto',u<1.5?.35+.25*S(u*18):0,u,-1);AG(.75);
 c.restore();box(28,230,W-56,330,44,null,INK,9);line([[70,262],[130,262]],7,'rgba(255,255,255,.6)');
 const m=u<.45?'bravo':u<1.35?'susto':'bravo',g=ez((u-1.35)/.3);c.save();c.translate(205,770);c.scale(1.5,1.5);c.translate(0,104);
 hero(0,0,1,{m,lh:[-62,-28+S(T*11)*8],rh:[62,-28-S(T*11)*8],lb:1,rb:-1,flex:.3+g*.7,front:true,tilt:u>.45&&u<1.35?.1:S(T*9)*.03,lean:u>.45&&u<1.35?-.06:0,mid:()=>at(0,-22,()=>{c.beginPath();c.ellipse(0,0,70,56,0,0,7);P(null,INK,24);P(null,'#3b3f58',14);line([[-60,0],[60,0]],18);line([[-60,0],[60,0]],9,'#3b3f58');circ(0,0,17,'#ffd43b')},1,S(T*11)*.12)},T);c.restore();
 c.fillStyle='#4a1826';c.fillRect(-60,845,W+120,200);line([[-60,845],[W+60,845]],8);at(474,842,()=>duck(0,0,.5,u),1,S(u*14)*.12);
 c.restore();cap(u<1.35?['Olha quem veio','dar OI...']:['Mexeu com o cara','ERRADO!'],pop((u-(u<1.35?0:1.35))/.4))}
// C: malabarismo no teto
function shC(u){PAL=PS;BGX=STORM;TT=u+6;start();const im=u>1.15&&u<1.4?S(u*97)*9*(1-(u-1.15)/.25):0;zoom(.78,W/2,CL+60,im,0);const cam=u*420+900;sky(cam*.5);sea(-250,W+250,WL-34,u+2,1,1,'54,141,160');
 const tx=300,bob=S(u*7)*5,ry=WL-235*.9+bob,hx=tx-60;barco(tx,WL+bob,0,u,true,.9,false);
 const hold=u>=1.15&&u<2.5,jug=u>=2.5&&u<4.5,fl=u>=4.5;const K=.82,top=ry-262*K;
 let p;if(u<1.15)p={m:'bravo',lh:[lerp(-84,-70,ez(u)),lerp(-20,-150,ez((u-.5)/.5))],rh:[84,lerp(-20,-150,ez((u-.5)/.5))],lb:1,rb:-1,flex:.7,front:true,st:44};
 else if(hold)p={m:u<1.5?'forca':'olha',lh:[-64,-238+S(u*9)*3],rh:[64,-238+S(u*9)*3],lb:-1,rb:1,flex:1,strain:u<1.5?.6:0,heady:30,st:46,front:true,dip:12*Math.exp(-(u-1.15)*6)};
 else if(jug)p={m:'feliz',lh:[-108,-150+S(u*13)*26],rh:[108,-150-S(u*13)*26],lb:1,rb:-1,flex:.8,st:42,tilt:S(u*6.5)*.1,lean:S(u*6.5)*.05};
 else p=u<4.75?{m:'bravo',lh:[-60,-150],rh:[130,-190],lb:1,rb:-1,flex:1,lean:.16,st:48}:u<5.0?{m:'feliz',lh:[-20,-90],rh:[20,-90],lb:1,rb:-1,flex:.7,front:true}:{m:'feliz',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1,st:42};
 hero(hx,ry+2,K,p,u);
 const cols=['#6d90ad','#7f8fb5','#5f9a9a'];
 if(u<1.15){const q=cl((u-.05)/1.1),x=lerp(-230,hx,q),y=lerp(WL+120,top-106,q)-S(q*3.14)*170;shark(x,y,.98,lerp(-.9,0,q),'bravo',1,u);splash(-170,WL,(u-.1)/.9,14)}
 if(hold){shark(hx,top-106+S(u*9)*3,.98,S(u*22)*.06,'susto',0,u*1.6)}
 // dois que vem
 if(u>1.75&&u<2.5){const q=(u-1.75)/.75;shark(lerp(-210,hx-130,q),lerp(WL+100,top+60,q)-S(q*3.14)*120,.7,lerp(-.8,.3,q),'bravo',1,u,1,{col:cols[1]});shark(lerp(700,hx+150,q),lerp(WL+100,top+60,q)-S(q*3.14)*120,.7,lerp(.8,-.3,q),'bravo',1,u,-1,{col:cols[2]});splash(-170,WL,(u-1.8)/.8);splash(640,WL,(u-1.8)/.8)}
 if(jug||fl)for(let i=0;i<3;i++){const t0=Math.min(u,4.5),q=((t0-2.5)*.95+i/3)%1;let x,y;if(q<.68){const w=q/.68;x=lerp(-128,128,w);y=-70-4*158*w*(1-w)}else{const w=(q-.68)/.32;x=lerp(128,-128,w);y=-70+S(w*3.14)*135}
  let kk=.66,X=hx+x,Y=top+60+y,r=(t0-2.5)*6+i*2;if(fl){const d=cl((u-4.5-i*.1)/.75);if(d>=1){const e=u-5.25-i*.1;if(e<.35)at(470-i*95,300-i*28,()=>{const R=26*S(e/.35*3.14);poly([[0,-R],[R*.22,-R*.22],[R,0],[R*.22,R*.22],[0,R],[-R*.22,R*.22],[-R,0],[-R*.22,-R*.22]],'#fff',INK,3)},1.4,e*3);continue}X=lerp(X,470-i*95,d);Y=lerp(Y,300-i*28,d)-S(d*3.14)*60;kk=lerp(kk,.06,d);r+=d*9}
  shark(X,Y,kk,r,'susto',.35,u,1,{col:cols[i]})}
 sea(-250,W+250,WL,u,1.3);ripples(-120,900,CL+40,u,600);if(u>1.2)for(let i=0;i<3;i++)fin(((i*230+u*(60+i*20))%760)-110,CL+70+i*52,.8+i*.2,u+i);c.restore();rain(u);
 if(u<1.15)cap(['Cuidado!'],pop(u/.4));else if(u<2.5)cap(['Pescou no braço!'],pop((u-1.15)/.4));else if(u<4.5)cap(['MALABARISMO','de tubarão!'],pop((u-2.5)/.4));else cap(['Tchauzinho!'],pop((u-4.5)/.4))}
// D: a gigante
function shD(u){PAL=PS;BGX=STORM;TT=u+12;start();const J=1.75,d=u-J,burst=ez(d/.45);let sh=d>0&&d<.6?S(u*97)*15*(1-d/.6):d<0?S(u*50)*3*ez(u/J):S(u*70)*2;
 zoom(lerp(.8,.74,ez(u/1.6)),W/2,CL+40,sh,0);sky(700+Math.min(u,J)*160);
 if(u<J+.3){const fx=lerp(800,-40,u/(J));at(fx,WL-26,()=>{c.scale(-1,1);c.beginPath();c.moveTo(-190,60);c.quadraticCurveTo(-90,-300,110,-350);c.quadraticCurveTo(60,-130,150,60);c.closePath();P('#3d5a75',INK,8)},1)}
 sea(-300,W+300,WL-34,u+2,1,1,'54,141,160');
 const tx=lerp(150,28,ez(d/.5)),bob=S(u*6)*5-(d>0?26*S(cl(d/.7)*3.14):0),rat=u>5.5?S(u*80)*4:0;
 const a0=1.02,close=ez((u-2.5)/.7),push=ez((u-3.7)/1.3);const a=lerp(0.1,a0,burst)-close*.2+push*.14+S(u*41)*.012,b=.36;const gx=lerp(760,484,burst),gy=lerp(CL+420,CL-92,burst);
 barco(tx+rat,WL+10+bob,(d>0?-.05*ez(d/.4):0),u,true,.76,false);
 if(d<.35)hero(tx-46,WL+10+bob-235*.76+2,.6,{m:u<.6?'feliz':'susto',lh:[-84,-6],rh:[84,-6],lb:1,rb:-1,flex:.4,tilt:u>.6?.12:0},u);
 if(d>-.15){giant(gx,gy,1,a,b,u>5.9?'susto':'bravo',u);}
 const g=d-.35;if(g>0){const q=cl(g/.4),hx=lerp(tx-46,320,q),hy=lerp(CL-190,CL-2,q)-S(q*3.14)*110;const tp=gy+S(-a)*285*.72+14;/* altura do ceu da boca em hx */
  const ang=a,roof=gy-Math.tan(ang)*(gx-320)+6,K=.84,hh=Math.max(-236,(roof-(hy+2))/K+104);const st=q<1?0:cl(.5+.5*ez((u-2.6)/.6))*(u>5.9?.3:1);
  hero(hx,hy,K,q<1?{m:'bravo',lh:[-100,-190],rh:[100,-190],lb:-1,rb:1,flex:1,lf:30,rf:10}:{m:u>5.9?'olha':'forca',lh:[-44,hh+S(u*40)*2],rh:[62,hh+46+S(u*40)*2],lb:-1,rb:1,flex:1,strain:st,heady:Math.min(34,hh+262),st:52,dip:lerp(14,0,push),front:false,tilt:S(u*40)*.015},u);
  if(q>=1&&u<5.8)for(let i=0;i<6;i++){const t=-2.9+i*.42,rr=205+S(u*30+i)*8;line([[hx+C(t)*rr,CL-180+S(t)*rr],[hx+C(t)*(rr+30),CL-180+S(t)*(rr+30)]],7,'#fff')}}
 splash(470,WL,d/1.0,22,1.7);splash(620,WL,(d-.1)/1.0,18,1.4);
 sea(-300,W+300,WL+14,u,1.1);ripples(-140,900,CL+50,u,d<0?500:30);
 c.restore();rain(u);
 if(u>2.9&&u<5.5)at(96,360,()=>{c.rotate(S(u*20)*.03);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-50,-42],[50,-42],[72,48],[-72,48]],'#3b3f58',INK,6);txt('20 t',0,20,42,'#ffd43b',null)},pop((u-2.9)/.45));
 if(u<J)cap(['Espera... essa é','GRANDE DEMAIS!'],pop(u/.4));else if(u<2.9)cap(['CORRE!'],pop((u-J)/.3));else if(u<5.5)cap(['Mordida de 20 t?','Só no braço!'],pop((u-2.9)/.4));else cap(['Que barulho','é esse?'],pop((u-5.5)/.4))}
// E: a carga
function shE(u){PAL=PS;BGX=STORM;TT=u+20;start();zoom(1+.12*ez((u-.9)/.5),205,600);sky(300);sea(-200,W+200,WL-34,u,.4,1,'54,141,160');
 const sk=u<.7?S(u*70)*5:0,tx=190+sk,ty=CL-44,o=ez((u-.7)/.3);
 boia(tx-190,620,CL-18,62);[-84,84].forEach(s=>box(tx+s-22,ty-38,44,44,10,'#2b2d42'));box(tx-134,ty-330,268,300,12,'#e9edf5');box(tx-118,ty-314,236,268,6,'#3a2437');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-312,232,264);c.clip();c.fillStyle='#55344c';c.fillRect(tx-116,ty-92,232,60);for(let i=0;i<12;i++){c.save();c.translate(tx,ty-140);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.28)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
  const pk=pop((u-.95)/.5);shark(tx-2,ty-128-Math.abs(S(u*6))*12,1.02*Math.max(.01,pk),S(u*6)*.1-.12,'bebe',0,u*1.6,1,{col:'#8fc1dc'});
  // banheirinha
  c.beginPath();c.moveTo(tx-92,ty-108);c.lineTo(tx+92,ty-108);c.quadraticCurveTo(tx+88,ty-52,tx+62,ty-50);c.lineTo(tx-62,ty-50);c.quadraticCurveTo(tx-88,ty-52,tx-92,ty-108);c.closePath();P('#ffd43b');ell(tx,ty-108,92,10,'#8fd3da',INK,5);[0,1,2].forEach(i=>circ(tx-50+i*50,ty-76,8,'#fff',INK,3));c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-314],[Y,ty-314-e],[Y,ty-46+e],[X,ty-46]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-200],[Y+s*16,ty-160]],8,'#9aa3b8')});
 box(tx-140,ty-50,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-47,26,12,4,'#e63946',INK,4));
 hero(412,CL-34,.92,u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08}:u<1.7?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4}:{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);
 if(u>1.7)hearts(400,470,u,6,220);sea(-200,W+200,CL+6,u,.5);ripples(-140,900,CL+60,u,40);c.restore();rain(u);
 if(u<.95)cap(['A carga tá','se mexendo...'],pop(u/.4));else if(u<2.0)cap(['Um BEBÊ','tubarão?!'],pop((u-.95)/.4));else cap(['Então a grandona','é a...'],pop((u-2)/.4))}
// F: a mae + carona
const F1=2.5;
function shF(u){TT=u;BGX=null;start();
 if(u<F1){PAL=P0;zoom(.82+.05*ez(u/2),W/2,CL);sky(500);sea(-250,W+250,WL-34,u,.4,1,'64,128,150');
  giant(452,CL-100,1,0,0,'amor',u);const q=ez(u/.45),bx=lerp(-60,232,q),by=lerp(CL-60,CL-262,q)-S(q*3.14)*120+Math.abs(S(u*7))*-8;shark(bx,by+14,.8,q<1?lerp(-.8,0,q):S(u*7)*.08,'bebe',0,u*1.7,1,{col:'#8fc1dc'});
  boia(-120,172,CL-12,60);hero(62,CL-28,.86,{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);hearts(250,450,u,7,460);sea(-250,W+250,CL+4,u,.5,.8,'40,104,130');ripples(-140,900,CL+60,u,40)
 }else{const v=u-F1;PAL=P0;zoom(.8,W/2,CL,0,S(v*3)*4);sky(v*200+300);sea(-250,W+250,WL-44,v+2,1,1,'64,128,150');
  const my=CL-34+S(v*3)*8,mr=S(v*3+1)*.025;
  at(250,my,()=>{shark(0,0,3.3,0,'feliz',0,v*.5,1,{col:'#567691',lw:7,big:1});at(-158,-118,()=>duck(0,0,.5,v),1,-.2);
   truck(94,-128,.1,0,v,false,.62,0,false);hero(44,-256,.56,{m:'feliz',lh:[-110,-190+S(v*9)*8],rh:[110,-190-S(v*9)*8],lb:-1,rb:1,flex:1,tilt:S(v*6)*.08},v)},1,mr);
  for(let i=0;i<3;i++){const q=((v*.62+i*.34)%1)/.62;if(q<1){const x0=-210+i*40,p=leap(q,x0,x0+230,WL+110,250-i*30);if(p[0]<130)shark(p[0],p[1],.62,lerp(-.85,.9,q),'feliz',0,v,1,{col:['#6d90ad','#7f8fb5','#5f9a9a'][i],galo:1})}}
  const bq=((v*.6)%1)/.75;if(bq<1){const p=leap(bq,470,640,WL+80,300);shark(p[0],p[1],.62,lerp(-.8,.85,bq),'bebe',0,v*1.7,1,{col:'#8fc1dc'})}
  sea(-250,W+250,CL+16,v,1.2,.82,'40,104,130');ripples(-140,900,CL+70,v,420);hearts(440,470,v,5,200)}
 c.restore();
 const L=[[0,F1,['...a MÃE dele!']],[F1,4.6,['E ainda virou','carona!']],[4.6,7.2,['Achou os 3 patinhos','escondidos?']],[7.2,99,['Fase nova no jogo!','Link no perfil']]];for(const [a,b,l] of L)if(u>=a&&u<b)cap(l,pop((u-a)/.4))}
const SC=[[0,shA],[3.2,shB],[5.8,shC],[11.6,shD],[18.2,shE],[21.3,shF]];
function frame(t){let i=SC.length-1;while(t<SC[i][0])i--;SC[i][1](t-SC[i][0]);c.setTransform(2,0,0,2,0,0);bar(t);for(const q of [3.2,5.8,11.6,18.2,21.3,21.3+F1])if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
