let T,DUR,PL;const PT=(w,k=0)=>{const n=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z]/g,'');const r=PL.filter(p=>n(p[0])==n(w))[k];if(!r)throw new Error('palavra '+w);return r[1]};
window.pronto=(async()=>{const j=await(await fetch('trem2.json')).json();T=j.tempos.map(x=>x[0]);DUR=j.duracao;PL=j.palavras;await Promise.all([load('A','A_bg.jpg'),load('At','A_t.png'),load('C','C_bg.jpg'),load('Ct','C_t.png'),load('B','B.jpg'),document.fonts.load('900 50px Mont')]);const F=(k,f)=>{const i=IM[k],o=document.createElement('canvas');o.width=i.width;o.height=i.height;const q=o.getContext('2d');q.filter=f;q.drawImage(i,0,0);IM[k]=o};F('C','saturate(1.2) contrast(1.07)');F('Ct','saturate(1.2) contrast(1.07)');F('A','saturate(1.15) contrast(1.05)');F('At','saturate(1.15) contrast(1.05)');F('B','saturate(1.25) contrast(1.08)')})();
// desenha o trem da foto deslocado ao longo do trilho (perspectiva real: 1/u desloca)
function trem(im,esc,VX,VY,w0,tA,tB,wFim,xEnt,s,topo,base){
 const k=esc,passo=2;for(let x=-40;x<xEnt;x+=passo){const u=VX-x,w=1e4/u;let ws=w+s,seam=0;if(ws<w0)continue;if(ws>wFim){const L=tB-tA;let r=((ws-wFim)%L+L)%L;ws=tA+r;if(r<L*.022||r>L*.985)seam=1}
  const us=1e4/ws,xs=VX-us,z=u/us;const sw=Math.max(.6,passo*us*us/(u*u));if(xs<0)continue;const y=VY+(topo-VY)*z,h=(base-topo)*z;
  c.drawImage(im,xs*k,topo*k,Math.min(sw*k+.6,im.width-xs*k),(base-topo)*k,x,y,passo+.7,h);
  if(seam&&esc>1){const Y=x=>VY-(VX-x)*.675,Z=x=>VY-(VX-x)*.56;const q=x;c.fillStyle='#15181b';c.fillRect(x,Y(q)+10,passo+.7,Z(q)-Y(q)-16)}}}
