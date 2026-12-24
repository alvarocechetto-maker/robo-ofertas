// EPISODIO 4 — NEVASCA E AVALANCHE (26/12/2026)
// pecas novas: boneco (boneco de neve gigante, vilao com cara), pinheiro, coelho, avalanche, monte de neve, serra (cenario de neve), flocos
const PN=['#d7e3ef','#b7c9de','#8ea6c4','#c9d6e6','#a3b6cf','#f4f8fc'],PFc=['#e3ecf6','#c9d9ec','#a9c0dc','#cdd9e8','#a9bcd4','#ffffff'],PG=['#ffc9a8','#f6a98f','#d98a95','#b8a3c9','#8f82b0','#fff1e6'];
const NEV=()=>{const T=TT;for(let i=0;i<8;i++){const x=((i*112-T*22)%896+896)%896-150;ell(x,212+rnd(i)*30,98,38,'#71839d',null);ell(x+48,196+rnd(i+2)*26,72,30,'#8191a9',null)}};
const SN='#f3f7fc',SH='#d2e0ee';
function pinheiro(x,y,k,r=0){at(x,y,()=>{box(-14,-48,28,52,4,'#7a4a2a');
 [[100,-36,-150],[80,-112,-222],[58,-180,-292]].forEach(([w,yb,yt])=>{poly([[-w,yb],[0,yt],[w,yb]],'#2f6b4f');
  const h=yb-yt;c.beginPath();c.moveTo(0,yt+4);c.lineTo(w*.42,yt+h*.42);c.quadraticCurveTo(w*.25,yt+h*.55,w*.1,yt+h*.44);c.quadraticCurveTo(-w*.05,yt+h*.58,-w*.2,yt+h*.46);c.quadraticCurveTo(-w*.32,yt+h*.55,-w*.42,yt+h*.42);c.closePath();P(SN,INK,4);
  for(let i=-2;i<=2;i++)ell(i*w*.36,yb-2,w*.17,6,SN,INK,3)})},k,r)}
// boneco de neve: origem = base da bola de baixo; altura ~360*k. m: bravo, susto, tonto, feliz. o.nose (cenoura), o.la/o.ra (angulo dos bracos)
function boneco(x,y,k,T,m='bravo',o={},r=0){at(x,y,()=>{const B=[[0,-66,70],[0,-170,52],[0,-252,40]],la=o.la??-2.5,ra=o.ra??-.6;
 [[-44,-184,la],[44,-184,ra]].forEach(([ax,ay,a])=>{const ex=ax+C(a)*78,ey=ay+S(a)*78;line([[ax,ay],[ex,ey]],12,INK);line([[ax,ay],[ex,ey]],6,'#6b3f22');
  [[a-.6,22],[a+.5,18]].forEach(([b,l])=>{const fx=ex-C(a)*10,fy=ey-S(a)*10;line([[fx,fy],[fx+C(b)*l,fy+S(b)*l]],8,INK);line([[fx,fy],[fx+C(b)*l,fy+S(b)*l]],4,'#6b3f22')})});
 B.forEach(q=>circ(q[0],q[1],q[2],null,INK,10));B.forEach(q=>circ(q[0],q[1],q[2],'#fbfdff',null));
 B.forEach(q=>{c.save();c.beginPath();c.arc(q[0],q[1],q[2],0,7);c.clip();circ(q[0]+q[2]*.35,q[1]+q[2]*.3,q[2]*.95,'rgba(140,170,205,.28)',null);c.restore()});
 [-195,-168,-141].forEach(yy=>circ(0,yy,5.5,'#2b2d42',null));[-96,-62].forEach(yy=>circ(0,yy,6,'#2b2d42',null));
 box(-44,-224,88,18,8,'#e63946');box(22,-214,20,46,6,'#e63946');line([[26,-172],[26,-166]],3,'#ffd43b');line([[36,-172],[36,-166]],3,'#ffd43b');
 const ey=-262;
 if(m=='tonto')[-15,15].forEach(s=>{c.beginPath();for(let a=0;a<11;a+=.35){const rr=a*.8;c.lineTo(s+C(a+T*9)*rr,ey+S(a+T*9)*rr)}P(null,INK,3.5)});
 else if(m=='feliz')[-15,15].forEach(s=>{c.beginPath();c.arc(s,ey+3,7,Math.PI+.2,-.2);P(null,INK,5)});
 else if(m=='susto')[-15,15].forEach(s=>{circ(s,ey,10,'#fff',INK,4);circ(s,ey,4,INK,null)});
 else{[-15,15].forEach(s=>{circ(s,ey,7,'#2b2d42',null);circ(s+2,ey-2,2.2,'#fff',null)});line([[-27,ey-17],[-6,ey-9]],6);line([[27,ey-17],[6,ey-9]],6)}
 if(m=='susto')line([[-26,ey-20],[-8,ey-22]],5),line([[26,ey-20],[8,ey-22]],5);
 if(o.nose)poly([[0,-257],[36,-249],[0,-242]],'#ff8c2b',INK,3);else{circ(0,-250,6,'#9fb2c8',INK,3);circ(1,-249,2.5,'#6d7f99',null)}
 const mo=m=='bravo'?[[-14,-226],[-6,-230],[6,-230],[14,-226]]:m=='feliz'?[[-16,-236],[-8,-230],[0,-228],[8,-230],[16,-236]]:null;
 if(mo)mo.forEach(q=>circ(q[0],q[1],3.6,'#2b2d42',null));else ell(0,-230,7,m=='tonto'?5:9,'#2b2d42',null);
 if(m=='feliz'){ell(-26,-240,7,4,'#ff9fb0',null);ell(26,-240,7,4,'#ff9fb0',null)}
 box(-48,-298,96,11,5,'#2b2d42');box(-30,-352,60,58,6,'#2b2d42');box(-30,-310,60,10,2,'#e63946',INK,3);
 if(m=='tonto')for(let i=0;i<3;i++){const a=T*4+i*2.09;at(C(a)*70,-330+S(a)*16,()=>poly([[0,-12],[4,-4],[12,0],[4,4],[0,12],[-4,4],[-12,0],[-4,-4]],'#ffd43b',INK,3))}},k,r)}
