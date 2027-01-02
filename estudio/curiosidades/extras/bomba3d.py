"""Cenas 3D do Short do furinho da bomba (versão 2, 02/01/2027). Blender como biblioteca: pip install bpy
python bomba3d.py <pasta> [--de=0 --ate=900 | --t=.5,3] [--w=1080 --h=1920 --am=24]   1 quadro = 1/30 s; grava NNNNN.png (fundo transparente) e NNNNN.json (pontos para as etiquetas)
Eixos: x direita, y para o fundo, z para cima. O cano fica em pé em x=0, ponta em z=-3.3; o furo olha para a câmera (-y)."""
import sys,json,math,random,bisect
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/"manual")]
from kit3d import *
import kit3d as K, pecas3d as P
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Matrix, noise as NZ
SL="2027-01-04-furinho-da-bomba-v2";J=json.loads((R/"estudio/curiosidades/saida"/f"{SL}.json").read_text())
INI=[a for a,b in J["tempos"]];D=J["duracao"];T=INI+[D];PAL=[(w.lower().strip(".,:!"),s,bisect.bisect_right(INI,s+.01)-1) for w,s in J["palavras"]]
acha=lambda w,f:next(s for p,s,i in PAL if i==f and p.startswith(w))
TAPA,CL=acha("tapa",3),acha("clique",3);VAC,MEM,GAT=acha("vácuo",4),acha("membrana",4),acha("gatilho",4)
ease=P.ease;sin,cos,pi=math.sin,math.cos,math.pi;LONGE=-60
TIP=-3.3;FURO=(0,-.40,TIP+.42);ANG=math.radians(50);RC=1.1;JX,JZ=-RC+RC*cos(ANG),RC*sin(ANG)
def caminho_cano(z0=TIP,n=26): return [(0,z0+(0-z0)*i/n) for i in range(n)]+[(-RC+RC*cos(ANG*i/16),RC*sin(ANG*i/16)) for i in range(17)]
def casca(cam,Rf,rf,m,a0=0,a1=2*pi,pai=None,n=72,ky=1.,tampa=True):
    """tubo de parede grossa ao longo de cam=[(x,z)]; a0..a1 = parte que fica (corte: 0..pi tira a frente). rf=None: maciço"""
    vs=[];fs=[];N=len(cam);f=lambda q,i:q(i/(N-1)) if callable(q) else q;S=2*(n+1)
    for i,(x,z) in enumerate(cam):
        p,q=cam[max(0,i-1)],cam[min(N-1,i+1)];tx,tz=q[0]-p[0],q[1]-p[1];l=math.hypot(tx,tz);nx,nz=tz/l,-tx/l
        for e,rr in ((0,f(Rf,i)),(1,f(rf,i) if rf is not None else 0)):
            for j in range(n+1):
                a=a0+(a1-a0)*(j if not e else n-j)/n;vs.append((x+nx*rr*cos(a),rr*sin(a)*ky,z+nz*rr*cos(a)))
    for i in range(N-1):
        for j in range(S): k=(j+1)%S;fs.append((i*S+j,i*S+k,(i+1)*S+k,(i+1)*S+j))
    for i in (0,N-1):
        for j in range(n): q=(i*S+j,i*S+j+1,i*S+S-2-j,i*S+S-1-j);fs.append(q if i else q[::-1])
    me=bpy.data.meshes.new("casca");me.from_pydata(vs,[],fs);me.update();o=K._obj("casca",me,m,pai)
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    me.shade_smooth();me.set_sharp_from_angle(angle=.6);return o
def perfil(pts):
    def g(u):
        for (a,b),(c,d) in zip(pts,pts[1:]):
            if u<=c: k=(u-a)/(c-a);k=k*k*(3-2*k);return b+(d-b)*k
        return pts[-1][1]
    return g
def fura(o,loc,r):
    c=torno([(r,-.3),(r,.3)],loc,None,pai=o.parent,n=48);c.rotation_euler=(pi/2,0,0);bpy.context.view_layer.update();b=o.modifiers.new("f","BOOLEAN");b.object=c;b.operation="DIFFERENCE";b.solver="EXACT"
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me;bpy.data.objects.remove(c);me.shade_smooth();me.set_sharp_from_angle(angle=.6)
def mats():
    m={};m["cano"]=textura(mat("cano","C9CED2",.24,1),55,.06);m["fund"]=textura(mat("fund","A9B0B6",.40,1),45,.30);m["corte"]=mat("corte","E3E7EA",.30,1)
    m["capa"]=textura(mat("capa","12457E",.36,coat=.35),60,.10);m["borr"]=textura(mat("borracha","17191C",.55),50,.25);m["verm"]=textura(mat("verm","C8201A",.30,coat=.5),40,.05)
    m["aco"]=mat("aco","D6DBDF",.16,1);m["memb"]=mat("memb","E2372B",.42,sss=.15);m["escuro"]=mat("escuro","07090C",.9);m["lat"]=mat("latao","C79A4B",.25,1)
    g=m["gas"]=mat("gas","FF9808",.05,trans=.50,ior=1.33,emis=.17);b=g.node_tree.nodes["Principled BSDF"];b.inputs["Emission Color"].default_value=(1.0,.44,.03,1)
    g2=m["mar"]=mat("mar","FFC24D",.02,trans=1,ior=1.33);nt=g2.node_tree;v=nt.nodes.new("ShaderNodeVolumeAbsorption");v.inputs["Color"].default_value=(1.0,.60,.07,1);v.inputs["Density"].default_value=.20;nt.links.new(v.outputs[0],nt.nodes["Material Output"].inputs["Volume"])
    def alfa(n,k,e,a): x=mat(n,k,.3,emis=e);x.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=a;return x
    m["ar"]=alfa("ar","7FE3FF",2.6,.80);m["bolha"]=mat("bolha","FFF6DC",.0,trans=1,ior=1.12,emis=.10);m["tubo"]=alfa("tubov","CFEFFF",.06,.16);m["vac"]=mat("vac","A05CFF",.25,emis=.9,coat=.5);m["espuma"]=mat("espuma","FFF3D0",.0,trans=1,ior=1.10,emis=.12)
    return m
