"""Shorts ilustrados do canal Manual do Dia a Dia (faça você mesmo). python manual/render.py [slug] [--quadros]
Roteiro em manual/roteiros, narração em manual/voz (narrar.py), desenhos de cada cena em manual/cenas.py, saída em manual/saida."""
import sys, json, math, subprocess, wave
from pathlib import Path
import cairo, numpy as np
A=Path(__file__).resolve().parent; sys.path.insert(0,str(A))
from kit import *; import cenas, visual, real
sys.path.insert(0,str(A.parent/"estudio")); import botao_inscricao
def inscrever(c,cx,cy,idade,larg=520):
    """botão padrão do YouTube (dono, 27/12/2026)"""
    if idade<0: return
    a=np.array(botao_inscricao.quadro(idade,larg)).astype(np.uint16);al=a[...,3:];b=np.dstack([a[...,2::-1]*al//255,al]).astype(np.uint8).copy()
    h,w=b.shape[:2];s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,w,h);c.set_source_surface(s,cx-w/2,cy-h/2);c.paint()
def musica(wav,dur,sem):
    sr=44100;n=int(sr*dur);t=np.arange(n)/sr;o=np.zeros(n);rng=np.random.default_rng(sem)
    f=lambda m:440*2**((m-69)/12)
    prog=[[60,64,67,71],[57,60,64,67],[65,69,72,76],[55,59,62,67]];b=0.5
    for k in range(int(dur/b)):
        c=prog[(k//4)%4]; s=int(k*b*sr); L=min(int(.9*sr),n-s); tt=np.arange(L)/sr
        for m,g in((c[k%4]+12,.5),(c[0]-12,.5 if k%4==0 else 0),(c[(k+2)%4],.22)):
            if g: o[s:s+L]+=g*np.exp(-tt*5)*(np.sin(2*np.pi*f(m)*tt)+.25*np.sin(4*np.pi*f(m)*tt))
    o*=np.clip((dur-t)/1.2,0,1)
    with wave.open(str(wav),"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o/abs(o).max()*.7*32767).astype(np.int16).tobytes())
def dur(a): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(a)]))
def legenda_chunks(pal):
    out=[];cur=[]
    for w in pal:
        cur.append(w)
        if len(cur)>=4 or sum(len(x[2])+1 for x in cur)>22: out.append(cur);cur=[]
    if cur: 
        if len(cur)==1 and out: out[-1]+=cur
        else: out.append(cur)
    return out
def quadro2(c,r,S,t,fundo):
    """visual 2 (pedido do dono, 01/01/2027): ver manual/visual.py"""
    V=visual;i=max(k for k,s in enumerate(S) if t>=s["a"] or k==0);s=S[i];lt=t-s["a"];d=s["d"];tipo,faixa=s["tipo"],s["faixa"]
    # câmera: avança devagar o tempo todo e troca de lado a cada cena
    lado=lambda k:0 if S[k]["tipo"]=="abre" else (26 if k%2 else -26)
    dx=lado(i) if i==0 else lado(i-1)+(lado(i)-lado(i-1))*ease(lt,0,.45);av=min(1,lt/max(d,.1));zf=1.07+.035*av
    c.save();c.translate(540+dx,960);c.scale(zf,zf);c.translate(-540,-960);c.set_source_surface(fundo,0,0);c.get_source().set_filter(cairo.FILTER_BILINEAR);c.paint();c.restore()
    z=(.76 if tipo=="abre" else .80 if tipo=="fim" else .93)*(1+.045*av);fx,fy=540,1360;oy=1395
    ent=1 if i==0 else V.mola(lt,.36);c.save();c.translate(540+dx*.5,oy+(1-ent)*90);c.scale(z*(.9+.1*ent),z*(.9+.1*ent))
    fo=(r.get("foco") or {}).get(str(i))
    if fo:
        q=ease(lt,.25,.95);zz=1+(fo[2]-1)*q;c.translate((540-fo[0])*q*zz,(-430-(fo[1]-1360)*zz)*q);c.scale(zz,zz)
    c.translate(-fx,-fy)
    on=V2["on"];V2["on"]=True;V2["pill"]=[]
    if not fo: c.save();c.translate(540,1318);c.scale(1,.12);g=cairo.RadialGradient(0,0,40,0,0,430);g.add_color_stop_rgba(0,0,0,0,.5);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,430,0,2*math.pi);c.fill();c.restore()
    c.push_group();getattr(cenas,s["fn"])(c,tipo,lt,d);g=c.pop_group();m=g.get_matrix()
    for o in (10,18,26): c.save();c.translate(o,o);c.set_source_rgba(0,0,0,.11);c.mask(g);c.restore()
    c.set_source(g);c.paint();ps=V2["pill"];V2["pill"]=None;V2["on"]=False;c.restore()
    textos(c,r,S,i,lt,d,ps,t)
