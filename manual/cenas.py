from kit import *
from math import sin,cos,pi
# ------------------------------------------------ PIA
def _u(c,dy=0,suj=1,ang=0,nut=0):
    c.save();c.translate(0,dy)
    def path():
        c.new_path();c.move_to(480,900);c.line_to(480,1060);c.arc_negative(590,1060,110,pi,0);c.line_to(700,960)
    c.set_line_cap(0)
    for k,lw in((CZ3,104),(hx("ECEFF1"),88)): path();cor(c,k);c.set_line_width(lw);c.stroke()
    if suj>0:
        c.new_path();c.arc_negative(590,1060,118,pi*.93,pi*.07);cor(c,(*MR,suj));c.set_line_width(62);c.stroke()
        for i in range(6):
            a=pi*(.2+.12*i);circ(c,590+112*cos(a),1060+112*sin(a),13+i%3*4,(*MR2,suj))
    c.restore()
def _porca(c,x,y,t=0):
    rr(c,x-70,y-28,140,56,12,AM,ESC,6)
    for i in range(5):
        q=((i*28+t*60)%140)-70; linha(c,[(x+q*.94,y-18),(x+q*.94,y+18)],(*ESC,.5),5)
def _pia(c,agua=0,cheia=0,torn=False,bica=True):
    rr(c,120,470,840,860,20,(0,0,0,.22));rr(c,90,520,900,46,12,CZ)
    poli(c,[(270,566),(690,566),(650,720),(310,720)],CZ2,CZ3,8)
    if cheia: 
        poli(c,[(285,590),(675,590),(645,708),(315,708)],hx("7FA9A0"));[circ(c,340+i*52,598+(i%2)*6,12,(1,1,1,.6)) for i in range(6)]
    if bica: linha(c,[(760,520),(760,400),(560,400),(560,440)],CZ3,48);linha(c,[(760,520),(760,400),(560,400),(560,440)],CZ,34);rr(c,725,335,70,40,14,VM if torn else AZ2)
    c.set_line_cap(0)
    for k,lw in((CZ3,104),(hx("ECEFF1"),88)):
        for p in([(480,720),(480,850)],[(700,920),(700,900),(960,900)]): c.new_path();[c.line_to(*q) for q in p];cor(c,k);c.set_line_width(lw);c.set_line_join(0);c.stroke()
    if agua: linha(c,[(560,460),(560,700)],AZ,26)
def _balde(c,x,y):
    poli(c,[(x-150,y),(x+150,y),(x+115,y+190),(x-115,y+190)],AZ2,ESC,8);rr(c,x-165,y-18,330,36,16,AZ,ESC,6)
def pia_entupida(c,k,t,d):
    if k=="abre": _pia(c,cheia=1,bica=False);_u(c);_porca(c,480,880);_porca(c,700,950);errado(c,860,640,70,ease(t,.3,.6))
    elif k=="onde":
        _pia(c,cheia=1);_u(c);_porca(c,480,880);_porca(c,700,950);circ(c,590,1090,200+10*sin(t*6),None,AM,12);seta(c,250,1290,420,1200);pill(c,"SIFÃO",230,1330,AM,ESC,50)
    elif k=="1":
        p=ease(t,.6,1.4);_pia(c,cheia=0,torn=True);_u(c);_porca(c,480,880);_porca(c,700,950);_balde(c,590,1230+(1-p)*400);pill(c,"FECHADA",880,290,VM,BR,36)
    elif k=="2":
        p=ease(t,d*.55,d*.85);_pia(c);_balde(c,590,1300);_u(c,p*110,1)
        for x,y in((480,880),(700,950)): _porca(c,x,y+p*90,-t*3 if p<.1 else 0)
        if p<.5: gira(c,480,880,112,t);gira(c,700,950,112,t)
        for i in range(3):
            if p>.3: gota(c,540+i*50,1190+((t*300+i*60)%110),10)
    elif k=="3":
        rr(c,160,900,760,420,40,CZ,CZ3,10);rr(c,200,960,680,330,30,AZ);s=1-ease(t,.5,d*.85)
        c.save();c.translate(540,1040);c.rotate(.15*sin(t*2));c.translate(-590,-1050);_u(c,0,s);c.restore()
        x=540+120*sin(t*7);c.save();c.translate(x,1120);c.rotate(.5);rr(c,-20,-330,40,260,18,TJ,ESC,5);rr(c,-60,-80,120,70,14,TJ,ESC,5);[linha(c,[(-48+i*24,-10),(-48+i*24,36)],BR,9) for i in range(5)];c.restore()
        for i in range(12): circ(c,240+i*56,965+14*sin(t*3+i),22+i%3*8,(1,1,1,.85))
        linha(c,[(540,600),(540,700)],CZ3,60);linha(c,[(540,730),(540,880)],AZ,26)
    elif k in("4","fim"):
        p=1 if k=="fim" else ease(t,.1,.8);q=k=="fim" or t>d*.5
        _pia(c,agua=q);_u(c,(1-p)*110,0);_porca(c,480,880+(1-p)*90,t*3 if p<1 else 0);_porca(c,700,950+(1-p)*90)
        if .1<p and t<d*.5 and k=="4": gira(c,480,880,112,t,sent=1);gira(c,700,950,112,t,sent=1)
        if q:
            c.set_line_cap(1);c.new_path();c.move_to(480,730);c.line_to(480,1060);c.arc_negative(590,1060,110,pi,0);c.line_to(700,900);c.line_to(950,900);cor(c,AZ2);c.set_line_width(34);c.set_dash([50,34],-t*260);c.stroke();c.set_dash([])
            certo(c,260,1120,90,1 if k=="fim" else ease(t,d*.6,d*.75))
    elif k=="!":
        c.save();c.translate(0,10*0);rr(c,350,700,380,560,50,hx("7B4FA3"),ESC,10);rr(c,455,590,170,120,20,AM,ESC,8);rr(c,385,860,310,250,20,BR);txt(c,"DESEN-",540,930,60,ESC,"c");txt(c,"TUPIDOR",540,995,60,ESC,"c");poli(c,[(540,1015),(590,1095),(490,1095)],AM,ESC,5);txt(c,"!",540,1087,58,ESC,"c")
        for i in range(3): gota(c,800+i*55,800+i*90+12*sin(t*5+i),24,hx("B388FF"))
        errado(c,730,1230,110,ease(t,.2,.5));c.restore()
# ------------------------------------------------ AR-CONDICIONADO
def _ar(c,y=620,aba=0,liga=False):
    rr(c,120,y,840,270,50,BR,CZ3,8);rr(c,170,y+205,740,30,15,GR)
    if aba>0: poli(c,[(150,y+20),(930,y+20),(960,y+20-170*aba),(120,y+20-170*aba)],hx("F5F7F8"),CZ3,8);rr(c,160,y+30,760,160,20,GR)
    else: linha(c,[(170,y+150),(910,y+150)],CZ,6)
    circ(c,880,y+180 if not aba else y+235,9,VD if liga else VM)
def _tela(c,x,y,w,h,suj=1,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);rr(c,-w/2,-h/2,w,h,16,hx("B3E5FC"),AZ2,10)
    n=int(w/34)
    for i in range(1,n): linha(c,[(-w/2+i*w/n,-h/2+8),(-w/2+i*w/n,h/2-8)],(*AZ2,.5),3)
    for i in range(1,int(h/34)): linha(c,[(-w/2+8,-h/2+i*34),(w/2-8,-h/2+i*34)],(*AZ2,.5),3)
    if suj>0:
        rr(c,-w/2+8,-h/2+8,w-16,h-16,10,(*hx("6D5F50"),.62*suj))
        for i in range(26): circ(c,((i*.618034)%1-.5)*(w-60),((i*.754878+.3)%1-.5)*(h-60),9+i%4*5,(*hx("4E4238"),.8*suj))
    c.restore()