class bico:
    """bico completo; corte=True tira a metade da frente e mostra o mecanismo"""
    def __init__(s,m,corte=False):
        s.m=m;s.corte=corte;g=s.g=vazio("bico");C=dict(a0=0,a1=pi) if corte else {}
        cano=casca(caminho_cano(),perfil([(0,.375),(.02,.40),(1,.40)]),perfil([(0,.335),(1,.325)]),m["cano"],pai=g,**C)
        if corte: cano.data.materials.append(m["corte"])
        else:
            fura(cano,FURO,.105);rosca(.118,.020,(0,-.392,FURO[2]),m["cano"],pai=g,rot=(pi/2,0,0))
            torno([(.10,0),(.10,.22),(0,.22)],(0,-.37,FURO[2]),m["escuro"],pai=g).rotation_euler=(-pi/2,0,0)
        casca([(0,-.60),(0,-.45),(0,-.30),(0,-.12)],perfil([(0,.46),(.3,.88),(.6,.90),(1,.50)]),.402,m["borr"],pai=g,**C)   # protetor de respingo
        casca([(0,-1.45),(0,-1.30)],.47,.40,m["fund"],pai=g,**C)
        c=s.c=vazio("corpo",(JX,0,JZ));c.parent=g;c.rotation_euler=(0,math.radians(40),0);ln=lambda a,b,n=30:[(a+(b-a)*i/n,0) for i in range(n+1)]
        casca(ln(.10,-3.55,60),perfil([(0,.50),(.06,.56),(.20,.78),(.66,.80),(.84,.60),(1,.52)]),perfil([(0,.33),(.10,.45),(.22,.68),(.66,.70),(.84,.48),(1,.40)]),m["fund"],pai=c,ky=.80,**C)
        casca(ln(-.55,-2.95,40),perfil([(0,.78),(.06,.86),(.94,.88),(1,.74)]),perfil([(0,.70),(.1,.795),(.9,.79),(1,.66)]),m["capa"],pai=c,ky=.82,**C)
        casca(ln(-3.45,-3.85,6),.60,.38,m["aco"],pai=c,**C)
        tubo([(-3.7,0,0),(-4.4,0,-.02),(-5.3,0,-.35),(-6.2,.2,-1.5),(-6.6,.6,-3.4),(-6.6,1.,-6)],.40,m["borr"],c)
        # câmara da membrana em cima do corpo
        q=s.q=vazio("camara",(-1.62,0,.72));q.parent=c
        zc=[(0,-.02),(0,.55),(0,.60),(0,.80)];casca([(0,i*.04) for i in range(19)],perfil([(0,.66),(.10,.70),(.55,.70),(.60,.76),(.72,.76),(.78,.66),(1,.50)]),perfil([(0,.57),(.78,.57),(1,.40)]),m["capa"] if not corte else m["fund"],pai=q,**C)
        casca([(0,.70),(0,.78)],.52,.001,m["fund"],pai=q,**C)
        if not corte:
            for i in range(6): torno([(.05,.0),(.05,.06),(0,.065)],(.66*cos(i*1.047),.66*sin(i*1.047),.50),m["aco"],pai=q,n=6)
        # gatilho e guarda
        l=s.l=vazio("gat",(-.75,0,-.86));l.parent=c;tubo([(0,0,0),(-.5,0,-.02),(-1.3,0,-.05),(-2.2,0,-.16),(-2.75,0,-.42)],.115,m["verm"],l);caixa(1.5,.34,.10,(-1.55,0,-.06),m["verm"],.045,l,(0,-.07,0));o=torno([(.15,-.2),(.15,.2)],(0,0,0),m["aco"],pai=l);o.rotation_euler=(pi/2,0,0)
        caixa(.34,.16,.34,(-.75,0,-.74),m["fund"],.05,c)
        tubo([(-.55,0,-.62),(-.62,0,-1.15),(-.95,0,-1.80),(-1.9,0,-2.02),(-3.0,0,-1.85),(-3.45,0,-1.2),(-3.42,0,-.45)],.085,m["aco"],c)
        if corte: s.dentro()
    def dentro(s):
        m,c,q=s.m,s.c,s.q
        # combustível: da mangueira à válvula e da válvula à ponta
        XV=-2.55;s.sobe=casca([(-3.75+( XV+.02+3.75)*i/10,0) for i in range(11)],.27,None,m["gas"],pai=c,n=36)
        base=caminho_cano(TIP+.02,60);B=c.rotation_euler.y;w=lambda x,z:(JX+x*cos(B)+z*sin(B),JZ-x*sin(B)+z*cos(B));s.desce=base+[w(-.06*i,0) for i in range(1,int(-XV/.06))]
        s.jg=casca(s.desce,.27,None,m["gas"],pai=s.g,n=36);s.vb=[v.co.copy() for v in s.jg.data.vertices]
        casca([(XV+.24,0),(XV+.16,0)],.40,.27,m["lat"],0,pi,c);casca([(XV-.24,0),(XV-.16,0)],.40,.27,m["lat"],0,pi,c)
        v=s.v=vazio("valv");v.parent=c;caixa(.17,.56,.60,(XV,-.02,0),m["lat"],.03,v);s.h=torno([(.045,-1.0),(.045,0)],(XV,-.34,0),m["aco"],pai=v)
        # tubo de ar
        s.pa=[(.20,FURO[2])]+[(.20,FURO[2]+(0-FURO[2])*i/10) for i in range(1,11)]+[(-RC+(RC+.20)*cos(ANG*i/8),(RC+.20)*sin(ANG*i/8)) for i in range(1,9)]+[w(*p) for p in ((-.35,.34),(-.70,.55),(-.80,.95),(-.80,1.40),(-1.05,1.68),(-1.45,1.70),(-1.62,1.55),(-1.62,1.38))]
        s.pa=[(.05,FURO[2]-.0)]+s.pa;Y=-.30
        s.ta=tubo([(x,Y,z) for x,z in s.pa],.082,m["tubo"],s.g);s.tv=tubo([(x,Y,z) for x,z in s.pa],.060,m["vac"],s.g)
        rosca(.10,.03,(.05,Y,FURO[2]),m["aco"],pai=s.g,rot=(pi/2,0,0));cu=s.ta
        bpy.context.view_layer.update();e=cu.evaluated_get(bpy.context.evaluated_depsgraph_get());S=bpy.data.curves.new("x","CURVE")
        # amostra o caminho para as bolinhas
        P0=[V((x,Y,z)) for x,z in s.pa];L=[0]
        for a,b in zip(P0,P0[1:]): L.append(L[-1]+(b-a).length)
        def pt(u):
            d=u*L[-1];i=min(len(P0)-2,max(0,bisect.bisect_right(L,d)-1));k=(d-L[i])/max(1e-6,L[i+1]-L[i]);return P0[i].lerp(P0[i+1],k)
        s.pt=pt;s.bo=[bola(.046,(0,0,LONGE),m["ar"],s.g) for _ in range(34)]
        # membrana, mola e pino
        n,k=48,14;vs=[(0,0,0)]*(1+n*k);fs=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in range(k-1) for i in range(n)]
        me=bpy.data.meshes.new("memb");me.from_pydata(vs,[],fs);me.update();s.mb=K._obj("memb",me,m["memb"],q);s.mb.modifiers.new("e","SOLIDIFY").thickness=.045
        p=s.p=vazio("pino");p.parent=q;torno([(.20,-.02),(.20,.03),(.06,.06),(0,.06)],(0,0,.02),m["aco"],pai=p);torno([(.055,-1.75),(.07,-1.70),(.07,0)],(0,-.33,0),m["aco"],pai=p);caixa(.16,.40,.07,(0,-.17,0),m["aco"],.02,p)
        caixa(.34,.14,.12,(-.87,-.33,-.05),m["lat"],.03,s.l);rosca(.105,.035,(-.87,-.33,.02),m["lat"],pai=s.l)
        s.est=[tubo([(0,0,LONGE)]*3,.016,m["bolha"],s.g) for _ in range(22)]
    def pose(s,t,fl=1,ar=1,vac=0,solta=0,fecha=0,dreno=0):
        """fl combustível correndo; ar entrando pelo furo; vac 0-1; solta = gatilho 0-1; fecha = válvula; dreno = cano esvaziando"""
        s.l.rotation_euler=(0,-.26*solta,0)
        if not s.corte: return
        s.v.location=(0,0,.56*(1-fecha));zm=.16+.34*vac;co=[0,0,zm]
        for j in range(14):
            q=(j+1)/14;f=(1-q*q)**1.0
            for i in range(48): a=2*pi*i/48;co+=[.58*q*cos(a),.58*q*sin(a),.30+(zm-.30)*f+.012*sin(q*18)*(1-q)]
        s.mb.data.vertices.foreach_set("co",co);s.mb.data.update();s.p.location=(0,0,zm)
        # cano esvazia de cima para baixo
        N=len(s.desce);k=int((1-dreno)*(N-1));S=len(s.vb)//N
        s.jg.hide_render=dreno>.97
        if not s.jg.hide_render:
            lim=dreno
            for v,b in zip(s.jg.data.vertices,s.vb): v.co=b
            if dreno>.001:
                topo=s.desce[max(1,k)]
                for v,b in zip(s.jg.data.vertices,s.vb):
                    if b.z>topo[1]+.02 or (b.x<-.35 and dreno>.3): v.co=(topo[0]+(b.x-b.x)*0,b.y*.2,topo[1])
            s.jg.data.update()
        for i,b in enumerate(s.bo):
            u=(t*.42+i/len(s.bo))%1 if ar else 2
            b.location=s.pt(u) if u<.995 else (0,0,LONGE)
        s.tv.hide_render=vac<.03;s.tv.data.bevel_depth=max(.001,.062*min(1,vac*1.6))
        for i,e in enumerate(s.est):
            if not fl: tubo_pts(e,[(0,0,LONGE)]*3);continue
            u=(t*.95+i*.0455)%1;n=len(s.desce)-1;a=n-int(u*n);r=random.Random(i);dx,dy=r.uniform(-.17,.17),-.27+abs(r.uniform(-.17,.17))*.5;pp=[s.desce[max(0,min(n,a-h))] for h in (0,2,4)];tubo_pts(e,[(x+dx,dy,z) for x,z in pp])
