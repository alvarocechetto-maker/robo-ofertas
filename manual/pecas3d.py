"""Objetos 3D prontos (privada, frascos, jarra, desentupidor, luvas, chave, decoração). Um tema novo usa estes e cria só o que faltar."""
from kit3d import *
def ease(t,a=0,b=1): p=max(0,min(1,(t-a)/max(b-a,1e-6)));return p*p*(3-2*p)
def mola(t,d=.4): x=max(0,min(1,t/d))-1;return 1+2.2*x**3+1.2*x**2
class privada:
    def __init__(s):
        L=textura(mat("louca","F3F2EE",.07,coat=.5),5,.02);s.esc=(.80,1.06,1)
        fora=curva_perfil([(.50,0),(.48,.04),(.43,.25),(.45,.45),(.57,.70),(.65,.90),(.675,.97),(.655,1.0)]);dentro=curva_perfil([(.545,1.005),(.52,.975),(.535,.93),(.50,.80),(.40,.60),(.27,.45),(.17,.36),(.13,.20)])
        s.dentro=dentro;ovo(torno(fora+dentro+[(0,.19)],(0,.12,0),L,s.esc,n=96))
        p=mat("assento","F7F6F3",.16,coat=.4);ovo(torno(curva_perfil([(.53,1.02),(.525,1.05),(.55,1.078),(.60,1.085),(.655,1.07),(.675,1.04),(.67,1.02)]),(0,.12,0),p,s.esc,n=96,anel=True))
        caixa(1.16,.40,.80,(0,1.20,1.40),L,.09);caixa(1.24,.47,.10,(0,1.19,1.84),L,.045);caixa(.66,.62,.94,(0,.95,.47),L,.14)
        cr=mat("cromo","D5DADD",.10,1);torno([(.12,0),(.12,.025),(.105,.04),(0,.04)],(0,1.18,1.885),cr)
        for x in (-.2,.2): torno(curva_perfil([(.05,0),(.05,.07),(.03,.09)]),(x,.80,1.02),cr)
        t=ovo(torno(curva_perfil([(0,.045),(.35,.045),(.60,.035),(.665,.01),(.66,-.02)]),(0,0,0),p,(.80,1.06,1),n=96));t.location=(0,.90,1.66);t.rotation_euler=(1.43,0,0)
        s.m=mat("agua","6B5B2E",.03,ior=1.33);b=s.m.node_tree.nodes["Principled BSDF"];b.inputs["Specular IOR Level"].default_value=.7
        s.a=Agua((0,.12,0),s.esc,s.m,n=96,k=40);s.a.ovo=.16;s.n=1
    def raio(s,z):
        d=s.dentro
        for (r1,z1),(r2,z2) in zip(d,d[1:]):
            if z2<=z<=z1: return r1+(r2-r1)*(z1-z)/max(z1-z2,1e-6)
        return d[0][0] if z>d[0][1] else d[-1][0]
    def nivel_z(s): return .36+.60*s.n
    def agua(s,n,sujo,rede,t,onda=.006):
        s.n=n;z=s.nivel_z();s.a.pinta(z,s.raio(z)+.012,rede*min(1,n*1.5),t,onda);cor_mat("agua",mistura("C3CFCB","5A4F38",sujo))
def grupo(f):
    def g(*a,**k): p=vazio(f.__name__,(0,0,-30));f(p,*a,**k);return p
    return g
