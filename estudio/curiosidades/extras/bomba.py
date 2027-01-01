"""Animação do Short "Esse furinho faz a bomba parar sozinha" (04/01/2027). Desenha tudo em código, por cima da voz e dos tempos do render.
python estudio/curiosidades/extras/bomba.py [segundos...]   (com segundos: só quadros de prévia em /home/claude/work)"""
import sys,json,math,subprocess,bisect,wave
from pathlib import Path
import cairo,numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/"manual"),str(R/"estudio")]
from kit import *; import cenas, render_short as rs
SL="2027-01-04-furinho-da-bomba";C=R/"estudio/curiosidades";sin,cos,pi=math.sin,math.cos,math.pi
r=json.loads((C/"roteiros"/f"{SL}.json").read_text());m=json.loads((C/"saida"/f"{SL}.json").read_text())
L=[tuple(x) for x in m["tempos"]];D=m["duracao"];ini=[a for a,b in L]
pal=[{"text":w,"start":s,"frase":bisect.bisect_right(ini,s+.01)-1} for w,s in m["palavras"]]
T=ini+[D]
acha=lambda w,f:next(p["start"] for p in pal if p["frase"]==f and rs.norm(p["text"]).startswith(w))
CL=acha("clique",3);TAPA=acha("tapa",3)
GA=hx("FFA726");GA2=hx("FFD180");AR=hx("7FE3FF");FER=hx("B8C4CC");FE2=hx("6C7A85");NAV=hx("0B1830")
X1,X2,TIP,FY=470,610,1335,1270
def caminho(u):
    """ponto do tubo de ar, u de 0 (furo) a 1 (câmara da membrana)"""
    P=[(606,FY),(586,FY-25),(586,600),(720,600),(720,478)];S=[math.dist(P[i],P[i+1]) for i in range(4)];q=u*sum(S)
    for i,s in enumerate(S):
        if q<=s: k=q/s;return P[i][0]+(P[i+1][0]-P[i][0])*k,P[i][1]+(P[i+1][1]-P[i][1])*k
        q-=s
    return P[-1]
def bico(c,t,fl,ar,vac,solta,nivel):
    """fl=combustível correndo; ar=ar entrando; vac=vácuo 0..1; solta=gatilho solto 0..1"""
    # tanque
    rr(c,110,1150,860,560,80,hx("14284A"),FER,14)
    c.save();rr(c,122,1162,836,536,70);c.new_path();rr_clip(c,122,1162,836,536,70)
    c.new_path();c.move_to(0,1900);c.line_to(0,nivel)
    for x in range(0,1081,20): c.line_to(x,nivel+7*sin(x*.02+t*6)*(1 if fl else .35))
    c.line_to(1080,1900);c.close_path();pinta(c,GA);
    for i in range(14):
        q=(t*.5+i*.137)%1;circ(c,(i*173)%800+140,1690-q*(1690-nivel-14),7+i%3*4,(*GA2,.55))
    c.restore()
    # jato
    if fl:
        linha(c,[(530,TIP-10),(530,max(TIP,nivel)+10)],GA,84)
        for i in range(5): q=(t*3+i/5)%1;linha(c,[(505+i*13,TIP+q*max(0,nivel-TIP)),(505+i*13,TIP+q*max(0,nivel-TIP)+14)],GA2,7)
    rr(c,410,1120,260,64,20,FE2,ESC,6)
    # cano em corte
    rr(c,X1,600,X2-X1,TIP-600,16,hx("20304A"),FER,14)
    # mangueira e corpo
    linha(c,[(-60,420),(320,420)],hx("2B3440"),130)
    rr(c,290,255,540,400,70,hx("24395C"),FER,14)
    # gatilho
    c.save();c.translate(470,668);c.rotate(-.42*solta);linha(c,[(0,0),(-90,26),(-215,30),(-250,8)],VM,34);circ(c,0,0,20,FER,ESC,6);c.restore()
    # canal do combustível
    for k,lw in((hx("101C30"),104),(GA if fl else hx("6B4A18"),84)):
        c.set_line_cap(0);c.new_path();c.move_to(280,420);c.line_to(528,420);c.line_to(528,TIP-4);cor(c,k);c.set_line_width(lw);c.set_line_join(1);c.stroke()
    if solta>.5: rr(c,486,520,84,0.1,1)
    if fl:
        for i in range(16):
            q=(t*.9+i/16)%1*1160;p=(290+q,400+(i%3)*20) if q<238 else (508+(i%3)*20,420+q-238)
            linha(c,[p,(p[0]+22,p[1]) if q<216 else (p[0],p[1]+26)],GA2,8)
    for s in(-1,1): poli(c,[(528+s*45,520),(528+s*17,572),(528+s*45,624)],FER)
    # tubo de ar
    P=[caminho(i/60) for i in range(61)];linha(c,P,ESC,36);linha(c,P,hx("E8F6FF") if not vac else tuple(a+(b-a)*vac for a,b in zip(hx("E8F6FF"),hx("B388FF"))),24)
    if ar:
        for i in range(16): circ(c,*caminho((t*.45+i/16)%1),9,AZ2)
        for i in range(6):
            q=(t*.9+i/6)%1;circ(c,616+(1-q)*150,FY+(i%3-1)*55*(1-q),12*(.5+.5*(1-q)),(*AR,min(1,q*3)))
    # câmara e membrana
    rr(c,640,325,160,160,26,hx("101C30"),FER,10);y=392+62*vac
    c.new_path();c.move_to(646,392);c.curve_to(680,y+14,760,y+14,794,392);cor(c,VM);c.set_line_width(16);c.stroke()
    ym=392+50*vac;linha(c,[(720,ym),(720,300)],BR,12);linha(c,[(720,300),(392,300+34*solta)],BR,12);circ(c,720,300,13,AM)
    rr(c,368,300+66*solta,48,92,8,BR,ESC,6)
    # furo
    circ(c,604,FY,17,hx("05101F"),BR,6)