class tanque:
    """tanque em corte, com combustível que sobe, ondula e recebe o jato"""
    def __init__(s,m,larg=3.1):
        g=s.g=vazio("tanque");s.w=w=larg;pl=textura(mat("tq","9C8C7C",.50,coat=.15),26,.25)
        caixa(2*w+1.2,.20,9,(0,1.75,-6.9),pl,.05,g);caixa(.30,3.2,9,(-w-.18,.15,-6.9),pl,.10,g);caixa(.30,3.2,9,(w+.18,.15,-6.9),pl,.10,g)
        for i in range(-3,4): caixa(.16,.16,9,(i*.95,1.62,-6.9),pl,.05,g)
        for sx in (-1,1): caixa(w-.50,3.4,.26,(sx*(w/2+.45),.15,-2.25),pl,.09,g)
        casca([(0,-2.62),(0,-2.02)],.66,.50,m["borr"],0,pi,g);casca([(0,-2.10),(0,-1.98)],.86,.50,m["aco"],0,pi,g)
        n,k=90,44;s.n,s.k=n,k;vs=[(0,0,0)]*(2*n*k);I=lambda i,j,b:b*n*k+j*n+i;fs=[]
        for j in range(k-1):
            for i in range(n-1): fs+=[(I(i,j,0),I(i+1,j,0),I(i+1,j+1,0),I(i,j+1,0)),(I(i,j,1),I(i,j+1,1),I(i+1,j+1,1),I(i+1,j,1))]
        for i in range(n-1): fs+=[(I(i,0,1),I(i+1,0,1),I(i+1,0,0),I(i,0,0)),(I(i,k-1,0),I(i+1,k-1,0),I(i+1,k-1,1),I(i,k-1,1))]
        for j in range(k-1): fs+=[(I(0,j,0),I(0,j+1,0),I(0,j+1,1),I(0,j,1)),(I(n-1,j,1),I(n-1,j+1,1),I(n-1,j+1,0),I(n-1,j,0))]
        me=bpy.data.meshes.new("mar");me.from_pydata(vs,[],fs);me.update();s.o=K._obj("mar",me,m["mar"],g);s.o.visible_shadow=False
        ns,ks=40,46;s.ns,s.ks=ns,ks;fs=[(j*ns+i,j*ns+(i+1)%ns,(j+1)*ns+(i+1)%ns,(j+1)*ns+i) for j in range(ks-1) for i in range(ns)]+[tuple(range(ns))[::-1],tuple((ks-1)*ns+i for i in range(ns))]
        me=bpy.data.meshes.new("jato");me.from_pydata([(0,0,0)]*(ns*ks),[],fs);me.update();s.j=K._obj("jato",me,m["gas"],g);s.j.visible_shadow=False
        r=random.Random(7);s.b=[(bola(.012+.042*r.random()**2,(0,0,LONGE),m["bolha"],g),r.random(),r.random(),r.random()) for _ in range(90)];s.e=[(bola(.014+.040*r.random()**2,(0,0,LONGE),m["espuma"],g),r.random(),r.random()) for _ in range(110)]
    def pose(s,nivel,t,fl=1,forca=1):
        n,k,w=s.n,s.k,s.w-.03;co=[]
        for b in (0,1):
            for j in range(k):
                y=-1.25+2.85*j/(k-1)
                for i in range(n):
                    x=-w+2*w*i/(n-1);d=math.hypot(x,y)
                    z=nivel+(.018*sin(x*2.1+t*2.3)+.014*sin(x*3.7-y*2+t*3.1)+.010*sin(y*4+t*2.7)) if not b else -11.2
                    if not b and forca>0: z+=forca*(.055*math.exp(-d*.9)*sin(d*9-t*13)+.030*math.exp(-d*1.4)*NZ.noise(V((x*4,y*4,t*3)))-.05*math.exp(-(d/.34)**2))
                    co+=[x,y,z]
        s.o.data.vertices.foreach_set("co",co);s.o.data.update()
        topo=TIP+.03;s.j.hide_render=not(fl>0 and topo>nivel-.6);co=[]
        if not s.j.hide_render:
            fim=min(nivel-.25,topo-.3)
            for j in range(s.ks):
                u=j/(s.ks-1);z=topo+(fim-topo)*u;r=(.315-.055*min(1,u*1.6))*fl
                for i in range(s.ns):
                    a=2*pi*i/s.ns;q=r*(1+(.05+.10*u)*NZ.noise(V((cos(a)*1.3,sin(a)*1.3,z*1.5+t*9)))+.03*NZ.noise(V((cos(a)*4,sin(a)*4,z*3+t*14))));co+=[q*cos(a),q*sin(a),z]
            s.j.data.vertices.foreach_set("co",co);s.j.data.update()
        for o,a,b,c in s.b:
            u=(t*(.25+.25*c)+a)%1;q=.15+.9*b;prof=1.5*(1-u)
            o.location=(q*cos(a*40)*(1-.3*u)+.05*sin(t*5+a*9),.75*q*sin(a*40)-.1,nivel-.05-prof) if forca>0 else (0,0,LONGE)
        for o,a,b in s.e:
            r=.33+.34*b*b+.04*sin(t*3+a*9);g=a*6.283+t*.3;o.location=(r*cos(g),r*sin(g),nivel+.01+.02*sin(t*8+a*30)) if forca>.2 else (0,0,LONGE)