def _vento(c,y,t,k,n=5,L=300):
    for i in range(n):
        x=230+i*155;pts=[(x+26*sin(j/4-t*6+i),y+j*L/20) for j in range(21)];linha(c,pts,k,14)
def ar_condicionado(c,k,t,d):
    if k=="abre": _ar(c,liga=True);_vento(c,930,t,(*VM,.75));rr(c,790,1030,170,170,30,ESC,VM,8);txt(c,"30°",875,1140,74,BR,"c")
    elif k=="onde":
        _tela(c,540,900,720,300);_vento(c,560,t,AZ,5,170);[linha(c,[(310+i*230,1070),(310+i*230,1130+14*sin(t*5+i))],(*AZ,.5),10) for i in range(3)];pill(c,"FILTRO SUJO",540,1240,VM,BR,50)
    elif k=="1":
        rr(c,240,560,600,760,40,CZ,CZ3,10);rr(c,300,640,480,600,24,BR)
        p=ease(t,.6,1)
        for i in range(3):
            x=350+i*140;rr(c,x,760,100,330,16,GR);y=790+(170 if i==1 and p>0 else 0)*p;rr(c,x+18,y,64,100,12,VM if i==1 and p>.5 else VD)
        txt(c,"AR",540,735,44,ESC,"c");pill(c,"DESLIGADO" if p>.5 else "LIGADO",540,1180,VM if p>.5 else VD,BR,46)
        if p<1: seta(c,540,1010-60+40*sin(t*6),540,1110,AM)
    elif k=="2":
        p=ease(t,.2,.9);q=ease(t,1.1,d*.9);_ar(c,760,max(p,.02));
        for x in(340,740): _tela(c,x,870+q*260,330,170)
        seta(c,540,1010,540,1180)
    elif k=="3":
        s=1-ease(t,.4,d*.8);linha(c,[(540,520),(540,600)],CZ3,70)
        for i in range(-2,3): linha(c,[(540+i*14,640),(540+i*70,790)],(*AZ,.9),16)
        _tela(c,540,960,680,330,s,.03*sin(t*3));
        for i in range(10): circ(c,250+i*64,900+((t*60+i*37)%220),16+i%3*7,(1,1,1,.8))
        for i in range(7): circ(c,270+i*90,1150+((t*220+i*43)%170),8,(*hx("6D5F50"),max(s,.12)))
        rr(c,800,1120,130,200,24,AM,ESC,7);rr(c,835,1070,60,56,10,VM,ESC,6);txt(c,"NEUTRO",865,1235,27,ESC,"c")
    elif k=="4":
        circ(c,860,600,80,AM);[linha(c,[(860+110*cos(a+t),600+110*sin(a+t)),(860+145*cos(a+t),600+145*sin(a+t))],AM,14) for a in[i*pi/4 for i in range(8)]]
        poli(c,[(110,760),(500,600),(880,760)],TJ,ESC,8);rr(c,480,760,30,560,6,MR);rr(c,130,770,720,550,0,(0,0,0,.18));linha(c,[(150,860),(840,860)],BR,8)
        for x in(320,680):
            _tela(c,x,1000,280,220,0,.04*sin(t*2+x));rr(c,x-90,845,20,50,6,AM);rr(c,x+70,845,20,50,6,AM)
            for i in range(3): 
                if t<d*.6: gota(c,x-70+i*70,1150+((t*160+i*50)%120),11)
        pill(c,"SOMBRA",540,1290,ESC,BR,44)
    elif k=="5":
        q=1-ease(t,.1,1);_ar(c,600,max(q,.0) if q>.02 else 0)
        if q>.02:
            for x in(340,740): _tela(c,x,710+q*300,330,170,0)
        p=max(.01,ease(t,1,1.4));c.save();c.translate(540,1130);c.scale(p,p);rr(c,-190,-160,380,340,30,BR,ESC,8);rr(c,-190,-160,380,90,30,VM);txt(c,"15",0,95,170,ESC,"c");txt(c,"DIAS",0,150,46,ESC,"c");c.restore()
    elif k=="fim": _ar(c,640,0,True);_vento(c,950,t,AZ);certo(c,880,1280,80);pill(c,"GELANDO",540,1310,AZ,ESC,50)
# ------------------------------------------------ VASO
def _vaso(c,tampa=0,ca=AZ,cb=AZ,vaza=0,t=0):
    c.save();c.translate(0,-260*0);c.translate(-tampa*30,-tampa*130);c.translate(350,560);c.rotate(-.18*tampa);rr(c,-180,-30,360,56,18,BR,CZ3,8);circ(c,0,-40,24,CZ2,CZ3,5);c.restore()
    rr(c,190,590,320,350,26,hx("F4F7F8"),CZ3,10);rr(c,218,660,264,252,12,ca)
    c.new_path();c.move_to(420,960);c.line_to(900,960);c.curve_to(900,1130,790,1190,700,1200);c.line_to(720,1320);c.line_to(400,1320);c.line_to(420,1200);c.close_path();pinta(c,hx("F4F7F8"),CZ3,10)
    rr(c,400,930,520,48,24,BR,CZ3,8)
    c.new_path();c.move_to(530,1040);c.line_to(850,1040);c.curve_to(830,1120,740,1150,690,1150);c.curve_to(620,1150,550,1120,530,1040);c.close_path();pinta(c,cb,CZ3,6)
    rr(c,330,912,40,90,8,CZ2);
    if vaza: linha(c,[(470,985),(540,1005),(580+10*sin(t*8),1060)],ca,12)
def _mix(a,b,p): return tuple(x+(y-x)*p for x,y in zip(a,b))
def vaso_vazando(c,k,t,d):
    if k=="abre":
        c.save();c.translate(540,900);c.rotate(-.05);rr(c,-270,-330,540,680,24,BR,CZ3,8);rr(c,-270,-330,540,110,24,AZ2);txt(c,"CONTA DE ÁGUA",0,-255,48,BR,"c")
        for i,h in enumerate((90,110,120,310)):
            p=ease(t,.1+i*.12,.4+i*.12);rr(c,-210+i*110,240-h*p,84,h*p,10,VM if i==3 else AZ)
        linha(c,[(-230,250),(230,250)],CZ3,8);c.restore();seta(c,760,900,860,600,VM,24);gota(c,250,1290,50)
    elif k=="onde": _vaso(c,vaza=1,t=t);pill(c,"SEM BARULHO",740,640,AM,ESC,42);pill(c,"CHÃO SECO",740,740,AM,ESC,42);circ(c,555,1030,90+8*sin(t*6),None,VM,10)
    elif k=="1": _vaso(c,ease(t,.3,1.1));seta(c,620,720,620,520)
    elif k=="2":
        p=ease(t,.7,d*.9);_vaso(c,1,_mix(AZ,RX,p))
        c.save();c.translate(420,520+8*sin(t*4));c.rotate(.5);rr(c,-26,-210,52,150,24,VM,ESC,6);rr(c,-18,-70,36,110,10,(*RX,.9),ESC,5);c.restore()
        for i in range(2): gota(c,385,580+((t*260+i*55)%110),14,RX)
        pill(c,"CORANTE",700,560,RX,BR,46)
    elif k=="3":
        relogio(c,540,860,270,.333*ease(t,.1,d*.8)*1.0);txt(c,"20 MIN",540,1250,110,AM,"c");pill(c,"NÃO DÊ DESCARGA",540,1340,VM,BR,42)
    elif k=="4": p=ease(t,.4,d*.5);_vaso(c,0,RX,_mix(AZ,RX,p),1,t);circ(c,690,1090,200+8*sin(t*6),None,AM,12);pill(c,"VAZANDO",740,740,VM,BR,60) if p>.8 else None
    elif k=="5":
        rr(c,230,560,620,700,40,hx("F4F7F8"),CZ3,12);rr(c,270,760,540,460,10,(*AZ,.85));rr(c,505,640,70,520,20,CZ2,CZ3,6)
        p=ease(t,.8,1.4);q=ease(t,1.4,2)
        c.save();c.translate(p*330*1.5,0);rr(c,420,1160,240,50,22,MR2,ESC,6) if p<.98 else None;c.restore()
        if q>0: rr(c,420-(1-q)*600,1160,240,50,22,VD,ESC,6)
        rr(c,490,1220,100,120,8,CZ2,CZ3,6);circ(c,540,1185,170+8*sin(t*6),None,AM,10);pill(c,"VEDAÇÃO",540,620,AM,ESC,48)
    elif k=="fim": _vaso(c);pill(c,"PASSOU",720,640,VD,BR,54);pill(c,"VAZOU",720,770,VM,BR,54)