def rr_clip(c,x,y,w,h,q):
    c.new_path();P=pi;c.arc(x+w-q,y+q,q,-P/2,0);c.arc(x+w-q,y+h-q,q,0,P/2);c.arc(x+q,y+h-q,q,P/2,P);c.arc(x+q,y+q,q,P,1.5*P);c.close_path();c.clip()
def cam(c,z,wx,wy,sx,sy): c.translate(sx,sy);c.scale(z,z);c.translate(-wx,-wy)
mix=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
PERTO=(1.75,575,FY,540,1330);LONGE=(1,540,960,540,960);CORPO=(1.24,560,450,540,475)
def anel(c,t,x=604,y=FY): circ(c,x,y,36+9*sin(t*9),None,VM,11)
def numero(c,n,s,x,y,p):
    if p<=0:return
    c.save();c.translate(x,y);c.scale(max(p,.01),max(p,.01));w=larg(c,s,42);rr(c,-w/2-58,-40,w+96,80,40,AM,ESC,6);circ(c,-w/2-24,0,28,ESC);txt(c,n,-w/2-24,14,40,AM,"c");txt(c,s,-w/2+14,15,42,ESC);c.restore()
def cena(c,t):
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.10,.22,.42);g.add_color_stop_rgb(1,.03,.07,.16);c.set_source(g);c.paint()
    i=max(0,bisect.bisect_right(T,t+.1)-1);i=min(i,6);lt=t-(T[i]-.1);d=T[i+1]-T[i]
    c.save()
    if i in(0,6):
        if i==0: k=ease(t,d-.35,d+.1);niv=1410-35*min(1,t/d)
        else: k=1-ease(lt,0,.35);niv=1445-35*min(1,lt/d)
        cam(c,*mix(PERTO,LONGE,k));bico(c,t,1,1,0,0,niv+ (230*k if i==0 else 0));anel(c,t)
        if k<.05: seta(c,800,FY-130+10*sin(t*8),655,FY-28,VM,20)
    elif i==1:
        cam(c,*LONGE);bico(c,t,1,1,0,0,1605-15*lt)
    elif i==2:
        k=ease(lt,d*.3,d*.62);cam(c,*mix(LONGE,PERTO,k*.8));bico(c,t,1,1,0,0,1570-70*lt/d);anel(c,t)
    elif i==3:
        fl=t<CL;n=1480-(1480-FY+22)*ease(t,T[3],TAPA+.25);q=max(0,t-CL);tr=14*math.exp(-q*9)*sin(q*70) if not fl else 0
        cam(c,*mix(mix(LONGE,PERTO,.8),PERTO,ease(lt,0,.5)));c.translate(tr,0);bico(c,t,fl,t<TAPA+.2,min(1,max(0,(t-TAPA)/.3)),0 if fl else ease(q,0,.12),n);anel(c,t)
    elif i==4:
        k=ease(lt,0,.5);a=acha("vácuo",4);b=acha("membrana",4);e=acha("gatilho",4)
        v=ease(t,a-.1,a+.5)*.45+.55*ease(t,b-.35,b+.2);s=ease(t,e-.15,e+.1)
        cam(c,*mix(PERTO,CORPO,k));bico(c,t,t<e-.05,0,v,s,FY-22)
    elif i==5: pass
    c.restore()
    if i==0 and lt<d-.4: pill(c,"BICO DA BOMBA",215,520,AM,ESC,42);seta(c,300,570,395,625,AM,16)
    if i==1:
        p=ease(lt,.15,.4);c.save();c.translate(540,455);c.scale(max(p,.01),max(p,.01));rr(c,-215,-215,430,430,60,BR,ESC,12)
        for s in range(-2,3):
            for o in(-1,1): linha(c,[(s*48,o*100),(s*48,o*150)],FE2,16);linha(c,[(o*100,s*48),(o*150,s*48)],FE2,16)
        rr(c,-105,-105,210,210,24,hx("1E7F4F"),ESC,8);txt(c,"SENSOR",0,16,44,BR,"c");c.restore()
        if lt>.55: p2=ease(lt,.55,.75);linha(c,[(540-190*p2,455-190*p2),(540+190*p2,455+190*p2)],VM,44);linha(c,[(540+190*p2,455-190*p2),(540-190*p2,455+190*p2)],VM,44)
    if i==2 and lt>d*.55: pill(c,"AR",850,1190,AR,ESC,58);seta(c,820,1260,735,1325,AR,18)
    if i==3 and t>=CL:
        q=t-CL;p=(1.25-.25*ease(q,.05,.2))*ease(q,0,.06);c.save();c.translate(540,500);c.rotate(-.07);c.scale(max(p,.01),max(p,.01))
        poli(c,[((430 if k%2==0 else 330)*cos(k*pi/12),(225 if k%2==0 else 150)*sin(k*pi/12)) for k in range(24)],AM,ESC,12);txt(c,"CLIQUE!",0,42,120,VM,"c");c.restore()
    if i==4:
        pill(c,"CÂMERA LENTA",815,1190,(1,1,1),ESC,40)
        numero(c,"1","VÁCUO",835,735,ease(t,a-.05,a+.15));numero(c,"2","MEMBRANA",862,578,ease(t,b-.05,b+.15));numero(c,"3","GATILHO",235,655,ease(t,e-.05,e+.15))
    if i==5:
        c.save();c.translate(540,1480);c.scale(1.32,1.32);cenas._carro(c,0,0,hx("E4574C"));c.restore()
        linha(c,[(330,1395),(430,770)],(1,1,1,.5),8,[26,22]);circ(c,330,1395,34,GA,BR,8)
        n=ease(lt,d*.15,d*.85);circ(c,540,500,300,hx("F4F7FA"),AM,16)
        rr(c,400,360,280,330,36,hx("4A5560"),ESC,12)
        c.save();rr_clip(c,408,368,264,314,30);h=300*n
        for a_ in range(6):
            for b_ in range(8): circ(c,430+a_*45+(b_%2)*18,392+b_*41,15,hx("1F262C"))
        c.rectangle(400,690-h,280,h+10);cor(c,(*GA,.78));c.fill();c.restore()
        linha(c,[(540,285),(540,372)],FE2,54);linha(c,[(540,262),(540,372)],GA,34)
        for k in range(4): q=(t*1.3+k/4)%1;gota(c,540,300+q*(390-h),15,GA)
        txt(c,"FILTRO DE VAPOR",540,760,0.1,ESC,"c");pill(c,"FILTRO ENCHARCADO" if n>.6 else "FILTRO DE VAPOR",540,1165,VM if n>.6 else AZ2,BR,46)