class sopro:
    """ar sendo puxado para dentro do furo"""
    def __init__(s,m,g,alvo,n=44):
        r=random.Random(11);s.a=V(alvo);s.f=[(tubo([(0,0,LONGE)]*4,.017,m["ar"],g),r.uniform(-.55,1.0),r.uniform(.55,1.35),r.random(),1 if r.random()<.68 else -1) for _ in range(n)]
        for o,*_ in s.f:
            for p,q in zip(o.data.splines[0].points,(.15,.7,1,.5)): p.radius=q
    def pose(s,t,p=1):
        for o,a,d,f,y in s.f:
            u=(t*.95+f)%1
            def pt(v):
                v=max(0,min(.90,v));k=(1-v)**1.35;h=a+.5*v*(1 if a<0 else -.6);return s.a+V((y*d*k*cos(h)*1.0,-.10*k-.55*k*abs(sin(f*9))+.06*(v>.97),d*k*sin(h)*.95))
            e=p*min(1,u*5)*max(0,min(1,(.84-u)*5));o.data.bevel_depth=max(.0005,.017*e);tubo_pts(o,[pt(u+q) for q in (0,.045,.09,.13)] if e>.02 and u<.84 else [(0,0,LONGE)]*4)
def luzes(tipo):
    if tipo=="tq": luz((-4.5,-5,2.5),(0,0,-2.8),420,2.2,(1,.96,.90));luz((4.5,-3.5,-1),(0,0,-3),170,2.0,(.70,.85,1));luz((0,1.2,-2.5),(0,.6,-6),150,1.6,(1,.86,.62));luz((2.5,.9,1.5),(0,0,-1.5),160,1.,(1,1,1));l=luz((0,-1.0,-8.2),(0,1.7,-4.2),260,2.0,(1,.90,.72));l.visible_camera=l.visible_transmission=l.visible_glossy=False
    else: luz((-4,-6,6),(-1,0,0),620,2.4,(1,.96,.90));luz((5,-4,1),(0,0,0),260,2.4,(.66,.83,1));luz((-3,4,5),(-1,0,1),520,2.0,(.75,.88,1));luz((2.5,3.5,-1),(0,0,-1),260,1.6,(1,.72,.42))