# ------------------------------------------------ BUCHA E BROCA
def _bucha(c,x,y,L=260,h=84,k=VM,n=None):
    poli(c,[(x,y-h/2),(x+L*.9,y-h/2),(x+L,y-h*.3),(x+L,y+h*.3),(x+L*.9,y+h/2),(x,y+h/2)],k,ESC,6);linha(c,[(x+L*.4,y),(x+L*.97,y)],ESC,7)
    for i in range(4): linha(c,[(x+L*(.45+i*.13),y-h/2),(x+L*(.5+i*.13),y-h*.2)],(*ESC,.6),5);linha(c,[(x+L*(.45+i*.13),y+h/2),(x+L*(.5+i*.13),y+h*.2)],(*ESC,.6),5)
    rr(c,x-14,y-h*.62,22,h*1.24,6,k,ESC,5)
    if n: txt(c,n,x+L*.2,y+h*.24,h*.7,BR,"c")
def _broca(c,x,y,L=420,h=56,n=None,fita=None,g=0):
    rr(c,x,y-h*.42,L*.3,h*.84,6,CZ2,ESC,6);xa=x+L*.3;xb=x+L
    c.save();c.rectangle(xa,y-h/2-4,L*.7+6,h+8);c.clip();poli(c,[(xa,y-h/2),(xb-24,y-h/2),(xb,y),(xb-24,y+h/2),(xa,y+h/2)],CZ,ESC,6)
    for i in range(-2,14): xx=xa+i*38+(g*38)%38;linha(c,[(xx,y+h/2),(xx+30,y-h/2)],CZ3,9)
    c.restore()
    if n: txt(c,n,x+L*.15,y+h*.3,h*.8,ESC,"c")
    if fita is not None: rr(c,x+L-fita-22,y-h*.68,44,h*1.36,8,AM,ESC,5)
def _furadeira(c,x,y,t=0):
    poli(c,[(x-290,y+60),(x-170,y+60),(x-200,y+340),(x-320,y+340)],GR,ESC,8);rr(c,x-360,y-95,330,180,40,AZ2,ESC,8);rr(c,x-50,y-48,70,96,14,GR,ESC,6);rr(c,x-330,y-50,120,24,10,(1,1,1,.4));rr(c,x-165,y+70,30,60,10,VM)
def _parede(c,x,w=320,y=500,h=820,furo=None,fy=880,fh=84,fl=270,drywall=False):
    rr(c,x,y,w,h,8,PAR if drywall else TJ,ESC,8)
    if not drywall:
        c.save();c.rectangle(x+4,y+4,w-8,h-8);c.clip()
        for i in range(12): linha(c,[(x,y+i*82),(x+w,y+i*82)],(*PAR,.7),8);[linha(c,[(x+q+(i%2)*80,y+i*82),(x+q+(i%2)*80,y+i*82+82)],(*PAR,.7),8) for q in(0,160,320)]
        c.restore();rr(c,x-6,y,34,h,4,PAR,ESC,5)
    if furo: 
        c.new_path();c.rectangle(x-12,fy-fh/2,furo,fh);pinta(c,hx("3A2418"))
def bucha_broca(c,k,t,d):
    if k=="abre": 
        _furadeira(c,470,820);_broca(c,490,820,380,56)
        for i,n in enumerate("5678"): circ(c,280+i*175,1250,66,ESC,AM,7);txt(c,n,280+i*175,1277,76,AM if int(t*4)%4==i else BR,"c")
    elif k=="1":
        q=t>d*.42;n="8" if q else "6";z=1.25 if q else 1
        rr(c,110,560,860,330,36,(0,0,0,.25));rr(c,110,960,860,330,36,(0,0,0,.25));txt(c,"BUCHA",160,640,50,AM);txt(c,"BROCA",160,1040,50,AM)
        _bucha(c,330,760,400,104*z,VM if not q else AZ2,n);_broca(c,250,1170,600,76*z,n);circ(c,540,925,62,AM,ESC,7);txt(c,"=",540,956,90,ESC,"c")
    elif k=="2":
        _bucha(c,500,700,330,92,VM,"6");_broca(c,180,960,650,70,None,330 if t>d*.5 else None)
        if t>d*.5: seta(c,500,1200,500,1060);pill(c,"FITA = LIMITE DO FURO",540,1250,AM,ESC,46)
        linha(c,[(500,780),(500,900)],AM,7,[16,16]);linha(c,[(830,780),(830,900)],AM,7,[16,16])
    elif k=="3":
        rr(c,110,500,860,820,10,PAR,ESC,8);a=.28+.12*sin(t*6)
        for x in(330,750): c.new_path();c.rectangle(x-70,506,140,808);pinta(c,(*VM,a));linha(c,[(x,520),(x,1300)],AM if x==330 else AZ2,12,[26,20])
        rr(c,250,920,160,190,18,BR,CZ3,8);[circ(c,330+q,1015+w,11,ESC) for q,w in((-32,0),(32,0),(0,14))]
        rr(c,710,900,80,50,10,CZ2,ESC,6);linha(c,[(750,950),(750,1010),(690,1010),(690,1050)],CZ2,36);rr(c,700,860,100,32,14,CZ3)
        errado(c,330,640,66,ease(t,.3,.6));errado(c,750,640,66,ease(t,.5,.8));certo(c,540,760,66,ease(t,1.5,1.8))
    elif k=="4":
        p=ease(t,.5,d*.85);_parede(c,700,270,furo=20+250*p if p>0 else None,fh=56);x=440+p*240-0
        _broca(c,x-60,880,330,56,None,262,t*30);_furadeira(c,x-60,880)
        for i in range(8): 
            if p>0 and p<1: circ(c,680-((t*260+i*41)%150),900+((t*300+i*67)%300),7+i%3*3,TJ)
        rr(c,130,560,160,90,40,(*AZ,.6),ESC,10);rr(c,310,560,160,90,40,(*AZ,.6),ESC,10);linha(c,[(285,590),(315,590)],ESC,10);pill(c,"ÓCULOS",300,720,AM,ESC,38)
    elif k=="5":
        p=ease(t,.1,1);q=ease(t,1.3,d*.9);_parede(c,560,400,furo=300);_bucha(c,250+p*310,880,275,84)
        if t>1.1:
            x=130+q*400;c.save();rr(c,x,845,30,70,8,CZ2,ESC,6);_l=300;poli(c,[(x+30,862),(x+_l-40,862),(x+_l,880),(x+_l-40,898),(x+30,898)],CZ,ESC,5)
            for i in range(9): linha(c,[(x+50+i*25,900),(x+62+i*25,860)],CZ3,6)
            c.restore();gira(c,x-10,880,90,t,sent=1) if q<1 else certo(c,300,1150,90)
    elif k=="!":
        _parede(c,300,60,520,760,drywall=True);_parede(c,720,60,520,760,drywall=True);txt(c,"OCO",540,1180,70,(1,1,1,.5),"c")
        _bucha(c,290,700,240,70);errado(c,190,700,64,ease(t,.3,.6));rr(c,270,965,220,50,10,AZ2,ESC,6);poli(c,[(370,960),(470,860),(490,965)],AZ2,ESC,6);poli(c,[(370,1020),(470,1120),(490,1015)],AZ2,ESC,6);certo(c,190,990,64,ease(t,.9,1.2))
    elif k=="fim":
        rr(c,110,600,860,700,10,PAR,ESC,8);rr(c,230,1010,620,44,8,MR,ESC,6);[poli(c,[(x,1054),(x+40,1054),(x,1120)],MR2) for x in(300,760)]
        for i,(x,h,k2) in enumerate(((290,180,VM),(350,220,AZ2),(405,160,AM),(455,200,VD))): rr(c,x,1010-h,50,h,6,k2,ESC,5)
        poli(c,[(660,900),(790,900),(770,1010),(680,1010)],TJ,ESC,6);[circ(c,725+50*cos(a),850+42*sin(a),44,VD) for a in(0,2,4)];certo(c,870,720,70)