let of=null,oc=null;
function tremC(s){trem(IM.Ct,1.35,2113,1747,6.14,6.84,8.03,8.03,878,s,715,1075)}
function tremA(s){trem(IM.At,1,3883,1935,3.0,3.2,3.845,4.27,1550,s,330,1010)}
function view(x0,y0,w){const k=1080/w;c.setTransform(k,0,0,k,-x0*k,-y0*k)}
function cenaC(s,x0,y0,w){view(x0,y0,w);c.drawImage(IM.C,0,0,1333,2000);tremC(s);c.setTransform(1,0,0,1,0,0)}
const tag=(s,x,y,tam=50,cor='#ffd600',tx='#000')=>{c.font=`900 ${tam}px Mont`;const w=c.measureText(s).width+56,h=tam*1.6;c.fillStyle=cor;c.strokeStyle='#000';c.lineWidth=7;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,18);c.stroke();c.fill();c.fillStyle=tx;c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y+3)};
const escala=(x,y,e,f)=>{if(e<=0)return;c.save();c.translate(x,y);c.scale(e,e);f();c.restore()};
const pop=(a,t)=>{const u=cl((t-a)/.35);return u<=0?0:1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2)};
const V=.42;
async function gancho(s,z){const w=850-40*z;cenaC(s,150+20*z,(window.CY?452-window.CY:452)+10*z,w);const g=c.createLinearGradient(0,700,0,1920);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.45)');c.fillStyle=g;c.fillRect(0,0,1080,1920);vin(.3)}
function roda(x,y,R,a,ferro){c.save();c.translate(x,y);
 if(!ferro){c.fillStyle='#15171b';c.beginPath();c.arc(0,0,R,0,7);c.fill();c.save();c.rotate(a);for(let i=0;i<36;i++){c.rotate(6.2832/36);c.fillStyle='#2c3038';c.beginPath();c.roundRect(R-34,-R*.055,40,R*.085,6);c.fill()}
  c.strokeStyle='#3b414c';c.lineWidth=8;for(const r of[.86,.66]){c.beginPath();c.arc(0,0,R*r,0,7);c.stroke()}
  const g=c.createRadialGradient(-R*.2,-R*.2,10,0,0,R*.6);g.addColorStop(0,'#f4f7fa');g.addColorStop(1,'#8b98a5');c.fillStyle=g;c.beginPath();c.arc(0,0,R*.58,0,7);c.fill();c.fillStyle='#59646f';for(let i=0;i<8;i++){c.rotate(6.2832/8);c.beginPath();c.ellipse(R*.37,0,R*.1,R*.075,0,0,7);c.fill()}c.fillStyle='#d9e0e6';c.beginPath();c.arc(0,0,R*.16,0,7);c.fill();for(let i=0;i<6;i++){c.rotate(6.2832/6);c.fillStyle='#4c5661';c.beginPath();c.arc(R*.1,0,R*.022,0,7);c.fill()}c.restore();
  const g2=c.createRadialGradient(-R*.5,-R*.6,0,0,0,R);g2.addColorStop(0,'rgba(255,255,255,.22)');g2.addColorStop(.6,'rgba(255,255,255,0)');c.fillStyle=g2;c.beginPath();c.arc(0,0,R,0,7);c.fill()}
 else{c.save();c.rotate(a);const g=c.createRadialGradient(-R*.3,-R*.3,10,0,0,R);g.addColorStop(0,'#e9edf1');g.addColorStop(.7,'#8d979f');g.addColorStop(1,'#4b545c');c.fillStyle=g;c.beginPath();c.arc(0,0,R,0,7);c.fill();c.strokeStyle='#3d454c';c.lineWidth=12;c.stroke();c.beginPath();c.arc(0,0,R*.8,0,7);c.stroke();c.fillStyle='#39414a';for(let i=0;i<5;i++){c.rotate(6.2832/5);c.beginPath();c.arc(R*.48,0,R*.15,0,7);c.fill()}c.fillStyle='#c6ced5';c.beginPath();c.arc(0,0,R*.2,0,7);c.fill();c.stroke();c.restore()}c.restore()}