# ---------- montagem de cada cena
def nova(w,h,am):
    S=K.cena(w,h,am,giro=2.2,forca=.55);S.cycles.max_bounces=10;S.cycles.transmission_bounces=8;S.cycles.transparent_max_bounces=12;S.cycles.adaptive_threshold=.035;S.view_settings.exposure=.35;S.cycles.denoising_quality="HIGH";S.cycles.denoising_prefilter="ACCURATE"
    S.render.image_settings.file_format="PNG";S.render.image_settings.color_mode="RGB";S.render.image_settings.compression=30;return S,mats()
def monta(k,w,h,am):
    S,m=nova(w,h,am);o={"m":m}
    if k in (0,3,6): o["b"]=bico(m);o["t"]=tanque(m);o["s"]=sopro(m,o["b"].g,(0,-.42,FURO[2]));luzes("tq");o["l1"]=[x for x in bpy.data.objects if x.type=="LIGHT"][0]
    elif k==2: o["b"]=bico(m,True);o["t"]=tanque(m);o["s"]=sopro(m,o["b"].g,(.05,-.36,FURO[2]));luzes("tq");luz((-4,-6,5),(-1,0,1.5),420,2.4)
    elif k==4: o["b"]=bico(m,True);o["t"]=tanque(m);o["s"]=sopro(m,o["b"].g,(.05,-.36,FURO[2]));luzes("ar")
    elif k==1:
        b=o["b"]=bico(m);f=math.radians(35);b.g.matrix_world=Matrix.Translation((0,-1.15,.55))@Matrix(((0,-1,0),(sin(f),0,-cos(f)),(cos(f),0,sin(f)))).to_4x4();carro(m);o["c"]=placa(m)
        luz((5,-7,7),(0,-2,0),900,2.6,(1,.96,.90));luz((7,-1,1),(0,-2,0),260,2.6,(.66,.83,1));luz((-5,-6,3),(0,-2,0),330,2.2,(1,.80,.58))
    elif k==5: o["f"]=filtro(m);[setattr(luz(*z),"visible_glossy",False) for z in (((-5,-5,6),(0,0,0),800,1.6,(1,.96,.90)),((5.5,-3,2),(0,0,0),480,1.6,(.66,.83,1)))];luz((0,4,4),(0,0,1),420,2,(1,.86,.66))
    o["cam"]=camera(46);o["bg"]=painel(o["cam"]);return S,o