# ------------------------------------------------ GELADEIRA
def _gel(c,t=0):
    rr(c,300,500,480,820,40,hx("ECEFF1"),CZ3,12);linha(c,[(306,780),(774,780)],CZ3,12);rr(c,345,600,26,130,12,CZ2);rr(c,345,830,26,220,12,CZ2);rr(c,340,1318,70,24,6,GR);rr(c,670,1318,70,24,6,GR)
def _lado(c,gap=0,px=0,frio=0,t=0):
    rr(c,120,500,500,820,30,hx("DCE7EC"),CZ3,12);rr(c,165,550,455,720,16,hx("B3E5FC"));[rr(c,165,y,400,16,4,(1,1,1,.8)) for y in(760,1000)]
    for x,y,k2 in((240,680,VD),(380,690,VM),(260,920,AM),(420,930,VD)): circ(c,x,y+10,52,k2,ESC,5)
    rr(c,470+px,840,480,120,4,BR,CZ2,5);[linha(c,[(690+px+20,y),(690+px+230,y)],CZ,7) for y in(875,900,925)]
    rr(c,620+gap,500,36,820,10,GR,ESC,4);rr(c,656+gap,490,90,840,24,hx("ECEFF1"),CZ3,10)
    if px<250 or True:
        rr(c,745+gap+0,840,max(0,950+px-745-gap),120,4,BR,CZ2,5)
    if frio: [linha(c,[(660+j*16,560+i*130+14*sin(j/1.6-t*7)) for j in range(16)],AZ,14) for i in(0,1,3,4,5)]
def geladeira_papel(c,k,t,d):
    if k=="abre": 
        _gel(c);poli(c,[(860,560),(800,720),(850,720),(815,860),(930,680),(870,680),(915,560)],AM,ESC,7);rr(c,690,960,210,150,4,BR,CZ2,5);rr(c,120,700,150,56,28,VM);txt(c,"R$",195,745,50,BR,"c");seta(c,195,920,195,780,VM)
    elif k=="1": g=130*(1-ease(t,.5,1.3));_lado(c,g);seta(c,960,660,800,660) if g>5 else certo(c,880,660,60)
    elif k=="2": _lado(c,0,10+10*sin(t*9));seta(c,800,1080,980,1080,AM,24)
    elif k=="ok": _lado(c,0,6*sin(t*20) if t<.8 else 0);certo(c,880,1130,100,ease(t,.3,.6));pill(c,"VEDANDO",880,1290,VD,BR,44)
    elif k=="!": p=ease(t,.2,1);_lado(c,10,p*210,1,t);errado(c,900,1150,90,ease(t,.6,.9));pill(c,"AR FRIO SAINDO",800,1290,VM,BR,40)
    elif k=="3":
        rr(c,120,560,840,720,40,hx("ECEFF1"),CZ3,10);rr(c,220,660,640,520,50,None,GR,64);rr(c,220,660,640,520,50,None,CZ3,10);a=ease(t,.2,d*.85)
        P=[(220,660),(860,660),(860,1180),(220,1180),(220,660)];L=[640,520,640,520];s=a*sum(L);i=0
        for j in range(22):
            q=j/22
            if q>a:
                u=q*sum(L);m=0
                while u>L[m]: u-=L[m];m+=1
                x=P[m][0]+(P[m+1][0]-P[m][0])*u/L[m];y=P[m][1]+(P[m+1][1]-P[m][1])*u/L[m];circ(c,x+(j%3-1)*12,y+(j%2)*12,15,MR)
        while i<3 and s>L[i]: s-=L[i];i+=1
        x=P[i][0]+(P[i+1][0]-P[i][0])*min(1,s/L[i]);y=P[i][1]+(P[i+1][1]-P[i][1])*min(1,s/L[i]);c.save();c.translate(x,y+10*sin(t*14));c.rotate(.2);rr(c,-80,-64,160,128,24,AZ,ESC,7);linha(c,[(-40,-20),(40,-20)],BR,8);linha(c,[(-40,20),(40,20)],BR,8);c.restore()
        txt(c,"ÁGUA MORNA +",540,910,50,ESC,"c");txt(c,"DETERGENTE NEUTRO",540,970,50,ESC,"c")
    elif k=="4":
        _gel(c);P=[(780,600),(780,900),(780,1180),(540,500),(300,620),(300,1150)];n=min(len(P)-1,int(t/(d/6.2)))
        for i,(x,y) in enumerate(P):
            if i<n: certo(c,x,y,46)
        x,y=P[n];rr(c,x-(110 if x<400 else 0)-(50 if x==540 else 0),y-(100 if x==540 else 45),110,100,4,BR,AM,8)
    elif k=="fim": _gel(c);rr(c,750,900,170,130,4,BR,CZ2,5);pill(c,"SEGUROU",200,1120,VD,BR,44);pill(c,"CAIU",200,1230,VM,BR,44)
# ------------------------------------------------ TAPAR FURO
def _corte_parede(c,massa=0,afunda=0,anc=None):
    _parede(c,480,440,500,820,furo=300,fy=880,fh=100)
    if anc is not None: _bucha(c,480-anc,880,270,92)
    if massa>0: c.new_path();c.rectangle(468+300*(1-massa)+0,830,300*massa,100);pinta(c,BR); 
    if massa>=1:
        e=26*(1-afunda*2);c.new_path();c.move_to(474,825);c.curve_to(474-e,850,474-e,910,474,935);c.close_path();pinta(c,BR if e>0 else hx("3A2418"))
