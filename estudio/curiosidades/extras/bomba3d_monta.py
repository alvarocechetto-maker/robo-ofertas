"""Junta os quadros 3D de bomba3d.py com fundo de posto à noite, etiquetas, legenda, voz e som.
python bomba3d_monta.py <pasta dos quadros> [saida.mp4]      |  prévia: python bomba3d_monta.py <pasta> --previa=saida.png"""
import sys,json,math,subprocess,bisect,wave
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/"estudio")]
import render_short as rs
SL="2027-01-04-furinho-da-bomba-v2";C=R/"estudio/curiosidades";W,H=1080,1920;sin,cos,pi=math.sin,math.cos,math.pi
r=json.loads((C/"roteiros"/f"{SL}.json").read_text());m=json.loads((C/"saida"/f"{SL}.json").read_text());r["marca"]=""
L=[tuple(x) for x in m["tempos"]];D=m["duracao"];INI=[a for a,b in L];T=INI+[D]
pal=[{"text":w,"start":s,"frase":bisect.bisect_right(INI,s+.01)-1} for w,s in m["palavras"]]
acha=lambda w,f:next(p["start"] for p in pal if p["frase"]==f and rs.norm(p["text"]).startswith(w))
TAPA,CL=acha("tapa",3),acha("clique",3);VAC,MEM,GAT=acha("vacuo",4) if any(rs.norm(p["text"]).startswith("vacuo") for p in pal) else acha("vácuo",4),acha("membrana",4),acha("gatilho",4)
AM,ESC,VM,BR,AR,RX,AZ=(255,201,60),(10,22,40),(232,42,34),(255,255,255),(127,227,255),(176,108,255),(30,136,199)
def ease(t,a,b): x=max(0,min(1,(t-a)/max(b-a,1e-6)));return x*x*(3-2*x)
def mola(t,d=.35): x=max(0,min(1,t/d))-1;return max(0,1+2.2*x**3+1.2*x**2)
# fundo: posto à noite, desfocado
def _fundo():
    y=np.linspace(0,1,H)[:,None,None];x=np.linspace(-1,1,W)[None,:,None];a=np.array([20,34,62.]);b=np.array([7,12,26.]);g=a*(1-y)+b*y;g=g*(1.15-.45*np.abs(x));return Image.fromarray(np.clip(np.broadcast_to(g,(H,W,3)),0,255).astype(np.uint8))
FUN=_fundo();_r=np.random.default_rng(4)
def _disco(rd,k,a):
    im=Image.new("L",(rd*2+40,)*2,0);d=ImageDraw.Draw(im);d.ellipse((20,20,20+2*rd,20+2*rd),fill=int(a*.72),outline=int(a),width=5);im=im.filter(ImageFilter.GaussianBlur(5));z=Image.new("RGBA",im.size,(*k,0));z.putalpha(im);return z
CORES=[(255,196,110),(255,150,70),(120,200,255),(255,236,200),(255,90,80),(90,230,190)]
BOK=[(_disco(int(_r.uniform(26,92)),CORES[i%6],_r.uniform(34,96)),_r.uniform(-60,W+60),(_r.uniform(120,980) if i%4 else _r.uniform(980,1750)),_r.uniform(.4,1.3),_r.uniform(0,6)) for i in range(34)]
def fundo(t):
    im=FUN.copy()
    for z,x,y,v,f in BOK: im.paste(z,(int(x-z.width/2+12*v*sin(t*.5+f)-9*v*t),int(y-z.height/2)),z)
    return im
yy,xx=np.mgrid[0:H,0:W];VIN=(1-.30*np.clip(np.hypot((xx-540)/820,(yy-900)/1250)-.50,0,1)).astype(np.float32)[...,None]
# etiquetas em alta (2x) com sombra
@lru_cache(None)
def pilula(s,k,tk,tam,n=""):
    f=rs.font(tam*2,b"Black");d=ImageDraw.Draw(Image.new("L",(8,8)));w=int(d.textlength(s,font=f));h=int(tam*3.7);e=int(h*.86) if n else 0;G=40
    im=Image.new("RGBA",(w+tam*3+e+2*G,h+2*G),(0,0,0,0));so=Image.new("RGBA",im.size,(0,0,0,0));ImageDraw.Draw(so).rounded_rectangle((G,G+12,im.width-G,G+h+12),h/2,fill=(0,0,0,150));im=so.filter(ImageFilter.GaussianBlur(14));d=ImageDraw.Draw(im);d.rounded_rectangle((G,G,im.width-G,G+h),h/2,fill=k)
    if n: d.ellipse((G+h*.11,G+h*.11,G+h*.89,G+h*.89),fill=tk);d.text((G+h/2,G+h/2),n,font=f,fill=k,anchor="mm")
    d.text((im.width/2+e*.42,G+h/2),s,font=f,fill=tk,anchor="mm");return im
