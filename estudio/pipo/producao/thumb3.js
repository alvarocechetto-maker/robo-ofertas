const L=require('./lib'),S=require('./scenes'),fs=require('fs');const o=L.createCanvas(1920,1080),c=o.getContext('2d');S.r3.bg(c);S.r3.draw(c,29.4);
const q=L.createCanvas(1280,720);q.getContext('2d').drawImage(o,320,90,1440,810,0,0,1280,720);fs.writeFileSync('Pipo_capa_Arco_Iris.jpg',q.toBuffer('image/jpeg',92));