def tapar_furo(c,k,t,d):
    w=lambda:rr(c,110,500,860,820,10,PAR,ESC,8)
    if k=="abre":
        w();p=ease(t,.5,1.2);circ(c,540,760,30,hx("3A2418"));[linha(c,[(540,760),(540+q,760+z)],hx("3A2418"),6) for q,z in((55,40),(-48,52),(60,-35))]
        c.save();c.translate(p*330,p*300);c.rotate(p*.25);rr(c,330,620,420,320,10,MR,ESC,8);rr(c,370,660,340,240,4,AZ);poli(c,[(370,900),(480,760),(560,840),(620,780),(710,900)],VD);circ(c,640,720,28,AM);c.restore()
        if p>=1: circ(c,540,760,110+8*sin(t*6),None,VM,11)
    elif k=="1":
        p=ease(t,.4,d*.75);_corte_parede(c,0,0,p*270);x=480-p*270
        c.save();c.translate(x-10,880);[ (c.save(),c.scale(1,q),poli(c,[(10,10),(-60,6),(-120,46),(-290,110),(-280,150),(-100,90),(10,40)],VM,ESC,7),c.restore()) for q in(1,-1)];circ(c,-90,0,22,CZ2,ESC,6);c.restore()
        if p>.3: [circ(c,420-((t*90+i*47)%200),960+((t*120+i*71)%260),8+i%3*4,(*PAR,.8)) for i in range(9)]
        seta(c,430,700,240,700)
    elif k=="2":
        p=ease(t,.3,d*.75);_corte_parede(c,max(.01,p));x=440;y=700+p*300
        c.save();c.translate(x,y);c.rotate(-.35);poli(c,[(34,-70),(34,70),(-120,40),(-120,-40)],CZ,ESC,7);rr(c,-330,-34,220,68,26,TJ,ESC,7);c.restore();rr(c,120,1120,260,200,20,BR,ESC,8);txt(c,"MASSA",250,1205,54,ESC,"c");txt(c,"CORRIDA",250,1260,48,ESC,"c")
    elif k=="3":
        a=ease(t,.3,d*.4);b=ease(t,d*.6,d*.85);_corte_parede(c,1,a*(1-b));relogio(c,270,700,150,min(1,t/(d*.45)));pill(c,"AFUNDOU?" if b<.5 else "2ª CAMADA",270,1050,VM if b<.5 else VD,BR,44)
        if t>d*.4: seta(c,270,950,430,885)
    elif k=="4":
        w();p=ease(t,0,d*.9);circ(c,540,860,120-40*p,(1,1,1,1-.6*p));x=540+95*cos(t*6);y=860+95*sin(t*6);rr(c,x-130,y-80,260,160,16,MR,ESC,7);rr(c,x-130,y+50,260,36,8,hx("E0A050"),ESC,5);txt(c,"LIXA FINA",x,y+14,40,BR,"c")
        [circ(c,300+i*62,1040+((t*110+i*59)%240),5+i%3*3,BR) for i in range(9)]
        rr(c,770,1100,170,110,46,hx("E3F2FD"),AZ2,7);linha(c,[(770,1130),(730,1100)],BR,7);linha(c,[(940,1130),(980,1100)],BR,7);pill(c,"MÁSCARA",855,1265,AM,ESC,34)
    elif k=="5":
        w();p=(t/d*1.1);circ(c,540,860,90,(1,1,1,.8));NV=hx("F6C9A8");y=600+470*abs(sin(t*2.2));xb=300+min(1,p)*300
        c.save();c.rectangle(114,504,852,812);c.clip();rr(c,300,560,max(1,xb-300)+180,640,30,PAR if 0 else hx("EFE4CF"));c.restore()
        rr(c,xb-60,y,260,96,30,AZ2,ESC,7);linha(c,[(xb+200,y+48),(xb+250,y+48),(xb+250,y+150),(xb+70,y+150),(xb+70,y+230)],CZ2,18);rr(c,xb+46,y+220,48,160,20,VM,ESC,6)
    elif k=="!":
        for i in range(5):
            for j in range(3): rr(c,130+i*166,510+j*130,154,118,8,hx("B2DFDB"),AZ2,4)
        linha(c,[(540,520),(540,600)],CZ2,24);poli(c,[(470,600),(610,600),(650,650),(430,650)],CZ2,ESC,6);[gota(c,450+i*45,700+((t*260+i*70)%170),12) for i in range(5)]
        for x,a,b,ok in((310,"MASSA","CORRIDA",0),(770,"MASSA","ACRÍLICA",1)):
            rr(c,x-170,980,340,280,26,BR,ESC,9);rr(c,x-185,950,370,56,20,CZ2,ESC,7);txt(c,a,x,1105,58,ESC,"c");txt(c,b,x,1170,58,ESC,"c");(certo if ok else errado)(c,x+140,1250,66,ease(t,.3+ok*.5,.6+ok*.5))
    elif k=="fim":
        w();[brilho(c,x,y,52,t) for x,y in((350,700),(700,640),(790,900),(300,980))];certo(c,540,830,120);c.save();c.translate(540,1130);c.rotate(.1*sin(t*4));circ(c,-110,0,62,None,AM,30);linha(c,[(-45,0),(150,0)],AM,30);linha(c,[(90,0),(90,50)],AM,26);linha(c,[(145,0),(145,60)],AM,26);c.restore()
# ------------------------------------------------ MOFO (30/12)
import random as _rd
_R=_rd.Random(7);_MF=[]
for _i in range(260):
    _cx,_cy=_R.choice([(250,600),(820,580),(560,640),(300,980),(760,1010)])
    _MF.append((_cx+_R.gauss(0,120),_cy+_R.gauss(0,95),_R.uniform(8,30),_R.random()))
_MF=[m for m in _MF if 140<m[0]<940 and 530<m[1]<1290]
def _sujo(x,lim): return x>130+840*lim
def _mofo(c,limpo=0,fade=0,mol=1.0,sp=None):
    rr(c,110,500,860,820,10,PAR,ESC,8)
    for x,y,r,q in _MF:
        if not _sujo(x,limpo): continue
        a=(.55+.4*q)*(1-fade)*mol
        if a<=0.02: continue
        circ(c,x,y,r*1.9,(.35,.38,.25,a*.12))
        circ(c,x,y,r*.75*(1-.3*fade),(.06+.08*q,.08+.06*q,.06,a*.85))
        circ(c,x+r*.5,y-r*.3,r*.35,(.02,.03,.02,a*.7))
    if 0<limpo<1:
        x=130+840*limpo;[brilho(c,x-60-i*90,620+i*170,30,i) for i in range(4)]
def _esponja(c,x,y,a=0):
    c.save();c.translate(x,y);c.rotate(a);rr(c,-120,-70,240,140,26,AM,ESC,7);rr(c,-120,30,240,40,12,VD,ESC,6);c.restore()
def _spray(c,x,y,s=1,jato=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-80,0,160,300,40,AZ,ESC,7);rr(c,-40,-60,80,70,10,BR,ESC,6);poli(c,[(-40,-60),(-40,-110),(-150,-110),(-150,-80),(-40,-70)],BR,ESC,6)
    linha(c,[(30,-50),(70,20)],CZ3,14);rr(c,-60,110,120,120,14,BR);txt(c,"MIX",0,190,44,ESC,"c")
    if jato: [circ(c,-170-((t*500+i*37)%300),-95+((i*53)%90)-45,6+i%3*3,(*AZ,.8)) for i in range(16)]
    c.restore()
def _frasco(c,x,y,a,b,k,tk=ESC):
    rr(c,x-110,y,220,330,30,k,ESC,8);rr(c,x-45,y-60,90,70,10,CZ2,ESC,6);rr(c,x-95,y+90,190,150,16,BR);txt(c,a,x,y+155,36,tk,"c");txt(c,b,x,y+205,36,tk,"c")