def textos(c,r,S,i,lt,d,ps,t):
    V=visual;s=S[i];tipo,faixa=s["tipo"],s["faixa"]
    if tipo=="abre":
        a1,a2,a3=r["abre"]
        for tx,y,mx,col in ((a1,300,132,BR),(a2,440,146,BR)): V.contorno(c,tx,540,y,ajusta(c,tx,mx,960),col)
        zz=ajusta(c,a3,100,800);w=larg(c,a3,zz)+80;c.save();c.translate(540,548);c.rotate(-.025);rr(c,-w/2+4,-62+12,w,128,26,(0,0,0,.35));rr(c,-w/2,-64,w,128,26,AM);txt(c,a3,0,zz*.36,zz,ESC,"c");c.restore()
        sz=ajusta(c,r["selo"],52,820);V.contorno(c,r["selo"],540,680,sz,BR,lw=.15)
    elif tipo=="fim":
        ls=["COMENTA","AÍ EMBAIXO"] if "me conta" in r["cenas"][-1][2] else ["SALVA ESSE","VÍDEO"]
        if "inscre" in r["cenas"][-1][2].lower(): ls=["SE INSCREVE","NO CANAL"]
        ls=r.get("fim") or ls  # texto próprio do final (ex.: continuação que aponta para outro vídeo)
        p=.85+.15*V.mola(lt,.3);V.contorno(c,ls[0],540,300,112*p,BR);V.contorno(c,ls[1],540,440,138*p,AM);V.contorno(c,"Manual do Dia a Dia",540,522,50,BR,f="Poppins SemiBold",lw=.15)
        if "botao_em" not in r: inscrever(c,540,630,lt-.3)
    if faixa:
        nums=[k for k,x in enumerate(S) if x["faixa"]];V.cartao(c,tipo if tipo in "12345!" else "!",faixa,lt,tipo=="!",nums.index(i)+1,len(nums))
    V.etiqueta(c,ps,lt)
    if r.get("botao_em")==i: inscrever(c,540,r.get("botao_y",610),lt-.3)
    for ch in s["leg"]:
        if ch["a"]<=t<ch["b"]: V.legenda(c,ch,t)
def quadro3(c,r,S,t,im,etq):
    """visual realista: filmagem ou cena 3D no quadro inteiro, com os mesmos textos do visual 2"""
    V=visual;i=max(k for k,s in enumerate(S) if t>=s["a"] or k==0);s=S[i];lt=t-s["a"];d=s["d"];tipo,faixa=s["tipo"],s["faixa"]
    f,_o=real.superficie(im);c.set_source_surface(f,0,0);c.paint();e=etq(tipo,lt,d)
    textos(c,r,S,i,lt,d,[(e[0],*{"vm":(VM,BR),"vd":(VD,BR),"am":(AM,ESC)}[e[1]])] if e else [],t)
