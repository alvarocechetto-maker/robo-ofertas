let T,DUR;
window.pronto=(async()=>{const j=await(await fetch('trem.json')).json();T=j.tempos.map(x=>x[0]);DUR=j.duracao;await Promise.all([load('A','A_bg.jpg'),load('At','A_t.png'),load('C','C_bg.jpg'),load('Ct','C_t.png'),load('B','B.jpg'),document.fonts.load('900 50px Mont')]);const F=(k,f)=>{const i=IM[k],o=document.createElement('canvas');o.width=i.width;o.height=i.height;const q=o.getContext('2d');q.filter=f;q.drawImage(i,0,0);IM[k]=o};F('C','saturate(1.2) contrast(1.07)');F('Ct','saturate(1.2) contrast(1.07)');F('A','saturate(1.15) contrast(1.05)');F('At','saturate(1.15) contrast(1.05)');F('B','saturate(1.25) contrast(1.08)')})();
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
async function quadro(t){
 const fl=(a,d=.14)=>{if(t>=a&&t<a+d){c.fillStyle=`rgba(255,255,255,${.4*(1-(t-a)/d)})`;c.fillRect(0,0,1080,1920)}};
 const A=T.map(x=>x-.08);
 if(t<A[1])return gancho(V*t,ss(0,4,t));
 if(t>=A[5])return (()=>{const r=DUR-t;return gancho(-(V*r-.028*r*r),0)})();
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
 if(t<A[4]){const u=t-A[3];c.fillStyle=grad([[0,'#123247'],[.43,'#1f5573'],[.431,'#3a1414'],[1,'#1c0808']]);c.fillRect(0,0,1080,1920);
  const v=620,a=u*v/250;
  // borracha em cima
  c.fillStyle='#aab0b3';c.fillRect(0,690,1080,120);c.fillStyle='#8b9194';for(let i=-1;i<8;i++)c.fillRect(((i*220-u*v)%1540+1540)%1540-220,690,10,120);c.fillStyle='#c9ced0';c.fillRect(0,690,1080,14);
  for(let i=0;i<14;i++){const p=(u*1.6+i/14)%1;c.strokeStyle=`rgba(255,255,255,${.16*(1-p)})`;c.lineWidth=5;c.beginPath();const y=260+i*30;c.moveTo(1080-p*1500,y);c.lineTo(1080-p*1500+190,y);c.stroke()}
  roda(540,452,242,a,0);c.fillStyle='#15171b';c.beginPath();c.ellipse(540,690,92,10,0,0,7);c.fill();
  escala(540,1180-1180+765,pop(.25,u),()=>tag('PNEU DE BORRACHA',0,0,50,'#3ddc7f'));
  // ferro embaixo
  const ry=1650;c.fillStyle='#737b82';c.fillRect(0,ry,1080,34);c.fillStyle='#d5dbe0';c.fillRect(0,ry,1080,10);c.fillStyle='#4a5157';c.fillRect(0,ry+34,1080,60);for(let i=-1;i<8;i++){c.fillStyle='#4b3424';c.fillRect(((i*220-u*v)%1540+1540)%1540-220,ry+94,130,60)}
  const b=ss(.5,1.1,u);roda(540+5*Math.sin(t*80),ry-218+4*Math.cos(t*95),215,a*1.15,1);
  for(let i=0;i<80;i++){const p=(t*2.4+rnd(i))%1,an=-.15-rnd(i*3)*.9,d=90+560*rnd(i*5);const x=560+Math.cos(an)*d*p*1.3,y=ry-4+Math.sin(an)*d*p+230*p*p;c.strokeStyle=['#fff3b0','#ffb300','#ff7a00'][i%3];c.globalAlpha=1-p;c.lineWidth=5;c.beginPath();c.moveTo(x,y);c.lineTo(x-26,y+10);c.stroke()}c.globalAlpha=1;
  for(const s of[-1,1])for(let i=0;i<3;i++){const p=(t*2.2+i/3)%1,X=540+s*(270+190*p);c.strokeStyle=`rgba(255,80,60,${1-p})`;c.lineWidth=14;c.beginPath();for(let q=-4;q<=4;q++)c.lineTo(X+(q%2?22:-10)*s,ry-218+q*34);c.stroke()}
  escala(540,1195,pop(1.5,u),()=>{tag('RODA DE FERRO',0,0,46,'#fff','#000')});
  const e=pop(1.9,u);if(e>0){c.strokeStyle='#ff2b2b';c.lineWidth=34;c.lineCap='round';const r=170*e;c.globalAlpha=.9;c.beginPath();c.moveTo(540-r,ry-218-r);c.lineTo(540+r,ry-218+r);c.moveTo(540+r,ry-218-r);c.lineTo(540-r,ry-218+r);c.stroke();c.globalAlpha=1}
  vin(.3);fl(A[3]);return}
 {const u=t-A[4],z=1+.025*u,w=760/z;const x0=1010+12*u,y0=mix(-0,0,0);const k=1080/w;c.setTransform(k,0,0,k,-x0*k,0);c.drawImage(IM.B,0,0,2000,1334);c.setTransform(1,0,0,1,0,0);vin(.3);
  const P=(x,y)=>[(x-x0)*k,y*k];const n=Math.min(19,Math.floor(1+18*ss(.15,1.7,u)));const[xb,yb]=P(1215,1333),[xt,yt]=P(1215,270);const H=Math.min(1700,yb),hy=i=>mix(H,yt,i/19);
  c.fillStyle='#ffd600';for(let i=0;i<n;i++){c.globalAlpha=.9;const a=hy(i+1),b=hy(i);c.fillRect(70,a+5,46,b-a-10)}c.globalAlpha=1;
  escala(260,Math.max(300,hy(n)+20),1,()=>{tag(n+(n>1?' ANDARES':' ANDAR'),60,0,54)});
  const e=pop(1.9,u);if(e>0){const[xa,ya]=P(1290,905);c.strokeStyle='#ff2b2b';c.lineWidth=12;const r=(150+8*Math.sin(t*8))*e;c.beginPath();c.arc(xa,ya,r,0,7);c.stroke();}
  escala(640,1560,pop(2.1,u),()=>tag('ESTAÇÃO AQUI DENTRO',0,0,50,'#ff2b2b','#fff'));
  fl(A[4]);return}
}
