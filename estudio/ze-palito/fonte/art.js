const tiles={};
function tile(city,sun){const k=(city?1:0)+'_'+(sun?1:0);if(tiles[k])return tiles[k];const o=document.createElement('canvas');o.width=W*2;o.height=H*2;const c=o.getContext('2d');c.scale(2,2);let s=city?13:4471;const R=()=>(s=(s*16807)%2147483647)/2147483647;
let g=c.createLinearGradient(0,0,0,GY);g.addColorStop(0,'#0c3518');g.addColorStop(.55,'#1f6230');g.addColorStop(1,'#2f7a3a');c.fillStyle=g;c.fillRect(0,0,W,GY);
c.fillStyle='rgba(255,240,170,.07)';for(let k=0;k<4;k++){const x=R()*W;c.beginPath();c.moveTo(x,0);c.lineTo(x+40,0);c.lineTo(x+140,GY);c.lineTo(x+60,GY);c.fill()}
if(city){c.fillStyle='#5b7fa8';c.fillRect(0,0,150,GY);c.fillStyle='#2c3a4d';[[0,70,40],[42,40,34],[78,95,30],[110,60,36]].forEach(([x,y,w])=>c.fillRect(x,y,w,GY-y));c.fillStyle='#ffd23f';for(let k=0;k<16;k++)c.fillRect(6+(k%4)*34+(k>7?6:0),80+(k>>2)*34,7,8);c.fillStyle='#555';c.fillRect(0,GY-6,150,6)}
c.fillStyle='#174d25';for(let k=0;k<9;k++){c.fillRect(R()*W,50,8+R()*8,GY-50)}
const lv=(x,y,r,cols)=>{for(let k=0;k<7;k++){const a=k/7*6.28+R()*.5,d=r*.55*R();c.fillStyle=cols[k%cols.length];c.beginPath();c.ellipse(x+Math.cos(a)*d,y+Math.sin(a)*d*.6,r*.55,r*.3,a,0,7);c.fill()}};
for(let k=0;k<14;k++)lv(R()*W,90+R()*80,34,['#1a5a2a','#1f6630']);
for(const x of[190,350,520]){const gg=c.createLinearGradient(x-12,0,x+12,0);gg.addColorStop(0,'#3e2610');gg.addColorStop(.45,'#7a5228');gg.addColorStop(1,'#3a230e');c.fillStyle=gg;c.fillRect(x-11,30,22,GY-30)}
for(let x=-30;x<W+40;x+=36)lv(x+R()*16,34+R()*22,40,['#256f2e','#2f7f35','#1f5f28']);
for(let x=-20;x<W+40;x+=48)lv(x+R()*20,12+R()*16,32,['#3b9a42','#4cae4c','#348c3b']);
g=c.createLinearGradient(0,GY,0,H);g.addColorStop(0,'#d1aa55');g.addColorStop(.18,'#a87a38');g.addColorStop(1,'#4a3016');c.fillStyle=g;c.fillRect(0,GY,W,H-GY);
c.fillStyle='#2e1d0b';c.fillRect(0,GY+54,W,30);c.fillStyle='#6b4a22';for(let k=0;k<26;k++){c.beginPath();c.ellipse(R()*W,GY+10+R()*40,2+R()*4,1.5+R()*2,0,0,7);c.fill()}
c.fillStyle='#3f8a2c';c.fillRect(0,GY-4,W,6);c.fillStyle='#5fae3a';for(let x=0;x<W;x+=5){const h=3+R()*7;c.beginPath();c.moveTo(x,GY);c.lineTo(x+2,GY-4-h);c.lineTo(x+4,GY);c.fill()}
if(sun){const sg=c.createLinearGradient(0,0,0,H);sg.addColorStop(0,'rgba(255,140,40,.35)');sg.addColorStop(1,'rgba(120,40,80,.25)');c.fillStyle=sg;c.fillRect(0,0,W,H)}
return tiles[k]=o}
// ---------- desenhos ----------
function ze(x,y,s,face,rot=0){ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.lineWidth=4;ctx.lineCap='round';ctx.strokeStyle='#121212';const sw=Math.sin(ph);
if(s==='air'||s==='hang'){line(0,-22,-9,-6);line(0,-22,11,-10)}else if(s==='walk'){line(0,-22,sw*11,0);line(0,-22,-sw*11,0)}else{line(0,-22,-5,0);line(0,-22,5,0)}
line(0,-22,0,-44);
if(s==='hang'){line(0,-41,-3,-66);line(0,-41,3,-66)}else if(s==='air'||s==='yay'){line(0,-41,-12,-56);line(0,-41,12,-56)}else if(s==='walk'){line(0,-41,-sw*10,-26);line(0,-41,sw*10,-26)}else{line(0,-41,-7,-27);line(0,-41,7,-27)}
ctx.fillStyle='#fff';ctx.lineWidth=3;ctx.beginPath();ctx.arc(0,-53,9,0,7);ctx.fill();ctx.stroke();
ctx.fillStyle='#121212';ctx.beginPath();ctx.arc(-1,-55,1.6,0,7);ctx.arc(5,-55,1.6,0,7);ctx.fill();
ctx.lineWidth=1.6;ctx.beginPath();if(face==='o')ctx.arc(2,-49,2,0,7);else ctx.arc(2,-51,3.5,.3,2.8);ctx.stroke();
ell(-4,-49,2.2,1.3,'rgba(255,120,120,.5)');ell(8,-49,2.2,1.3,'rgba(255,120,120,.5)');
ctx.fillStyle='#c58a3a';ctx.strokeStyle='#5a3a1c';ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(0,-60,13,3,0,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.moveTo(-7,-60);ctx.quadraticCurveTo(0,-74,7,-60);ctx.fill();ctx.stroke();ctx.fillStyle='#7a2e1e';ctx.fillRect(-7,-63,14,2.5);
ctx.restore()}
function logD(x,rot){ctx.save();ctx.translate(x,GY-11);ell(0,11,15,3,'rgba(0,0,0,.3)');const g=ctx.createRadialGradient(-4,-4,2,0,0,15);g.addColorStop(0,'#b07a40');g.addColorStop(1,'#5a3416');ctx.fillStyle=g;ctx.strokeStyle='#2e1a08';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(0,0,15,11,0,0,7);ctx.fill();ctx.stroke();ctx.rotate(rot);ctx.strokeStyle='#e0b27a';ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(0,0,8,6,0,0,7);ctx.stroke();ctx.beginPath();ctx.ellipse(0,0,3.5,2.5,0,0,7);ctx.stroke();ctx.restore()}
function starD(x,y,s=1){ctx.save();ctx.translate(x,y);ctx.rotate(Math.sin(T*3+x)*.2);ctx.scale(s,s);ctx.fillStyle='#ffd23f';ctx.strokeStyle='#b8901a';ctx.lineWidth=1.5;ctx.beginPath();for(let k=0;k<10;k++){const r=k%2?4.5:11,a=-Math.PI/2+k*Math.PI/5;ctx.lineTo(Math.cos(a)*r,Math.sin(a)*r)}ctx.closePath();ctx.fill();ctx.stroke();ell(-2,-2,1.3,1.3,'#5a3a1c');ell(3,-2,1.3,1.3,'#5a3a1c');ctx.restore()}
function chestD(x,open,big){ctx.save();ctx.translate(x,GY);const s=big?1.6:1;ctx.scale(s,s);if(open>0){const gl=ctx.createRadialGradient(0,-18,2,0,-18,50);gl.addColorStop(0,'rgba(255,230,120,.7)');gl.addColorStop(1,'rgba(255,230,120,0)');ctx.fillStyle=gl;ctx.beginPath();ctx.arc(0,-18,50,0,7);ctx.fill()}
ctx.fillStyle='#8a5a2a';ctx.strokeStyle='#3a220c';ctx.lineWidth=2;ctx.fillRect(-18,-22,36,22);ctx.strokeRect(-18,-22,36,22);
ctx.save();ctx.translate(-18,-22);ctx.rotate(-Math.min(1,open)*1.2);ctx.fillStyle='#a8743c';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(4,-10);ctx.lineTo(32,-10);ctx.lineTo(36,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
ctx.fillStyle='#ffcc2e';ctx.fillRect(-3,-16,6,7);if(open>0){ell(0,-24,10,4,'#ffcc2e')}ctx.restore()}
function crocD(x){const y=GY;ell(x,y+4,40,5,'rgba(0,30,60,.35)');ctx.fillStyle='#2a6b2e';ctx.beginPath();ctx.moveTo(x+30,y-2);ctx.quadraticCurveTo(x+48,y-4,x+56,y+2);ctx.quadraticCurveTo(x+44,y+4,x+30,y+4);ctx.fill();
const g=ctx.createLinearGradient(0,y-12,0,y+5);g.addColorStop(0,'#4fa34f');g.addColorStop(1,'#1f5a24');ctx.fillStyle=g;ctx.strokeStyle='#123d17';ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(x-34,y-9,68,14,7);ctx.fill();ctx.stroke();
ctx.fillStyle='#9be07a';ctx.beginPath();ctx.roundRect(x-20,y-12,44,4,2);ctx.fill();ell(x-26,y-9,7,6,'#4fa34f');ctx.strokeStyle='#123d17';line(x-30,y-10,x-22,y-10);
ctx.fillStyle='#fff';ctx.font='bold 11px system-ui';ctx.textAlign='center';const z=(T*1.2+x*.01)%1;ctx.globalAlpha=1-z;ctx.fillText('z',x-30-z*6,y-20-z*14);ctx.globalAlpha=1}
function snakeD(x){const y=GY;ell(x,y+2,18,3,'rgba(0,0,0,.3)');ctx.fillStyle='#e0a020';ctx.strokeStyle='#6a4a08';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y-6,16,7,0,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(x,y-13,10,5,0,0,7);ctx.fill();ctx.stroke();const b=Math.sin(T*4)*2;ell(x-10,y-20+b,6,5,'#e0a020');ell(x-12,y-21+b,1.3,1.3,'#111');ctx.strokeStyle='#c0392b';ctx.lineWidth=1.2;const f=Math.sin(T*14)>0?4:1;line(x-16,y-19+b,x-16-f,y-18+b)}
function monkeyD(x){ctx.save();ctx.translate(0,34);ctx.fillStyle='#5a3a1c';ctx.fillRect(x-40,40,80,7);const b=Math.abs(Math.sin(T*5))*3;ell(x,30-b,13,11,'#5a3410');ell(x,32-b,8,6,'#e6c08a');ell(x-9,20-b,4,4,'#5a3410');ell(x+9,20-b,4,4,'#5a3410');ell(x,22-b,9,8,'#5a3410');ell(x,24-b,6,5,'#e6c08a');ell(x-2,23-b,1.2,1.2,'#111');ell(x+2,23-b,1.2,1.2,'#111');ctx.strokeStyle='#111';ctx.lineWidth=1;ctx.beginPath();ctx.arc(x,25.5-b,2,.2,2.9);ctx.stroke();ctx.restore()}