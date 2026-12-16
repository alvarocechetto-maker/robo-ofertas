const L=require('./lib'),S=require('./scenes'),fs=require('fs');const{tree,star,orn,fly,tinsel}=S._e5;const o=L.createCanvas(1920,1080),c=o.getContext('2d');
c.fillStyle=L.rg(c,800,480,80,960,540,1200,0,'#ff8a7a',.55,'#e0455f',1,'#b02a50');c.fillRect(0,0,1920,1080);for(let i=0;i<26;i++)L.ell(c,L.rnd(i)*1920,L.rnd(i+9)*900,6+12*L.rnd(i+3),6+12*L.rnd(i+3),'rgba(255,240,200,.35)');
L.ell(c,960,1120,1300,190,'#fff3e6');tree(c,1500,1010,1.08,1.3,{tin:1,lit:1,st:1});
const x=760,y=1030,s=2.45;L.pipo(c,{x,y,s,t:1.9,eye:'wide',mouth:'big',open:.7,aL:.9,aR:.9,lx:.15,ly:-.1,blink:false});
const p=[];for(const[r,yy,w]of[[0,40,150],[1,232,98]])for(let i=0;i<34;i++){const u=i/33;p.push([x-w*s+2*w*s*u,y-yy*s+(40*Math.sin(u*Math.PI)-18*u)*1.6])}tinsel(c,p,40,[255,200,70],0);
[[-.62,-38,[240,70,90]],[.05,-16,[90,150,250]],[.66,-36,[255,110,170]],[-.46,-236,[190,110,240]],[.5,-234,[255,130,60]]].forEach(([a,b,k])=>orn(c,x+a*150*s,y+b*s,46,k,a*.2));
star(c,x+6,y-302*s-62,128,-.1,1);fly(c,235,330,1.9,.5,{lit:1,eye:'happy',mouth:'laugh',hat:1});
const q=L.createCanvas(1280,720);q.getContext('2d').drawImage(o,0,0,1280,720);fs.writeFileSync('../capas/Pipo_capa_Natal.jpg',q.toBuffer('image/jpeg',92));