@grupo
def detergente(p,k="12833F"):
    """origem na altura do meio; deitar com rotation y negativa despeja para a esquerda"""
    m=mat("det",k,.12,coat=.6,sss=.1);b=mat("detb","A3201A",.3)
    torno(curva_perfil([(.24,-.5),(.27,-.46),(.27,-.1),(.235,.05),(.27,.2),(.24,.36),(.12,.46),(.10,.5)]),(0,0,0),m,(1,.62,1),pai=p)
    torno([(.13,.48),(.13,.60),(.07,.64),(.05,.76),(0,.77)],(0,0,0),b,pai=p)
    torno([(.276,-.36),(.276,-.08)],(0,0,0),mat("rotulo","F4F1E6",.45),(1,.63,1),pai=p)
    letreiro_curvo("DETERGENTE" if k=="12833F" else "ÁGUA SANITÁRIA",.276,-.19,.072 if k=="12833F" else .050,mat("tinta","0B2F3A",.5),p,(1,.63,1));letreiro_curvo("NEUTRO" if k=="12833F" else "USO DOMÉSTICO",.276,-.28,.040 if k=="12833F" else .030,mat("tinta","0B2F3A"),p,(1,.63,1))
@grupo
def jarra(p):
    v=mat("vidro","EAF7FC",.03,trans=.92,ior=1.2);torno(curva_perfil([(.28,-.42),(.31,-.38),(.33,0),(.36,.36),(.38,.42)])+curva_perfil([(.36,.42),(.335,.36),(.305,0),(.28,-.34)]),(0,0,0),v,pai=p)
    torno([(.285,-.35),(.31,0),(.315,.10)],(0,0,0),mat("aguaq","D5E6EA",.03,trans=.8,ior=1.2),pai=p)
    tubo([(.33,0,.30),(.62,0,.34),(.66,0,0),(.56,0,-.28),(.31,0,-.24)],.045,mat("cabo","2A2D30",.3,coat=.4),p)
    rosca(.375,.022,(0,0,.42),mat("cabo","2A2D30"),pai=p)
def desentupidor():
    p=vazio("des",(0,0,-30));r=mat("borracha","8E2119",.42)
    b=torno(curva_perfil([(.27,0),(.30,.03),(.285,.12),(.22,.22),(.10,.27),(.07,.33)]),(0,0,0),r,pai=p);rosca(.27,.035,(0,0,.02),r,pai=b)
    c=textura(mat("cabomad","B98552",.5),30,.25,.5,"7A4D28",6);torno([(.05,.3),(.05,1.5),(.065,1.56),(.05,1.63),(0,1.65)],(0,0,0),c,pai=p)
    class D(object): pass
    p2=D();object.__setattr__(p2,"o",p)
    class W:
        def __setattr__(s,n,v): setattr(p,n,v)
        def amassa(s,z): b.scale=(1+.22*(1-z),1+.22*(1-z),z)
    return W()
@grupo
def luvas(p):
    m=mat("luva","FFC21F",.35,coat=.3,sss=.1)
    for sx in (-1,1):
        q=vazio("mao");q.parent=p;q.location=(sx*.27,0,0);q.rotation_euler=(-.55,0,sx*.10)
        bola(.2,(0,0,.34),m,q,(1,.55,1.12));torno(curva_perfil([(.155,-.22),(.15,0),(.165,.22)]),(0,0,0),m,(1,.75,1),pai=q);rosca(.155,.03,(0,0,-.2),m,(1,.76,1),q)
        for i,(a,l) in enumerate(((-.30,.30),(-.10,.36),(.10,.35),(.30,.27))): tubo([(a*.43,0,.42),(a*.52,0,.55),(a*.60,0,.60+l*.5),(a*.66,-.02,.50+l)],.055,m,q)
        tubo([(-sx*.12,0,.26),(-sx*.22,0,.36),(-sx*.30,-.01,.46),(-sx*.31,-.02,.54)],.058,m,q)
@grupo
def chave(p):
    m=mat("aco","C9D2D8",.22,1);r=mat("caboR","E23B33",.3,coat=.4);caixa(.13,.07,.75,(0,0,-.1),r,.035,p);caixa(.1,.06,.4,(0,0,.38),m,.02,p)
    caixa(.34,.08,.14,(.06,0,.62),m,.03,p);caixa(.12,.08,.26,(-.08,0,.76),m,.03,p);caixa(.12,.08,.2,(.19,0,.74),m,.03,p);torno([(.07,-.05),(.07,.05)],(.04,0,.5),mat("cromo","DDE3E8",.12,1),pai=p).rotation_euler=(1.57,0,0)