def painel(cam):
    """fundo de posto à noite, preso à câmera (só aparece para a câmera e através do vidro)"""
    me=bpy.data.meshes.new("fundo");a,b=9*1.12,16*1.12;me.from_pydata([(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],"uv",q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    m=bpy.data.materials.new("fundo");m.use_nodes=True;N=m.node_tree;N.nodes.clear();e=N.nodes.new("ShaderNodeEmission");x=N.nodes.new("ShaderNodeTexImage");x.image=bpy.data.images.load(str(Path(__file__).with_name("bomba3d_fundo.jpg")));s=N.nodes.new("ShaderNodeOutputMaterial");N.links.new(x.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],s.inputs[0]);e.inputs[1].default_value=1.25
    o=K._obj("fundo",me,m,cam,False);o.visible_diffuse=o.visible_glossy=o.visible_shadow=False;return o
def carro(m):
    """lateral do carro com a boca do tanque"""
    t=mat("lata","8E1317",.24,.35,coat=1);n=160;vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):
            x=-24+48*i/n;z=-16+32*j/n;vs.append((x,.10*(z/3)**2-.05*math.exp(-((z-3.4)/.22)**2),z))
    fs=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)];me=bpy.data.meshes.new("lat");me.from_pydata(vs,[],fs);me.update();o=K._obj("lat",me,t);o.modifiers.new("e","SOLIDIFY").thickness=.05
    c=torno([(1.12,-.6),(1.12,.6)],(0,0,0),None,n=96);c.rotation_euler=(pi/2,0,0);b=o.modifiers.new("f","BOOLEAN");b.object=c;b.solver="EXACT";c.hide_render=True
    tg=torno(curva_perfil([(1.13,0),(1.11,-.05),(1.06,-.10),(1.02,-.45),(.90,-.58),(.56,-.62)]),(0,0,0),mat("bocal","14171A",.45,coat=.2),n=96,anel=2);tg.rotation_euler=(pi/2,0,0)
    a=rosca(.55,.07,(0,.60,0),m["aco"],rot=(pi/2,0,0));torno([(.55,0),(0,.01)],(0,1.0,0),m["escuro"]).rotation_euler=(pi/2,0,0)
    d=vazio("portinhola",(-1.16,-.02,0));d.rotation_euler=(0,0,-1.95);p=torno(curva_perfil([(0,.05),(.9,.05),(1.07,.035),(1.10,0)]),(1.12,0,0),t,pai=d,n=96);p.rotation_euler=(pi/2,0,0);q=torno([(1.02,-.04),(0,-.05)],(1.12,0,0),mat("fundop","1B1E22",.5),pai=d,n=96);q.rotation_euler=(pi/2,0,0);caixa(.4,.05,.2,(.06,.02,0),mat("fundop","1B1E22"),.02,d)
    tubo([(-.9,-.02,-.75),(-1.1,-.5,-1.3),(-1.15,-.55,-1.9)],.03,m["borr"]);z=torno(curva_perfil([(.52,0),(.55,.06),(.52,.22),(.30,.25)]),(-1.2,-.55,-2.45),m["borr"],n=48);z.rotation_euler=(1.2,0,.4)
def placa(m):
    """placa de sensor eletrônico"""
    g=vazio("placa");v=textura(mat("pcb","0E6B3A",.38,coat=.6),30,.05);ou=mat("ouro","E2B54A",.22,1);pr=textura(mat("ci","101216",.42),60,.1);caixa(1.9,.07,1.9,(0,0,0),v,.03,g);caixa(.95,.15,.95,(0,-.09,0),pr,.03,g);letreiro("SENSOR",(0,-.17,.02),.185,mat("silk","E9EEF2",.5),g,fundo=.004)
    r=random.Random(3)
    for i in range(8):
        for sx,sz in ((1,0),(-1,0),(0,1),(0,-1)):
            d=-.385+i*.11;x,z=(sx*.53,d) if sx else (d,sz*.53);caixa(.11 if sx else .05,.03,.05 if sx else .11,(x,-.05,z),ou,.008,g);x2,z2=(sx*(.72+.16*(i%3)/2),d*1.35) if sx else (d*1.35,sz*(.72+.16*(i%3)/2))
            tubo([(x,-.037,z),((x+x2)/2,-.037,z) if sx else (x,-.037,(z+z2)/2),(x2,-.037,z2)],.011,ou,g);torno([(.032,0),(.032,.012),(0,.013)],(x2,-.036,z2),ou,pai=g,n=20).rotation_euler=(pi/2,0,0)
    for x,z,k in ((-.78,.78,"D9A06B"),(.78,-.78,"2B2F36"),(.78,.78,"D9A06B"),(-.78,-.78,"8C3B2A")): caixa(.20,.09,.11,(x,-.07,z),mat("cp"+k,k,.35),.012,g)
    return g