function coelho(x,y,k,T,m='feliz',cen=-1){at(x,y,()=>{const b=S(T*6)*2,ch=cen>=0&&m=='come'?Math.abs(S(T*22))*3:0;
 ell(0,-34,36,32,'#f1eef6');ell(-26,-6,14,7,'#f1eef6',INK,4);ell(26,-6,14,7,'#f1eef6',INK,4);
 [[-13,-.18],[13,.18]].forEach(([ex,rt])=>{ell(ex,-128+b,10,28,'#f1eef6',INK,4,rt);ell(ex,-126+b,5,19,'#ffb3c6',null,0,rt)});
 circ(0,-84+b,30,'#f1eef6');
 [-11,11].forEach(s=>{if(m=='feliz'||m=='come'&&ch>2.5){c.beginPath();c.arc(s,-90+b,6,Math.PI+.3,-.3);P(null,INK,4)}else{circ(s,-90+b,m=='susto'?9:7,INK,null);circ(s+2,-93+b,2.6,'#fff',null)}});
 ell(-20,-76+b,6,3.5,'#ff9fb0',null);ell(20,-76+b,6,3.5,'#ff9fb0',null);ell(0,-79+b,4,3,'#ff7f9c',INK,2);
 box(-5,-74+b+ch,10,8,2,'#fff',INK,2);line([[0,-74+b+ch],[0,-66+b+ch]],1.5);
 if(cen>=0){const L=58*cen;at(0,-52+b,()=>{c.beginPath();c.moveTo(-28,-6);c.lineTo(-28+L,-1);c.lineTo(-28,5);c.closePath();P('#ff8c2b',INK,3);
  if(cen<1){circ(-28+L,-1,5,'#ff8c2b',null)}[-.5,0,.5].forEach(a=>line([[-28,0],[-28-C(a)*16,S(a)*14-3]],4,'#4caf50'))});
  [-1,1].forEach(s=>circ(s*12-6,-50+b,9,'#f1eef6',INK,3))}},k)}
// avalanche: frente em xf, vai para a direita; gy = chao; h = altura
function avalanche(xf,gy,T,h){const pts=[];for(let i=0;i<22;i++){const s=Math.min(1,i/6),px=xf+i*34+S(T*9+i)*4,py=gy-h*s*(.8+rnd(i)*.25),r=34+rnd(i+5)*22+(i<5?12:0);pts.push([px,py,r])}
 for(let i=0;i<18;i++)pts.push([xf+40+i*40,gy-20,40+rnd(i+30)*20]);
 pts.forEach(q=>circ(q[0],q[1],q[2],null,INK,10));pts.forEach(q=>circ(q[0],q[1],q[2],'#fbfdff',null));pts.forEach((q,i)=>{if(i%3==0)circ(q[0]+8,q[1]+12,q[2]*.55,'rgba(140,170,205,.25)',null)});
 for(let i=0;i<9;i++){const q=(T*2.2+i/9)%1;circ(xf-10-q*80+rnd(i)*30,gy-h*.6-q*120+rnd(i+3)*140,(10+rnd(i)*10)*(1-q*.6),`rgba(255,255,255,${.9*(1-q)})`,INK,3*(1-q))}
 for(let i=0;i<3;i++){const a=T*10+i*2;at(xf+60+i*90,gy-h*.35+S(T*5+i)*20,()=>{circ(0,0,20,'#fbfdff',INK,4);line([[-8,-4],[6,6]],3,SH)},1,a)}}