def bolhas(n):
    """espuma: muitas bolhas transparentes de tamanhos variados, em montinhos"""
    r=random.Random(5);m=mat("espuma","F3F5F2",.12,coat=1,sss=.35);o=[];ce=[(r.uniform(0,6.28),r.random()**.6) for _ in range(9)];base=bola(1,(0,0,-30),m)
    for i in range(int(n*4)):
        c=r.choice(ce);x=c[1]*math.cos(c[0])+r.gauss(0,.17);y=c[1]*math.sin(c[0])+r.gauss(0,.17);a=math.atan2(y,x);q=min(.98,math.hypot(x,y));s=.006+.017*r.random()**2.6;b=base.copy();bpy.context.scene.collection.objects.link(b);b["d"]=(a,q,s,r.random());o.append(b)
    return o
def poe_bolhas(bs,p,z,t):
    for i,b in enumerate(bs):
        a,q,s,f=b["d"];k=max(0,min(1,(p*1.3-f)*4))
        if k<=0: b.location=(0,0,-30);continue
        s*=k;b.scale=(s,s,s*.85);b.location=(.36*q*math.cos(a+t*.12),.12+.44*q*math.sin(a+t*.12),z+s*.3)
def planta(x,y,s=1):
    p=vazio("planta",(x,y,0));p.scale=(s,s,s);torno(curva_perfil([(.19,0),(.21,.03),(.27,.40)])+[(.31,.41),(.315,.50),(.275,.505),(.265,.43),(0,.43)],(0,0,0),textura(mat("barro","9C5537",.85),22,.35,.5,"C9B6A2",3),pai=p)
    retalho((0,0,.45),.25,textura(mat("terra","2A1C13",1),60,1),3,.05,.05,pai=p)
    m=textura(mat("folha","24552B",.42,coat=.1,sss=.08),7,.25,.55,"5E8A3A",4);r=random.Random(2)
    for i in range(20):
        a=i*2.4;ab=.15+.75*r.random()**.8;L=.75+.5*r.random();q=vazio("f");q.parent=p;q.location=(.06*math.cos(a),.06*math.sin(a),.42);q.rotation_euler=(0,ab,a);to=r.uniform(-.5,.5);cai=r.uniform(.25,.7)
        me=bpy.data.meshes.new("folha");n=18;vs=[];fs=[];uv=(-1,-.5,0,.5,1)
        for j in range(n+1):
            u=j/n;w=.075*math.sin(math.pi*min(1,u**.75*.94+.05))**.75*(.5+.5*min(1,u*6));z=u*L*(1-.18*u*cai);c=cai*L*u**2.2
            for e in uv: t=to*u;vs.append((c-.022*(1-abs(e))*math.sin(math.pi*u)+e*w*math.sin(t)+.006*math.sin(u*23+i)*abs(e),e*w*math.cos(t),z))
            if j<n:
                for g in range(4): b0=j*5+g;fs.append((b0,b0+1,b0+6,b0+5))
        me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new("folha",me);bpy.context.scene.collection.objects.link(o);me.materials.append(m);me.shade_smooth();o.parent=q
def banheiro_real():
    """banheiro neutro, com luz de janela: combina com filmagem de verdade"""
    planta(-1.45,1.25,.9)
    caixa(.9,.34,.05,(1.45,1.70,2.0),textura(mat("madeira","8A5A33",.45),30,.3,.5,"4A2C15",5),.01)
    for x,h,k in ((1.2,.40,"E9E4DA"),(1.45,.30,"B9A27F"),(1.68,.36,"6F8F84")):
        torno(curva_perfil([(.09,0),(.10,.02),(.10,h*.8),(.045,h)]),(x,1.68,2.03),mat("fr"+k,k,.25,coat=.3));torno([(.045,0),(.045,.08),(0,.085)],(x,1.68,2.03+h),mat("tampinha","2B2B2B",.3))
    r=torno(curva_perfil([(.055,-.13),(.16,-.13),(.165,0),(.16,.13),(.055,.13)]),(-.98,1.62,1.25),textura(mat("papel","F2EFEA",.95),60,.5));r.rotation_euler=(0,1.57,0)
    sol((-3.4,-2.6,4.6),(.35,1.2,1.0));luz((-3.2,-1.2,4.6),(0,.2,.9),120,1.6,(1,.95,.88));luz((2.6,-2.8,3.6),(0,.3,1),50,2.6,(.86,.93,1))