def quadro(c,r,S,t,fundo):
    if r["_v2"]: return quadro2(c,r,S,t,fundo)
    c.set_source_surface(fundo,0,0);c.paint()
    i=max(k for k,s in enumerate(S) if t>=s["a"] or k==0); s=S[i]; lt=t-s["a"]; d=s["d"]; tipo,faixa=s["tipo"],s["faixa"]
    if tipo=="abre":
        a1,a2,a3=r["abre"]; 
        for k,(tx,y,mx,col) in enumerate(((a1,330,104,BR),(a2,462,118,BR),(a3,590,96,AM))):
            p=1 if k==0 else 0.9+0.1*ease(lt,0,.25); txt(c,tx,540,y,ajusta(c,tx,mx,940)*p,col,"c")
        sz=44;w=larg(c,r["selo"],sz)+70
        c.save();c.translate(540,690);c.rotate(-.04);rr(c,-w/2,-40,w,80,40,AM);txt(c,r["selo"],0,16,sz,ESC,"c");c.restore()
    c.save()
    z=.72 if tipo=="abre" else .8 if tipo=="fim" else .92
    c.translate(540,1395);c.scale(z,z);c.translate(-540,-1360)
    getattr(cenas,s["fn"])(c,tipo,lt,d); c.restore()
    if faixa:
        p=ease(lt,0,.25); y=170-(1-p)*40; cor=VM if tipo=="!" else AM
        ls=quebra(c,faixa,56,800); h=84+len(ls)*70
        c.push_group(); rr(c,70,y,940,h,34,ESC,cor,5)
        for k,l in enumerate(ls): txt(c,l,540,y+92+k*70,56,BR,"c")
        if tipo in"12345!":
            circ(c,110,y+4,48,cor); txt(c,tipo,110,y+25,62,BR if tipo=="!" else ESC,"c")
        c.pop_group_to_source();c.paint_with_alpha(p)
    if tipo=="fim":
        ls=["COMENTA","AÍ EMBAIXO"] if "me conta" in r["cenas"][-1][2] else ["SALVA ESSE","VÍDEO"]; p=.85+.15*ease(lt,0,.3)
        if "inscre" in r["cenas"][-1][2].lower(): ls=["SE INSCREVE","NO CANAL"]
        txt(c,ls[0],540,300,100*p,BR,"c");txt(c,ls[1],540,425,124*p,AM,"c"); txt(c,"Manual do Dia a Dia",540,505,44,BR,"c","Poppins Medium")
        if "botao_em" not in r: inscrever(c,540,610,lt-.3)
    if r.get("botao_em")==i: inscrever(c,540,r.get("botao_y",610),lt-.3)  # botão mudo no meio (teste do pedido na última fala, 27/12/2026)
    for ch in s["leg"]:
        if ch["a"]<=t<ch["b"]:
            tx=ch["t"]; w=larg(c,tx,52,"Poppins SemiBold")+60; rr(c,540-w/2,1440,w,92,26,(0,0,0,.45)); txt(c,tx,540,1504,52,BR,"c","Poppins SemiBold")