def _luva(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);k=hx("7E57C2")
    for i,dx in enumerate((-60,-20,20,60)): rr(c,dx-18,-150+abs(i-1.5)*14,36,140,18,k,ESC,5)
    c.save();c.translate(-80,-30);c.rotate(-.7);rr(c,-18,-80,36,110,18,k,ESC,5);c.restore()
    rr(c,-82,-40,164,170,40,k,ESC,6);rr(c,-70,120,140,80,14,hx("5E35B1"),ESC,5);c.restore()
def _janela(c,x,y,ab=0,t=0):
    rr(c,x,y,300,380,12,BR,ESC,8);rr(c,x+16,y+16,268,348,6,hx("BDE7F7"))
    circ(c,x+220,y+90,40,AM);rr(c,x+16+130*ab,y+16,138,348,6,(1,1,1,.55),ESC,5)
    if ab>.5: [linha(c,[(x+310+((t*220+i*60)%180),y+90+i*70),(x+380+((t*220+i*60)%180),y+90+i*70)],BR,8) for i in range(4)]
def tirar_mofo(c,k,t,d):
    if k=="abre":
        p=ease(t,.5,d*.85);_mofo(c,p);_esponja(c,130+840*p,800+120*sin(t*7),.2*sin(t*5))
    elif k=="1":
        _mofo(c);_janela(c,150,560,ease(t,.2,d*.5),t)
        a=ease(t,d*.35,d*.6);b=ease(t,d*.55,d*.8)
        if a>0: _luva(c,700,880,.9*a)
        if b>0:
            c.save();c.translate(700,1150);c.scale(b,b);rr(c,-110,-60,220,120,50,hx("E3F2FD"),AZ2,7);linha(c,[(-110,-20),(-160,-50)],BR,8);linha(c,[(110,-20),(160,-50)],BR,8);c.restore()
            pill(c,"LUVAS E MÁSCARA",540,1300,AM,ESC,40)
    elif k=="2":
        rr(c,110,500,860,820,10,(1,1,1,.12))
        _frasco(c,280,620,"ÁGUA","SANITÁRIA",BR);_frasco(c,800,620,"ÁGUA","",AZ)
        p=ease(t,.3,d*.7);_spray(c,540,900+40*(1-p),.8)
        seta(c,330,1000,440,1060);seta(c,750,1000,640,1060)
        if t>d*.45: pill(c,"VEJA O RÓTULO",540,1290,VM,BR,40)
    elif k=="3":
        _mofo(c,0,0,1);_spray(c,880,800,.75,1,t);relogio(c,280,1150,120,min(1,t/(d*.85)))
        pill(c,"10 MIN",280,1330,AM,ESC,40)
    elif k=="4":
        p=ease(t,.1,d*.8);_mofo(c,p);x=130+840*p;_esponja(c,x,760+180*sin(t*6),.25*sin(t*5))
        if p>.55: rr(c,x-480,1100,220,150,20,hx("90CAF9"),ESC,6);txt(c,"PANO",x-370,1190,40,ESC,"c")
    elif k=="!":
        _frasco(c,250,640,"ÁGUA","SANITÁRIA",BR);_frasco(c,830,640,"VINAGRE","",hx("FFF59D"))
        txt(c,"+",540,860,200,BR,"c");errado(c,540,1180,110,ease(t,.3,.7))
        for i in range(6):
            q=((t*.6+i/6)%1);circ(c,540+(i-2.5)*80+30*sin(t*2+i),560-q*200,40+30*q,(.75,.9,.45,.5*(1-q)))
    elif k=="5":
        _mofo(c,1);_janela(c,150,560,1,t)
        [brilho(c,x,y,46,t) for x,y in((620,650),(820,760),(560,960))]
        if t>d*.45:
            linha(c,[(900,520),(950,520)],AZ2,10);[gota(c,920,640+((t*200+i*90)%400),16,AZ2) for i in range(3)]
            pill(c,"VOLTOU? ACHE A UMIDADE",540,1300,VM,BR,36)
    elif k=="fim":
        _mofo(c,1);[brilho(c,x,y,52,t) for x,y in((350,700),(700,640),(790,900),(300,980))];certo(c,540,830,120)
# ------------------------------------------------ VASO ENTUPIDO (31/12)
def _oval(c,x,y,rx,ry,f=None,s=None,lw=6):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*pi);c.restore();pinta(c,f,s,lw)
_TURVA=hx("7D8F7A")
def _privada(c,nivel=1,t=0,gira=0,limpa=0,cheia_alerta=0):
    rr(c,330,440,420,250,26,hx("F4F7F8"),CZ3,10);rr(c,500,470,80,30,12,CZ2,CZ3,5)
    poli(c,[(400,1000),(680,1000),(640,1310),(440,1310)],hx("F4F7F8"),CZ3,10)
    _oval(c,540,900,320,200,hx("F4F7F8"),CZ3,10);_oval(c,540,905,262,152,CZ,CZ3,6)
    rx=95+150*nivel;ry=50+92*nivel;k=_mix(_TURVA,AZ,limpa)
    _oval(c,540,915+30*(1-nivel),rx,ry,k)
    if gira:
        for i in range(3):
            c.save();c.translate(540,915+30*(1-nivel));c.scale(1,ry/rx);c.new_path();a=t*5*gira+i*2.1;c.arc(0,0,rx*(.3+.2*i),a,a+2.2);c.restore();cor(c,(1,1,1,.55));c.set_line_width(8);c.stroke()
    if cheia_alerta:
        for i,(x,y) in enumerate(((250,960),(830,960),(290,1080))): gota(c,x,y+((t*120+i*40)%120),18,_TURVA)
def _detergente(c,x,y,a=0,p=0,t=0):
    c.save();c.translate(x,y);c.rotate(a);rr(c,-70,-150,140,300,40,VD,ESC,7);rr(c,-25,-210,50,70,10,BR,ESC,5);rr(c,-55,-40,110,110,12,BR);txt(c,"DET",0,30,40,ESC,"c");c.restore()
    if p: [circ(c,x-150-((t*40+i*9)%30),y+80+((t*400+i*50)%260),12,(*VD,.9)) for i in range(5)]
def _jarra(c,x,y,a=0,jato=0,t=0,vapor=1):
    c.save();c.translate(x,y);c.rotate(a);poli(c,[(-110,-140),(110,-140),(90,150),(-90,150)],(1,1,1,.85),CZ3,8);poli(c,[(-100,-40),(100,-40),(90,145),(-90,145)],(*AZ,.8));linha(c,[(110,-100),(170,-60),(170,60),(100,90)],CZ3,14);poli(c,[(-110,-140),(-160,-170),(-110,-110)],(1,1,1,.85),CZ3,6);c.restore()
    if jato: linha(c,[(x-150,y-120),(x-175,y+260)],(*AZ,.85),26)
    if vapor:
        for i in range(3): q=(t*.7+i/3)%1;linha(c,[(x-60+i*50+18*sin(t*3+i),y-170-q*140),(x-60+i*50-18*sin(t*3+i),y-230-q*140)],(1,1,1,.5*(1-q)),10)
def _desentupidor(c,x,y):
    linha(c,[(x,y),(x,y-430)],MR,34);linha(c,[(x,y),(x,y-430)],(*MR2,.5),8)
    c.new_path();c.move_to(x-120,y+60);c.curve_to(x-120,y-60,x+120,y-60,x+120,y+60);c.close_path();pinta(c,VM,ESC,7)