function monte(x,gy,w,h,front=false){const n=9;const pts=[];for(let i=0;i<n;i++){const s=i/(n-1),px=x-w+s*2*w,py=gy-h*S(s*3.1416)*(.85+rnd(i+60)*.2),r=w/4+rnd(i+70)*12;pts.push([px,py+r*.4,r])}
 if(front){pts.length=0;for(let i=0;i<5;i++)pts.push([x-w*.6+i*w*.3,gy-10-rnd(i+80)*14,w/4])}
 pts.forEach(q=>circ(q[0],q[1],q[2],null,INK,10));pts.forEach(q=>circ(q[0],q[1],q[2],'#fbfdff',null));c.fillStyle='#fbfdff';c.fillRect(x-w,gy-20,2*w,40)}
function montanha(x,gy,w,h){poly([[x-w,gy],[x-w*.25,gy-h*.8],[x,gy-h],[x+w*.3,gy-h*.82],[x+w,gy]],'#8ea2bf');
 c.beginPath();c.moveTo(x-w*.25,gy-h*.8);c.lineTo(x,gy-h);c.lineTo(x+w*.3,gy-h*.82);c.lineTo(x+w*.42,gy-h*.62);c.lineTo(x+w*.24,gy-h*.68);c.lineTo(x+w*.1,gy-h*.56);c.lineTo(x-w*.06,gy-h*.66);c.lineTo(x-w*.22,gy-h*.56);c.lineTo(x-w*.38,gy-h*.64);c.closePath();P(SN,INK,4);
 line([[x+w*.05,gy-h*.45],[x+w*.18,gy-h*.2]],4,'rgba(26,28,44,.25)');line([[x-w*.45,gy-h*.3],[x-w*.3,gy-h*.1]],4,'rgba(26,28,44,.25)')}
// cenario: chao de neve, mid(), estrada com bancos de neve. o.ice (0..1), o.edge (x do precipicio)
function serra(cam,T,mid=null,o={}){const FY=CL-62;c.fillStyle=SN;c.fillRect(-300,FY,W+600,H+400);
 for(let i=0;i<12;i++){const x=((i*76-cam*.35)%912+912)%912-140;pinheiro(x,FY+8,.2+rnd(i)*.06)}
 c.fillStyle=SN;c.fillRect(-300,FY+6,W+600,40);line([[-300,FY],[W+300,FY]],5);
 for(let i=0;i<10;i++){const x=((i*90-cam*.5)%900+900)%900-120;line([[x,FY+22],[x+40,FY+20]],4,SH)}
 if(mid)mid();
 c.fillStyle='#7a7f96';c.fillRect(-300,CL-8,W+600,62);line([[-300,CL+54],[W+300,CL+54]],5);
 if(o.ice){c.fillStyle=`rgba(190,232,255,${.75*o.ice})`;c.fillRect(-300,CL-8,W+600,62);for(let i=0;i<7;i++){const x=((i*110+T*30)%770+770)%770-100;line([[x,CL+8],[x+44,CL+4]],4,`rgba(255,255,255,${o.ice})`);line([[x+20,CL+34],[x+50,CL+30]],3,`rgba(255,255,255,${o.ice*.8})`)}}
 else{c.fillStyle='#ffd43b';const q=((cam%110)+110)%110;for(let x=-q-40;x<W+120;x+=110)c.fillRect(x,CL+20,56,7)}
 const bk=((cam*1)%60+60)%60;for(let x=-bk-60;x<W+120;x+=60)ell(x,CL-8,34,11,SN,null);line([[-300,CL-2],[W+300,CL-2]],4,SH);
 c.fillStyle=SN;c.fillRect(-300,CL+56,W+600,H);for(let x=-bk-60;x<W+120;x+=60)ell(x+30,CL+58,34,10,SN,null);line([[-300,CL+64],[W+300,CL+64]],4,SH);
 if(o.edge){const E=o.edge;c.fillStyle='#a9bcd6';c.fillRect(E,FY-10,W+400,H+400);c.fillStyle='#8da4c4';c.fillRect(E,CL+160,W+400,H);for(let i=0;i<6;i++)pinheiro(E+40+i*36,CL+190+rnd(i)*40,.12);
  for(let i=0;i<5;i++)ell(E+60+i*70,CL+120+rnd(i+4)*40,60,14,'rgba(255,255,255,.5)',null);
  poly([[E-6,CL-14],[E+8,CL+40],[E-14,CL+120],[E+4,CL+200],[E-30,H+300],[E-300,H+300],[E-300,CL-14]],null,null);
  c.beginPath();c.moveTo(E+2,CL-14);c.lineTo(E+10,CL+40);c.lineTo(E-12,CL+120);c.lineTo(E+6,CL+200);c.lineTo(E-26,H+300);c.lineTo(E-60,H+300);c.lineTo(E-60,CL-14);c.closePath();P('#7f8ea6',null);
  c.beginPath();c.moveTo(E+2,CL-14);c.lineTo(E+10,CL+40);c.lineTo(E-12,CL+120);c.lineTo(E+6,CL+200);c.lineTo(E-26,H+300);P(null,INK,6);
  ell(E-8,CL-12,26,12,SN,INK,4);ell(E-8,FY,24,10,SN,INK,4)}}