def banheiro():
    planta(-1.25,1.1,1.0)
    caixa(1.0,.36,.06,(-1.25,1.68,2.35),mat("madeira","C98A4B",.4,coat=.3),.02)
    for x,h,k in ((-1.5,.42,"FF7E93"),(-1.22,.32,"FFD257"),(-.96,.38,"7EE0B5")):
        torno(curva_perfil([(.10,0),(.11,.03),(.11,h*.8),(.05,h)]),(x,1.66,2.38),mat("fr"+k,k,.15,coat=.6));torno([(.055,0),(.055,.09),(0,.095)],(x,1.66,2.38+h),mat("tampinha","FFFFFF",.3))
    tubo([(.95,1.72,2.3),(1.3,1.72,2.3),(1.9,1.72,2.3)],.03,mat("cromo","DDE3E8",.12,1));caixa(.62,.09,1.05,(1.35,1.70,1.80),mat("toalha","FF9A4A",.9),.04);caixa(.63,.10,.09,(1.35,1.695,1.42),mat("toalha2","FFF3E4",.9),.02)
    rr=mat("papel","FFFFFF",.8);torno([(.06,-.13),(.16,-.13),(.16,.13),(.06,.13)],(-.86,1.62,1.1),rr).rotation_euler=(0,1.57,0)
    caixa(1.9,1.0,.05,(0,-.75,.0),mat("tapete","F7D9C4",.95),.02)
    luz((-2.6,-2.6,5.2),(0,.2,.8),330,1.6,(1,.94,.84));luz((3.2,-1.6,3.2),(0,.3,1),90,2.5,(.75,.88,1));luz((0,1.0,5),(0,1.6,1.5),60,2)
# ---------- sala com ar-condicionado e lavanderia com máquina (01/01/2027, para os temas nº 3 e nº 4 do teste de casa)
def parede_lisa(par="DAD5CB",chao="8A5E3B",y=1.9):
    """parede pintada e piso de tábua"""
    caixa(12,.1,8,(0,y+.05,3.5),textura(mat("pintura",par,.85),90,.25),0);r=random.Random(4)
    ms=[textura(mat(f"tab{i}",tuple(v*(.8+.13*i) for v in hx(chao)),.38,coat=.15),9,.25,.45,"3A2314",2.5) for i in range(4)]
    for j in range(22):
        x=r.uniform(-1.4,0)-5
        while x<6: caixa(2.38,.33,.06,(x+1.2,1.75-j*.34,-.03),r.choice(ms),.006);x+=2.4
    caixa(12,.05,.22,(0,y-.02,.11),mat("rodape","F1EFEA",.4),.012)
