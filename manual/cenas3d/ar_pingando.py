"""Ar-condicionado pingando dentro de casa (nº 3 do teste de casa, 02/01/2027). Só filtro e mangueira visível: nada da parte elétrica."""
from kit3d import *
import pecas3d as P
LONGE=-30
LARGO=((.9,-5.6,2.2),(0,1.5,1.9),.02)
def montar():
    o={};P.parede_lisa("D9D3C6");P.luz_sala();o["ar"]=P.ar_split();o["g"]=[bola(.05,(0,0,-30),mat("gota","EAF4F7",.02,trans=.95,ior=1.33),esc=(1,1,1.5)) for _ in range(9)];o["balde"]=P.balde();P.planta(1.75,1.2,1.3)
    o["poca"]=retalho((-.3,1.1,.012),.6,P.molhado(),4,0,.22)
    # mangueira de dreno saindo pela lateral e descendo a parede
    o["mang"]=tubo([(1.25,1.78,3.05),(1.42,1.80,2.95),(1.48,1.82,2.6),(1.48,1.82,2.0),(1.48,1.82,1.2)],.035,mat("mang","D8D6CF",.45,coat=.1))
    o["pano"]=P.pano();o["esp"]=bola(.05,(0,0,LONGE),mat("espuma","FAFAF7",.6),esc=(1,1,.6))
    return o
def pose(o,k,t,d):
    a=o["ar"];e=P.ease;u=min(1,t/max(d,.1));tela=.0
    a.tampa(0);a.filtro(0);o["balde"].location=(0,0,LONGE);o["pano"].location=(0,0,LONGE);pinga=True;o["poca"].scale=(1,1,1)
    cam=LARGO
    if k=="abre":
        cam=((.3-.2*u,-6.0+.3*u,2.3),(-.3,1.45,2.4),.02)
    elif k=="1":
        o["balde"].location=(-.3,1.35,0) if t>d*.4 else (-.3-1.5*(1-P.mola(t-d*.2,.4)),1.35,0) if t>d*.2 else (0,0,LONGE)
        cam=((.5-.4*u,-6.2,2.3),(-.1,1.5,2.4),.02);pinga=t<d*.55
    elif k=="2":
        pinga=False;o["balde"].location=(-.3,1.35,0);a.tampa(e(t,.1,d*.4));a.filtro(e(t,d*.4,d*.85));cam=((-.7+.2*u,-2.5,3.05),(-.35,1.4,2.85),.02)
    elif k=="3":
        pinga=False;o["balde"].location=(-.3,1.35,0);a.tampa(1);a.filtro(1);tela=e(t,.2,d*.9)
        o["pano"].location=(-.55+.3*math.sin(t*5),1.05,2.42+.05*math.cos(t*5));o["pano"].rotation_euler=(1.2,0,t)
        cam=((-.75,-1.35,2.65),(-.55,1.2,2.45),.02)
    elif k=="4":
        pinga=False;o["balde"].location=(-.3,1.35,0);a.tampa(0);a.filtro(0);cam=((1.0+.2*u,-1.6,2.6),(1.45,1.8,2.45),.02)
    elif k=="!":
        o["balde"].location=(-.3,1.35,0);cam=((.5+.3*u,-6.2,2.3),(0,1.5,2.4),.02)
    else:
        pinga=False;tela=1;o["poca"].location=(0,0,LONGE);cam=((-.5+.8*u,-6.2+.3*u,2.3),(0,1.5,2.4),.02)
    if k!="fim": o["poca"].location=(-.3,1.1,.012)
    from kit3d import cor_mat,mistura
    cor_mat("tela",mistura("8C8375","E6E3DA",tela))
    if pinga: P.pinga(o["g"],-.3,1.45,2.95,.05 if o["balde"].location.z<0 else .32,t,1.2)
    else:
        for g in o["g"]: g.location=(0,0,LONGE)
    return cam
def etiqueta(k,t,d):
    return {"abre":("PINGANDO NO CHÃO","vm"),"1":("DESLIGUE","vm"),"2":("FILTRO SUJO","vm") if t>d*.5 else ("TAMPA DA FRENTE","am"),"3":("SABÃO NEUTRO","am"),"4":("SEM DOBRA","am"),"!":("CHAME O TÉCNICO","vm"),"fim":("PAROU DE PINGAR","vd")}.get(k)
