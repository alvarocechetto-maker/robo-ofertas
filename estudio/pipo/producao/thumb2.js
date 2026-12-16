const L=require('./lib'),S=require('./scenes'),fs=require('fs');const o=L.createCanvas(1920,1080),c=o.getContext('2d'),b=L.createCanvas(1920,1080);S.s4.bg(b.getContext('2d'));
c.translate(960,540);c.scale(1.5,1.5);c.translate(-900,-610);c.drawImage(b,0,0);S.s4.draw(c,10.95);
const q=L.createCanvas(1280,720);q.getContext('2d').drawImage(o,0,0,1280,720);fs.writeFileSync('Pipo_capa_Poca_de_Lama.jpg',q.toBuffer('image/jpeg',92));