def vaso_entupido(c,k,t,d):
    if k=="abre":
        p=ease(t,d*.35,d*.9);_privada(c,1-.65*p,t,gira=p>0,limpa=.6*p,cheia_alerta=p<.05)
        if p<.05: pill(c,"QUASE TRANSBORDANDO",540,1330,VM,BR,38)
        else: seta(c,900,820,900,1000,AM,22);pill(c,"DESCEU!",540,1330,VD,BR,46)
    elif k=="1":
        p=ease(t,.2,d*.7);_privada(c,1-.15*p,t);_luva(c,860,880,.8*ease(t,d*.4,d*.7)+.01)
        pill(c,"NÃO DÊ DESCARGA",540,1330,VM,BR,40);errado(c,180,560,60,ease(t,.1,.4))
    elif k=="2":
        _privada(c,.85,t);_detergente(c,780,620,-.9,1,t)
        relogio(c,230,1170,110,min(1,t/(d*.9)));pill(c,"½ XÍCARA",780,1330,AM,ESC,42)
    elif k=="3":
        _privada(c,.85+.08*ease(t,.2,d*.6),t);_jarra(c,800,600,-.7,1,t)
        pill(c,"QUENTE, NÃO FERVENDO",540,1330,VM,BR,38)
    elif k=="4":
        q=ease(t,d*.55,d*.95);_privada(c,.9-.5*q,t,gira=q>0,limpa=.4*q)
        y=900-40*abs(sin(t*6)) if q<.5 else 860;_desentupidor(c,560,y)
        pill(c,"DESENTUPIDOR DE VASO",540,1330,AM,ESC,38)
    elif k=="5":
        _privada(c,1,t,cheia_alerta=1);seta(c,880,1000,880,760,VM,22)
        c.save();c.translate(230,1120);c.rotate(-.6);rr(c,-30,-130,60,200,20,CZ2,ESC,6);circ(c,0,-150,60,CZ2,ESC,6);circ(c,0,-170,26,hx("135F7C"));c.restore()
        pill(c,"PARE",540,1330,VM,BR,52)
    elif k=="fim":
        _privada(c,.35,t,limpa=1);[brilho(c,x,y,52,t) for x,y in((300,700),(780,700),(840,1050),(250,1050))];certo(c,540,1180,90)
# ------------------------------------------------ RALO COM MAU CHEIRO (01/01)
def _piso(c):
    rr(c,110,500,860,820,10,hx("DCE3E6"),ESC,8)
    for i in range(1,4): linha(c,[(110+i*215,500),(110+i*215,1320)],CZ2,5);linha(c,[(110,500+i*205),(970,500+i*205)],CZ2,5)
def _cheiro(c,x,y,t,a=1,n=4):
    if a<=0.02: return
    for i in range(n):
        q=(t*.55+i/n)%1;yy=y-q*360;xx=x+(i-1.5)*70
        c.new_path();c.move_to(xx,yy)
        for s in range(1,6): c.line_to(xx+28*sin(s*1.6+t*3+i),yy-s*28)
        cor(c,(.45,.7,.2,a*(1-q)));c.set_line_width(14);c.set_line_cap(1);c.stroke()
def _grelha(c,x,y,s=1,suja=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-190,-190,380,380,26,CZ,CZ3,10)
    for i in range(-2,3): rr(c,-150,-16+i*60,300,32,14,GR)
    c.restore()
def _ralo_topo(c,t,cheiro=1,grelha=1,suj=0):
    _piso(c);rr(c,330,690,420,420,30,CZ3)
    if not grelha:
        circ(c,540,900,150,GR,ESC,8);circ(c,540,900,110,hx("26323A"))
        for i in range(9): circ(c,540+80*cos(i*.7+1),900+70*sin(i*1.3),14+i%3*5,(*MR2,suj))
    else: _grelha(c,540,900)
    _cheiro(c,540,760,t,cheiro)
def _corte(c,agua=0,t=0,gas=1,jato=0):
    rr(c,110,500,860,180,10,hx("DCE3E6"),ESC,8);rr(c,440,500,200,40,6,CZ3)
    c.set_line_cap(0)
    def path(): c.new_path();c.move_to(540,540);c.line_to(540,980);c.arc_negative(670,980,130,pi,0);c.line_to(800,760);c.line_to(960,760)
    for k,lw in((CZ3,104),(hx("ECEFF1"),84)): path();cor(c,k);c.set_line_width(lw);c.stroke()
    if agua>0:
        h=agua*170;c.save();c.new_path();c.rectangle(0,1150-h,1080,h);c.clip();path();cor(c,AZ);c.set_line_width(80);c.stroke();c.restore()
    txt(c,"ESGOTO",880,1010,40,BR,"c")
    if gas>0:
        for i in range(5):
            q=(t*.5+i/5)%1;pts=[(960-q*0,760),(800,760),(800,980)]
            x=800 if q<.35 else 670+130*cos(pi*(q-.35)/.3) if q<.65 else 540;y=760+q*600 if q<.35 else 980+130*sin(pi*(q-.35)/.3) if q<.65 else 980-(q-.65)*1300
            circ(c,x,y,20,(.45,.7,.2,.8*gas))
        _cheiro(c,540,470,t,gas,3)
    if jato: linha(c,[(540,420),(540,520)],(*AZ,.9),26)
def ralo_mau_cheiro(c,k,t,d):
    if k=="abre":
        p=ease(t,d*.35,d*.7);_ralo_topo(c,t,1-p)
        if p>0 and p<1: _jarra(c,760,560,-.9,1,t,0)
        if p<.05: pill(c,"CHEIRO DE ESGOTO",540,1330,VM,BR,42)
        else: pill(c,"PAROU!",540,1330,VD,BR,48)
    elif k=="1": _corte(c,0,t,1);pill(c,"SECOU",300,1250,VM,BR,46)
    elif k=="2":
        p=ease(t,.3,d*.7);_corte(c,p,t,1-p,jato=p<.98);_jarra(c,700,430,-.9,0,t,0) if p<.98 else None
        if p>.9: pill(c,"VIRA UMA TAMPA",300,1250,VD,BR,40)
    elif k=="3":
        p=ease(t,.2,d*.4);_ralo_topo(c,t,.4,grelha=0,suj=1-ease(t,d*.5,d*.9))
        _grelha(c,540+380*p,900-330*p,.55)
        if t>d*.5: _esponja(c,540+90*sin(t*7),900+50*cos(t*7),.3*sin(t*5))
    elif k=="!":
        _frasco(c,250,640,"ÁGUA","SANITÁRIA",BR);_frasco(c,830,640,"VINAGRE","",hx("FFF59D"))
        txt(c,"+",540,860,200,BR,"c");errado(c,540,1180,110,ease(t,.3,.7))
        for i in range(6):
            q=((t*.6+i/6)%1);circ(c,540+(i-2.5)*80+30*sin(t*2+i),560-q*200,40+30*q,(.75,.9,.45,.5*(1-q)))
    elif k=="4":
        _corte(c,1,t,.8)
        c.save();c.translate(260,1180);c.rotate(-.6);rr(c,-30,-130,60,200,20,CZ2,ESC,6);circ(c,0,-150,60,CZ2,ESC,6);circ(c,0,-170,26,hx("135F7C"));c.restore()
        pill(c,"ENCANADOR",620,1250,AM,ESC,44)
    elif k=="fim":
        _ralo_topo(c,t,0);[brilho(c,x,y,52,t) for x,y in((300,650),(800,650),(820,1150),(260,1150))];certo(c,540,1200,80)
