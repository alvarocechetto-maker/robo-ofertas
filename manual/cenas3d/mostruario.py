"""Mostruário das peças prontas (não é tema): abre = ar-condicionado pingando, 1 = filtro, 2 = lavadora com mofo, 3 = gaveta. Serve de modelo para criar ar_condicionado_pingando.py e maquina_de_lavar.py."""
from kit3d import *
import pecas3d as P
CASA="ar"
def montar():
    o={}
    if CASA=="ar":
        P.parede_lisa();P.luz_sala();o["ar"]=P.ar_split();o["g"]=P.gotas_caindo(7);o["balde"]=P.balde();P.planta(1.75,1.2,1.3)
        o["poca"]=retalho((-.3,1.1,.012),.6,P.molhado(),4,0,.22)
    else:
        piso_parede("DCE3E3","AEB6B5","84807A",.5,.5,rejc="6A655C");P.luz_sala();o["lav"]=P.lavadora();o["vin"]=P.vinagre();o["pano"]=P.pano()
        o["vin"].location=(-.5,.2,2.62);P.planta(1.5,1.2,1.0)
    return o
def pose(o,k,t,d):
    if CASA=="ar":
        a=o["ar"];a.tampa(0 if k=="abre" else 1);a.filtro(0 if k=="abre" else 1);P.pinga(o["g"],-.3,1.45,2.95,.05,t,1.2);o["balde"].location=(0,0,-30) if k=="abre" else (-.3,1.35,0)
        return ((.9,-5.6,2.2),(0,1.5,1.85),0) if k=="abre" else ((-.6,-2.6,3.0),(-.3,1.4,2.9),0)
    l=o["lav"];l.porta(1);l.mofo(1);l.gaveta(0 if k=="2" else 1);l.gira(t);o["pano"].location=(0,0,-30)
    return ((.55,-3.3,1.75),(0,-.1,.95),0) if k=="2" else ((-.5,-3.6,2.6),(-.1,0,1.35),0)
def etiqueta(k,t,d): return None
