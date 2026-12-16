const L=require('./lib'),S=require('./scenes'),fs=require('fs');const o=L.createCanvas(1920,1080),c=o.getContext('2d');S.m3.bg(c);S.m3.draw(c,16.9);
const q=L.createCanvas(1280,720);q.getContext('2d').drawImage(o,270,250,1400,787,0,0,1280,720);fs.writeFileSync('Pipo_capa_Supermercado.jpg',q.toBuffer('image/jpeg',92));
