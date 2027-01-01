"""Visual 2 do Manual do Dia a Dia (pedido do dono, 01/01/2027: melhorar os gráficos dos próximos vídeos).
Cenário de verdade atrás do desenho, luz e sombra, câmera que se move, passo em cartão grande e legenda que acende na palavra falada.
Campos do roteiro: "cenario": banheiro | cozinha | lavanderia | sala | garagem;  "foco": {"nº da cena": [x, y, zoom]} aproxima do ponto (coordenadas do desenho)."""
import math, random, cairo, numpy as np
from PIL import Image, ImageFilter
import kit
from kit import *
CHAO=1235
def _mistura(a,b,p): return tuple(x+(y-x)*p for x,y in zip(a,b))
def _azulejo(c,y0,y1,lado,base,rej,rng,alt=None):
    cor(c,rej);c.rectangle(0,y0,W,y1-y0);c.fill();alt=alt or lado;y=y0;n=0
    while y<y1:
        x=-(lado/2 if alt!=lado and n%2 else 0)
        while x<W:
            k=_mistura(base,(1,1,1),rng.uniform(0,.10));c.rectangle(x+3,y+3,lado-6,min(alt-6,y1-y-3));cor(c,k);c.fill()
            c.rectangle(x+3,y+3,lado-6,4);cor(c,(1,1,1,.28));c.fill();x+=lado
        y+=alt;n+=1
def _piso_persp(c,base,madeira=False):
    g=cairo.LinearGradient(0,CHAO,0,H);g.add_color_stop_rgb(0,*kit._tom(base,-.28));g.add_color_stop_rgb(.35,*base);g.add_color_stop_rgb(1,*kit._tom(base,-.45));c.set_source(g);c.rectangle(0,CHAO,W,H-CHAO);c.fill()
    r=kit._tom(base,-.4)
    for i in range(-14,15): linha(c,[(540+i*70,CHAO),(540+i*260,H)],(*r,.55),4)
    if not madeira:
        y=CHAO;p=22
        while y<H: linha(c,[(0,y),(W,y)],(*r,.5),4);y+=p;p*=1.45
def _rodape(c,k): rr(c,-20,CHAO-34,W+40,40,4,k,kit._tom(k,-.25),3)
def _planta(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for i,a in enumerate((-1.1,-.6,-.15,.3,.75,1.2)):
        c.save();c.rotate(a);c.new_path();c.move_to(0,0);c.curve_to(-38,-70,-26,-150,0,-190);c.curve_to(26,-150,38,-70,0,0);pinta(c,hx("3E9B63") if i%2 else hx("57B87C"));c.restore()
    poli(c,[(-58,-8),(58,-8),(42,92),(-42,92)],hx("E07A4B"));c.restore()
def _prateleira(c,x,y,w,k=hx("B98254")): rr(c,x,y,w,26,8,k);rr(c,x+8,y+26,w-16,12,4,(0,0,0,.14))
def _toalha(c,x,y):
    rr(c,x-20,y,190,16,8,hx("B0BEC5"));rr(c,x,y+6,150,270,14,hx("F2A65A"));rr(c,x,y+210,150,26,2,BR)
def _vidros(c,x,y,ks):
    for i,k in enumerate(ks): h=(110,86,130,96)[i%4];rr(c,x+i*78,y-h,58,h,14,k);rr(c,x+i*78+17,y-h-22,24,26,5,hx("ECEFF1"))
def _janela_luz(c,x,y,w,h):
    rr(c,x-16,y-16,w+32,h+32,10,BR);g=cairo.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*hx("9EDCFB"));g.add_color_stop_rgb(1,*hx("E9F9FF"));c.set_source(g);c.rectangle(x,y,w,h);c.fill();rr(c,x+w/2-6,y,12,h,2,BR);rr(c,x,y+h/2-6,w,12,2,BR)