class filtro:
    """cânister: caixa de carvão ativado em corte; f.pose(nível 0-1)"""
    def __init__(s,m):
        g=s.g=vazio("filtro");c=textura(mat("plastico","23272D",.42,coat=.25),40,.15);W2,H2,Dp=1.55,1.75,.95
        caixa(2*W2+.3,.16,2*H2+.3,(0,Dp,0),c,.10,g)
        for sx in (-1,1): caixa(.18,2*Dp,2*H2+.3,(sx*(W2+.08),0,0),c,.08,g)
        for sz in (-1,1): caixa(2*W2+.34,2*Dp,.18,(0,0,sz*(H2+.08)),c,.08,g)
        for sx in (-.95,.95): casca([(sx,H2+.05),(sx,H2+.62)],.27,.19,c,pai=g);rosca(.28,.045,(sx,0,H2+.50),c,pai=g);rosca(.33,.06,(sx,0,H2+.20),c,pai=g)
        s.fio=tubo([(-.95,0,H2-.1),(-.95,0,H2+1.1),(-1.1,0,H2+2.2),(-2.4,.3,H2+3.4),(-4,.6,H2+3.7)],.185,m["gas"],g)
        tubo([(.95,0,H2+.35),(.95,0,H2+1.2),(1.2,.2,H2+2.4),(2.6,.6,H2+3.2)],.24,m["borr"],g)
        k=textura(mat("carvao","15161A",.55,coat=.25),9,.5);r=random.Random(5);bs=[]
        for q in range(5):
            bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.135)
            for v in bm.verts: v.co*=1+.55*NZ.noise(v.co*9+V((q*5,0,0)))
            me=bpy.data.meshes.new("gr");bm.to_mesh(me);bm.free();me.materials.append(k);bs.append(me)
        nz=17
        for j in range(nz):
            for i in range(15):
                for y in range(4):
                    o=bpy.data.objects.new("gr",bs[r.randrange(5)]);bpy.context.scene.collection.objects.link(o);o.parent=g;o.location=(-W2+.12+(i+(j%2)*.5)*.194+r.uniform(-.03,.03),-Dp+.26+y*.19+r.uniform(-.03,.03),-H2+.14+j*.185+r.uniform(-.03,.03));o.rotation_euler=(r.random()*6,r.random()*6,r.random()*6);e=r.uniform(.72,1.08);o.scale=(e,e,e)
        s.H2=H2;me2=m["mar"].copy();b=me2.node_tree.nodes["Principled BSDF"];b.inputs["Emission Color"].default_value=(1,.36,.02,1);b.inputs["Emission Strength"].default_value=.085;s.jt=tubo([(0,0,LONGE)]*6,.12,m["gas"],g);s.l=caixa(2*W2-.03,2*Dp-.14,2,(0,-.05,0),me2,0,g);s.l.data=s.l.data.copy();s.v=[v.co.copy() for v in s.l.data.vertices];s.l.modifiers.clear();s.l.visible_shadow=False
        
        for x,z in ((-1,-1),(1,-1),(-1,1),(1,1)): torno([(.085,0),(.085,.06),(.05,.08),(0,.08)],(x*(W2+.07),-Dp-.02,z*(H2+.07)),m["aco"],pai=g,n=24).rotation_euler=(pi/2,0,0)
        s.dr=[bola(.05,(0,0,LONGE),m["gas"],g,(1,1,1.4)) for _ in range(9)]
    def pose(s,n,t):
        z0=-s.H2+.03;z1=z0+max(.02,n)*(2*s.H2-.12)
        for v,b in zip(s.l.data.vertices,s.v): v.co=(b.x,b.y,z1 if b.z>0 else z0)
        s.l.data.update();s.l.location=(0,-.05,0)
        tubo_pts(s.jt,[(-.95+.03*sin(t*11+j*1.3)*(j>0),-.35*(j>0),s.H2+.2-(s.H2+.25-z1)*j/5) for j in range(6)])
        for i,o in enumerate(s.dr): u=(t*1.7+i/9)%1;z=s.H2-.1-(s.H2-.1-z1)*u*u;o.location=(-.95+.26*sin(i*7),-.45+.15*sin(i*4),z)