// --- cenas novas: por que atravessa
function ceu(t){c.fillStyle=grad([[0,'#6fb7dc'],[.55,'#cfe9f2'],[1,'#e9f3ee']]);c.fillRect(0,0,1080,1920);for(let i=0;i<4;i++){const x=((i*420+t*26)%1700)-300,y=230+i%2*170;c.fillStyle='rgba(255,255,255,.75)';for(const[a,b,r]of[[0,0,60],[64,-22,76],[140,0,58],[70,20,90]]){c.beginPath();c.ellipse(x+a,y+b,r,r*.62,0,0,7);c.fill()}}}
function vale(t,e=1,f=1){ceu(t);
 // montanhas ao fundo
 c.fillStyle='#9cc3cf';c.beginPath();c.moveTo(0,1250);for(let i=0;i<=12;i++)c.lineTo(i*90,1120-120*Math.abs(Math.sin(i*1.3+.6)));c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
 // predios ao longe
 for(let i=0;i<11;i++){const w=46+30*rnd(i),h=150+260*rnd(i*3),x=430+i*62;c.fillStyle=i%2?'#a9c0cb':'#98b2bf';c.fillRect(x,1330-h,w,h+90);c.fillStyle='rgba(255,255,255,.35)';for(let q=0;q<h/40;q++)for(let w2=0;w2<2;w2++)c.fillRect(x+9+w2*20,1345-h+q*38,10,16)}
 // rio a direita
 const rx=mix(1500,0,f);c.save();c.translate(rx,0);c.fillStyle='#1b6fa3';c.beginPath();c.moveTo(650,1510);c.lineTo(1100,1460);c.lineTo(1100,1940);c.lineTo(610,1940);c.fill();for(let i=0;i<34;i++){const y=1500+i*13,p=(t*.25+rnd(i))%1;c.strokeStyle=`rgba(200,236,255,${.55*Math.sin(p*3.14)})`;c.lineWidth=6;c.beginPath();const x=660+p*420;c.moveTo(x,y);c.quadraticCurveTo(x+30,y-10,x+70,y);c.stroke()}
  c.save();c.translate(905+14*Math.sin(t),1600+5*Math.sin(t*3));c.fillStyle='#e8eef2';c.beginPath();c.roundRect(-46,-52,70,40,6);c.fill();c.fillStyle='#b5382c';c.beginPath();c.moveTo(-90,-14);c.lineTo(90,-14);c.lineTo(62,24);c.lineTo(-70,24);c.fill();c.restore();c.restore();
 // faixa de terra
 c.fillStyle='#8b6b47';c.beginPath();c.moveTo(-20,1490);c.lineTo(690+rx*.3,1490);c.lineTo(640+rx*.3,1940);c.lineTo(-20,1940);c.fill();c.fillStyle='#6fa850';c.fillRect(-20,1474,712+rx*.3,26);
 // morro a esquerda
 const mx=mix(-700,0,e);c.save();c.translate(mx,0);const g=c.createLinearGradient(0,400,420,1500);g.addColorStop(0,'#4d8a3c');g.addColorStop(1,'#28552a');c.fillStyle=g;c.beginPath();c.moveTo(-20,420);c.quadraticCurveTo(120,440,190,640);c.quadraticCurveTo(250,900,300,1120);c.quadraticCurveTo(330,1330,420,1500);c.lineTo(420,1940);c.lineTo(-20,1940);c.fill();c.save();c.clip();for(let i=0;i<170;i++){const x=rnd(i*3)*430,y=430+rnd(i*7)*1500,r=18+32*rnd(i);c.fillStyle=i%3?'rgba(112,172,84,.5)':'rgba(16,54,24,.5)';c.beginPath();c.arc(x,y,r,0,7);c.fill()}c.fillStyle='rgba(120,112,98,.75)';for(let i=0;i<9;i++){c.beginPath();const x=210+i*16+20*rnd(i),y=760+i*85;c.moveTo(x-10,y);c.lineTo(x+42,y+14);c.lineTo(x+56,y+70);c.lineTo(x+4,y+62);c.fill()}c.restore();c.restore()}
function tremD(x,y,s,t,n=3){c.save();c.translate(x,y+2*Math.sin(t*25));c.scale(s,s);for(let i=n-1;i>=0;i--){const X=-i*262;c.fillStyle='#eef3f4';c.strokeStyle='#101820';c.lineWidth=6;c.beginPath();c.roundRect(X-250,-112,250,112,i?[12,12,8,8]:[12,62,16,8]);c.fill();c.stroke();c.fillStyle='#2aa34a';c.fillRect(X-246,-40,i?242:232,14);c.fillStyle='#17313c';for(let q=0;q<(i?4:3);q++){c.beginPath();c.roundRect(X-232+q*58,-92,44,40,6);c.fill()}if(!i){c.beginPath();c.moveTo(-58,-94);c.lineTo(-38,-94);c.quadraticCurveTo(-8,-82,-6,-52);c.lineTo(-58,-52);c.fill();c.fillStyle='#ffe680';c.beginPath();c.arc(-16,-22,8,0,7);c.fill()}c.fillStyle='#69757c';c.fillRect(X-216,0,70,18);c.fillRect(X-104,0,70,18)}c.restore()}
function trilho(x0,x1,y){c.fillStyle='#b9bdbd';c.fillRect(x0,y,x1-x0,34);c.fillStyle='#8f9595';c.fillRect(x0,y+26,x1-x0,10)}
function terreno(t,u){ // placa da construtora
 const q=pop(.15,u);escala(510,1480,q,()=>{c.fillStyle='#5b4630';c.fillRect(-118,-150,16,150);c.fillRect(102,-150,16,150);c.fillStyle='#fff';c.strokeStyle='#101820';c.lineWidth=8;c.beginPath();c.roundRect(-190,-300,380,180,14);c.fill();c.stroke();c.fillStyle='#d6322b';c.fillRect(-186,-296,372,64);texto('CONSTRUTORA',0,-262,42,'#fff','center',0);texto('TERRENO',0,-196,42,'#101820','center',0);texto('COMPRADO',0,-152,42,'#101820','center',0)})}
