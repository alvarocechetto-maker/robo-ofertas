PAL=['#a83a3c','#7a2a44','#4a1d42','#4b2038','#2b1428','#6a2a45'];let TT=0;
BGX=()=>{const T=TT;for(let i=0;i<9;i++){const q=(T*.22+i/9)%1;circ(300+S(i*3+T)*18+q*70,262-q*300,34+q*62,`rgba(43,20,40,${.85*(1-q*.6)})`,null)}
 for(let i=0;i<12;i++){const q=(T*.8+rnd(i))%1,a=(rnd(i+3)-.5)*330;circ(300+a*q,268-230*q+340*q*q,7*(1-q*.5),i%2?'#ffd43b':'#ff7b1c',null)}
 poly([[20,760],[150,500],[238,284],[268,268],[330,268],[362,290],[450,510],[590,760]],'#5d2638',INK,5);ell(299,274,36,11,'#ffd43b',INK,4);
 for(const [a,b,w] of [[285,250,15],[318,345,12],[300,305,9]]){c.beginPath();c.moveTo(a,276);c.bezierCurveTo(a-20,380,b+38,430,b,650);P(null,'#ff5a1f',w+7);P(null,'#ffc22e',w*.45)}};
function lava(x0,x1,y,T,front){c.beginPath();c.moveTo(x0,H+260);for(let x=x0;x<=x1;x+=12)c.lineTo(x,y+S(x*.035+T*4)*7+S(x*.013-T*2)*6);if(front){c.quadraticCurveTo(x1+55,y+10,x1+48,y+70);c.quadraticCurveTo(x1+75,CL+8,x1+62,CL+16);c.lineTo(x1,CL+16)}c.lineTo(x1,front?CL+16:H+260);if(front)c.lineTo(x0,CL+16);c.closePath();P('#ff5a1f');c.save();c.clip();for(let i=0;i<30;i++){const X=x0+((rnd(i)*(x1-x0)+T*60)%(x1-x0)),Y=y+26+rnd(i+9)*(front?70:170);ell(X,Y,34,7,i%3?'#ffa32b':'#ffd43b',null)}c.restore();
 for(let i=0;i<6;i++){const q=(T*1.3+i/6)%1;circ(x0+rnd(i+20)*(x1-x0),y-q*46,9*(1-q)+2,'#ffb52e',INK,3)}}
function fire(T,n=5){for(let i=0;i<n;i++){const q=(T*.9+i/n)%1,x=640-q*520+i*90-200,y=180+q*620;for(let k=1;k<5;k++)circ(x+k*15,y-k*19,15-k*2.6,'rgba(255,150,40,.5)',null);circ(x,y,14,'#5a2a2a',INK,4);circ(x-3,y-3,6,'#ff7b1c',null)}}
function thermo(v,k){at(82,372,()=>{box(-18,-92,36,150,18,'#fff',INK,6);circ(0,62,31,'#e63946',INK,6);const h=118*cl((v-20)/50)+14;box(-8,44-h,16,h+8,7,'#e63946',null);box(-46,98,92,38,9,INK,null);txt(Math.round(v)+' °C',0,126,25,v>45?'#ffd43b':'#fff',null)},k)}
// picole com cara. b=0 inteiro, 1 mordido, 2 so palito
function pop2(x,y,k,m,t,bite=0){at(x,y,()=>{box(-8,40,16,52,7,'#e8c08a',INK,5);if(bite>=1){c.beginPath();c.moveTo(-34,42);c.lineTo(-34,14);c.quadraticCurveTo(-24,22,-16,8);c.quadraticCurveTo(-4,22,6,6);c.quadraticCurveTo(16,20,34,10);c.lineTo(34,42);c.quadraticCurveTo(34,50,24,50);c.lineTo(-24,50);c.quadraticCurveTo(-34,50,-34,42);c.closePath();P('#ff7aa8');return}
 c.beginPath();c.moveTo(-34,42);c.lineTo(-34,-30);c.quadraticCurveTo(-34,-68,0,-68);c.quadraticCurveTo(34,-68,34,-30);c.lineTo(34,42);c.quadraticCurveTo(34,50,24,50);c.lineTo(-24,50);c.quadraticCurveTo(-34,50,-34,42);c.closePath();P('#ff7aa8');line([[-20,-30],[-20,-6]],6,'#ffd0e0');
 if(m=='medo'){[-12,14].forEach(q=>{circ(q,-12,10,'#fff',INK,3.5);circ(q,-15,3,INK,null)});ell(1,14,6,9,'#7a1f2b',INK,3.5)}else{[-12,14].forEach(q=>{circ(q,-12,7,INK,null);circ(q+2,-15,2.5,'#fff',null)});c.beginPath();c.arc(1,0,10,.25,2.9);P(null,INK,4)}},k)}