mix=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
# câmeras: (de, para, deslocamento vertical, foco)
PERTO=((.55,-6.3,-2.35),(.05,0,-2.72),.145,(0,-.4,-2.9));MACRO=((.35,-5.4,-2.5),(.05,0,-2.78),.10,(0,-.4,-2.9));CORTE=((1.2,-15.5,-.2),(-.85,0,-.75),.0,(0,-.2,-1));MEC=((.6,-9.5,2.3),(-1.72,0,1.66),-.10,(-1.3,-.2,1.9))
def junta(a,b,k): return mix(a[0],b[0],k),mix(a[1],b[1],k),a[2]+(b[2]-a[2])*k,mix(a[3],b[3],k)
def quadro(o,k,t):
    lt=t-T[k] if k else t;d=(T[k+1]-T[k]) if k else T[1];u=max(0,min(1,lt/d));pts={"furo":(0,-.42,FURO[2])};n0=TIP-.62
    if k in (0,6):
        o["l1"].visible_glossy=True;b,tq=o["b"],o["t"];niv=n0-.10+(.20*u if k==0 else .10*u);b.pose(t);tq.pose(niv,t);o["s"].pose(t)
        A=((.95,-5.6,-2.45),)+PERTO[1:];c=junta(A,PERTO,ease(lt,0,d)) if k==0 else junta(PERTO,A,ease(lt,0,d))
    elif k==1:
        o["b"].pose(t);c=(mix((9.6,-11.2,3.2),(8.7,-11.6,2.6),u),(-.1,-2.3,.35),.0,(0,-2,0));q=o["c"];p=P.mola(lt-.05,.45);q.location=(1.0,-3.4,3.05+.05*sin(t*2.4));q.rotation_euler=(.06*sin(t*1.7),.05*sin(t*1.3),.62+.10*sin(t*1.5));q.scale=(max(.01,p*1.02),)*3;pts["chip"]=tuple(q.location)
    elif k==2:
        q=ease(lt,d*.22,d*.72);o["b"].pose(t);o["t"].pose(TIP-2.3+1.35*u,t);o["s"].pose(t);c=junta(CORTE,((.9,-7.2,-1.9),(.02,0,-2.35),.06,(0,-.3,-2.9)),q)
    elif k==3:
        o['l1'].visible_glossy=False  # sem reflexo branco correndo na gasolina
        sobe=ease(t,T[3],TAPA+.22);niv=(TIP-.50)+(.50+.42+.30)*sobe;fl=t<CL;r=max(0,t-CL);tr=.05*math.exp(-r*8)*sin(r*75) if not fl else 0
        o["b"].pose(t,fl,1,0,0 if fl else 1);o["t"].pose(niv,t,1 if fl else max(0,1-r*9),1 if fl else max(0,1-r*2.2)*.6);o["s"].pose(t,1-ease(t,TAPA-.15,TAPA+.12));c=junta(MACRO,((.2,-5.0,-2.55),)+MACRO[1:],u);o["b"].g.location=(tr,0,0)
    elif k==4:
        v=ease(t,VAC-.15,VAC+.45)*.40+.60*ease(t,MEM-.30,MEM+.20);g=ease(t,GAT-.22,GAT+.02);f=ease(t,GAT-.16,GAT+.08)
        o["b"].pose(t,t<GAT-.02,0,v,g,f,ease(t,GAT+.0,GAT+.45));o["t"].pose(FURO[2]+.30,t,0,0);o["s"].pose(t,0);c=junta((CORTE[0],CORTE[1],0,CORTE[3]),MEC,ease(lt,.05,.75));c=junta(c,(mix(MEC[0],(-.1,-9.2,1.7),1),)+MEC[1:],ease(lt,.8,d))
        bpy.context.view_layer.update();B=o["b"];pts.update(memb=tuple(B.q.matrix_world@V((0,-.4,.40))),tubo=tuple(B.pt(.60)),pino=tuple(B.p.matrix_world@V((0,-.33,-1.6))),gat=tuple(B.l.matrix_world@V((-1.35,-.2,-.10))),valv=tuple(B.v.matrix_world@V((-2.55,-.3,0))))
    else:
        o["f"].pose(.04+.84*ease(lt,d*.08,d*.92),t);c=(mix((2.6,-11.2,2.2),(1.5,-10.3,1.6),u),(0,0,.15),.02,(0,-.9,0));o["f"].g.rotation_euler=(0,0,.10*sin(t*.8));pts["filtro"]=(0,-1,-1.9);pts["cano"]=(-.95,0,2.6)
    de,pa,sy,fo=c;m=lambda f,a:a*(sin(t*f)+.5*sin(t*f*2.3+1));mira(o["cam"],(de[0]+m(1.3,.018),de[1],de[2]+m(1.0,.014)),pa,sy,fo,1.0 if k in(0,3,6) else 2.0);z=46/36*32*1.0;o["bg"].location=(-.45+.030*t-32*0,sy*32,-z);return pts
def cena_de(t): return max(0,min(6,bisect.bisect_right(T,t+.06)-1))
if __name__=="__main__":
    pasta=Path(sys.argv[1]);pasta.mkdir(parents=True,exist_ok=True);a=dict(x[2:].split("=") for x in sys.argv[2:]);w,h,am=int(a.get("w",1080)),int(a.get("h",1920)),int(a.get("am",24));ult=int(D*30)
    ks=[int(float(x)*30) for x in a["t"].split(",")] if "t" in a else range(int(a.get("de",0)),min(ult,int(a.get("ate",ult))))
    if "faixas" in a:
        ks=[k for f in a["faixas"].split(",") for k in range(int(f.split("-")[0]),min(ult,int(f.split("-")[1])))];i,n=map(int,a["parte"].split("/"));q=-(-len(ks)//n);ks=ks[i*q:i*q+q]
    at=None;import time
    for n in ks:
        f=pasta/f"{n:05d}.png"
        if f.exists() and f.with_suffix(".json").exists(): continue
        t=n/30;k=cena_de(t);q={0:0,3:0,6:0}.get(k,k)
        if q!=at: S,o=monta(k,w,h,am);at=q
        t0=time.time();o.get("b") and q==0 and setattr(o["b"].g,"location",(0,0,0));pts=quadro(o,k,t);bpy.context.view_layer.update();r={}
        for z,p in pts.items(): v=w2c(S,o["cam"],V(p));r[z]=[round(v.x*1080,1),round((1-v.y)*1920,1)]
        S.cycles.seed=n;S.render.filepath=str(f);bpy.ops.render.render(write_still=True);f.with_suffix(".json").write_text(json.dumps(dict(cena=k,pts=r)));print(n,k,round(time.time()-t0,1),file=sys.stderr,flush=True)