function obra(t,u){ // predio e estacao sobem juntos
 ceu(t);c.fillStyle='#8fb3a6';c.beginPath();c.moveTo(0,1500);for(let i=0;i<=12;i++)c.lineTo(i*90,1380-130*Math.abs(Math.sin(i*1.1+.3)));c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();c.fillStyle='#7a6a55';c.fillRect(0,1740,1080,180);c.fillStyle='#5f9346';c.fillRect(0,1724,1080,22);
 const N=19,h=76,base=1724,x0=300,w=480,k=ss(.1,2.3,u)*N,yT=base-5*h-20; // trilho entre o 6o e o 8o
 // pilares e trilho crescem dos dois lados
 const e=ss(.5,2.0,u);for(const x of[60,190,850,980]){const H=(base-yT-34)*ss(.3,1.4,u);c.fillStyle='#a7adad';c.fillRect(x-20,base-H,40,H);if(H>300){c.fillRect(x-44,base-H,88,26)}}trilho(-20,mix(-20,x0,e),yT);trilho(mix(1100,x0+w,e),1100,yT);
 const andar=i=>{const y=base-(i+1)*h,f=cl(k-i);if(f<=0)return;const Y=y-90*(1-f);c.globalAlpha=f;const est=i>=5&&i<=7;c.fillStyle=i<8?'#e08a4f':'#9fc9b8';if(!est){c.fillRect(x0,Y,w,h+1);c.fillStyle='rgba(0,0,0,.16)';c.fillRect(x0,Y+h-6,w,6);for(let q=0;q<6;q++){const X=x0+26+q*76;c.fillStyle='#24404c';c.fillRect(X,Y+15,46,38);c.fillStyle=rnd(i*7+q)>.45?'#ffe08a':'#5b8496';c.fillRect(X+4,Y+19,38,30)}}else{c.fillStyle='#1d2a31';c.fillRect(x0,Y,w,h+1)}c.globalAlpha=1};
 for(let i=0;i<N;i++)andar(i);
 if(k>7.5){trilho(x0,x0+w,yT);c.save();c.beginPath();c.rect(-10,0,1100,1920);c.clip();const a=u-2.35;if(a>0)tremD(-40+a*640,yT,1.0,t);c.restore();
  // moldura da estacao por cima do trem
  c.fillStyle='#e08a4f';const yA=base-8*h;c.fillRect(x0,yA-2,w,26);c.fillRect(x0,yT+36,w,base-5*h-yT-34);for(const q of[0,w/2-11,w-22])c.fillRect(x0+q,yA,22,3*h);c.strokeStyle='#ffd600';c.lineWidth=10;c.globalAlpha=.6+.4*Math.sin(t*8);c.strokeRect(x0-5,yA,w+10,3*h);c.globalAlpha=1}
 // guindaste
 const gy=base-Math.max(k,1)*h-130,gx=880;if(u<2.6){c.strokeStyle='#f2a900';c.lineWidth=12;c.beginPath();c.moveTo(gx,yT-10);c.lineTo(gx,gy);c.moveTo(gx+120,gy);c.lineTo(470,gy);c.stroke();c.lineWidth=5;c.beginPath();c.moveTo(540,gy);c.lineTo(540,gy+80);c.stroke();c.fillStyle='#9fc9b8';c.fillRect(470,gy+80,140,34)}}
