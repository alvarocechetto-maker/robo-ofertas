src=open('build.py').read().split("# ep1: remapeia")[0]
exec(src)
lib=lib.replace("DUR=+(process.env.DUR||21)","DUR=41.5")
fr=fr.replace("function frame(T){","function frameA(T){").replace("bar(T);","")
s2=open('scene2.js').read()
def q(a,b):
    global s2
    assert a in s2,a
    s2=s2.replace(a,b)
q("PAL=['#a83a3c','#7a2a44','#4a1d42','#4b2038','#2b1428','#6a2a45'];let TT=0;","const PV=['#a83a3c','#7a2a44','#4a1d42','#4b2038','#2b1428','#6a2a45'];let TT=0;")
q("BGX=()=>{","const VULC=()=>{")
q("R1=1600","R1=1560");q("[1760,0]]","[1880,0]]");q("hx=1760;","hx=1880;");q("puff(1760+","puff(1880+")
q("off-down*150","off-down*50");q("hero(hx+down*70","hero(hx+down*185");q("puff(hx+70+","puff(hx+185+")
q("lerp(430,hx-270,ez((T-9.5)/.6))","lerp(430,hx-270+down*70,ez((T-9.5)/.6))")
# meteoros atras do caminhao
q("truck(tx,CL+16,S(T*21)*.014","fire(T,4);truck(tx,CL+16,S(T*21)*.014");q("T,true);fire(T,4);heat();","T,true);heat();")
q("c.restore();fire(T,3);heat();","c.restore();heat();");q("sky(cam*.6);","sky(cam*.6);fire(T,3);")
q("function frame(T){TT=T;","function frameC(T){TT=T;PAL=PV;BGX=VULC;");q("bar(T);","")
q("['A lava tá chegando','e a carga DERRETE!']","['Agora é um','VULCÃO?!']")
open('long.cjs','w').write(lib+br+fr+s2+open('extra.js').read()+main)