function neveFrente(cam,T){for(let i=0;i<9;i++){const x=((i*88-cam*1.4)%792+792)%792-110,y=CL+150+rnd(i)*150,w=46+rnd(i+3)*30;ell(x,y,w,w*.42,SN,INK,5);ell(x+8,y+6,w*.6,w*.18,SH,null);if(i%3==0)pinheiro(x+w*.4,y-4,.28)}}
function flocos(T,n=40,wind=.6,a=.9){for(let i=0;i<n;i++){const q=(T*(.28+rnd(i)*.2)+rnd(i+20))%1,x=((rnd(i+40)*(W+200)+q*wind*260+S(T*2+i)*14)%(W+200))-100,y=-30+q*(H+60);circ(x,y,2.5+rnd(i+9)*3.5,`rgba(255,255,255,${a})`,null)}}
function bolaNeve(x,y,R,a){at(x,y,()=>{circ(0,0,R,'#fbfdff',INK,5);c.save();c.beginPath();c.arc(0,0,R,0,7);c.clip();circ(R*.35,R*.3,R*.9,'rgba(140,170,205,.3)',null);c.restore();line([[-R*.4,-R*.2],[R*.1,R*.2]],3,SH)},1,a)}
function peso(x,y,s,k,T){at(x,y,()=>{c.rotate(S(T*20)*.03);box(-22,-72,44,34,16,null,INK,20);box(-22,-72,44,34,16,null,'#9aa3b8',9);poly([[-52,-42],[52,-42],[74,48],[-74,48]],'#3b3f58',INK,6);txt(s,0,20,40,'#ffd43b',null)},k)}
function fromHero(X,Y,K,lean,dip,lx,ly){return [X+K*(C(lean)*lx-S(lean)*ly),Y+K*(-104+(dip||0)+S(lean)*lx+C(lean)*ly)]}
function nevoa(x,y,u,n=8){if(u<0||u>1)return;for(let i=0;i<n;i++){const a=3.14+i/(n-1)*3.14,r=30+u*110*(.7+rnd(i)*.5);circ(x+C(a)*r*1.4,y+S(a)*r*.4,(18+rnd(i)*12)*(1-u*.6),`rgba(255,255,255,${.9*(1-u)})`,INK,3*(1-u))}}
const star=(x,y,k)=>at(x,y,()=>poly([[0,-12],[4,-4],[12,0],[4,4],[0,12],[-4,4],[-12,0],[-4,-4]],'#fff',INK,3),k);

// A: FLASH do climax
function shA(u){shE(3.2+u*.3,true)}
// B: nevasca e o boneco bravo
function shB(u){PAL=PN;BGX=NEV;TT=u+1;start();zoom(.9,W/2,CL,S(u*41)*2,0);const cam=u*700;sky(cam*.4);
 const mx=150-cam*.12;serra(cam,u,()=>{montanha(mx,CL-50,230,300);const j=Math.abs(S(u*7))*14;boneco(mx,CL-346-j,.3,u,'bravo',{la:-2.6+S(u*7)*.5,ra:-.5-S(u*7)*.6})});
 const tx=360;truck(tx,CL+40,S(u*19)*.012,u*14,u,true,.92,Math.abs(S(u*16))*-4,true);
 for(let i=0;i<3;i++){const q=(u*1.1+i*.33)%1;bolaNeve(lerp(mx+30,640,q),CL-380+S(q*3.14)*-80+q*260,18+i*4,u*8+i)}
 puff(tx-230-((u*300)%80),CL+20,16+((u*300)%80)/6,.7,'255,255,255');
 neveFrente(cam,u);duck(95,CL+232,.6,u);c.restore();flocos(u,46,.9);
 if(u<.85)cap(['Pouco antes...'],pop(u/.3));else cap(['NEVASCA','na serra!'],pop((u-.85)/.4))}