def _quadro(c,x,y): rr(c,x,y,190,240,6,hx("8D5A35"));rr(c,x+18,y+18,154,204,3,hx("FFF4DF"));circ(c,x+112,y+92,32,AM);poli(c,[(x+18,y+222),(x+80,y+120),(x+130,y+180),(x+150,y+155),(x+172,y+222)],hx("57B87C"))
def fundo(nome,tom,sem=1):
    """cenário pronto (maior que a tela, para a câmera andar), desfocado, com luz da janela e cantos escuros"""
    rng=random.Random(sem);sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);on=V2["on"];V2["on"]=True;t=tuple(tom)
    cl=_mistura(_mistura(t,(1,1,1),.34),hx("7FC4D6"),.18)
    if nome=="banheiro":
        _azulejo(c,0,CHAO,180,cl,kit._tom(cl,-.16),rng);_piso_persp(c,_mistura(t,(1,1,1),.22));_rodape(c,hx("E8F1F4"))
        _prateleira(c,-20,560,230);_vidros(c,6,560,[hx("F58FA0"),hx("FFD66B"),hx("8FD3B6")]);_toalha(c,890,600);_planta(c,105,1170,.95)
    elif nome=="cozinha":
        _azulejo(c,0,1010,216,cl,kit._tom(cl,-.16),rng,108);rr(c,-20,1000,W+40,56,6,hx("E6DDD0"));b=_mistura(t,(1,1,1),.12)
        c.rectangle(0,1056,W,H);cor(c,kit._tom(b,-.2));c.fill()
        for i in range(3): rr(c,20+i*352,1080,336,420,14,b);rr(c,20+i*352+138,1116,60,16,8,hx("E6DDD0"))
        _prateleira(c,-20,560,260);_vidros(c,8,560,[hx("F2A65A"),hx("E07A4B"),hx("8FD3B6")]);_planta(c,985,960,.8);rr(c,820,420,280,16,8,hx("78909C"))
        for i,x in enumerate((850,920,990)): rr(c,x,436,14,90,6,hx("90A4AE"));circ(c,x+7,560,34-4*i,hx("90A4AE"))
    elif nome=="lavanderia":
        c.rectangle(0,0,W,H);cor(c,kit._tom(cl,.12));c.fill();_azulejo(c,760,CHAO,154,cl,kit._tom(cl,-.16),rng);_piso_persp(c,_mistura(t,(1,1,1),.2));_rodape(c,hx("E8F1F4"))
        _janela_luz(c,800,380,240,300);_prateleira(c,-20,600,300);_vidros(c,8,600,[hx("4FC3F7"),hx("F58FA0"),hx("FFD66B")])
        poli(c,[(-20,1060),(170,1060),(140,1260),(0,1260)],hx("E3C79B"));circ(c,60,1040,56,hx("F58FA0"));circ(c,118,1044,46,hx("4FC3F7"))
    elif nome=="garagem":
        c.rectangle(0,0,W,H);cor(c,kit._tom(cl,-.05));c.fill()
        for i in range(9): rr(c,-10,300+i*104,W+20,98,4,kit._tom(cl,-.1))
        _piso_persp(c,hx("7C878D"),True);rr(c,860,520,240,16,4,hx("8D5A35"));_vidros(c,880,520,[hx("F0524B"),hx("FFC93C")])
    else:
        c.rectangle(0,0,W,H);cor(c,cl);c.fill();_piso_persp(c,hx("C08A5B"),True);_rodape(c,BR);_quadro(c,20,520);_planta(c,980,1140,1.25);_janela_luz(c,835,420,300,360)
    # luz entrando pela diagonal e cantos escuros
    for k,a in ((0,.16),(260,.10)): c.new_path();c.move_to(700+k,0);c.line_to(880+k,0);c.line_to(330+k,H);c.line_to(30+k,H);c.close_path();cor(c,(1,1,.9,a));c.fill()
    V2["on"]=on;sf.flush();a=np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3].copy()
    a=np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W];v=1-.50*np.clip(np.hypot((xx-540)/760,(yy-900)/1180)-.35,0,1)
    v*=1-.34*np.clip((420-yy)/420,0,1)-.38*np.clip((yy-1330)/420,0,1)  # escurece atrás do cartão e da legenda
    o=np.zeros((H,W,4),np.uint8);o[...,:3]=np.clip(a*v[...,None],0,255);o[...,3]=255
    s2=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);np.ndarray((H,W,4),np.uint8,s2.get_data())[:]=o;s2.mark_dirty();return s2