const R0=900,R1=1600,HOP=[[700,0],[1010,1],[1225,1],[1440,1],[1760,0]],TH=[9.5,10.2,10.9,11.6,12.4];
function heat(){c.fillStyle='rgba(255,90,31,.10)';c.fillRect(-250,-250,W+500,H+500)}
function frame(T){TT=T;c.setTransform(2,0,0,2,0,0);c.save();
 if(T<2.8){const cam=T*640;const z=1+.05*ez(T/2.8);c.translate(W/2,H*.6);c.scale(z,z);c.translate(-W/2,-H*.6+S(T*41)*2.2);sky(cam*.25);
  c.fillStyle='#4a2430';c.fillRect(-60,CL+24,W+120,400);c.fillStyle='#4b4a60';c.fillRect(-60,CL-26,W+120,74);line([[-60,CL-26],[W+60,CL-26]],6);line([[-60,CL+48],[W+60,CL+48]],6);
  for(let i=0;i<7;i++){const x=((i*120-cam)%840+840)%840-120;box(x,CL+8,62,9,3,'#ffe9a8',null)}
  for(let i=0;i<6;i++){const x=((i*170-cam*1.25)%1020+1020)%1020-160;ell(x,CL+110+rnd(i)*80,30,16,'#33161f')}
  const tx=lerp(330,300,ez(T/2.8));truck(tx,CL+16,S(T*21)*.014,T*18,T,true,1.0,S(T*30)*3);
  lava(-200,lerp(20,62,S(T*3)*.5+.5),CL-150+S(T*5)*12,T,true);fire(T,4);heat();
 }else if(T<5.2){const u=T-2.8;c.translate(S(T*43)*3,S(T*51)*3);const z=1+.1*ez(u/2.4);c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);
  c.fillStyle='#742636';c.fillRect(-60,-60,W+120,H+120);box(28,230,W-56,330,44,'#a83a3c',INK,9);c.save();c.beginPath();c.roundRect(32,234,W-64,322,40);c.clip();for(let i=0;i<7;i++){const x=((i*130-T*900)%910+910)%910-140;poly([[x-20,560],[x+20,440-rnd(i)*60],[x+80,430-rnd(i)*50],[x+130,560]],'#4b2038',null)}for(let i=0;i<6;i++){const q=(T*1.6+rnd(i))%1;circ(520-q*460+i*40-100,230+q*330,13,'#ff7b1c',INK,3)}c.restore();box(28,230,W-56,330,44,null,INK,9);
  const m=u<1.1?'susto':'bravo',g=ez((u-1)/.3);c.save();c.translate(270,770);c.scale(1.5,1.5);c.translate(0,104);
  hero(0,0,1,{m,lh:[-62,-28+S(T*11)*8],rh:[62,-28-S(T*11)*8],lb:1,rb:-1,flex:.3+g*.7,strain:.35+.3*ez(u/2),front:true,tilt:S(T*9)*.04,mid:()=>at(0,-22,()=>{c.beginPath();c.ellipse(0,0,70,56,0,0,7);P(null,INK,24);P(null,'#3b3f58',14);line([[-60,0],[60,0]],18);line([[-60,0],[60,0]],9,'#3b3f58');circ(0,0,17,'#ffd43b')},1,S(T*11)*.12)},T);c.restore();
  c.fillStyle='#4a1826';c.fillRect(-60,845,W+120,200);line([[-60,845],[W+60,845]],8);heat();
 }else if(T<13.6){
  const stop=1-Math.pow(1-cl((T-5.2)/1.9),2);let tx=lerp(250,662,stop);
  // heroi
  let hx=700,hy=CL,lf=0,rf=0,sq=0,hop=-1,air=0;const L=ez((T-8.1)/1.1);
  for(let i=0;i<4;i++)if(T>=TH[i]&&T<TH[i+1]){hop=i;const q=cl((T-TH[i])/(TH[i+1]-TH[i])/.82);const a=HOP[i],b=HOP[i+1];hx=lerp(a[0],b[0],q);air=4*q*(1-q);const ya=CL+(a[1]?14:0),yb=CL+(b[1]?14:0);hy=lerp(ya,yb,q)-air*105;sq=q>=1?1-((T-TH[i])/(TH[i+1]-TH[i])-.82)/.18:0;lf=air*34;rf=air*12}
  if(T>=TH[4]){hx=1760;sq=Math.max(0,1-(T-12.4)*4)}
  const down=ez((T-12.65)/.3);
  const cam=T<8?lerp(tx-250,560,ez((T-6.4)/1)):T<9.5?lerp(560,430,ez((T-8)/.5)):lerp(430,hx-270,ez((T-9.5)/.6));
  const z=T<7.4?.92:lerp(.92,.84,ez((T-7.4)/.8));const sh=(hop>=0&&sq>0?S(T*90)*6*sq:0)+(T>12.4&&T<12.9?S(T*90)*9*(1-(T-12.4)*2):0);
  c.translate(W/2+sh,CL-40);c.scale(z,z);c.translate(-W/2,-(CL-40));sky(cam*.6);
  c.save();c.translate(-cam,0);lava(R0-60,R1+60,CL+34,T);
  // pedras
  [1,2,3].forEach(i=>{const land=TH[i-1]+.57,lv=TH[i]+.02;const sink=T>lv?Math.min(1,(T-lv)*1.5)*120:T>land?10*S(Math.min(1,(T-land)*5)*3.14):S(T*2+i)*3;const X=HOP[i][0],Y=CL+14+sink;c.save();c.beginPath();c.rect(X-90,0,180,CL+58);c.clip();poly([[X-66,Y+8],[X-44,Y-2],[X+48,Y-2],[X+68,Y+10],[X+46,Y+80],[X-48,Y+80]],'#4a2430');line([[X-30,Y+16],[X-6,Y+22],[X+4,Y+38]],4,'#2b1428');c.restore()});
  c.save();cliff(-400,R0,1);cliff(R1,2700,-1);c.restore();
  const fr=T>7.2?lerp(250,505,ez((T-7.2)/2.3))+cl((T-9.5)/1.2)*370:lerp(-260,250,(T-5.2)/2);lava(-500,Math.min(fr,R0-52),CL-120+S(T*5)*10,T,true);
  if(T>5.7&&T<7.4)for(let i=0;i<8;i++){const q=(T*2.2+i/8)%1;puff(tx-110-q*90+i*30,CL-6-q*30,9+q*20,.7*(1-q))}
  const K=.84,crouch=L>0&&L<1?30*(1-L):0;const hand=lerp(-30,-236,L)+down*206;
  if(T<8.1)truck(tx,CL,T<7.1?.0+S(T*30)*.01:0+.03*S((T-7.1)*14)*Math.exp(-(T-7.1)*5),tx/27,T,true,.9);
  else{const dipy=(crouch+sq*16)*K;const ty=hy+(-104+hand+36)*K+dipy;const tyy=Math.min(ty+ (1-L)*34,CL);
   const off=lerp(-38,0,ez((T-8.1)/1));const tk=T>12.65?lerp(ty,CL,down):tyy;const txx=hx+off-down*150;truck(txx,tk,S(T*16)*.02*L*(1-down)-air*.05,40,T,true,.9,0,false);
   const win=T>12.95;hero(hx+down*70,hy,K,win?{m:'feliz',lh:[-110,-190+S(T*10)*5],rh:[110,-190-S(T*10)*5],lb:-1,rb:1,flex:1}:{m:T<8.3?'bravo':'forca',lh:[-64,hand],rh:[64,hand],lb:hand>-150?1:-1,rb:hand>-150?-1:1,flex:.6+.4*L,strain:.4+.6*L,heady:34*L*(1-down),dip:crouch+sq*16,lf,rf,st:44,tilt:S(T*36)*.02},T);
   if(L>.2&&T<12.5)for(let i=0;i<6;i++){const a=-2.7+i*.46,rr=lerp(250,262,S(T*30+i));if(T<9.5)line([[hx+C(a)*rr*1.0,CL-250+S(a)*rr*.75],[hx+C(a)*(rr+30),CL-250+S(a)*(rr+30)*.75]],7,'#fff')}
   if(T>12.4&&T<13.1){const q=(T-12.4)/.7;for(let i=0;i<10;i++)puff(1760+(i-5)*34*(1+q),CL-8-q*40*rnd(i),14+q*24,.8*(1-q))}
   if(T>12.9)[-1,1].forEach(s=>{for(let i=0;i<3;i++){const q=(T*1.2+i/3)%1;puff(hx+70+s*38+S(T*4+i)*5,CL-18-q*60,6+q*12,.6*(1-q),'90,70,90')}})}
  c.restore();fire(T,3);heat();
 }else{const u=T-13.6;sky(0);c.fillStyle='#4a2430';c.fillRect(-60,CL+20,W+120,400);c.fillStyle='#4b4a60';c.fillRect(-60,CL-40,W+120,130);line([[-60,CL-40],[W+60,CL-40]],6);line([[-60,CL+90],[W+60,CL+90]],6);
  const ck=u>3.95&&u<4.25?S(T*95)*8*(1-(u-3.95)/.3):0;const z=1+.14*ez((u-.95)/.5)-.14*ez((u-2.3)/.35)+.16*ez((u-3.1)/.6)-.16*ez((u-4.7)/.4);c.translate(270+ck,600);c.scale(z,z);c.translate(-270,-600);
  const tx=190,ty=CL+20,o=ez((u-.55)/.35);[-84,84].forEach(s=>box(tx+s-22,ty-38,44,44,10,'#2b2d42'));box(tx-134,ty-330,268,300,12,'#e9edf5');box(tx-118,ty-314,236,268,6,'#1f4e79');
  if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-312,232,264);c.clip();c.fillStyle='#bfe9ff';c.fillRect(tx-116,ty-80,232,60);for(let i=0;i<12;i++){c.save();c.translate(tx,ty-140);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(191,233,255,.28)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}
   for(let i=0;i<7;i++)poly([[tx-112+i*36,ty-316],[tx-82+i*36,ty-316],[tx-97+i*36,ty-284+rnd(i)*26]],'#e8f8ff',INK,4);
   if(u<2.6)pop2(tx,ty-166-Math.abs(S(u*6))*(u>1.4?10:0),.98*pop((u-.8)/.5),'ok',u);c.restore();
   for(let i=0;i<9;i++){const q=(u*.45+i/9)%1;puff(tx-120+rnd(i)*240+S(u+i)*20,ty-50+q*80,16+q*30,.5*(1-q),'225,245,255')}}
  [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-314],[Y,ty-314-e],[Y,ty-46+e],[X,ty-46]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-200],[Y+s*16,ty-160]],8,'#9aa3b8')});
  box(tx-140,ty-50,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-47,26,12,4,'#e63946',INK,4));
  const hold=u>2.6,ch=u>3.95;let p;
  if(!hold)p=u<.6?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08,lb:1,rb:-1}:u<1.2?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4,lb:1,rb:-1}:{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07};
  else{const up=ez((u-3.4)/.5)*(1-ez((u-4.15)/.3));p={m:ch?(u<4.15?'susto':'feliz'):u<3.2?'amor':'olha',lh:[-72,-112-up*26],rh:[70,-4],lb:1,rb:-1,flex:.8,front:true,tilt:u<3.2?S(u*5)*.06:-.06+S(u*22)*(ch&&u<4.9?.03:0),post:()=>{pop2(-84,-196-up*18,.82,u<3.2?'ok':'medo',u,ch?1:0);c.save();circ(-72,-114-up*26,18,'#e9a878');[-6,2,10].forEach(q=>line([[-84,-120-up*26+q],[-70,-120-up*26+q]],3));c.restore()}}}
  if(u>1.3&&!ch)for(let i=0;i<7;i++){const q=(u*.55+i/7)%1,X=400+(rnd(i)-.5)*240+S(u*3+i)*12,Y=590-q*250;c.globalAlpha=cl((1-q)*2)*(u>3.1?0:1);at(X,Y,()=>{c.beginPath();c.moveTo(0,12);c.bezierCurveTo(-26,-8,-12,-26,0,-10);c.bezierCurveTo(12,-26,26,-8,0,12);P('#ff5d73',INK,4)},.8);c.globalAlpha=1}
  const X=hold?lerp(400,325,ez((u-2.6)/.3)):410;hero(X,CL+64,hold?1.1:.94,p,T);
  if(ch&&u<4.9)for(let i=0;i<12;i++){const q=(u-3.95)/.95,a=i*.5236;circ(X-30+C(a)*150*q,CL-190+S(a)*110*q+160*q*q,8*(1-q)+1,'#ff7aa8',INK,3)}
 }
 c.restore();
 if(T<8)thermo(T<2.8?lerp(28,40,T/2.8):lerp(40,66,(T-2.8)/5),1+(T>2.8?.05*S(T*12):0));
 const C2=[[0,2.8,['A lava tá chegando','e a carga DERRETE!']],[2.8,5.2,['Ar-condicionado?','Quebrou!']],[5.2,8.1,['Acabou a estrada...','e agora?!']],[8.1,9.5,['Ele vai levantar','O CAMINHÃO?!']],[9.5,12.4,['O chão é lava!','Literalmente!']],[12.7,13.6,['PASSOU!']],[13.6,14.5,['Tudo isso pra','salvar a carga...']],[14.5,16.2,['Um picolé!']],[16.2,17.5,['Entregar ou...']],[17.6,18.6,['Entrega cancelada!']],[18.6,30,['Qual vai ser a','próxima carga?']]];
 for(const [a,b,l] of C2)if(T>=a&&T<b)cap(l,a==0?1:pop((T-a)/.4));bar(T);
 for(const q of [2.8,5.2,13.6])if(T>=q&&T<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(T-q)/.1)})`;c.fillRect(0,0,W,H)}
}
