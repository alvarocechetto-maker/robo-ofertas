s=open('anim.cjs').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("DUR=21","DUR=+(process.env.DUR||21)")
r("function sky(cam){c.fillStyle='#ffb36b'","let PAL=['#ffb36b','#ff9a62','#f77f5e','#c9607a','#8c4370','#ffe3c4'],BGX=null;\nfunction sky(cam){c.fillStyle=PAL[0]")
r("c.fillStyle='#ff9a62';c.fillRect(-250","c.fillStyle=PAL[1];c.fillRect(-250");r("c.fillStyle='#f77f5e';c.fillRect(-250","c.fillStyle=PAL[2];c.fillRect(-250")
r(" circ(390,410,74,'#fff0b0',null);circ(390,410,92,'rgba(255,240,176,.35)',null);"," if(BGX)BGX();else{circ(390,410,74,'#fff0b0',null);circ(390,410,92,'rgba(255,240,176,.35)',null)}")
r("c.fillStyle='#ffe3c4';c.beginPath()","c.fillStyle=PAL[5];c.beginPath()")
r("600,'#c9607a',250","600,PAL[3],250");r("670,'#8c4370',210","670,PAL[4],210")
# nome no bau
r("at(-82,-146,()=>{txt('FRÁGIL',0,14,38,'#e63946',null)});","at(-82,-146,()=>{txt('FRÁGIL',0,14,38,'#e63946',null);txt('TONELADA TRANSPORTES',0,90,16,INK,null)});")
# pes que levantam, cabeca baixa
r("[fx,-16]],46,INK)","[fx,-16-L(s)]],46,INK)");r("[fx,-16]],36,'#31528f')","[fx,-16-L(s)]],36,'#31528f')")
r("box(fx-24+s*6,-24,48","box(fx-24+s*6,-24-L(s),48");r("box(fx-24+s*6,-7,48","box(fx-24+s*6,-7-L(s),48")
r("const st=o.st||34,","const L=s=>s<0?(o.lf||0):(o.rf||0),st=o.st||34,")
r("at((o.headx||0),-204+br,","at((o.headx||0),-204+br+(o.heady||0),")
r("const P(","const P(") if 0 else None
i=s.index("const B0=700");j=s.index("function frame(T)");k=s.index("(async()=>")
lib,br,fr,main=s[:i],s[i:j],s[j:k],s[k:]
# ep1: remapeia o tempo (trecho do puxao 2x mais rapido) 
tm="const MAP=[[0,0],[8.9,8.9],[9.4,9.3],[10.4,10.2],[11.5,12.4],[18.9,19.8]];const warp=t=>{for(let i=1;i<MAP.length;i++)if(t<=MAP[i][0]){const a=MAP[i-1],b=MAP[i];return a[1]+(t-a[0])/(b[0]-a[0])*(b[1]-a[1])}return 19.8};\n"
fr1=fr.replace("function frame(T){","function frame(T0){const T=warp(T0);").replace("bar(T);","bar(T0);")
open('ep1.cjs','w').write(lib+br+tm+fr1+main)
open('ep2.cjs','w').write(lib+open('scene2.js').read()+main)