class ar_split:
    """split de parede. a.tampa(0-1) abre o painel, a.filtro(0-1) puxa o filtro para fora, .sujeira = cor do filtro"""
    def __init__(s,z=3.3,y=1.9):
        L=textura(mat("plast","F1F0EC",.28,coat=.2),12,.02);E=mat("escuro","1E2124",.5);s.z,s.y=z,y
        caixa(2.5,.40,.70,(0,y-.22,z),L,.07);caixa(2.25,.05,.44,(0,y-.425,z+.05),E,.01)
        al=mat('serp','9AA3A8',.35,.9)
        for i in range(74): caixa(.008,.03,.40,(-1.08+i*.0296,y-.452,z+.05),al,0)
        for i in range(4): caixa(2.2,.012,.012,(0,y-.462,z-.10+i*.10),mat('cobre','A8643C',.3,1),0)
        s.p=vazio("painel",(0,y-.44,z+.31));caixa(2.44,.05,.47,(0,-.02,-.235),L,.022,s.p);letreiro("24°",(.92,-.05,-.36),.075,mat("led","8FE3FF",.3,emis=2.5),s.p)
        caixa(2.2,.10,.05,(0,y-.40,z-.285),E,.01);s.al=vazio("aleta",(0,y-.43,z-.27));caixa(2.2,.02,.13,(0,-.01,-.05),L,.008,s.al);s.al.rotation_euler=(-.7,0,0)
        s.f=vazio("filtro",(0,0,-30));q=mat("moldura","3C5A70",.45);s.tela=textura(mat("tela","8C8375",.95),70,.9,.8,"4B443A",5)
        caixa(1.02,.02,.42,(0,0,0),s.tela,.004,s.f)
        for dx in (-.51,-.17,.17,.51): caixa(.022,.035,.44,(dx,0,0),q,.006,s.f)
        for dz in (-.21,0,.21): caixa(1.04,.035,.022,(0,0,dz),q,.006,s.f)
    def tampa(s,a): s.p.rotation_euler=(-1.25*a,0,0)
    def filtro(s,a,lado=-.55): s.f.location=(lado,s.y-.45-.55*a,s.z+.05-.75*a) if a>0 else (0,0,-30);s.f.rotation_euler=(-.55*a,0,0)
def gotas_caindo(n=6): return [bola(.022,(0,0,-30),mat("gota","EAF4F7",.02,trans=.95,ior=1.33),esc=(1,1,1.35)) for _ in range(n)]
def pinga(gs,x,y,z0,z1,t,vel=1.0):
    """gotas caindo de z0 até z1"""
    for i,g in enumerate(gs): q=(t*vel+i/len(gs))%1;g.location=(x+.12*math.sin(i*5),y,z0-(z0-z1)*q*q)
@grupo
def balde(p,k="2F6FA8"):
    m=mat("balde"+k,k,.3,coat=.3);torno(curva_perfil([(.34,0),(.38,.04),(.46,.62),(.49,.66)])+[(.455,.64),(.36,.08),(0,.07)],(0,0,0),m,pai=p);torno([(.40,.30),(0,.301)],(0,0,0),mat("aguab","BBD0D6",.02,coat=1),pai=p)
    tubo([(-.48,0,.6),(-.5,-.25,.35),(0,-.52,.22),(.5,-.25,.35),(.48,0,.6)],.014,mat("cromo","D5DADD",.1,1),p)