leg=rs.Legendas(r,pal,L,D)
cta={"texto":r["cta"]["youtube"],"sub":r["cta"]["sub"],"tam":90,"botao":{"texto":"INSCREVER-SE","feito":"INSCRITO"}}
sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf)
def quadro(t,limpo=False):
    c.save();cena(c,t);c.restore();sf.flush()
    im=Image.fromarray(np.ndarray((H,W,4),np.uint8,sf.get_data())[:,:,2::-1].copy())
    return im if limpo else leg.desenhar(im,t,cta)
if __name__=="__main__":
    a=[float(x) for x in sys.argv[1:]]
    if a:
        for k in range(0,len(a),8):
            f=Image.new("RGB",(270*len(a[k:k+8]),480))
            for j,t in enumerate(a[k:k+8]): f.paste(quadro(t).resize((270,480)),(270*j,0))
            f.save(f"/home/claude/work/p{k//8}.png")
        sys.exit()
    sr=44100;w=np.zeros(int(sr*D));q=np.arange(int(.09*sr))/sr
    for o,g in((0,1),(.055,.6)): s=int((CL+o)*sr);w[s:s+len(q)]+=g*np.exp(-q*90)*(np.sin(2*pi*2100*q)+.7*np.sin(2*pi*900*q)+.5*np.random.default_rng(1).normal(size=len(q)))
    with wave.open("/tmp/clique.wav","wb") as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((w/abs(w).max()*.6*32767).astype(np.int16).tobytes())
    voz="/tmp/voz-bomba.m4a";orig=Path(voz)
    if not orig.exists(): subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(C/"saida"/f"{SL}.mp4"),"-vn","-c:a","copy",voz],check=True)
    out=C/"saida"/f"{SL}.mp4"
    e=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",voz,"-i","/tmp/clique.wav","-filter_complex","[2:a]volume=0.5[k];[1:a][k]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.8:level=false[a]","-map","0:v","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","44100","-t",str(D),"-movflags","+faststart",str(out)],stdin=subprocess.PIPE)
    for k in range(int(D*30)): e.stdin.write(quadro(k/30).tobytes())
    e.stdin.close();assert e.wait()==0
    quadro(.5).save(C/"saida"/f"{SL}_capa.jpg",quality=90)