// C: o pinheiro de 8 t
function shC(u){PAL=PN;BGX=NEV;TT=u+3;start();const lift=2.25,d=u-lift,im=d>0&&d<.35?S(u*90)*9*(1-d/.35):0;zoom(.86,W/2,CL,im,0);sky(1500);
 const mx=70;let hitP=u>=.55;
 serra(1300,u,()=>{montanha(mx,CL-50,200,280);boneco(mx,CL-328,.28,u,u<.6?'bravo':'feliz',{la:u<.15?-2.2:-.9,ra:-.6})});
 truck(40,CL+40,0,0,u,u>.6,.82,0,u<1.0);
 const X0=355,Y0=CL+44,K=.95,PK=.82;
 // pinheiro
 let px,py,pr,lying=false;const BX=470,BY=CL+16;
 if(u<1.45){const q=cl((u-.55)/.4);pr=-1.5708*q*q+(q>=1?S((u-.95)*30)*.04*Math.exp(-(u-.95)*8):0);px=BX;py=BY;lying=true}
 const dip=u>=1.45&&u<1.8?30*ez((u-1.45)/.2):u>=1.8&&u<lift?30*(1-ez((u-1.8)/.45)):d>0&&u<3.2?16*Math.exp(-d*5):0;
 const ly=u<1.8?40:u<lift?lerp(40,-238,ez((u-1.8)/.45)):u<3.2?-238+S(u*9)*2:-250;
 const hw=fromHero(X0,Y0,K,0,dip,0,ly);
 if(u>=1.45&&u<3.2){px=hw[0]+145*PK;py=hw[1]+(u<1.8?4:0);pr=-1.5708}
 else if(u>=3.2){const q=cl((u-3.2)/.6);px=lerp(hw[0]+145*PK,780,q);py=lerp(hw[1],CL-420,q)-S(q*3.14)*120;pr=-1.5708+q*4}
 if(u<4)pinheiro(px,py,PK,pr);
 // bola de neve que derrubou o pinheiro
 if(u<.55){const q=ez(u/.55);bolaNeve(lerp(mx+20,BX-10,q),lerp(CL-330,BY-230,q)-S(q*3.14)*90,16,u*10)}
 if(u>=.55&&u<1.1)for(let i=0;i<8;i++){const a=i*.785,r=20+(u-.55)*160;circ(BX-10+C(a)*r,BY-230+S(a)*r*.7,9*(1-(u-.55)/.55)+2,'#fff',INK,3)}
 if(u>=.95&&u<1.5)nevoa(354,BY+10,(u-.95)/.55,10);
 // heroi
 if(u>=1.0){let p,hx=X0,hy=Y0;
  if(u<1.45){const q=ez((u-1.0)/.45),L=leap(q,170,X0,Y0,120);hx=L[0];hy=L[1];p={m:'bravo',lh:[-84,-150],rh:[84,-150],lb:1,rb:-1,flex:.6,st:40}}
  else if(u<lift)p={m:'forca',lh:[-62,ly],rh:[62,ly],lb:-1,rb:1,flex:1,strain:.5,dip,st:50,front:true,heady:u>=1.8?lerp(0,30,ez((u-1.8)/.45)):0};
  else if(u<3.2)p={m:u<2.9?'forca':'feliz',lh:[-62,ly],rh:[62,ly],lb:-1,rb:1,flex:1,strain:u<2.9?.7:0,dip,st:50,front:true,heady:30};
  else p={m:'bravo',lh:[-70,-250],rh:[90,-262],lb:-1,rb:1,flex:1,st:48,front:true,lean:.08};
  hero(hx,hy,K,p,u)}
 if(d>0&&d<.5)for(let i=0;i<6;i++){const t=-2.9+i*.42,rr=110+d*80;line([[X0+C(t)*rr,hw[1]+S(t)*rr*.7],[X0+C(t)*(rr+26),hw[1]+S(t)*(rr+26)*.7]],6,'#fff')}
 nevoa(X0,Y0,d/.6);neveFrente(1300,u);c.restore();flocos(u,40,.8);
 if(u>lift+.2&&u<3.2)peso(84,370,'8 t',pop((u-lift-.2)/.4),u);
 if(u<1.0)cap(['Um PINHEIRO','na pista!'],pop(u/.35));else if(u<1.8)cap(['E agora?!'],pop((u-1.0)/.3));else if(u<3.2)cap(['Pinheiro de 8 t?','Só no braço!'],pop((u-1.8)/.35));else cap(['Arremessou!'],pop((u-3.2)/.35))}
