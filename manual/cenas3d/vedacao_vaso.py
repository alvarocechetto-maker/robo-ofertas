"""Vedação do vaso em 3D: o vaso inteiro sobe, balança e solta cheiro pela base; anel e cano ficam no chão."""
from kit3d import *
import pecas3d as P
LONGE=-30;XC,YC=0,.55
def montar():
    piso_parede("E4E1DA","B7B2A8","8B857B",.62,.31,rejc="6A655C");o={}
    antes=set(bpy.data.objects);o["v"]=P.privada();novos=[b for b in bpy.data.objects if b not in antes];g=o["g"]=vazio("vasotodo")
    for b in novos:
        if not b.parent: b.parent=g
    P.banheiro_real()
    pv=mat("pvc","E9E6DC",.4);o["cano"]=torno([(.17,-.04),(.17,.035),(.145,.035),(.145,-.04)],(XC,YC,0),pv)
    torno([(0,.004),(.145,.004)],(XC,YC,0),mat("fundo","0B0B0A",.9))
    o["anel"]=rosca(.215,.062,(0,0,LONGE),textura(mat("cera","D9A441",.45,coat=.2,sss=.3),30,.3))
    o["poca"]=retalho((0,0,LONGE),.95,mat("poca","6E7468",.02,coat=1),4,0,.5)
    m=mat("cheiro","9CCB3B",.9,emis=.35);m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.27
    o["ch"]=[tubo([(0,0,LONGE)]*9,.024,m) for _ in range(7)]
    for c in o["ch"]:
        for j,q in enumerate(c.data.splines[0].points): q.radius=.35+1.0*math.sin(math.pi*j/8)  # pontas finas
    o["luva"]=P.luvas()
    r=o["ralo"]=vazio("ralo",(0,0,LONGE));a=mat("inox","C4C8CA",.22,1);torno([(.30,0),(.30,.018),(.27,.026),(0,.026)],(0,0,0),a,pai=r);f=mat("fenda","0B0B0A",.9)
    for i in range(-3,4): caixa(2*math.sqrt(.22**2-(i*.062)**2),.026,.006,(0,i*.062,.0275),f,.002,r)
    return o
def cheiro(o,t,f,pts,alt=1.25):
    for i,c in enumerate(o["ch"]):
        if f<=.02 or i>=len(pts): tubo_pts(c,[(0,0,LONGE)]*9);continue
        x,y=pts[i];q=(t*.42+i*.37)%1;z0=.03+q*.35;h=alt*f*(.7+.3*math.sin(i*2+t))
        tubo_pts(c,[(x*(1+.25*j/8)+.085*math.sin(j*1.15-t*3.2+i*1.7)*(.3+j/8),y-.05*j/8,z0+h*j/8) for j in range(9)])
BASE=[(-.52,-.15),(.52,-.18),(-.30,-.48),(.34,-.46),(.02,-.56),(-.62,.3),(.62,.28)]
def pose(o,k,t,d):
    g=o["g"];g.location=(0,0,0);g.rotation_euler=(0,0,0);o["v"].agua(.36,0,0,t,.006);e=P.ease;u=min(1,t/max(d,.1))
    for n in ("anel","poca","luva","ralo"): o[n].location=(0,0,LONGE)
    cheiro(o,t,0,[]);de,pa,sy=(1.0,-3.9,2.1),(0,.1,.72),.05
    if k=="abre": cheiro(o,t+2,1,BASE);de=(1.0-.4*u,-3.7+.35*u,2.0)
    elif k=="1":
        q=e(t,.1,d*.4);g.location=(0,.10*q,1.0*q);g.rotation_euler=(-.10*q,0,0);o["anel"].location=(XC,YC,.06);cheiro(o,t+1,1-e(t,d*.5,d*.8),[(-.05,YC),(.06,YC),(0,YC-.05)],.8)
        de=(.9-.5*u,-3.3,1.9);pa=(0,.45,.62)
    elif k=="2":
        r=.06*math.sin(t*5.2)*e(t,.3,.8);g.rotation_euler=(0,r,0);g.location=(0,0,.55*abs(math.sin(r)));o["luva"].location=(.93+.06*math.sin(t*5.2),-.25,.95);o["luva"].rotation_euler=(.2,-1.25,0);o["luva"].scale=(.8,)*3
        de=(.25-.3*u,-4.0,1.75)
    elif k=="3":
        o["v"].agua(.36+.35*math.sin(min(1,u*1.3)*math.pi),0,.8*math.sin(min(1,u*1.3)*math.pi),t,.014);q=e(t,d*.35,d*.95);o["poca"].location=(.1,-.25,.006);o["poca"].scale=(.25+.55*q,.25+.55*q,1) if q>0 else (.01,.01,1);de=(.8-.3*u,-3.6,2.5);pa=(0,-.1,.6)
    elif k=="4":
        q=1;g.location=(0,.10,1.0);g.rotation_euler=(-.10,0,0);w=e(t,d*.3,d*.6);o["anel"].location=(XC+.13*w,YC-.10*w,.06);o["anel"].rotation_euler=(.0,.10*w,0);o["anel"].scale=(1,1,1-.35*w);cheiro(o,t,w,[(-.10,YC+.02),(-.05,YC+.05),(-.12,YC-.05)],.9)
        de=(.55-.25*u,-2.6,1.9);pa=(0,.5,.42)
    elif k=="!": o["poca"].location=(.1,-.25,.006);o["poca"].scale=(.8,.8,1);cheiro(o,t,.8,BASE[:5]);de=(-.9+.5*u,-3.8,2.0)
    else: o["ralo"].location=(.42,-1.0,0);cheiro(o,t,e(t,.2,.9),[(.32,-1.0),(.46,-.95),(.52,-1.06)],.8);de=(-.5+.5*u,-4.3+.2*u,2.3);pa=(.1,-.2,.5);sy=.05
    z=1.06 if k in ('1','4') else 1.17  # afasta e sobe: a base do vaso fica acima da etiqueta e da legenda
    return tuple(p+(q-p)*z for p,q in zip(pa,de)),pa,sy-{'1':.15,'4':.15,'fim':.13}.get(k,.13)
def etiqueta(k,t,d):
    return {"abre":("SAI PELA BASE","vm"),"1":("ANEL DE VEDAÇÃO","am"),"2":("NÃO PODE BALANÇAR","vm"),"3":("OLHE A BASE","am"),"4":("FORA DO LUGAR" if t>d*.45 else "ANEL DE VEDAÇÃO","vm" if t>d*.45 else "am"),"!":("ANEL SEMPRE NOVO","vd")}.get(k)
