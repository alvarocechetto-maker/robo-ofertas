const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');const {spawn}=require('child_process');
GlobalFonts.registerFromPath(__dirname+'/../Anton.ttf','Anton');
const L=JSON.parse(fs.readFileSync(__dirname+'/linha.json')),DUR=L.dur,FPS=30,W=540,H=960,INK='#14151c',Y='#ffd21f',R='#ff3b30';
const cv=createCanvas(W*2,H*2),c=cv.getContext('2d');c.scale(2,2);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k,S=Math.sin,C=Math.cos;
const pop=x=>{x=cl(x);return x>=1?1:1+Math.pow(2,-9*x)*S((x*9-.75)*2.1)};
const wt=(i,s)=>L.palavras.find(q=>q[3]==i&&q[2].toLowerCase().startsWith(s))[0],seg=L.seg;
function P(f,s=INK,w=5){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke()}}
const circ=(x,y,r,f,s=INK,w=5)=>{c.beginPath();c.arc(x,y,r,0,7);P(f,s,w)},ell=(x,y,a,b,f,s=INK,w=5,r=0)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,7);P(f,s,w)};
const box=(x,y,w,h,r,f,s=INK,l=5)=>{c.beginPath();c.roundRect(x,y,w,h,r);P(f,s,l)},poly=(p,f,s=INK,w=5)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();P(f,s,w)};
const line=(p,w=5,s=INK)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));P(null,s,w)};
const at=(x,y,fn,k=1,r=0)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fn();c.restore()};
function txt(s,x,y,z,f='#fff',st=INK,w=10,al='center'){c.font=`${z}px Anton`;c.textAlign=al;c.lineJoin='round';if(st){c.strokeStyle=st;c.lineWidth=w;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
function chip(s,y,k,f=Y,tx=INK,z=40){c.font=`${z}px Anton`;const w=c.measureText(s).width+44;at(W/2,y,()=>{box(-w/2,-z*.75,w,z*1.5,z*.75,f);txt(s,0,z*.37,z,tx,null)},k)}
// ---- Ze Palito: origem = chao entre os pes. o:{m, lh, rh, lf, rf, lean, tilt, cor, sit}
function ze(x,y,k,o,t){at(x,y,()=>{
 const hy=o.sit?-22:-78,lf=o.lf||[-20,0],rf=o.rf||[20,0];
 if(!o.semsombra)ell(0,4,52,8,'rgba(0,0,0,.28)',null);
 if(o.sit){line([[-8,hy],[-34,-46],[-52,-2],[-64,-2]],8);line([[8,hy],[34,-46],[52,-2],[64,-2]],8)}
 else{line([[-9,hy],[lerp(-9,lf[0],.5)-6,(hy+lf[1])/2],lf,[lf[0]-11,lf[1]]],8);line([[9,hy],[lerp(9,rf[0],.5)+6,(hy+rf[1])/2],rf,[rf[0]+11,rf[1]]],8)}
 c.save();c.translate(0,hy);c.rotate(o.lean||0);
 poly([[-19,-6],[19,-6],[24,14],[15,8],[8,17],[0,8],[-8,17],[-15,8],[-24,14]],'#9a5a26',INK,4);
 const lh=o.lh||[-40,-14],rh=o.rh||[40,-14],el=(a,h)=>[(a+h[0])/2+Math.sign(a)*9,(-58+h[1])/2+5];
 const bracos=()=>{line([[-18,-58],el(-18,lh),lh],8);line([[18,-58],el(18,rh),rh],8);circ(lh[0],lh[1],6,INK,null);circ(rh[0],rh[1],6,INK,null)};
 if(!o.frente)bracos();
 poly([[-18,-68],[18,-68],[23,2],[-23,2]],'#ff8a1f');circ(0,-42,4,'#fff',null);
 at(0,-106,()=>{const pf=o.puff||0;
  poly([[36,-18],[62,-30+S(t*9)*5],[54,-12],[66,0+S(t*9+1)*5],[36,-8]],'#2fb765',INK,4);
  ell(0,0,41+pf*7,40,o.cor||'#fff',INK,6);
  c.save();c.beginPath();c.arc(0,0,38.5,0,7);c.clip();c.fillStyle='#2fb765';c.fillRect(-50,-50,100,36);c.restore();line([[-38,-14],[38,-14]],5);
  const m=o.m,lk=o.olha||0,bl=t%2.7<.1&&m!='susto';
  for(const s of[-1,1]){const x=s*15+lk*5,y=2;
   if(m=='susto'){circ(x,y,10.5,'#fff',INK,4);circ(x+lk*2+S(t*31)*.8,y,3.6,INK,null)}
   else if(m=='calmo'||bl){c.beginPath();c.arc(x,y,7,.2,Math.PI-.2);P(null,INK,4)}
   else if(m=='forca')line([[x-s*-7,y-6],[x-s*5,y],[x-s*-7,y+6]],4.5);
   else circ(x,y,6,INK,null);
   if(m=='susto')line([[x+s*9,-11],[x-s*7,-17+0]],4);if(m=='bravo')line([[x+s*9,-12],[x-s*8,-6]],5)}
  if(m=='susto')ell(lk*4,23,8,10+S(t*25),'#7a1f2b',INK,4);
  else if(pf)line([[-5,21],[5,21]],5);
  else if(m=='forca'){box(-14,15,28,12,4,'#fff',INK,4);line([[-5,15],[-5,27]],2);line([[5,15],[5,27]],2)}
  else if(m=='bravo')line([[-10,22],[10,20]],5);
  else{c.beginPath();c.arc(lk*4,14,12,.25,Math.PI-.25);P(null,INK,5)}
  if(m=='susto'||m=='forca')for(const s of[-1,1]){const q=(t*1.7+(s+1)*.25)%1;ell(s*(52+q*20),-22+q*q*46,4,7,'#8fe0ff',INK,3)}
 },1,o.tilt||0);
 if(o.frente)bracos();c.restore()},k)}
// ---- cabine por dentro. ab = abertura da porta 0..1, luz 0..1
function cabine(t,{ab=0,luz=1,verm=0,visor='7',fora}={}){
 c.fillStyle='#8d97a8';c.fillRect(-80,-80,W+160,H+160);
 poly([[-80,-80],[70,150],[70,610],[-80,860]],'#a9b3c2',INK,5);poly([[W+80,-80],[W-70,150],[W-70,610],[W+80,860]],'#a9b3c2',INK,5);
 poly([[-80,-80],[W+80,-80],[W-70,150],[70,150]],'#d9dee7',INK,5);
 poly([[-80,880],[70,610],[W-70,610],[W+80,880],[W+80,1100],[-80,1100]],'#5b4a6b',INK,5);
 for(let i=1;i<6;i++){const x=70+i*66.7;line([[x,610],[270+(x-270)*2.3,1060]],2.5,'rgba(20,21,28,.35)')}for(const y of[640,690,770,880])line([[-80,y],[W+80,y]],2.5,'rgba(20,21,28,.35)');
 poly([[190,80],[350,80],[330,118],[210,118]],luz>.5?'#fffbe0':'#6b7080',INK,4);
 c.fillStyle='#c3cbd8';c.fillRect(70,150,400,460);c.strokeStyle=INK;c.lineWidth=5;c.strokeRect(70,150,400,460);
 box(222,164,96,40,8,'#1b1d28');txt(visor,270,196,30,R,null);
 c.save();c.beginPath();c.rect(135,222,270,388);c.clip();c.fillStyle='#20222e';c.fillRect(135,222,270,388);if(fora)fora();
 const d=ab*128;for(const s of[-1,1]){const x=s<0?135-d:270+d;c.fillStyle='#e3e8f0';c.fillRect(x,222,135,388);c.strokeStyle=INK;c.lineWidth=5;c.strokeRect(x,222,135,388);line([[x+30,250],[x+30,580]],5,'rgba(20,21,28,.12)');line([[x+105,250],[x+105,580]],5,'rgba(255,255,255,.8)')}
 c.restore();c.strokeStyle=INK;c.lineWidth=7;c.strokeRect(135,222,270,388);
 box(420,330,36,130,6,'#6d7789',INK,4);for(let i=0;i<8;i++)circ(430+(i%2)*16,348+(i>>1)*24,6,i==2?Y:'#eef1f6',INK,2.5);circ(438,447,6,R,INK,2.5);
}
function escuro(a,verm=0,x=270,y=420){const g=c.createRadialGradient(x,y,40,x,y,520);g.addColorStop(0,verm?`rgba(150,10,10,${a*.35})`:`rgba(8,10,28,${a*.45})`);g.addColorStop(1,verm?`rgba(40,0,0,${a})`:`rgba(5,6,18,${a})`);c.fillStyle=g;c.fillRect(-100,-100,W+200,H+200)}
// ---- poco em corte
function poco(cam){c.fillStyle='#3a3f52';c.fillRect(-80,-80,W+160,H+160);const o=((cam%150)+150)%150;for(let y=-150+o;y<H+200;y+=150){c.fillStyle='#4a5068';c.fillRect(-80,y,150,120);c.fillRect(W-70,y,150,120);c.strokeStyle=INK;c.lineWidth=4;c.strokeRect(-80,y,150,120);c.strokeRect(W-70,y,150,120)}
 c.fillStyle='#262a3a';c.fillRect(84,-80,W-168,H+160);for(const x of[92,W-108]){c.fillStyle='#aeb7c7';c.fillRect(x,-80,16,H+160);c.strokeRect(x,-80,16,H+160)}}
function caixa(x,y,fn){c.save();c.translate(x,y);c.fillStyle='#f2e3b8';c.fillRect(-130,-150,260,300);if(fn)fn();c.strokeStyle=INK;c.lineWidth=12;c.strokeRect(-130,-150,260,300);c.strokeStyle='#8e99ad';c.lineWidth=5;c.strokeRect(-130,-150,260,300);box(-146,-170,292,24,5,'#6d7789');box(-146,148,292,24,5,'#6d7789');c.restore()}
function carimbo(s,x,y,q,f=R){if(q<=0)return;const k=q<.14?lerp(2.6,1,q/.14):1;c.save();c.globalAlpha=cl(q/.08);at(x,y,()=>{c.font='64px Anton';const w=c.measureText(s).width+40;box(-w/2,-50,w,92,12,'#fff',INK,14);box(-w/2,-50,w,92,12,'#fff',f,8);txt(s,0,22,64,f,null)},k,-.14);c.restore()}
const sh=(t,a)=>c.translate(S(t*83)*a,S(t*97+1)*a);
const dec=(t,t0,d=.4)=>t<t0?0:Math.max(0,1-(t-t0)/d);
const closeup=(x,y,k,cy=440)=>{c.translate(270,cy);c.scale(k,k);c.translate(-x,-y)};
const CENAS=[
(t,u)=>{const k=lerp(3.7,1.3,ez((u-.75)/.45))+.12*ez(u/.75),fy=lerp(436,440,ez((u-.75)/.45));c.translate(270,lerp(560,470,ez((u-.75)/.45)));c.scale(k,k);c.translate(-270,-fy);sh(t,4+9*dec(t,0,.5));cabine(t,{luz:0,visor:S(t*30)>0?'--':''});const b=Math.abs(S(t*13))*5;ze(270,656,1.5,{m:'susto',frente:1,lh:[-40,-98+b],rh:[40,-98-b],tilt:S(t*20)*.04,olha:S(t*5)*.6},t);escuro(.82,1,270,430)},
(t,u)=>{const ap=wt(1,'apaga'),pt=wt(1,'porta'),lz=t<ap?1:(t<ap+.35&&S(t*70)>0?1:0);sh(t,12*dec(t,seg[1][0],.5));
  if(t<pt-.1){if(t>ap+.1)closeup(270,505,2.1,480);cabine(t,{luz:lz,visor:t<ap?'7':''});const j=dec(t,seg[1][0],.4);ze(270,650-j*46,1.35,{m:'susto',lh:[-52,-66-j*30],rh:[52,-66-j*30],lf:[-28,0],rf:[28,0],olha:u>1?S(t*4):0},t);if(!lz)escuro(.86)}
  else{const h=(t-pt)*9;c.translate(270,430);c.scale(1.16,1.16);c.translate(-270,-430);sh(t,2);cabine(t,{luz:0,visor:'',ab:.02+.02*S(h)});ze(270,648,1.35,{m:'forca',lh:[-16+S(h)*5,-76],rh:[16+S(h)*5,-76],frente:1,lean:S(h)*.07,lf:[-30,0],rf:[30,0]},t);escuro(.6)}},
(t,u)=>{const n=wt(2,'não'),cb=wt(2,'cabine'),ok=t>=cb-.1;if(t>n-.02&&!ok)closeup(270,505,2,480);if(ok&&t>wt(2,'entrada'))closeup(270,500,1.5,430);cabine(t,{luz:ok?1:0,visor:'!'});
  if(!ok){const q=cl(u/1.1);ze(270,650,1.5,{m:'susto2',puff:1+S(t*22)*.15,cor:`rgb(${255-110*q|0},${255-65*q|0},255)`,frente:1,lh:[-12,-72],rh:[12,-72]},t);escuro(.5);
   box(88,250,34,270,17,'#fff');const hh=250*(1-cl(u/1.25)*.93);c.save();c.beginPath();c.roundRect(93,255,24,260,12);c.clip();c.fillStyle=q>.6?R:'#39b8ff';c.fillRect(93,515-hh,24,hh);c.restore();txt('AR',105,240,30);at(305,572,()=>carimbo('MITO!',0,0,t-n),.6)}
  else{for(const x of[95,365])box(x,166,80,26,5,'#394055',INK,4),[0,1,2].forEach(i=>line([[x+12,173+i*6],[x+68,173+i*6]],2.5,'#9aa6bb'));
   for(let i=0;i<8;i++){const q=(t*.8+i/8)%1,x=(i%2?405:135),yy=200+q*280,xx=x+(270-x)*q*.5;c.save();c.globalAlpha=S(q*Math.PI);line([[xx-12+S(q*9)*8,yy],[xx+S(q*9)*8,yy+16],[xx+12+S(q*9)*8,yy]],7,'#17a2ff');c.restore()}
   ze(270,650,1.5,{m:'calmo',lh:[-50,-40-S(t*4)*6],rh:[50,-40-S(t*4)*6]},t)}},
(t,u)=>{const tb=wt(3,'também'),fr=wt(3,'freio')+.22,st=t>=fr;const v=st?0:1;const cam=-(Math.min(t,fr)-seg[3][0])*1500;sh(t,st?14*dec(t,fr,.5):4);poco(cam);
  if(!st)for(let i=0;i<14;i++){const x=110+(i*53%320),y=H-((t*1900+i*171)%(H+300));line([[x,y],[x,y+90]],4,'rgba(255,255,255,.35)')}
  const cy=st?430+14*dec(t,fr,.4)*S((t-fr)*30):400+S(t*9)*14;line([[270,-60],[270,cy-170]],7,'#c9d1de');
  caixa(270,cy,()=>{st?ze(0,146,1.1,{m:t>fr+.45?'feliz':'susto',lh:[-48,-60],rh:[48,-60],lf:[-30,0],rf:[30,0],olha:S(t*5)},t):ze(0,96+S(t*8)*8,1.1,{m:'susto',semsombra:1,lh:[-46,-104],rh:[46,-104],lf:[-34,-20+S(t*20)*8],rf:[34,-20-S(t*20)*8],tilt:S(t*6)*.15},t)});
  if(t>fr-.22){const q=ez((t-fr+.22)/.22);for(const s of[-1,1]){const x=270+s*(130+14*q);poly([[x,cy+150],[x+s*32,cy+160],[x+s*32,cy+215],[x,cy+205]],Y);if(t<fr+.5)for(let i=0;i<9;i++){const a=(t*5+i*.37)%1;circ(x+s*(20+S(i*9)*40*a),cy+180-a*130,5*(1-a)+1,i%2?'#fff3a0':'#ff9a1f',null)}}
   if(st){const k=pop((t-fr)/.4);chip('FREIO TRAVOU',250-0,k,'#2fb765','#fff',38)}}
  if(!st)carimbo('MITO!',270,655,t-tb)},
(t,u)=>{const pt=wt(4,'porta'),bt=Math.pow(Math.abs(S((t-seg[4][0])*Math.PI/.62)),6),z=1+.55*ez(u/(pt-seg[4][0]))+.04*bt+(t>pt?.25*pop((t-pt)/.3):0);c.translate(270,410);c.scale(z,z);c.translate(-270,-410);if(t>pt)sh(t,10*dec(t,pt,.4));const mq=wt(4,'machuca');if(t>mq-.05&&t<pt){c.setTransform(2,0,0,2,0,0);closeup(270,597,2.5,450);sh(t,3)}
  cabine(t,{luz:.2,visor:'!',ab:.05+.03*bt,fora:()=>{c.fillStyle='#ff2015';c.fillRect(135,222,270,388)}});escuro(.72,1,270,410);
  if(t<pt)ze(270,700,1.0,{m:'susto',lh:[-34,-30],rh:[34,-30],lean:.05*S(t*18),olha:0},t);
  if(t>pt)at(270,400,()=>{poly([[0,-82],[84,62],[-84,62]],Y,INK,9);txt('!',0,50,108,INK,null)},pop((t-pt)/.3)*.82)},
(t,u)=>{const vt=wt(5,'volta'),sa=wt(5,'tenta'),mv=t>vt?Math.min(95,Math.pow((t-vt)*2.2,2)*22):0;const cw=wt(5,'com');sh(t,t>vt?5+6*dec(t,vt,.4):0);if(t>cw-.03)closeup(372,430+mv+10,2.0,440);poco(0);
  // corredor a esquerda, piso no meio da cabine
  const fy=400;c.fillStyle='#ffe9b8';c.fillRect(-80,fy-230,236,230);c.fillStyle='#7c5c3c';c.fillRect(-80,fy,236,44);c.strokeStyle=INK;c.lineWidth=5;c.strokeRect(-80,fy-230,236,230);c.strokeRect(-80,fy,236,44);box(40,fy-190,66,38,6,'#2fb765',INK,4);txt('SAÍDA',73,fy-162,23,'#fff',null);
  const cy=430+mv;line([[330,-60],[330,cy-170]],7,'#c9d1de');
  c.save();c.translate(60,0);caixa(270,cy,()=>{});c.fillStyle='#f2e3b8';c.fillRect(130,cy-145,18,292);c.restore();
  if(t<sa-.05){const h=S(t*24)*4;ze(250+h,cy+146,1.1,{m:'forca',lh:[-50,-72],rh:[-34,-50],lean:-.16,frente:1},t)}
  else if(t<vt+.28){const q=ez((t-sa)/.5);ze(lerp(250,196,q),lerp(cy+146,fy+62,q)+mv*.3,1.1,{m:t>vt?'susto':'bravo',semsombra:1,lean:-.95*q,tilt:.6*q,lh:[-52,-78],rh:[-26,-96],lf:[-8,10+S(t*14)*10],rf:[34,16-S(t*14)*10],frente:1},t)}
  else{const q=ez((t-vt-.28)/.25);ze(lerp(200,355,q),lerp(fy+60,cy+146,q)-S(q*Math.PI)*40,1.1,{m:'susto',lean:.12,lh:[-50,-96],rh:[46,-90],lf:[-34,0],rf:[30,0],olha:-1},t)}
  if(t>vt){const b=S(t*14)*6;for(const x of[502])at(x,470+b,()=>poly([[-20,-70],[20,-70],[20,0],[46,0],[0,56],[-46,0],[-20,0]],R,INK,7),.75*pop((t-vt)/.3));if(t<cw-.03)chip('VOLTOU A ANDAR!',118,pop((t-vt)/.35),R,'#fff',36)}},
(t,u)=>{const al=wt(6,'alarme')-.12,it=wt(6,'interfone')-.1,ng=wt(6,'ninguém'),lg=wt(6,'liga');
  if(t<ng){const f=t<it-.25?0:1,zz=1;c.fillStyle='#aab4c4';c.fillRect(-80,-80,W+160,H+160);for(const x of[60,480])line([[x,-80],[x,H+80]],4,'rgba(20,21,28,.2)');box(130,180,280,440,24,'#6d7789',INK,8);
   for(let i=0;i<4;i++)circ(205+(i%2)*130,228+(i>>1)*66,24,'#eef1f6'),txt(''+(8-i),205+(i%2)*130,240+(i>>1)*66,30,INK,null);
   const A=t>al,I=t>it;circ(270,385,A?46+S(t*30)*2:42,A?Y:'#c9a21a',INK,7);at(270,383,()=>{c.beginPath();c.moveTo(-20,14);c.quadraticCurveTo(-14,8,-14,-6);c.quadraticCurveTo(-13,-24,0,-24);c.quadraticCurveTo(13,-24,14,-6);c.quadraticCurveTo(14,8,20,14);c.closePath();P(INK,null);circ(0,20,5,INK,null)},1,A?S(t*35)*.25:0);
   box(190,470,160,112,14,I?'#2fb765':'#394055');for(let i=0;i<15;i++)circ(222+(i%5)*24,500+(i/5|0)*26,5.5,INK,null);
   if(A&&!I)for(let i=0;i<3;i++){const q=(u*1.5+i/3)%1;c.save();c.globalAlpha=1-q;circ(270,385,50+q*110,null,Y,7);c.restore()}
   if(I)for(const s of[-1,1])for(let i=0;i<3;i++){c.save();c.globalAlpha=S(t*12-i)>0?1:.25;c.beginPath();c.arc(270+s*70,526,30+i*24,s>0?-.7:Math.PI-.7,s>0?.7:Math.PI+.7);P(null,'#fff',8);c.restore()}
   const hx=270,hy=f?lerp(400,540,ez((t-it+.25)/.22)):lerp(640,400,ez((t-al+.2)/.2));line([[560,940],[440,hy+140],[hx+14,hy+16]],20);line([[560,940],[440,hy+140],[hx+14,hy+16]],9,'#33364a');circ(hx+8,hy+8,15,INK,null);}
  else{cabine(t,{luz:.5,visor:'!'});escuro(.45);const rp=wt(6,'respondeu');ze(150,700,1.35,{m:t<lg?'susto':'feliz',olha:1,lh:[-38,-20],rh:[46,-74]},t);
   at(350,400,()=>{box(-98,-180,196,360,28,'#1b1d28',INK,8);box(-84,-160,168,320,14,t<lg?'#39405a':'#153a2a',null);
    if(t<lg){txt('SEM',0,-20,48,'#fff',null);txt('RESPOSTA',0,34,36,R,null)}else{txt('BOMBEIROS',0,-112,30,'#fff',null);['um','nove','três'].forEach((w,i)=>{const q=(t-wt(6,w)+.04)/.25;if(q>0)at(-50+i*50,20,()=>txt('193'[i],0,20,82,Y,null),pop(q))});circ(0,112,30,'#2fb765',INK,5);at(0,112,()=>{c.beginPath();c.arc(0,-8,13,.45,Math.PI-.45);P(null,'#fff',8)},1,-2.3)}},pop((t-ng)/.35),.05)}},
(t,u)=>{cabine(t,{luz:1,visor:'!'});const q=ez(u/.7);ze(lerp(270,168,q),lerp(650,740,q),1.35,q<1?{m:'feliz',lf:[-20,-Math.abs(S(t*16))*12],rf:[20,-Math.abs(C(t*16))*12]}:{m:'calmo',sit:1,lh:[-32,-12],rh:[32,-12]},t);
  if(u>.55){const k=pop((u-.55)/.35);at(330,640,()=>{line([[-70,50],[46,-34]],16);line([[-70,50],[46,-34]],8,Y);poly([[62,-46],[26,-44],[48,-12]],Y,INK,5);poly([[-86,62],[-52,62],[-72,32]],Y,INK,5)},k);chip('LONGE DA PORTA',300,k,Y,INK,36)}},
(t,u)=>{const q=ez(u/.45);cabine(t,{luz:1,visor:'OK',ab:q,fora:()=>{c.fillStyle='#fff1c4';c.fillRect(135,222,270,388);c.fillStyle='#e8c98a';c.fillRect(135,560,270,50);at(270,604,()=>{line([[-14,-84],[-18,0],[-30,0]],20);line([[14,-84],[18,0],[30,0]],20);box(-34,-176,68,100,14,'#d62828');c.fillStyle=Y;c.fillRect(-32,-128,64,12);line([[-32,-160],[-62,-112]],16);line([[32,-160],[66,-200+S(t*14)*10]],16);circ(0,-208,30,'#f0b98a');circ(-10,-208,3.5,INK,null);circ(10,-208,3.5,INK,null);c.beginPath();c.arc(0,-202,11,.3,Math.PI-.3);P(null,INK,4);c.beginPath();c.arc(0,-216,32,Math.PI,0);c.closePath();P('#d62828');box(-42,-222,84,11,5,'#d62828');circ(0,-234,8,Y,INK,3)},1.12)}});
  const j=Math.abs(S(t*9));ze(122,724-j*18,1.35,{m:'feliz',olha:1,lh:[-44,-96],rh:[44,-96]},t);
  {const pk=wt(8,'porta')-.04;if(t>pk)at(275,212,()=>{box(-150,-62,300,118,24,'#fff',INK,9);poly([[-110,50],[-60,50],[-118,92]],'#fff',INK,9);c.fillStyle='#fff';c.fillRect(-112,38,56,16);txt('PORTA',0,28,84,R,null)},pop((t-pk)/.3)*.9*(1+.03*S(t*10)))}
  if(t>DUR-.2){c.fillStyle='rgba(60,0,0,'+cl((t-DUR+.2)/.14)*.85+')';c.fillRect(-90,-90,W+180,H+180)}}
];
// ---- legendas
const DEST=/(preso|elevador|porta|luz|ar|não|despencar|freio|emergência|machuca|força|andar|meio|alarme|interfone|um|nove|três|longe|espera|comenta|sair)$/i,CH=[];
{let cur=[];L.palavras.forEach((q,i)=>{if(q[3]==0)return;cur.push(q);const n=L.palavras[i+1],tam=cur.reduce((a,b)=>a+b[2].length+1,0);if(!n||n[3]!=q[3]||cur.length>=4||/[.,:;!?]$/.test(q[2])||tam+n[2].length>17){CH.push(cur);cur=[]}})}
function legenda(t){if(t<seg[1][0]-.08){const k=1+.02*S(t*9);at(270,196,()=>{txt('E SE VOCÊ FICASSE',0,0,52,'#fff',INK,15);txt('PRESO NO ELEVADOR?',0,68,62,Y,INK,16)},k);return}
 const i=CH.findIndex((q,j)=>t>=q[0][0]-.06&&(!CH[j+1]||t<CH[j+1][0][0]-.06));if(i<0)return;const q=CH[i],k=.86+.14*pop((t-q[0][0]+.06)/.22);let ws=q.map(w=>w[2].toUpperCase());if(q[0][3]==6&&/^um/i.test(q[0][2]))ws=ws;
 c.font='54px Anton';const sp=13,w=ws.map(s=>c.measureText(s).width),tot=w.reduce((a,b)=>a+b,0)+sp*(ws.length-1),z=Math.min(1,470/tot);at(270,796,()=>{let x=-tot/2;ws.forEach((s,j)=>{const on=t>=q[j][0]-.03;txt(s,x,18,54,on&&DEST.test(q[j][2].replace(/[.,:;!?]/g,''))?Y:'#fff',INK,14,'left');x+=w[j]+sp})},k*z)}
function pilulas(t){const f=t<seg[2][0]?-1:t<seg[4][0]?0:t<seg[6][0]?1:2,n=['2 MITOS','O PERIGO','COMO SAIR'];n.forEach((s,i)=>{const x=60+i*142;box(x,48,134,30,15,i==f?Y:'#2b2e40',INK,3.5);txt(s,x+67,71,19,i==f?INK:'#b9bfd0',null);if(i<f){c.fillStyle='rgba(255,210,31,.25)';c.beginPath();c.roundRect(x,48,134,30,15);c.fill()}})}
function quadro(t){let i=seg.findIndex((q,j)=>!seg[j+1]||t<seg[j+1][0]-.05);c.save();c.beginPath();c.rect(0,0,W,H);c.clip();CENAS[i](t,Math.max(0,t-seg[i][0]+.05));c.restore();
 const f=t-(seg[i][0]-.05);if(i&&f<.07){c.fillStyle='rgba(255,255,255,.5)';c.fillRect(0,0,W,H)}
 if(t>=seg[1][0]-.05)pilulas(t);const g=wt(1,'apaga');if(i==1&&t>g+.1)at(270,170,()=>{txt('2 MEDOS SÃO MITO',0,0,40,'#fff',INK,13);txt('O 3º MACHUCA',0,52,48,Y,INK,14)},pop((t-g-.1)/.3));
 legenda(t)}
const a=process.argv;
if(a[2]=='fotos'){const ts=a[3].split(',').map(Number),n=6,rw=270,rh=480,g=createCanvas(n*rw,Math.ceil(ts.length/n)*rh),x=g.getContext('2d');ts.forEach((t,i)=>{quadro(t);x.drawImage(cv,(i%n)*rw,(i/n|0)*rh,rw,rh)});fs.writeFileSync(a[4],g.toBuffer('image/jpeg',88))}
else if(a[2]=='capa'){quadro(+a[3]);fs.writeFileSync(a[4],cv.toBuffer('image/jpeg',92))}
else{const[A,B,o]=[+a[2],+a[3],a[4]],p=spawn('ffmpeg',['-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',`${W*2}x${H*2}`,'-r',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
(async()=>{for(let f=A;f<B;f++){quadro(f/FPS);if(!p.stdin.write(Buffer.from(c.getImageData(0,0,W*2,H*2).data.buffer)))await new Promise(r=>p.stdin.once('drain',r))}p.stdin.end()})()}
