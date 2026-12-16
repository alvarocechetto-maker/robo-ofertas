const P0=PAL.slice(),P1=['#ff9e73','#f0776b','#b9506f','#a84a72','#6b3564','#ffc9b0'];
function boulder(x,y,R,a,crack){at(x,y,()=>{c.beginPath();for(let i=0;i<14;i++){const t=i/14*6.283,r=R*(.93+rnd(i+40)*.12);c.lineTo(C(t)*r,S(t)*r)}c.closePath();P('#8d6a6a',INK,7);c.save();c.clip();circ(R*.28,R*.3,R*.95,'rgba(60,30,50,.22)',null);[[-.4,-.35,.2],[.35,-.45,.14],[.1,.25,.24],[-.5,.35,.12],[.6,.2,.11]].forEach(q=>ell(q[0]*R,q[1]*R,q[2]*R,q[2]*R*.8,'#6f5056',INK,4));c.restore();
 if(crack)for(let i=0;i<7;i++){const t=i*.9;line([[0,0],[C(t)*R*.4,S(t)*R*.4],[C(t+.25)*R*.65,S(t+.25)*R*.65],[C(t+.05)*R*.93,S(t+.05)*R*.93]],7,'#ffe9a8')}},1,a)}
function road(){c.fillStyle='#9c4a50';c.fillRect(-250,CL+24,W+500,600);c.fillStyle='#565a72';c.fillRect(-250,CL-26,W+500,74);line([[-250,CL-26],[W+250,CL-26]],6);line([[-250,CL+48],[W+250,CL+48]],6)}
function frameB(u){PAL=P1;BGX=null;c.setTransform(2,0,0,2,0,0);c.save();
 if(u<2){const cam=u*600;c.translate(W/2,CL);c.scale(.86,.86);c.translate(-W/2+S(u*47)*4,-CL+Math.abs(S(u*15))*7);sky(cam);road();
  for(let i=0;i<9;i++){const x=((i*120-cam)%1080+1080)%1080-240;box(x,CL+8,62,9,3,'#ffe9a8',null)}
  for(let i=0;i<7;i++){const x=((i*170-cam*1.25)%1190+1190)%1190-280;ell(x,CL+110+rnd(i)*80,30,16,'#73343f')}
  truck(lerp(450,400,ez(u/2)),CL+16,S(u*21)*.014,u*18,u,true,.95,S(u*30)*3);const bx=lerp(-150,40,ez(u/1.8));boulder(bx,CL-150+14-Math.abs(S(u*8))*26,165,u*6);
  for(let i=0;i<10;i++){const q=(u*2.4+i/10)%1;puff(bx-60-q*150+i*14,CL+6-q*60,14+q*34,.75*(1-q))}
 }else{const v=u-2,hit=1.25,rel=v-hit,slow=v<hit?v/hit:1;const sh=rel>0&&rel<.5?S(u*97)*16*(1-rel/.5):0;const z=lerp(.88,1.02,ez(v/hit))-.1*ez((rel-.5)/.4);
  c.translate(W/2+sh,CL);c.scale(z,z);c.translate(-W/2,-CL+S(u*60)*(rel<0?2.5:0));sky(1200);road();for(let i=0;i<7;i++)box(i*120-180,CL+8,62,9,3,'#ffe9a8',null);
  truck(690,CL+4,0,30,u,true,.95,0,false);
  const bx=lerp(-190,38,Math.pow(slow,1.3));
  if(rel<.2)boulder(bx,CL-152+16,160,rel<0?v*5:hit*5,rel>=0);
  const wind=ez((v-.35)/.5),pu=ez((rel+.09)/.09),bk=ez((rel-.85)/.25);
  const pose=rel>.95?(rel>1.5&&rel<1.95?{m:'susto',lh:[-84,-6],rh:[84,-6],lb:1,rb:-1,flex:.4,heady:rel<1.65?12:0}:{m:'feliz',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1}):{m:rel>.2?'bravo':v<.35?'bravo':'forca',lh:[lerp(lerp(-98,-30,wind),-192,pu),lerp(lerp(-70,-128,wind),-124,pu)],rh:[lerp(66,40,pu),lerp(-40,-70,pu)],lb:lerp(1,1,0),rb:-1,flex:.5+.5*wind,lean:lerp(wind*.16,-.16,pu),strain:.5*wind,front:true,st:50};
  hero(330,CL+30,.94,pose,u);
  if(rel>=0&&rel<.2){const k=1+rel*2;c.save();c.translate(165,CL-176);c.scale(k,k);const p=[];for(let i=0;i<20;i++){const r=i%2?46:96,t=i*.314;p.push([C(t)*r,S(t)*r])}poly(p,'#ffd43b',INK,7);txt('POW!',0,16,44,'#e63946','#fff',8);c.restore()}
  if(rel>.2){const d=rel-.2;for(let i=0;i<20;i++){const a=-3.3+i*.19,sp=240+rnd(i)*430,X=40+C(a)*sp*d-d*80,Y=CL-140+S(a)*sp*d+620*d*d,fl=CL+20+rnd(i)*110;const yy=Math.min(Y,fl),s=12+rnd(i+7)*26;at(X,yy,()=>poly([[-s,-s*.5],[-s*.1,-s],[s,-s*.4],[s*.7,s*.7],[-s*.6,s*.8]],i%2?'#8d6a6a':'#6f5056',INK,5),1,yy<fl?d*9*(rnd(i)-.5):i)}for(let i=0;i<9;i++){const q=cl(d/.9);puff(40+(i-4)*40*(1+q),CL-130+(i%3-1)*70-q*50,44+q*60,.7*(1-q),'222,190,180')}}
  if(rel>1.15&&rel<2.2){const d=rel-1.5,Y=d<0?CL-345+d*1500:CL-345-240*d+900*d*d;at(330+(d>0?d*160:0),Y,()=>poly([[-13,-8],[4,-14],[14,2],[2,13],[-12,8]],'#8d6a6a',INK,5),1,d*9)}
 }
 c.restore();
 if(u<2)cap(['Achou que acabou?','OLHA A PEDRA!'],pop(u/.4));else if(u<3.2)cap(['Ele não vai','correr...'],pop((u-2)/.4));else if(u>3.5&&u<5.6)cap(['Pedra? Que pedra?'],pop((u-3.5)/.4))}

