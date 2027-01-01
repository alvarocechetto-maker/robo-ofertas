const K=document.getElementById('k');let c=K.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(a,b,t)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const rnd=n=>{const x=Math.sin(n*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const IM={};const load=(n,u)=>new Promise((r,j)=>{const i=new Image();i.onload=()=>{IM[n]=i;r()};i.onerror=()=>j(new Error(u));i.src=u});
const bgc={};async function quadroVideo(dir,k,n){k=((k%(2*n-2))+(2*n-2))%(2*n-2);if(k>=n)k=2*n-2-k;const key=dir+k;if(!bgc[key]){const i=new Image();i.src=`bg/${dir}/${String(k+1).padStart(3,'0')}.jpg`;await i.decode();bgc[key]=i;const ks=Object.keys(bgc);if(ks.length>12)delete bgc[ks[0]]}return bgc[key]}
const cover=(im,z=1,dx=0,dy=0)=>{const s=Math.max(1080/im.width,1920/im.height)*z;c.drawImage(im,540-im.width*s/2+dx,960-im.height*s/2+dy,im.width*s,im.height*s)};
const grad=(a)=>{const g=c.createLinearGradient(0,0,0,1920);a.forEach(([p,k])=>g.addColorStop(p,k));return g};
const vin=(f=.5)=>{const g=c.createRadialGradient(540,960,600,540,960,1200);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${f})`);c.fillStyle=g;c.fillRect(0,0,1080,1920)};
const texto=(s,x,y,tam,cor='#fff',al='center',bo=10)=>{c.font=`900 ${tam}px Mont`;c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';c.lineWidth=bo;c.strokeStyle='#000';if(bo)c.strokeText(s,x,y);c.fillStyle=cor;c.fillText(s,x,y)};
window.jpg=async t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';await quadro(t);return K.toDataURL('image/jpeg',.95).split(',')[1]};