# ------------------------------------------------ ETANOL OU GASOLINA (extra de 01/01/2027)
GAS=hx("FF9F1C");ETA=hx("2FB86E");PRE=hx("14202A")
def _rs(v): return "R$ "+f"{v:.2f}".replace(".",",")
def _bomba(c,x,y,k,nome,preco,s=1,cp=AM):
    c.save();c.translate(x,y);c.scale(s,s)
    linha(c,[(165,120),(225,150),(235,430),(215,560),(180,520)],ESC,26)
    rr(c,-170,0,340,640,40,k,ESC,10);rr(c,-205,620,410,60,16,CZ3,ESC,8)
    rr(c,-140,40,280,170,18,PRE,ESC,8);txt(c,preco,0,148,ajusta(c,preco,76,250),cp,"c")
    rr(c,-140,250,280,90,20,BR);txt(c,nome,0,316,ajusta(c,nome,52,250),ESC,"c")
    gota(c,0,500,62,(1,1,1,.9))
    rr(c,145,60,50,120,14,GR,ESC,6);linha(c,[(170,70),(215,40)],GR,24)
    c.restore()
def _nota(c,x,y,a,s=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-95,-50,190,100,12,hx("8BD3A0"),hx("2C7A4B"),7);circ(c,0,0,30,hx("2C7A4B"));txt(c,"R$",0,13,34,BR,"c");c.restore()
def _calc(c,l1,l2):
    rr(c,230,520,620,800,50,GR,ESC,10);rr(c,275,565,530,220,24,hx("DDEFD8"),ESC,6)
    txt(c,l1,540,650,ajusta(c,l1,70,490),ESC,"c")
    if l2: txt(c,l2,540,755,ajusta(c,l2,92,490),hx("1B7F46"),"c")
    for i in range(4):
        for j in range(4): rr(c,280+j*135,825+i*118,112,94,20,GAS if j==3 else CZ)
    for i,l in enumerate(("789÷","456×","123-","0,=+")):
        for j,g in enumerate(l): txt(c,g,336+j*135,890+i*118,54,BR if j==3 else ESC,"c")
def _tecla(c,j,i,a):
    if a>0: rr(c,276+j*135,821+i*118,120,102,22,None,(*AM,a),12)
def _carro(c,x,y,k=AZ2):
    poli(c,[(x-210,y-110),(x-130,y-230),(x+120,y-230),(x+215,y-110)],k,ESC,10)
    poli(c,[(x-165,y-118),(x-110,y-202),(x-15,y-202),(x-15,y-118)],hx("CFEFFF"));poli(c,[(x+12,y-118),(x+12,y-202),(x+105,y-202),(x+165,y-118)],hx("CFEFFF"))
    rr(c,x-340,y-120,680,150,50,k,ESC,10);rr(c,x+285,y-85,50,40,14,AM);rr(c,x-335,y-85,40,40,12,VM)
    for q in(-200,200): circ(c,x+q,y+30,72,GR,ESC,8);circ(c,x+q,y+30,34,CZ)
def _regua(c,t,mark,y=900):
    X=lambda v:150+(v-.6)/.2*780
    rr(c,150,y,X(.7)-150,90,20,ETA);rr(c,X(.7),y,930-X(.7),90,20,GAS);c.new_path()
    return X
def etanol_gasolina(c,k,t,d):
    if k=="abre":
        for i in range(5):
            q=(t*.3+i/5)%1;_nota(c,60+q*960,565+22*sin(t*4+i*2),.25*sin(t*3+i*1.7),.78)
        _bomba(c,285,640,ETA,"ETANOL","4,15",.94);_bomba(c,770,640,GAS,"GASOLINA","6,00",.94,AM if int(t*5)%2==0 else VM)
        txt(c,"?",540,1010+10*sin(t*5),230,AM,"c")
        pill(c,"QUAL PESA MENOS NO BOLSO?",540,1340,VM,BR,42)
    elif k=="1":
        p=t/d;_calc(c,"6,00" if p<.45 else "6,00 ×" if p<.62 else "6,00 × 0,7","= ?" if p>.8 else "")
        _tecla(c,2,1,1-ease(t,.3,.9));
        if .45<p<.62: _tecla(c,3,1,1)
        if p>=.62: _tecla(c,0,0,1-ease(p,.8,1))
    elif k=="2":
        p=ease(t,d*.38,d*.6);_bomba(c,270,560,GAS,"GASOLINA","6,00",1.0)
        seta(c,530,880,530+110*max(p,.05),880,BR,22)
        if p>0:
            c.save();c.translate(805,880);c.scale(p,p);rr(c,-155,-170,310,340,40,BR,ETA,14);txt(c,"LIMITE",0,-70,58,ESC,"c");txt(c,"R$",0,10,54,hx("1B7F46"),"c");txt(c,"4,20",0,120,110,hx("1B7F46"),"c");c.restore()
    elif k=="3":
        m=d*.56;et=t<m;_bomba(c,290,600,ETA if et else hx("5B6B64"),"ETANOL","3,99" if et else "4,49",.98);_bomba(c,770,600,hx("7A6A55") if et else GAS,"GASOLINA","6,00",.98)
        x=290 if et else 770;q=ease(t,d*.3,d*.42) if et else ease(t,m+.35,m+.6);certo(c,x,1085,92,q)
        txt(c,"limite: R$ 4,20",540,1335,54,AM,"c")
    elif k=="!":
        p=ease(t,d*.35,d*.75);rr(c,330,520,420,780,50,(1,1,1,.16),BR,12)
        h=730;e=.32*p;rr(c,352,545,376,h,34,GAS)
        if p>0: rr(c,352,545+h*(1-e),376,h*e,34,ETA)
        txt(c,"GASOLINA",540,760,58,ESC,"c")
        if p>.5: txt(c,"32%",540,1165,104,BR,"c");txt(c,"ETANOL",540,1235,54,BR,"c")
    elif k=="4":
        X=_regua(c,t,0);p=ease(t,d*.45,d*.72)
        if p>0: c.rectangle(X(.7)-4,900,(X(.73)-X(.7))*p+4,90);cor(c,ETA);c.fill()
        txt(c,"ETANOL",325,962,50,BR,"c");txt(c,"GASOLINA",785,962,46,ESC,"c")
        linha(c,[(X(.7),860),(X(.7),1030)],BR,12);txt(c,"0,70",X(.7)-20,1100,72,BR,"c");txt(c,"média",X(.7)-20,1160,44,BR,"c")
        if p>0: xx=X(.7+.03*p);seta(c,xx,690,xx,880,AM,20);txt(c,"0,73",xx,660,110,AM,"c");txt(c,"alguns carros",xx,545,50,AM,"c")
    elif k=="5":
        rr(c,140,520,800,500,36,BR,ESC,10);rr(c,140,520,800,100,36,AZ2);txt(c,"CONSUMO DO SEU CARRO",540,588,46,BR,"c")
        for i,(n,v,kk) in enumerate((("Etanol","9,0 km/l",ETA),("Gasolina","12,5 km/l",GAS))): circ(c,215,705+i*105,28,kk);txt(c,n,265,725+i*105,54,ESC);txt(c,v,890-larg(c,v,54),725+i*105,54,ESC)
        txt(c,"9 ÷ 12,5 = 0,72",540,960,76,hx("1B7F46"),"c");_carro(c,540,1270)
    elif k=="fim":
        _carro(c,540,1180);certo(c,540,760,110);[brilho(c,x,y,52,t) for x,y in((230,760),(850,760),(880,980),(200,980))]
        for i in range(3): _nota(c,310+i*230,600+18*sin(t*3+i),.15*sin(t*2+i))
