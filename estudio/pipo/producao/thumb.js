const L=require('./lib'),S=require('./scenes'),fs=require('fs');const o=L.createCanvas(1920,1080),c=o.getContext('2d');S.s2.bg(c);
L.glow(c,1000,560,900,[255,255,255],.85);c.fillStyle=L.lg(c,0,900,0,1080,0,'#ffd6a3',1,'#e0a062');c.fillRect(0,900,1920,180);
const F=[['banana',330,330,2.5,-.3],['orange',300,790,2.2,.1],['strawberry',1620,330,2.6,.3],['blueberry',1660,800,2.8,.1],['blueberry',560,560,1.5,0],['strawberry',1400,170,1.3,-.4]];for(const[f,x,y,s,r]of F){L.shadow(c,x,y+75*s,80*s,14*s,.2);L.fruit[f](c,x,y,s,r)}
for(let i=0;i<12;i++)L.soap(c,L.rnd(i)*1900,L.rnd(i+9)*900,25+45*L.rnd(i+3),L.hsv(i*.15,.6,1));
L.pipo(c,{x:980,y:1035,s:2.5,t:1.9,col:u=>L.hsv(u*.88,.72,1),eye:'wide',mouth:'big',open:.75,aL:.85,aR:.85,blink:false});
const q=L.createCanvas(1280,720);q.getContext('2d').drawImage(o,0,0,1280,720);fs.writeFileSync('Pipo_capa.jpg',q.toBuffer('image/jpeg',92));