def cola(im,z,x,y,p,rot=0):
    if p<=.02: return
    q=z.resize((max(1,int(z.width*p/2)),max(1,int(z.height*p/2))),Image.LANCZOS)
    if rot: q=q.rotate(rot,expand=True,resample=Image.BICUBIC)
    x=min(max(x,q.width/2+14),W-q.width/2-14) if not rot else x;im.paste(q,(int(x-q.width/2),int(y-q.height/2)),q)
def camada(im,f,box):
    """desenho vetorial suave: f(d, escala, ox, oy) numa área recortada, em 3x"""
    x0,y0,x1,y1=[int(v) for v in box];z=Image.new("RGBA",((x1-x0)*3,(y1-y0)*3),(0,0,0,0));f(ImageDraw.Draw(z),lambda x,y:((x-x0)*3,(y-y0)*3));z=z.resize((x1-x0,y1-y0),Image.LANCZOS);a=z.getchannel("A");s=Image.new("RGBA",z.size,(0,0,0,0));s.putalpha(a.point(lambda v:int(v*.5)).filter(ImageFilter.GaussianBlur(6)));im.paste(s,(x0+3,y0+6),s);im.paste(z,(x0,y0),z)
def anel(im,x,y,q,t,k=VM):
    q=q+6*sin(t*8);camada(im,lambda d,P:d.ellipse((*P(x-q,y-q),*P(x+q,y+q)),outline=k,width=33),(x-q-20,y-q-20,x+q+20,y+q+20))
def seta(im,x1,y1,x2,y2,k=VM,lw=22):
    a=math.atan2(y2-y1,x2-x1);l=lw*2.7
    def f(d,P):
        d.line([P(x1,y1),P(x2-l*.8*cos(a),y2-l*.8*sin(a))],fill=k,width=lw*3);d.ellipse((*P(x1-lw/2,y1-lw/2),*P(x1+lw/2,y1+lw/2)),fill=k);d.polygon([P(x2,y2)]+[P(x2-l*cos(a+s),y2-l*sin(a+s)) for s in (.52,-.52)],fill=k)
    camada(im,f,(min(x1,x2)-70,min(y1,y2)-70,max(x1,x2)+70,max(y1,y2)+70))
def fio(im,x1,y1,x2,y2,k=BR):
    camada(im,lambda d,P:(d.line([P(x1,y1),P(x2,y2)],fill=k,width=15),d.ellipse((*P(x2-13,y2-13),*P(x2+13,y2+13)),fill=k)),(min(x1,x2)-30,min(y1,y2)-30,max(x1,x2)+30,max(y1,y2)+30))
def nota(im,n,s,ex,ey,ax,ay,p,k=AM):
    if p>.02: fio(im,ex,ey,ax,ay,k);cola(im,pilula(s,k,ESC,40,n),ex,ey,p)
def xis(im,x,y,q,p):
    def f(d,P):
        for s in (1,-1):
            a=P(x-q,y-q*s);b=P(x-q+2*q*p,y-q*s+2*q*s*p);d.line([a,b],fill=VM,width=126)
            for e in (a,b): d.ellipse((e[0]-62,e[1]-62,e[0]+62,e[1]+62),fill=VM)
    camada(im,f,(x-q-40,y-q-40,x+q+40,y+q+40))
@lru_cache(None)
def estrela():
    n=1500;z=Image.new("RGBA",(n,1000),(0,0,0,0));d=ImageDraw.Draw(z);P=lambda e,g=1:[(n/2+(700 if k%2==0 else 560)*e*cos(k*pi/15),500+(440 if k%2==0 else 320)*e*sin(k*pi/15)) for k in range(30)]
    d.polygon(P(1),fill=ESC);d.polygon(P(.955),fill=AM);f=rs.font(250,b"Black");d.text((n/2,500),"CLIQUE!",font=f,fill=VM,anchor="mm",stroke_width=10,stroke_fill=ESC);return z