async function quadro(t){
 const fl=(a,d=.14)=>{if(t>=a&&t<a+d){c.fillStyle=`rgba(255,255,255,${.4*(1-(t-a)/d)})`;c.fillRect(0,0,1080,1920)}};
 const A=T.map(x=>x-.08);
 if(t<A[1])return gancho(V*t,ss(0,4,t));
 if(t>=A[6])return (()=>{const r=DUR-t;return gancho(-(V*r-.028*r*r),0)})();
 if(t<A[2]){const u=t-A[1],k=ss(0,1.0,u);const y0=mix(440,70,k),x0=mix(170,300,k),w=mix(830,880,k);cenaC(2.6+u*.9,x0,y0,w);vin(.35);
  const k2=1080/w,P=(x,y)=>[(x-x0)*k2,(y-y0)*k2];
  const J=[[742,283,34,50],[798,262,62,80],[798,338,64,70],[742,360,34,52],[800,415,66,78],[745,512,32,56],[805,512,64,72],[748,592,32,58],[806,598,68,74],[800,172,58,68]];
  J.forEach((j,i)=>{const e=pop(.55+i*.1,u);if(e<=0)return;const[x,y]=P(j[0]+j[2]/2,j[1]+j[3]/2),W=j[2]*k2*1.25*e,H=j[3]*k2*1.2*e;c.fillStyle=`rgba(255,214,0,${.38+.14*Math.sin(t*7+i*2)})`;c.strokeStyle='#ffd600';c.lineWidth=7;c.beginPath();c.roundRect(x-W/2,y-H/2,W,H,8);c.fill();c.stroke()});
  const[a,b]=P(690,905);escala(330,500,pop(.9,u),()=>tag('CASAS',0,0,58));escala(300,1290,pop(1.3,u),()=>{tag('TREM',0,0,58,'#fff')});
  const e2=pop(1.3,u);if(e2>0){c.strokeStyle='#fff';c.fillStyle='#fff';c.lineWidth=12;c.lineCap='round';c.beginPath();c.moveTo(360,1235);c.lineTo(440,1150);c.stroke()}
  const e1=pop(.9,u);if(e1>0){c.strokeStyle='#ffd600';c.lineWidth=12;c.lineCap='round';c.beginPath();c.moveTo(450,500);c.lineTo(520,500);c.stroke()}
  fl(A[1]);return}
 if(t<A[3]){const u=t-A[2];const sh=2*Math.sin(t*55);cenaC(1+u*.1,150,430,850);view(900-30*u,300+sh,690);c.drawImage(IM.A,0,0,2000,1333);tremA(1.4+u*.75);c.setTransform(1,0,0,1,0,0);
  // painel
  const y=1130;c.fillStyle='rgba(8,14,24,.93)';c.beginPath();c.roundRect(50,y,980,560,46);c.fill();c.strokeStyle='#ffd600';c.lineWidth=7;c.stroke();
  const nivel=(x,nome,f)=>{for(let i=0;i<9;i++){const on=i<5+Math.round(.5+.5*Math.sin(t*11+f))*1;const e=ss(.15+i*.05,.3+i*.05,u);c.globalAlpha=e;c.fillStyle=on?(i<4?'#3ddc7f':'#ffd600'):'#2a3446';c.beginPath();c.roundRect(x+120,y+405-i*41,90,31,8);c.fill()}c.globalAlpha=1;texto(nome,x+45,y+495,44,'#fff','center',0)};
  // icone trem
  escala(195,y+245,1+.02*Math.sin(t*30),()=>{c.fillStyle='#f2f5f7';c.strokeStyle='#000';c.lineWidth=6;c.beginPath();c.roundRect(-85,-120,170,215,[60,60,24,24]);c.fill();c.stroke();c.fillStyle='#15303a';c.beginPath();c.roundRect(-62,-85,124,80,20);c.fill();c.fillStyle='#2fae4e';c.fillRect(-85,20,170,24);c.fillStyle='#ffe680';for(const s of[-50,50]){c.beginPath();c.arc(s,68,13,0,7);c.fill()}c.fillStyle='#8f979e';c.fillRect(-40,97,80,46)});nivel(190,'TREM',0);
  // lava-loucas
  escala(655,y+245,1,()=>{c.rotate(.012*Math.sin(t*40));c.fillStyle='#eef2f5';c.strokeStyle='#000';c.lineWidth=6;c.beginPath();c.roundRect(-92,-120,184,250,18);c.fill();c.stroke();c.fillStyle='#b9c4cd';c.fillRect(-89,-117,178,40);c.fillStyle='#2d3a44';c.beginPath();c.arc(58,-97,11,0,7);c.fill();c.fillStyle='#4cc3ff';c.beginPath();c.roundRect(-70,-62,140,165,16);c.fill();c.save();c.beginPath();c.roundRect(-70,-62,140,165,16);c.clip();c.strokeStyle='#fff';c.lineWidth=7;for(const s of[-38,0,38]){c.beginPath();c.ellipse(s,35,13,42,0,0,7);c.stroke()}for(let i=0;i<34;i++){const p=(t*1.7+rnd(i))%1;c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(-70+140*rnd(i*3)+18*Math.sin(p*9+i),103-165*p,3+5*rnd(i*7),0,7);c.fill()}c.restore()});nivel(665,'LAVA-LOUÇAS',1.3);
  texto('=',500,y+235,120,'#ffd600','center',0);fl(A[2]);return}
 if(t<A[4]){const u=t-A[3],R=PT('morro')-A[3],W=PT('rio')-A[3];const z=1+.02*u;c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);vale(t,ss(R-.35,R+.15,u),ss(W-.35,W+.15,u));trilho(-20,1100,700);tremD(mix(-60,540,ss(0,1.2,u)),700,1.05,t,4);c.restore();
  escala(540,420,u<R-.3?pop(.2,u):0,()=>tag('POR QUE NÃO DESVIARAM?',0,0,56));escala(215,1190,pop(R,u),()=>tag('MORRO',0,0,66,'#3ddc7f'));escala(830,1380,pop(W,u),()=>tag('RIO',0,0,66,'#7dd3ff'));
  escala(540,1760,pop(W+.45,u),()=>tag('SÓ SOBRAVA ESSA FAIXA',0,0,54,'#fff'));const e=pop(W+.45,u);if(e>0){c.fillStyle='#ffd600';c.strokeStyle='#000';c.lineWidth=6;const y=1500+14*Math.sin(t*8);c.beginPath();c.moveTo(520,y+20);c.lineTo(470,y+90);c.lineTo(503,y+90);c.lineTo(503,y+170);c.lineTo(537,y+170);c.lineTo(537,y+90);c.lineTo(570,y+90);c.closePath();c.fill();c.stroke()}vin(.2);fl(A[3]);return}
 if(t<A[5]){const u=t-A[4];const z=1.25+.05*u;c.save();c.translate(510,1300);c.scale(z,z);c.translate(-510,-1300);vale(t,1,1);trilho(-20,1100,700);tremD(300+6*Math.sin(t*30)*Math.exp(-u*2),700,1.05,t,3);terreno(t,u);c.restore();escala(540,360,pop(.9,u),()=>tag('E AGORA?',0,0,76,'#ff3b30','#fff'));vin(.25);fl(A[4]);return}
 const F=A[6]-1.5;if(t<F){const u=t-A[5];obra(t,u);escala(540,1830,pop(.4,u),()=>tag('OBRA CONJUNTA, DESDE 2001',0,0,46));vin(.2);fl(A[5]);return}
 {const u=t-F+1.9,z=1+.025*u,w=760/z;const x0=1010+12*u,y0=mix(-0,0,0);const k=1080/w;c.setTransform(k,0,0,k,-x0*k,0);c.drawImage(IM.B,0,0,2000,1334);c.setTransform(1,0,0,1,0,0);vin(.3);
  const P=(x,y)=>[(x-x0)*k,y*k];const n=Math.min(19,19);const[xb,yb]=P(1215,1333),[xt,yt]=P(1215,270);const H=Math.min(1700,yb),hy=i=>mix(H,yt,i/19);
  c.fillStyle='#ffd600';for(let i=0;i<n;i++){c.globalAlpha=.9;const a=hy(i+1),b=hy(i);c.fillRect(70,a+5,46,b-a-10)}c.globalAlpha=1;
  escala(260,Math.max(300,hy(n)+20),1,()=>{tag(n+(n>1?' ANDARES':' ANDAR'),60,0,54)});
  const e=pop(1.9,u);if(e>0){const[xa,ya]=P(1290,905);c.strokeStyle='#ff2b2b';c.lineWidth=12;const r=(150+8*Math.sin(t*8))*e;c.beginPath();c.arc(xa,ya,r,0,7);c.stroke();}
  escala(640,1560,pop(2.1,u),()=>tag('ESTAÇÃO AQUI DENTRO',0,0,50,'#ff2b2b','#fff'));
  fl(F);return}
}