def render(slug,so=None):
    r=json.loads((A/"roteiros"/f"{slug}.json").read_text()); v=json.loads((A/"voz"/f"{slug}.json").read_text())
    S=[];t=.15;fn=r.get("desenho") or slug[11:].replace("-","_")
    r["_v2"]=r.get("visual",2 if slug[:10]>="2027-01-02" else 1)>=2  # vídeos antigos continuam iguais se forem refeitos
    for i,(tipo,faixa,fala) in enumerate(r["cenas"]):
        m=A/"voz"/f"{slug}-{i:02d}.mp3"; pal=v["palavras"][i]; fim=pal[-1][1]; a=0 if i==0 else t; 
        toks=fala.split(); P=[[p[0],p[1],p[2]] for p in pal]
        if len(toks)==len(P): P=[[p[0],p[1],k] for p,k in zip(P,toks)]
        cs=legenda_chunks(P)
        if r["_v2"]: cs=visual.partes(cs)
        leg=[{"a":t+ch[0][0],"b":t+(cs[k+1][0][0] if k+1<len(cs) else fim+.2),"t":" ".join(x[2] for x in ch).strip(",."),"w":[(t+x[0],x[2].rstrip(",.") if x is ch[-1] else x[2]) for x in ch]} for k,ch in enumerate(cs)]
        S.append(dict(tipo=tipo,faixa=faixa,a=a,voz=t,mp3=m,leg=leg,fn=fn)); t+=fim+(.28 if i<len(r["cenas"])-1 else 1.1)
    D=round(t,2)
    for i,s in enumerate(S): s["d"]=(S[i+1]["a"] if i+1<len(S) else D)-s["a"]
    print(slug,"duração",D)
    fundo=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);fc=cairo.Context(fundo);g=cairo.LinearGradient(0,0,0,H);f1,f2=r.get("fundo",[[.067,.37,.49],[.03,.18,.25]]);g.add_color_stop_rgb(0,*f1);g.add_color_stop_rgb(1,*f2);fc.set_source(g);fc.paint();circ(fc,960,260,260,(1,1,1,.045));circ(fc,90,1500,330,(1,1,1,.04))
    v3=r.get("visual")==3
    if v3:
        sys.path.insert(0,str(A/"cenas3d"));etq=real.etiquetas(r.get("desenho") or fn);import hashlib;ps=Path("/tmp")/("real-"+slug+"-"+hashlib.md5(b"".join((A/f).read_bytes() for f in (f"cenas3d/{r.get('desenho') or fn}.py","pecas3d.py","kit3d.py","render3d.py"))+json.dumps([r["planos"],[x["a"] for x in S]]).encode()).hexdigest()[:8])
    elif r["_v2"]: fundo=visual.fundo(r.get("cenario","banheiro"),f1,sum(map(ord,slug)))
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf)
    if so and v3:
        ts=[s["a"]+s["d"]*q for s in S for q in (.25,.85)];P,q=real.prepara(r,S,r.get('desenho') or fn,str(ps)+"-previa",6,ts);ims=[]
        for t in ts:
            a,b,f=next(p for p in P if p[0]<=t<p[1])
            if f=="3d": im=real._le(q/f"{int(t*15):05d}.png");im=np.asarray(real.Image.fromarray(im).resize((W,H)))
            else: F=real.Fonte([[a,b,f]],q,ps,D);im=F.pega(t)
            quadro3(c,r,S,t,im,etq);sf.flush();ims.append(np.ndarray((H,W,4),np.uint8,sf.get_data())[::4,::4,2::-1].copy())
        while len(ims)%8: ims.append(np.zeros_like(ims[0]))
        real.Image.fromarray(np.vstack([np.hstack(ims[k:k+8]) for k in range(0,len(ims),8)])).save(f"{so}/{slug}.png");return
    if so:
        ims=[]
        for s in S:
            for q in (.45,.9): quadro(c,r,S,s["a"]+s["d"]*q,fundo);sf.flush();ims.append(np.ndarray((H,W,4),np.uint8,sf.get_data())[::4,::4,2::-1].copy())
        from PIL import Image
        while len(ims)%8: ims.append(np.zeros_like(ims[0]))
        Image.fromarray(np.vstack([np.hstack(ims[:8]),np.hstack(ims[8:16])])).save(f"{so}/{slug}.png");return
    (A/"saida").mkdir(exist_ok=True);tmp=Path("/tmp")/slug;tmp.mkdir(exist_ok=True)
    musica(tmp/"m.wav",D,sum(map(ord,slug)))
    out=A/"saida"/f"{slug}.mp4"; ins=[];fl=""
    for k,s in enumerate(S): ins+=["-i",str(s["mp3"])];ms=int(s["voz"]*1000);fl+=f"[{k+1}:a]aresample=44100,adelay={ms}|{ms}[a{k}];"
    n=len(S);fl+="".join(f"[a{k}]" for k in range(n))+f"amix=inputs={n}:normalize=0[v];[{n+1}:a]volume=0.10[mu];[v][mu]amix=inputs=2:normalize=0,apad,atrim=0:{D},loudnorm=I=-14:TP=-1.5:LRA=11[o]"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-",*ins,"-i",str(tmp/"m.wav"),"-filter_complex",fl,"-map","0:v","-map","[o]","-c:v","libx264","-preset","veryfast","-crf","24" if v3 else "21","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","44100","-movflags","+faststart","-t",str(D),str(out)],stdin=subprocess.PIPE)
    if v3: P,q=real.prepara(r,S,r.get('desenho') or fn,ps);F=real.Fonte(P,q,ps,D)
    for k in range(int(D*30)):
        if v3: quadro3(c,r,S,k/30,F.pega(k/30),etq)
        else: quadro(c,r,S,k/30,fundo)
        sf.flush();p.stdin.write(sf.get_data())
    p.stdin.close();assert p.wait()==0
if __name__=="__main__":
    a=[x for x in sys.argv[1:] if not x.startswith("--")]; so=next((x[7:] for x in sys.argv if x.startswith("--dest=")),"/home/claude/work") if "--quadros" in sys.argv else None
    for s in a or sorted(p.stem for p in (A/"roteiros").glob("*.json")): render(s,so)