def mola(t,d=.34):
    x=max(0,min(1,t/d))-1;return 1+2.2*x**3+1.2*x**2
def contorno(c,s,x,y,z,k=BR,al="c",lw=.22,f="Poppins ExtraBold",borda=(.03,.08,.11)):
    w=larg(c,s,z,f);x-=w/2 if al=="c" else 0
    for dy,a in ((z*.10,.35),(0,1)):
        c.move_to(x,y+dy);c.text_path(s);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_width(z*lw);cor(c,(*borda,a));c.stroke()
    c.move_to(x,y);cor(c,k);c.show_text(s);c.new_path();return w
def cartao(c,num,faixa,lt,perigo,feitos,total):
    """passo em cartão grande: número num bloco de cor, texto à esquerda, 2ª frase em amarelo, barra de progresso"""
    k=VM if perigo else AM;p=mola(lt,.32);frases=faixa.replace("? ","?|").replace(". ",".|").split("|");z=62
    while True:
        ls=[(l,BR if j==0 else AM) for j,fr in enumerate(frases) for l in quebra(c,fr,z,720)]
        if len(ls)<=(2 if z>54 else 3) or z<46: break
        z-=4
    lh=z*1.2;h=max(178,len(ls)*lh+66);y=168
    c.save();c.translate(540,y+h/2);c.scale(.86+.14*p,.86+.14*p);c.translate(-540,-y-h/2);on=V2["on"];V2["on"]=False
    for i in range(5): rr(c,56-i*3,y+12-i*2,968+i*6,h+i*5,40,(0,0,0,.09))
    rr(c,56,y,968,h,38,hx("0B2431"));c.save();rr(c,56,y,968,h,38);c.new_path();c.rectangle(56,y,156,h);c.clip();rr(c,56,y,968,h,38,k);c.restore()
    txt(c,num,134,y+h/2+40,116,BR if perigo else ESC,"c")
    y0=y+h/2-(len(ls)*lh)/2+z*.86-(8 if total else 0)
    for j,(l,q) in enumerate(ls): txt(c,l,246,y0+j*lh,z,q)
    if total:
        w=(744-10*(total-1))/total
        for i in range(total): rr(c,246+i*(w+10),y+h-26,w,10,5,k if i<feitos else (1,1,1,.2))
    V2["on"]=on;c.restore()
def etiqueta(c,ps,lt):
    for i,(s,k,tk) in enumerate(ps):
        z=ajusta(c,s,62,820);w=larg(c,s,z)+84;y=1352-i*128;q=mola(lt-.12 if len(ps)==1 else lt-.12-.1*i,.3) if lt<1 else 1
        if q<=0.02: continue
        on=V2["on"];V2["on"]=False;c.save();c.translate(540,y);c.rotate(-.022);c.scale(q,q)
        rr(c,-w/2+4,-50+12,w,104,30,(0,0,0,.34));rr(c,-w/2,-52,w,104,30,k,BR,8);txt(c,s,0,z*.36,z,tk,"c");c.restore();V2["on"]=on
def partes(cs):
    """divide o pedaço de legenda que ficaria pequeno (letra grande sempre)"""
    o=[]
    for ch in cs:
        if sum(len(x[2]) for x in ch)+len(ch)-1>19 and len(ch)>1:
            k=min(range(1,len(ch)),key=lambda k:abs(sum(len(x[2]) for x in ch[:k])-sum(len(x[2]) for x in ch[k:])));o+=partes([ch[:k],ch[k:]])
        else: o.append(ch)
    return o
def legenda(c,ch,t):
    ws=ch["w"];z=76;esp=.30
    def tot(z): return sum(larg(c,w[1],z) for w in ws)+esp*z*(len(ws)-1)
    z=min(z,z*930/tot(z));x=540-tot(z)/2
    xs=[]
    for a,w in ws: xs.append(x);x+=larg(c,w,z)+esp*z
    for p in (0,1):
        for j,(a,w) in enumerate(ws):
            fim=ws[j+1][0] if j+1<len(ws) else ch["b"]
            if p: txt(c,w,xs[j],1500,z,AM if a<=t<fim else BR)
            else: contorno(c,w,xs[j],1500,z,BR,"l")
