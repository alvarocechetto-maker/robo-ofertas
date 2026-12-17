# Monta jogo/index.html a partir de jogo/game.html + pecas de base.js. Uso: python3 jogo/montar.py [saida]
import base64,io,os,re,sys
from fontTools import subset
D=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(D)
src=open(B+'/base.js').read();L=src.split('\n')
def entre(a,b):
    i=src.index(a);return src[i:src.index(b,i)]
pre="let W=540;const H=960,FPS=30,DUR=31,INK='#1a1c2c';\n"+entre("const cl=","const CL=720")+"const CL=720;\n"
def wide(t):
    for a,b in (("for(let i=0;i<5;i++){const x=((i*190-cam*.06)%950+950)%950-150","const NC=Math.ceil((W+410)/190),PC=NC*190;for(let i=0;i<NC;i++){const x=((i*190-cam*.06)%PC+PC)%PC-150"),("i<b+6","i<b+Math.ceil(W/n)+4"),("circ(390,410,74","circ(W*.72,410,74"),("circ(390,410,92","circ(W*.72,410,92")):
        assert a in t,a;t=t.replace(a,b)
    return t
v=open(B+'/ep1/scene2.js').read();v=v[v.index("BGX=()=>{"):v.index("function lava")].replace("BGX=()=>{","const VULC=()=>{",1)
lib=wide(pre)+entre("function boulder","// ===== pecas do episodio 2")+v+"\n"+entre("function sea","function ripples")+entre("function fin(","// tubarao de lado")+entre("function shark","function giant")
o=subset.Options();o.flavor='woff';f=subset.load_font(B+'/Poppins-Bold.ttf',o);s=subset.Subsetter(o);s.populate(unicodes=list(range(32,127))+list(range(160,256))+[0x2014,0x2026]);s.subset(f);b=io.BytesIO();f.flavor='woff';f.save(b)
page=open(D+'/game.html').read().replace("/*FONT*/","@font-face{font-family:Pop;font-weight:700;src:url(data:font/woff;base64,"+base64.b64encode(b.getvalue()).decode()+")}").replace("/*LIB*/",lib)
if 'teste' not in sys.argv:page=re.sub(r'window\.__t=.*\n','',page)  # ganchos de teste so na versao de teste
out=sys.argv[1] if len(sys.argv)>1 else D+'/index.html';open(out,'w').write(page);print(out,len(page))