class lavadora:
    """máquina de abrir na frente. .porta(0-1), .gaveta(0-1), .gira(angulo); .mofo = borracha suja ou limpa (0-1)"""
    def __init__(s,y=.55):
        L=textura(mat("esmalte","EFEFEC",.18,coat=.4),8,.015);s.y=y;f=y-.72;E=mat("preto","15171A",.2,coat=.5);C=mat("cromo","D5DADD",.1,1);cz=1.0
        # corpo em moldura para a boca ficar aberta
        for w,h,x,z in ((1.7,.42,0,1.93),(1.7,.38,0,.19),(.38,1.345,-.66,1.049),(.38,1.345,.66,1.049)): caixa(w,1.4,h,(x,y,z),L,.03)
        me=torno([(.50,0),(.50,.03),(.52,.045),(.76,.045),(.80,.03),(.80,0)],(0,f+.02,cz),L,anel=True);me.rotation_euler=(1.5708,0,0)
        caixa(1.1,.03,.24,(.22,f-.005,1.94),E,.012);letreiro("0:45",(.50,f-.03,1.94),.11,mat("led","8FE3FF",.3,emis=2.5));k=torno(curva_perfil([(.095,0),(.09,.07),(.07,.085),(0,.085)]),(.02,f-.02,1.94),C);k.rotation_euler=(1.5708,0,0)
        s.g=vazio("gaveta",(-.60,f,1.94));caixa(.44,.05,.24,(0,-.01,0),L,.02,s.g);caixa(.38,.6,.03,(0,.3,-.08),mat("gav","D9DCDD",.4),.005,s.g)
        for dx in (-.19,0,.19): caixa(.012,.6,.12,(dx,.3,-.03),mat("gav","D9DCDD"),.003,s.g)
        s.pgav=manchas(M["gav"],"6B5638",16,.52)
        for q in s.g.children: zona(q,lambda x,y,z:.97)
        s.b=mat("borr","8C8F90",.5);b=torno(curva_perfil([(.52,0),(.54,.06),(.50,.11),(.44,.08),(.42,.0),(.45,-.08),(.50,-.14)]),(0,f+.03,cz),s.b,anel=True);b.rotation_euler=(1.5708,0,0);s.mo=[]
        textura(s.b,35,.12,.3,"5E605C",3);s.pmofo=manchas(s.b,"1B1C14",30,.585);s.bor=b
        # x,y locais = plano da boca; mais mofo embaixo, onde a água fica parada
        zona(b,lambda x,y,z:(.5+.5*(-y)/max(.01,math.hypot(x,y)))**1.4*1.12)
        s.d=vazio("tambor",(0,f+.15,cz));I=mat("inox","A9AEB1",.28,1);d=torno([(.50,0),(.56,-.05),(.56,-.86),(.53,-.90),(.48,-.915),(0,-.92)],(0,0,0),I,pai=s.d,anel=2);d.rotation_euler=(1.5708,0,0)
        fu=mat("furo","2A2C2E",.8)
        for i in range(24):
            for j in range(5): a=i*.2618;bola(.012,(.555*math.cos(a),.14+j*.15,.555*math.sin(a)),fu,s.d)
        for R0,n0 in ((.10,8),(.20,14),(.30,20),(.40,26)):
            for i in range(n0): a=i*6.283/n0;bola(.014,(R0*math.cos(a),.912,R0*math.sin(a)),fu,s.d)
        for i in range(3): a=i*2.094;q=caixa(.10,.75,.14,(.50*math.cos(a),.48,.50*math.sin(a)),I,.04,s.d);q.rotation_euler=(0,-a,0)
        s.p=vazio("porta",(-.60,f-.03,cz));an=rosca(.49,.085,(.60,-.05,0),C,(1,1,.7),s.p,(1.5708,0,0));v=torno(curva_perfil([(.45,-.03),(.38,-.16),(.22,-.24),(0,-.26)]),(.60,-.05,0),mat("vidrop","BFC9CC",.02,trans=.9,ior=1.15),pai=s.p);v.rotation_euler=(1.5708,0,0)
    def porta(s,a): s.p.rotation_euler=(0,0,-1.9*a)
    def gaveta(s,a): s.g.location.y=s.y-.72-.45*a
    def gira(s,a): s.d.rotation_euler=(0,a,0)
    def mofo(s,p):
        """0 = borracha limpa, 1 = tomada de mofo"""
        s.pmofo(p)
    def crosta(s,p): s.pgav(p)  # gaveta do sabão: 1 = com crosta, 0 = limpa
    def mofo_ate(s,a):
        """limpa da esquerda até o ângulo a (o pano passando): -3.14 = tudo sujo, 0 = metade de baixo limpa"""
        o=s.bor;v=[]
        for q in o.data.vertices: x,y,z=q.co;g=math.atan2(y,x);b=(.5+.5*(-y)/max(.01,math.hypot(x,y)))**1.4*1.12;v.append(0. if (g<a if g<0 else a>-2.6) else min(1.,b))
        o.data.attributes["zona"].data.foreach_set("value",v);o.data.update()