// final: 17 patinhos, todos visiveis no quadro final
const SL=[];SL.push([190,664,.8]);[0,1,2,3].forEach(i=>SL.push([92+i*64,408,.62]));SL.push([400,424,.72]);SL.push([297,497,.6]);SL.push([503,497,.6]);for(let i=0;i<9;i++)SL.push([34+i*53,CL+84+(i%2)*28,.7]);
const ORD=[0,8,9,10,5,11,1,12,6,13,2,14,7,15,3,16,4],TD=ORD.map((_,i)=>i?2.5+3*(1-Math.pow(1-(i-1)/15,1.5)):0);
function frameD(u){PAL=P0;BGX=null;c.setTransform(2,0,0,2,0,0);c.save();sky(300);
 c.fillStyle='#b85a45';c.fillRect(-60,CL+20,W+120,400);c.fillStyle='#5d6178';c.fillRect(-60,CL-40,W+120,130);line([[-60,CL-40],[W+60,CL-40]],6);line([[-60,CL+90],[W+60,CL+90]],6);
 const z=1+.14*ez((u-1.05)/.5)-.14*ez((u-2.2)/.35);c.translate(270,600);c.scale(z,z);c.translate(-270,-600);
 const sk=u>2.3&&u<5.6?S(u*40)*2.5:0,tx=190+sk,ty=CL+20,o=ez((u-.7)/.35);
 [-84,84].forEach(s=>box(tx+s-22,ty-38,44,44,10,'#2b2d42'));box(tx-134,ty-330,268,300,12,'#e9edf5');box(tx-118,ty-314,236,268,6,'#3a2437');
 if(o>.1){c.save();c.beginPath();c.rect(tx-116,ty-312,232,264);c.clip();c.fillStyle='#55344c';c.fillRect(tx-116,ty-92,232,60);for(let i=0;i<12;i++){c.save();c.translate(tx,ty-120);c.rotate(i*.5236+u*.6);c.fillStyle='rgba(255,212,59,.28)';c.beginPath();c.moveTo(0,0);c.lineTo(-26,-260);c.lineTo(26,-260);c.fill();c.restore()}box(tx-64,ty-78,128,26,12,'#e63946');c.restore()}
 [-1,1].forEach(s=>{const X=tx+s*118,Y=X+(o<1?s*-118*C(o*2.5):s*95),e=Math.abs(S(o*2.5))*14;poly([[X,ty-314],[Y,ty-314-e],[Y,ty-46+e],[X,ty-46]],'#f4f6fb');if(o<.5)line([[Y+s*16,ty-200],[Y+s*16,ty-160]],8,'#9aa3b8')});
 box(tx-140,ty-50,280,18,5,'#3b3f58');[-110,110].forEach(s=>box(tx+s-13,ty-47,26,12,4,'#e63946',INK,4));
 const fim=u>5.5;const pose=u<.75?{m:'olha',lh:[-112,-92],rh:[58,0],flex:.5,tilt:-.08,lb:1,rb:-1}:u<1.2?{m:'susto',lh:[-84,-6],rh:[84,-6],flex:.4,lb:1,rb:-1}:u<2.4?{m:'amor',lh:[-50,-196],rh:[50,-196],flex:.6,lb:-1,rb:1,front:true,tilt:S(u*7)*.07}:{m:fim?'feliz':'susto',lh:[-110,-190],rh:[110,-190],lb:-1,rb:1,flex:1};
 hero(400,CL+64,.94,pose,u);
 ORD.forEach((id,i)=>{const s=SL[id];if(!i){if(u>.95)duck(s[0],s[1]-(u<2.4?Math.abs(S(u*6))*9:0),s[2]*pop((u-.95)/.5)*1.25,u);return}
  const q=cl((u-TD[i])/.75);if(u<TD[i])return;const x=lerp(190,s[0],q),n=s[1]<600?1:2,base=lerp(664,s[1],q),hgt=s[1]<600?170:80;const y=base-Math.abs(S(q*Math.PI*n))*hgt*(1-q*.4)-(q>=1?Math.max(0,S(u*7+i*1.7))*7:0);duck(x,y,lerp(.5,s[2],Math.min(1,q*3)),u+i*.37)});
 if(u>1.2&&u<2.5)for(let i=0;i<7;i++){const q=(u*.55+i/7)%1,X=400+(rnd(i)-.5)*260,Y=560-q*220;c.globalAlpha=cl((1-q)*2);at(X,Y,()=>{c.beginPath();c.moveTo(0,12);c.bezierCurveTo(-26,-8,-12,-26,0,-10);c.bezierCurveTo(12,-26,26,-8,0,12);P('#ff5d73',INK,4)},.8);c.globalAlpha=1}
 c.restore();
 const L=[[0,.95,['Tudo isso pra','salvar a carga...']],[.95,2.4,['Um patinho!']],[2.4,3.6,['Um?!','Tem certeza?']],[3.6,5.6,['É PATINHO','DEMAIS!']],[5.6,8.3,['Quantos patinhos','você contou?']],[8.3,99,['Jogue grátis!','Link no perfil']]];for(const [a,b,l] of L)if(u>=a&&u<b)cap(l,pop((u-a)/.4))}
const pw=(M,t)=>{for(let i=1;i<M.length;i++)if(t<=M[i][0]){const a=M[i-1],b=M[i];return a[1]+(t-a[0])/(b[0]-a[0])*(b[1]-a[1])}return M[M.length-1][1]};
const MA=[[0,0],[8.9,8.9],[9.4,9.3],[10.4,10.2],[11.5,12.4],[13.8,14.7]],MC=[[0,0],[2.2,2.8],[3.9,5.2],[6.3,8.1],[11.7,13.5]],Q=[13.6,19.2,30.9];
function frame(t){if(t<Q[0]){PAL=P0;BGX=null;frameA(pw(MA,t))}else if(t<Q[1])frameB(t-Q[0]);else if(t<Q[2])frameC(pw(MC,t-Q[1]));else frameD(t-Q[2]);bar(t);for(const q of [Q[0],Q[0]+2,Q[1],Q[2]])if(t>=q&&t<q+.1){c.fillStyle=`rgba(255,255,255,${.6*(1-(t-q)/.1)})`;c.fillRect(0,0,W,H)}}
