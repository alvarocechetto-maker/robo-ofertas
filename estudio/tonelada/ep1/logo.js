function mk(w,h){cv=createCanvas(w,h);c=cv.getContext('2d')}
function rays(x,y,R,a,b,n=24){c.fillStyle=a;c.fillRect(x-R,y-R,2*R,2*R);c.fillStyle=b;for(let i=0;i<n;i+=2){c.beginPath();c.moveTo(x,y);c.arc(x,y,R*1.5,i/n*6.2832,(i+1)/n*6.2832);c.fill()}}
function word(x,y,s,k=1){at(x,y,()=>{const L=[...'TONELADA'];c.font=s+'px Pop';c.textAlign='left';let tot=0;const ws=L.map(l=>{const w=c.measureText(l).width*.97;tot+=w;return w});const draw=(st,w,fi,dy=0)=>{let X=-tot/2;L.forEach((l,i)=>{const u=(X+ws[i]/2)/(tot/2),sc=1.0+.2*(1-Math.abs(u));c.save();c.translate(X+ws[i]/2,dy);c.scale(1,sc);c.lineJoin='round';if(st){c.strokeStyle=st;c.lineWidth=w;c.strokeText(l,-ws[i]/2,0)}if(fi){c.fillStyle=fi;c.fillText(l,-ws[i]/2,0)}c.restore();X+=ws[i]})};draw(INK,s*.3,INK,s*.07);draw(INK,s*.3,INK);draw('#fff',s*.11,'#fff');draw(null,0,'#e63946');
 c.save();c.beginPath();c.rect(-tot,-s*2,tot*2,s*1.62);c.clip();draw(null,0,'#ff5a4e');c.restore()},k)}
const lift={m:'bravo',lh:[-64,-236],rh:[64,-236],lb:-1,rb:1,flex:1,heady:34,st:46};
function liftHero(x,y,k){at(x,y,()=>{truck(0,(-104-236+36)*1,0,.4,1,true,1.05,0,false);hero(0,0,1,lift,1)},k)}
// perfil 800x800: rosto
mk(800,800);rays(400,430,800,'#ffd43b','#ffb92e');at(400,1640,()=>hero(0,0,1,{m:'bravo',lh:[-112,-190],rh:[112,-190],lb:-1,rb:1,flex:1},1),3.95);fs.writeFileSync('tonelada_foto_perfil.png',cv.toBuffer('image/png'));
// logo transparente 1600x1400
mk(1600,1400);liftHero(800,1085,1.98);word(800,1270,235);fs.writeFileSync('tonelada_logo.png',cv.toBuffer('image/png'));
// capa 2560x1440 (area segura 1546x423 no centro)
mk(2560,1440);{const s=2560/1080;c.save();c.scale(s,s);c.translate(0,-330);
 const g=(y,h,f)=>{c.fillStyle=f;c.fillRect(-10,y,1100,h)};g(300,700,'#ffb36b');g(300,150,'#f77f5e');g(450,110,'#ff9a62');circ(820,600,66,'#fff0b0',null);circ(820,600,84,'rgba(255,240,176,.35)',null);
 for(const[yy,col,n,o]of[[690,'#c9607a',210,40],[750,'#8c4370',180,0]])for(let i=-1;i<7;i++){const x=i*n-o,h=90+rnd(i+n)*90;poly([[x-60,1000],[x-10,yy-h*.6],[x+28,yy-h],[x+n*.45,yy-h*.94],[x+n*.62,yy-h*.45],[x+n+60,1000]],col,null)}
 poly([[-20,752],[300,752],[286,800],[300,860],[280,1000],[-20,1000]],'#a24a3d');poly([[800,752],[1100,752],[1100,1000],[826,1000],[812,860],[824,800]],'#a24a3d');c.fillStyle='#6b6f86';c.fillRect(-20,752,320,14);c.fillRect(800,752,320,14);line([[-20,752],[300,752]],5);line([[800,752],[1100,752]],5);
 for(let i=0;i<5;i++)at(330+i*22,775+i*i*9,()=>box(-16,-6,32,12,3,'#b9773f',INK,3),1,i*.5);
 at(345,700,()=>truck(0,0,-.13,1,1,true,.52));
 for(let i=0;i<7;i++)puff(236-i*16,714+i*5,7+i*2,.7-i*.08);
 for(const[x,y]of[[880,752],[925,752],[970,752]])duck(x,y,.5,x);
 hero(790+62,752,.0001,lift,1);
 c.restore();word(1560,700,150);c.font='44px Pop';c.textAlign='center';txt('O caminhoneiro mais forte do mundo',1560,800,42,'#fff',INK,14)}
fs.writeFileSync('tonelada_capa_youtube.png',cv.toBuffer('image/png'));
mk(1700,620);c.fillStyle='#cfd5e3';c.fillRect(0,0,1700,620);const {loadImage}=require('@napi-rs/canvas');(async()=>{let i=await loadImage('tonelada_foto_perfil.png');c.save();c.beginPath();c.arc(150,150,130,0,7);c.clip();c.drawImage(i,20,20,260,260);c.restore();c.drawImage(i,110,330,80,80);i=await loadImage('tonelada_logo.png');c.drawImage(i,290,40,600,525);i=await loadImage('tonelada_capa_youtube.png');c.drawImage(i,900,60,780,439);c.strokeStyle='red';c.lineWidth=2;c.strokeRect(900+(2560-1546)/2*780/2560,60+(1440-423)/2*780/2560,1546*780/2560,423*780/2560);fs.writeFileSync('logos.jpg',cv.toBuffer('image/jpeg',88))})();