_dl=rs.draw_lines;DY=[0]
rs.draw_lines=lambda d,lines,y,*a,**k:_dl(d,lines,y+DY[0],*a,**k)
leg=rs.Legendas(r,pal,L,D);cta={"texto":"SE INSCREVE\nAGORA","sub":r["cta"]["sub"],"tam":96,"botao":{"texto":"INSCREVER-SE","feito":"INSCRITO"}}
def quadro(t,pasta):
    n=int(t*30+1e-6);f=pasta/f"{n:05d}.png";j=json.loads(f.with_suffix(".json").read_text());i=j["cena"];p={k:tuple(v) for k,v in j["pts"].items()};lt=t-(T[i] if i else 0);d=T[i+1]-(T[i] if i else 0)
    a=Image.open(f).convert("RGB");a=a if a.size==(W,H) else a.resize((W,H),Image.LANCZOS)
    im=a.filter(ImageFilter.UnsharpMask(2,55,2));im=Image.fromarray(np.clip(np.asarray(im,np.float32)*VIN*1.04,0,255).astype(np.uint8))
    fx,fy=p.get("furo",(0,0))
    if i in (0,6):
        anel(im,fx,fy,86,t);b=12*sin(t*7)
        if i==0: seta(im,fx+330+b,fy+215+b*.7,fx+112+b,fy+72+b*.7)
        else: seta(im,fx+330+b,fy+215+b*.7,fx+112+b,fy+72+b*.7)
    elif i==1:
        x,y=p["chip"];q=ease(lt,.62,.86)
        if q>0: xis(im,x,y,165,q)
    elif i==2:
        z=ease(lt,d*.22,d*.72);anel(im,fx,fy,46+34*z,t)
        if lt>d*.58: pp=mola(lt-d*.58);cola(im,pilula("AR",AR,ESC,58),fx+300,fy-190,pp);seta(im,fx+232,fy-140,fx+108,fy-62,AR,20)
    elif i==3:
        fy-=94*ease(t,T[3]+.71*(TAPA+.22-T[3])-.08,T[3]+.71*(TAPA+.22-T[3])+.08)  # a gasolina desvia a imagem do furo
        anel(im,fx,fy,92,t)
        if t>=CL: q=t-CL;cola(im,estrela(),540+6*sin(q*40)*math.exp(-q*5),560,mola(q,.22)*(1+.02*sin(t*6))*1.16,5)
    elif i==4:
        nota(im,"1","VÁCUO",850,930,*p["tubo"],mola(t-VAC+.05),(205,160,255));nota(im,"2","MEMBRANA",300,330,*p["memb"],mola(t-MEM+.05));nota(im,"3","GATILHO",300,1180,*p["gat"],mola(t-GAT+.05))
    elif i==5:
        e=ease(lt,d*.08,d*.92);cola(im,pilula("FILTRO ENCHARCADO" if e>.62 else "FILTRO DE VAPOR",VM if e>.62 else AZ,BR,46),540,1640 if False else 470,mola(lt-.1) if e<=.62 else .94+.06*min(1,(e-.62)*12))
    rs.small(ImageDraw.Draw(im,"RGBA"),"CURIOSIDADES CURIOSAS",140)
    DY[0]=0 if t<leg.hook_end else -215 if t>=leg.cta_start else 500
    im=leg.desenhar(im,t,cta);DY[0]=0;return im
def sons(arq):
    """jato correndo (para no clique), clique duplo e gotejar do filtro"""
    sr=44100;N=int(sr*D);rg=np.random.default_rng(2);x=np.arange(N)/sr;F=np.fft.rfft(rg.normal(size=N));fq=np.fft.rfftfreq(N,1/sr);ban=lambda a,b:np.fft.irfft(F*np.exp(-((np.log(np.maximum(fq,1))-math.log(a))/b)**2),N)
    j=ban(620,.75);j/=abs(j).max();g=ban(190,.5);g/=abs(g).max();j=j*.75+g*.5*(1+.5*np.sin(x*23)*np.sin(x*7.3))
    env=np.interp(x,[0,.05,T[1]-.1,T[1]+.05,T[2]-.05,T[2]+.1,CL-.01,CL+.03,T[5]-.02,T[5]+.15,T[6]-.1,T[6]+.1,D-.05,D],[.5,1,1,.25,.25,1,1,0,0,.45,.45,.8,.8,.5]);w=j*env*.085
    def clq(t0,g):
        q=np.arange(int(.12*sr))/sr;s=int(t0*sr);w[s:s+len(q)]+=g*(np.exp(-q*95)*(np.sin(2*pi*2050*q)+.7*np.sin(2*pi*870*q)+.6*rg.normal(size=len(q)))+.9*np.exp(-q*45)*np.sin(2*pi*150*q))
    clq(CL,.28);clq(CL+.055,.16);clq(GAT+.03,.18);clq(GAT+.08,.10)
    w=np.clip(w,-1,1)
    with wave.open(arq,"wb") as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((w*32767).astype(np.int16).tobytes())
if __name__=="__main__":
    pasta=Path(sys.argv[1]);o=dict(x[2:].split("=") for x in sys.argv[2:] if x.startswith("--"))
    if "previa" in o:
        fs=sorted(pasta.glob("*.png"));F=Image.new("RGB",(405*len(fs),720))
        for k,f in enumerate(fs): F.paste(quadro(int(f.stem)/30,pasta).resize((405,720),Image.LANCZOS),(405*k,0))
        F.save(o["previa"]);sys.exit()
    voz=str(Path(__file__).with_name("bomba3d_voz.m4a"))
    sons("/tmp/sons.wav");out=next((x for x in sys.argv[2:] if x.endswith(".mp4")),"/home/claude/work/final.mp4")
    e=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",voz,"-i","/tmp/sons.wav","-filter_complex","[1:a][2:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=false[a]","-map","0:v","-map","[a]","-c:v","libx264","-preset","slow","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-ar","44100","-t",str(D),"-movflags","+faststart",out],stdin=subprocess.PIPE)
    for k in range(int(D*30)): e.stdin.write(quadro(k/30,pasta).tobytes())
    e.stdin.close();assert e.wait()==0;quadro(.5,pasta).save(out[:-4]+"_capa.jpg",quality=92)
