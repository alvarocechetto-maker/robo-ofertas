"""Máquina de lavar com mau cheiro (nº 4 do teste de casa, 03/01/2027)."""
from kit3d import *
import pecas3d as P
LONGE=-30
def montar():
    piso_parede("DCE3E3","AEB6B5","84807A",.5,.5,rejc="6A655C");P.luz_sala();o={"lav":P.lavadora(),"vin":P.vinagre(),"pano":P.pano()}
    o["sani"]=P.detergente("E8E4D8");P.planta(1.5,1.2,1.0);o["esc"]=P.escova()
    return o
def pose(o,k,t,d):
    l=o["lav"];e=P.ease;u=min(1,t/max(d,.1));l.porta(1);l.gaveta(0);l.gira(0);l.mofo(1);l.mofo_ate(-9)
    for n in ("pano","vin","sani","esc"): o[n].location=(0,0,LONGE)
    LARGO=((-.5+.3*u,-3.9,2.5),(-.1,0,1.3),.02)
    if k=="abre": cam=((.2-.15*u,-1.45+.1*u,.85),(0,-.1,.55),.03)
    elif k=="1": cam=LARGO
    elif k=="2":
        p=e(t,.3,d*.9);a=-1.57-1.2+2.4*p;l.mofo_ate(a+.12 if p<.97 else 9);o["pano"].location=(.47*math.cos(a),-.26,1.0+.47*math.sin(a));o["pano"].rotation_euler=(1.5708,a,0)
        cam=((.2,-1.55,1.0),(0,-.1,.66),.03)
    elif k=="3":
        l.mofo(0);l.crosta(1-.6*e(t,d*.45,d*.95));l.gaveta(e(t,.1,d*.45));o["esc"].location=(-.56+.07*math.sin(t*9),-.36,2.06+.9*(1-e(t,d*.28,d*.48)));o["esc"].rotation_euler=(0,-.30,-.5);cam=((-.25,-1.75,3.0),(-.45,-.35,1.95),.02)
    elif k=="4": l.mofo(0);l.porta(0);l.gira(t*7);cam=((.4-.3*u,-3.0,1.6),(0,0,1.1),.02)
    elif k=="!":
        l.mofo(0);l.porta(0);o["vin"].location=(-.35,.2,2.62);o["sani"].location=(.35,.2,2.55);o["sani"].scale=(.82,)*3;cam=((0,-2.2,2.6),(0,.2,2.35),.02)
    elif k=="5": l.mofo(0);l.porta(e(t,.2,d*.7));cam=LARGO
    else: l.mofo(0);cam=((-.6+.6*u,-4.2,2.5),(0,0,1.3),.02)
    return cam
def etiqueta(k,t,d):
    return {"abre":("MOFO NA BORRACHA","vm"),"1":("TOMADA E TORNEIRA","vm"),"2":("LIMPOU","vd") if t>d*.75 else ("ABRA AS DOBRAS","am"),"3":("GAVETA DO SABÃO","am"),"4":("SEM ROUPA","am"),"!":("NUNCA MISTURE","vm"),"5":("PORTA ABERTA","vd"),"fim":("SEM CHEIRO","vd")}.get(k)