// D: pista congelada, caminhao escorrega para o precipicio
const DH=1.8;
function shD(u){PAL=PN;BGX=NEV;TT=u+7;start();const EX=462,d=u-DH,im=d>0&&d<.35?S(u*90)*9*(1-d/.35):0;zoom(.86,W/2,CL,im,0);sky(2200);
 const ice=ez((u-.2)/.7),mx=95;
 serra(2100,u,()=>{montanha(mx,CL-50,210,290);boneco(mx,CL-337,.29,u,u<3.4?'bravo':'susto',{la:-2.9,ra:-.25})},{ice,edge:EX});
 if(u<1.2)for(let i=0;i<10;i++){const q=(u*1.5+i/10)%1;line([[mx+40+q*380,CL-300+i*14+q*200],[mx+90+q*380,CL-298+i*14+q*200]],5,`rgba(220,245,255,${.8*(1-q)})`);if(i%3==0)star(mx+60+q*360,CL-290+i*14+q*200,.5*(1-q))}
 const K=.9,Y0=CL+44,TK=.85;
 let X0=u<DH?400:u<DH+.3?lerp(400,422,ez(d/.3)):u<3.4?422:u<4.6?lerp(422,310,ez((u-3.4)/1.2)):310;
 const lean=u<1.3?0:u<DH?-.1:u<4.6?-.24+S(u*5)*.02:-.05;
 const lh=[-104,-86],rh=[-40,-36];
 const hand=fromHero(X0,Y0,K,lean,0,lh[0],lh[1]);
 const cont=hand[0]-214*TK;let tx=u<.9?60:u<DH?lerp(60,cont,Math.pow((u-.9)/.9,1.6)):cont;if(u>=4.6)tx=cont-6;
 truck(tx,CL+40,u>.9&&u<DH?S(u*20)*.03:0,0,u,true,TK,0,false);
 if(u>.9&&u<DH)for(let i=0;i<4;i++){const q=(u*3+i/4)%1;circ(tx-150-q*60,CL+30-q*20,8*(1-q)+3,`rgba(255,255,255,${.9*(1-q)})`,null)}
 let p;
 if(u<1.3)p={m:'olha',lh:[-84,-8],rh:[84,-8],flex:.4,st:40,tilt:u>.9?.08:0};
 else if(u<DH)p={m:'susto',lh:[lerp(-84,lh[0],ez((u-1.3)/.4)),lerp(-8,lh[1],ez((u-1.3)/.4))],rh:[lerp(84,rh[0],ez((u-1.3)/.4)),lerp(-8,rh[1],ez((u-1.3)/.4))],flex:.6,st:44,lean,front:true};
 else p={m:u<4.6?'forca':'feliz',lh,rh,lb:1,rb:1,flex:1,strain:u<4.6?.85:0,lean,st:46,front:true};
 hero(X0,Y0,K,p,u);
 if(d>0&&d<1)for(let i=0;i<5;i++){const q=cl(d*1.4-i*.1);if(q>0&&q<1)box(EX-4+i*6,CL-10+q*q*420,12,9,3,SN,INK,3)}
 if(d>0&&d<.5)for(let i=0;i<5;i++){const t=-2.5+i*.55,rr=60+d*90;line([[hand[0]+C(t)*rr,hand[1]+S(t)*rr],[hand[0]+C(t)*(rr+24),hand[1]+S(t)*(rr+24)]],6,'#fff')}
 if(u>3.4&&u<4.6)for(let i=0;i<4;i++){const q=(u*2.4+i/4)%1;circ(X0+40+q*50,Y0-6-q*16,9*(1-q)+3,`rgba(255,255,255,${.9*(1-q)})`,null)}
 neveFrente(2100,u);duck(282,CL+262,.52,u);c.restore();flocos(u,40,.8);
 if(u>DH+.3&&u<4.6)peso(84,380,'18 t',pop((u-DH-.3)/.4),u);
 if(u<.9)cap(['Ele CONGELOU','a pista!'],pop(u/.35));else if(u<DH)cap(['O caminhão','tá ESCORREGANDO!'],pop((u-.9)/.35));else if(u<3.4)cap(['18 t no gelo?','Só no braço!'],pop((u-DH)/.35));else cap(['Empurrou','de volta!'],pop((u-3.4)/.35))}