def _tecido(tam,n,bola_r,sem,quadros=20):
    """solta um pano quadrado sobre uma mão fechada invisível e congela as dobras"""
    bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=n,y_segments=n,size=tam);r=random.Random(sem)
    for v in bm.verts: v.co.z=.02*math.sin(v.co.x*9+sem)+r.uniform(0,.004)
    me=bpy.data.meshes.new("pano");bm.to_mesh(me);bm.free();o=bpy.data.objects.new("pano",me);S=bpy.context.scene;S.collection.objects.link(o);o.location=(0,0,bola_r+.05);o.rotation_euler=(0,0,.5)
    c=bola(bola_r,(0,0,0),None,esc=(1.3,.9,.55));c.modifiers.new("c","COLLISION");c.collision.thickness_outer=.01;m=o.modifiers.new("t","CLOTH");m.settings.quality=6;m.settings.mass=.2;m.settings.bending_stiffness=.9;m.collision_settings.use_self_collision=True;m.collision_settings.self_distance_min=.008;m.point_cache.frame_end=quadros
    for f in range(1,quadros+1): S.frame_set(f)
    bpy.context.view_layer.update();q=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));q.transform(o.matrix_world);bpy.data.objects.remove(o);bpy.data.objects.remove(c);S.frame_set(1);return q
@grupo
def pano(p,k="D9B93A"):
    """pano de limpeza com dobras de tecido; a face de cima (z) fica para fora"""
    m=textura(mat("pano"+k,k,.97,sss=.05),150,.35);me=_tecido(.30,48,.17,2);o=bpy.data.objects.new("pano",me);bpy.context.scene.collection.objects.link(o);me.materials.clear();me.materials.append(m);me.shade_smooth();o.parent=p
    o.modifiers.new("e","SOLIDIFY").thickness=.008;q=o.modifiers.new("s","SUBSURF");q.levels=q.render_levels=1
@grupo
def escova(p,k="2F5F8F"):
    """escovinha: cabo no eixo x para a direita, cerdas para baixo"""
    c=mat("cabo"+k,k,.3,coat=.3);tubo([(-.16,0,0),(0,0,.005),(.2,0,.02),(.42,0,.05),(.62,0,.045)],.026,c,p);caixa(.30,.085,.04,(-.06,0,-.005),c,.018,p);m=mat("cerda","EDEDE6",.5,sss=.2);r=random.Random(3);cu=bpy.data.curves.new("cerdas","CURVE");cu.dimensions="3D";cu.bevel_depth=.0028;cu.bevel_resolution=1;cu.materials.append(m)
    for i in range(26):
        for j in range(7):
            x=-.19+i*.0104;y=-.03+j*.01;s=cu.splines.new("POLY");s.points.add(2);a,b=r.gauss(0,.010),r.gauss(0,.010)
            for q,(h,f) in zip(s.points,((-.02,0),(-.07,.4),(-.115,1))): q.co=(x+a*f,y+b*f,h,1)
    o=bpy.data.objects.new("cerdas",cu);bpy.context.scene.collection.objects.link(o);o.parent=p
@grupo
def vinagre(p):
    torno(curva_perfil([(.17,-.45),(.19,-.42),(.19,.10),(.15,.22),(.07,.34),(.065,.45)]),(0,0,0),mat("vin","E9E3C4",.04,trans=.75,ior=1.2),pai=p);torno([(.075,.44),(.075,.54),(0,.55)],(0,0,0),mat("tampav","9C211A",.35),pai=p)
    torno([(.193,-.30),(.193,.02)],(0,0,0),mat("rotulo","F4F1E6",.45),pai=p);letreiro_curvo("VINAGRE",.193,-.10,.066,mat("tintav","244A2C",.5),p);letreiro_curvo("DE ÁLCOOL",.193,-.18,.030,mat("tintav","244A2C"),p)
def luz_sala():
    sol((-3.6,-3.2,4.9),(.5,1.6,1.5));luz((-3.4,-2.2,4.8),(0,1,2.2),150,1.8,(1,.95,.88));luz((3,-3.2,3.4),(0,.8,1.5),80,2.8,(.86,.93,1))
def molhado():
    """poça de água limpa: escurece o piso e reflete a luz"""
    m=mat("molhado","2A211A",.02,coat=1);m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.38;return m
