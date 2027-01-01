"""Vaso entupido em 3D. montar() cria tudo uma vez; pose(o,k,t,d) mexe a cada quadro e devolve a câmera; etiqueta(k,t,d) dá o texto grande do pé."""
from kit3d import *
import pecas3d as P
LONGE=-30
def montar():
    piso_parede("E4E1DA","B7B2A8","8B857B",.62,.31,rejc="6A655C");o={"v":P.privada()}
    P.banheiro_real()
    o["det"]=P.detergente();o["jar"]=P.jarra();o["des"]=P.desentupidor();o["luva"]=P.luvas();o["chave"]=P.chave()
    o["fio"]=tubo([(0,0,0)]*5,.017,mat("sabao","159A48",.05,coat=1));o["jato"]=tubo([(0,0,0)]*5,.04,mat("jato","E6F1F3",.02,trans=.95,ior=1.33));o["bolhas"]=P.bolhas(170)
    o["poca"]=retalho((.05,-.62,.004),.62,mat("poca","4A4230",.02,coat=1),4,0,.5);pa=textura(mat("papelm","CFC6B0",.45,sss=.3),25,.6)
    o["papel"]=[retalho((0,0,LONGE),r,pa,sm,.022,.35) for r,sm in ((.15,1),(.11,7),(.13,12),(.07,5))]
    return o
def escorre(o,t,f):
    o["poca"].location=(.05,-.62,.004);o["poca"].scale=(.4+.6*f,.4+.6*f,1)
def pose(o,k,t,d):
    for n in ("det","jar","des","luva","chave"): o[n].location=(0,0,LONGE)
    for b in o["papel"]+[o["poca"]]: b.location=(0,0,LONGE)
    tubo_pts(o["jato"],[(0,0,LONGE)]*5);tubo_pts(o["fio"],[(0,0,LONGE)]*5);pap=1;v=o["v"];bol=0;e=P.ease;u=min(1,t/max(d,.1))
    de,pa,sy=(0,-2.35,4.15),(0,.16,.95),.035
    if k=="abre":
        p=e(t,d*.33,d*.9);v.agua(1-.72*p,sujo=1-.9*p,rede=math.sin(min(1,p*1.15)*math.pi)**.6*.9 if 0<p<.97 else 0,t=t,onda=.014*(1-p)+.004)
        escorre(o,t,1)
        de=(-.25+.4*u,-2.45+.3*u,4.3-.25*u);sy=.055
    elif k=="1":
        v.agua(1-.12*e(t,.2,d),1,0,t,.01);q=P.mola(t-.35,.5);o["luva"].rotation_euler=(0,0,.12*math.sin(t*3));de=(.45-.25*u,-2.4,4.1)
    elif k=="2":
        v.agua(.86,1,0,t,.006);q=P.mola(t,.45);o["det"].location=(.56+1.5*(1-q),-.05,2.03);o["det"].rotation_euler=(0,-2.05-.06*math.sin(t*7),.25)
        if t>.35: w=.008*math.sin(t*9);tubo_pts(o["fio"],[(.03,-.05,1.72),(.0,-.05,1.62),(-.02+w,-.05,1.4),(-.03,-.05+w,1.15),(-.03-w,-.05,.86)])
        bol=e(t,.9,d);de=(-.6+.3*u,-2.75,3.7)
    elif k=="3":
        v.agua(.80+.10*e(t,.5,d),.9,0,t,.016);bol=1-.3*u;q=P.mola(t,.45);o["jar"].location=(.78+1.5*(1-q),.02,1.80);o["jar"].rotation_euler=(0,-1.02-.03*math.sin(t*2),.1)
        if t>.4: x=.34;w=.012*math.sin(t*17);tubo_pts(o["jato"],[(x,.02,1.80),(x-.10,.02,1.74),(x-.17+w,.02,1.5),(x-.2,.02+w,1.2),(x-.2-w,.02,.86)])
        de=(-.7+.35*u,-2.8,3.6)
    elif k=="4":
        q=e(t,d*.55,d*.95);v.agua(.86-.5*q,1-.85*q,.8*math.sin(q*math.pi),t,.022);bol=.5*(1-q);z=.16*abs(math.sin(t*6.2)) if q<.35 else .16+1.1*e(q,.35,.8)
        o["des"].location=(0,-.02,.66+z+.6*(1-P.mola(t,.35)));o["des"].rotation_euler=(.10,.10,0);o["des"].amassa(1 if q>.3 else .72+.28*abs(math.sin(t*6.2)));de=(.6-.3*u,-3.1,3.6)
    elif k=="5":
        v.agua(.93+.07*e(t,0,d*.6),1,0,t,.014);q=P.mola(t-.5,.5);o["chave"].rotation_euler=(.35,.45+.1*math.sin(t*4),0);de=(.3-.5*u,-2.3+.2*u,3.9)
        if t>d*.35: escorre(o,t,e(t,d*.35,d*.8))
    else: v.agua(.36,0,0,t,.006);pap=0;de=(-.4+.7*u,-2.9+.2*u,3.9);sy=.055
    if k=="4" and t>d*.55: pap=1-e(t,d*.55,d*.85)
    if k=="abre": pap=1-e(t,d*.33,d*.7)
    for i,b in enumerate(o["papel"]):
        if pap>.02: a=i*1.7+.5+t*.12+(1-pap)*5;r=(.12+.07*i)*pap;b.location=(r*math.cos(a),.1+r*1.2*math.sin(a),v.nivel_z()+.012);b.rotation_euler=(0,0,a);b.scale=(pap,)*3
    P.poe_bolhas(o["bolhas"],bol,v.nivel_z(),t);return de,pa,sy
def etiqueta(k,t,d):
    return {"abre":("QUASE TRANSBORDANDO","vm") if t<d*.55 else ("DESCEU!","vd"),"1":("NÃO DÊ DESCARGA","vm"),"2":("½ XÍCARA","am"),"3":("QUENTE, NÃO FERVENDO","vm"),"4":("DESENTUPIDOR DE VASO","am"),"5":("PARE","vm")}.get(k)
