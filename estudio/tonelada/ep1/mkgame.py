import base64,io
from fontTools import subset
src=open('long.cjs').read()
lib=src[src.index("const W=540"):src.index("const B0=700")]
import re
def fn(name,txt):
    i=txt.index("function "+name);j=txt.index("\nfunction",i+5) if "\nfunction" in txt[i+5:] else len(txt)
    return txt[i:j]
ex=open('extra.js').read();s2=open('scene2.js').read()
boulder=fn("boulder",ex);lava=fn("lava",s2)
vulc=s2[s2.index("BGX=()=>{"):s2.index("function lava")].replace("BGX=()=>{","const VULC=()=>{")
pre=lib.replace("const cv=createCanvas(W*2,H*2),c=cv.getContext('2d');c.scale(2,2);","")
assert "createCanvas" not in pre
sh=open('scene_sh.js').read();pe=lambda n:fn(n,sh).split("\n//")[0]
TUB=pe('sea')+"\n"+pe('fin')+"\n"+pe('shark')+"\n"
def wide(t):
    for a,b in (("const W=540,H=960","let W=540;const H=960"),("for(let i=0;i<5;i++){const x=((i*190-cam*.06)%950+950)%950-150","const NC=Math.ceil((W+410)/190),PC=NC*190;for(let i=0;i<NC;i++){const x=((i*190-cam*.06)%PC+PC)%PC-150"),("i<b+6","i<b+Math.ceil(W/n)+4"),("circ(390,410,74","circ(W*.72,410,74"),("circ(390,410,92","circ(W*.72,410,92")):
        assert a in t,a;t=t.replace(a,b)
    return t
# --- logos (node)
art="const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');GlobalFonts.registerFromPath('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','Pop');let cv,c;\n"+pre+open('logo.js').read()
open('logo.cjs','w').write(art)
o=subset.Options();o.flavor='woff';f=subset.load_font('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',o);sb=subset.Subsetter(o);sb.populate(unicodes=list(range(32,127))+list(range(160,256))+[0x2014,0x2026]);sb.subset(f);b=io.BytesIO();f.flavor='woff';f.save(b)
page=open('game.html').read().replace("/*FONT*/","@font-face{font-family:Pop;font-weight:700;src:url(data:font/woff;base64,"+base64.b64encode(b.getvalue()).decode()+")}").replace("/*LIB*/",wide(pre)+boulder+"\nlet TT=0;\n"+lava+"\n"+vulc+"\n"+TUB)
import os;os.makedirs('jogo',exist_ok=True);open('jogo/index.html','w').write(page);print(len(page))