// E: avalanche e o boneco de 50 t (climax)
const EC=2.4;
function shE(u,flash=false){PAL=PN;BGX=NEV;TT=u+12;start();const d=u-EC,im=d>0&&d<.45?S(u*95)*14*(1-d/.45):0;
 const cu=flash?1:ez((d-.35)/.4)*(1-ez((u-4.3)/.3));const X0=190,Y0=CL+44,K=.92,BK=.72;
 const thr=u>=4.6,land=5.3,dp=d>0?K*14*Math.exp(-d*4):0,handY=Y0+K*(-104-238)+dp;
 zoom(lerp(.86,1.0,cu),lerp(W/2,X0+40,cu),lerp(CL,720,cu),im,0);sky(3000);
 // avalanche: frente
 const af=u<1.0?999:u<EC?lerp(640,X0+78,ez((u-1.0)/1.4)):X0+78,ah=u<EC?lerp(90,230,ez((u-1.0)/1.2)):lerp(230,150,ez(d/.6));
 serra(2900,u,()=>{montanha(470,CL-50,240,330);if(u<1.0){const j=u>.5?Math.abs(S((u-.5)*6.3))*40:0;boneco(470,CL-376-j,.42,u,'bravo',{la:-2.4-S(u*9)*.4,ra:-.7+S(u*9)*.4})}
  if(u>=1.0&&u<1.6)for(let i=0;i<10;i++){const q=(u-1.0)/.6;circ(470+(rnd(i)-.5)*200*q,CL-330+q*200*rnd(i+4),(26+rnd(i)*20)*q,'#fbfdff',INK,5)}});
 if(cu<.3)truck(-40,CL+40,0,0,u,true,.75,0,false);
 if(u>=1.0)avalanche(af,CL+40,u,ah);
 // boneco
 let bx,by,br=0,bk=BK,bm='bravo',bo={};
 if(u<1.0)bx=-999;else if(u<2.0){const q=ez((u-1.0)/.4);bx=af+50;by=CL+40-ah*.92+8-(1-q)*120;br=S(u*6)*.12;bo={la:-2.8,ra:-.3};bk=lerp(.42,BK,q)}
 else if(u<EC){const q=ez((u-2.0)/.4);bx=lerp(af+50,X0,q);by=lerp(CL+40-ah*.92+8,handY+30,q)-S(q*3.14)*90;br=lerp(.1,0,q);bm='susto';bo={la:-2.7,ra:-.4}}
 else if(!thr){bx=X0;by=handY+30+(u>3.9?lerp(0,-14,ez((u-3.9)/.4)):S(u*9)*2);bm='susto';bo={la:-2.6+S(u*14)*.5,ra:-.5-S(u*14)*.5};br=S(u*30)*.01}
 else{const q=cl((u-4.6)/(land-4.6));bx=lerp(X0,440,q);by=lerp(handY+16,CL-100-360*BK,q)-S(q*3.14)*220;br=q*3.1416;bm=u<land?'susto':'tonto';bo={la:-2.6,ra:-.5}}
 if(u>=land){bx=440;by=CL-100-360*BK;br=3.1416;bm='tonto';bo={la:-2.3+S(u*12)*.5,ra:-.8-S(u*12)*.5}}
 if(bx>-900)boneco(bx,by,bk,u,bm,bo,br);
 if(u>=land-.05)monte(440,CL-78,110,60,true);
 if(u>=land&&u<land+.5)for(let i=0;i<8;i++){const a=i*.785,r=30+(u-land)*240;star(440+C(a)*r,CL-260+S(a)*r*.6,1.3*(1-(u-land)/.5))}
 // heroi
 let p;const hold=u>=EC&&!thr;
 if(u<EC)p={m:u<1.0?'olha':'susto',lh:[-84,lerp(-20,-210,ez((u-1.7)/.6))],rh:[84,lerp(-20,-210,ez((u-1.7)/.6))],lb:1,rb:-1,flex:.7,front:true,st:46};
 else if(hold){const s=u<3.6?.95:u<3.9?.5:.8;p={m:u<3.6||u>3.9?'forca':'feliz',lh:[-52,-238+S(u*9)*2],rh:[52,-238+S(u*9)*2],lb:-1,rb:1,flex:1,strain:s,heady:30,st:52,front:true,dip:dp/K}}
 else p=u<land+.3?{m:'bravo',lh:[-60,-150],rh:[130,-200],lb:1,rb:-1,flex:1,lean:.12,st:50}:{m:'feliz',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1,st:44};
 hero(X0,Y0,K,p,u);
 if(u>=EC-.05&&u<EC+.8)nevoa(X0+90,Y0-10,(u-EC+.05)/.85,10);
 if(d>0&&d<.6)for(let i=0;i<7;i++){const t=-2.95+i*.36,rr=150+d*90;line([[X0+C(t)*rr,handY-60+S(t)*rr*.6],[X0+C(t)*(rr+30),handY-60+S(t)*(rr+30)*.6]],7,'#fff')}
 neveFrente(2900,u);c.restore();flocos(u,u<EC?60:36,u<EC?1.4:.6);
 if(flash){cap(['Um BONECO DE NEVE','de 50 TONELADAS?!'],1);peso(445,760,'50 t',1,u);return}
 if(u>EC+.4&&u<4.6)peso(cu>.3?445:86,cu>.3?760:400,'50 t',pop((u-EC-.4)/.4),u);
 if(u<1.0)cap(['Agora ficou','BRAVO...'],pop(u/.4));else if(u<EC)cap(['AVALANCHE!'],pop((u-1.0)/.3));else if(u<4.6)cap(['50 t?','Só no braço!'],pop((u-EC)/.35));else if(u<land)cap(['Pro montinho!'],pop((u-4.6)/.35));else cap(['De CABEÇA','pra baixo!'],pop((u-land)/.35))}
// F: a carga
function shF(u){PAL=PFc;BGX=null;TT=u;start();zoom(1+.1*ez((u-.9)/.5),250,600);sky(400);serra(400,u);
 const sk=u<.75?S(u*70)*5:0,tx=212+sk,ty=CL+40,o=ez((u-.75)/.3);
 [-84,84].forEach(s=>box(tx+s-22,ty-44,44,44,10,'#2b2d42'));box(tx-134,ty-336,268,300,12,'#e9edf5');box(tx-118,ty-320,236,268,6,'#3a2437');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-318,232,264);c.clip();for(let i=0;i<12;i++){c.save();c.translate(tx,ty-150);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.22)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
  c.fillStyle='#5b8fd1';c.beginPath();c.ellipse(tx,ty-52,130,40,0,Math.PI,0);c.fill();for(let i=0;i<9;i++)line([[tx-104+i*26,ty-60],[tx-96+i*26,ty-86]],5,'#7fb0ea');
  const pk=pop((u-.95)/.5),cen=u<2.4?1:lerp(1,.35,cl((u-2.4)/2.2));coelho(tx,ty-60,1.3*Math.max(.01,pk),u,u<2.0?'susto':u<2.4?'feliz':'come',cen);c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-320],[Y,ty-320-e],[Y,ty-52+e],[X,ty-52]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-206],[Y+s*16,ty-166]],8,'#9aa3b8')});
 box(tx-140,ty-56,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-53,26,12,4,'#e63946',INK,4));
 ell(tx,ty-338,128,14,SN,INK,4);duck(tx+80,ty-344,.5,u);
 hero(415,CL+44,.88,u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08}:u<2.4?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4}:{m:'feliz',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07},u);
 if(u>3.2)hearts(tx,420,u,5,200);neveFrente(400,u);c.restore();flocos(u,24,.3,.8);
 if(u<.95)cap(['A carga tá','se mexendo...'],pop(u/.4));else if(u<2.4)cap(['Um','COELHINHO?!'],pop((u-.95)/.4));else cap(['Ele comeu o NARIZ','do boneco de neve!'],pop((u-2.4)/.4))}
// G: o nariz devolvido
function shG(u){PAL=PG;BGX=null;TT=u;start();zoom(.84,W/2,CL);sky(800);serra(800,u);
 const tx=105,ty=CL+40,sx=440,sy=CL+40,SK=.7,gave=u>=1.15;
 truck(tx,ty,0,0,u,true,.9,0,true);
 boneco(sx,sy,SK,u,gave?'feliz':'bravo',{nose:gave,la:gave?-2.4+S(u*8)*.5:-2.6,ra:gave?-1.0-S(u*8)*.6:-.4});
 let bx,by;const r0=[tx-60,ty-178],r1=[sx-8,sy-SK*250+36];
 if(u<.3){bx=r0[0];by=r0[1]}else if(u<1.15){const q=ez((u-.3)/.85);bx=lerp(r0[0],r1[0],q);by=lerp(r0[1],r1[1],q)-S(q*3.14)*150}else if(u<1.5){bx=r1[0];by=r1[1]}else if(u<2.3){const q=ez((u-1.5)/.8);bx=lerp(r1[0],r0[0],q);by=lerp(r1[1],r0[1],q)-S(q*3.14)*130}else{bx=r0[0];by=r0[1]}
 coelho(bx,by,.42,u,'feliz',u<1.15?.35:-1);
 if(gave)hearts(sx,sy-260,u,5,140);if(gave&&u<1.6)for(let i=0;i<6;i++){const a=i*1.05,r=20+(u-1.15)*140;star(sx+20+C(a)*r,sy-SK*250+S(a)*r,.9)}
 neveFrente(800,u);c.restore();flocos(u,20,.3,.7);cap(['Achou os 3 patinhos','escondidos?'],pop(u/.4))}
// H: inscricao
function shH(u){PAL=PG;BGX=null;TT=u;start();fimInscricao(u);c.restore()}
const SC=[[0,shA],[1.1,shB],[3.0,shC],[7.2,shD],[12.6,shE],[19.8,shF],[25.0,shG],[28.4,shH]];
function frame(t){let i=SC.length-1;while(t<SC[i][0])i--;SC[i][1](t-SC[i][0]);c.setTransform(2,0,0,2,0,0);bar(t);for(const q of SC.slice(1).map(s=>s[0]))if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
