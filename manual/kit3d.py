"""Peças 3D do Manual do Dia a Dia (Blender como biblioteca: pip install bpy). Cada tema fica em manual/cenas3d/<tema>.py e é renderizado por render3d.py.
Eixos: x direita, y para o fundo, z para cima; 1 unidade ~ 40 cm. O objeto principal fica em volta de (0,0,0) no chão; a parede do fundo em y=1.9."""
import math, random, glob, os, bpy, bmesh
from mathutils import Vector
V=Vector
def hx(s): # hex sRGB -> linear
    return tuple((lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(s[i:i+2],16)/255) for i in (0,2,4))
M={}
def mat(nome,k,rug=.35,metal=0,coat=.0,trans=0,ior=1.45,emis=0,sss=0):
    """material por nome; k = hex ou cor linear"""
    if nome in M: return M[nome]
    m=bpy.data.materials.new(nome);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];k=hx(k) if isinstance(k,str) else k
    for n,v in (("Base Color",(*k,1)),("Roughness",rug),("Metallic",metal),("Coat Weight",coat),("Transmission Weight",trans),("IOR",ior),("Subsurface Weight",sss),("Emission Color",(*k,1)),("Emission Strength",emis)):
        b.inputs[n].default_value=v
    m.diffuse_color=(*k,1);M[nome]=m;return m
def cor_mat(nome,k): M[nome].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*(hx(k) if isinstance(k,str) else k),1)
def mistura(a,b,p): a=hx(a);b=hx(b);return tuple(x+(y-x)*p for x,y in zip(a,b))
def _obj(nome,me,m,pai=None,liso=True):
    o=bpy.data.objects.new(nome,me);bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if liso: me.shade_smooth()
    if pai: o.parent=pai
    return o
def ovo(o,q=.16):
    """afina a frente (y negativo) e alarga atrás, como louça de verdade"""
    for v in o.data.vertices: v.co.x*=1+q*max(-1,min(1,v.co.y/.6))
    o.data.update();return o
def textura(m,escala=40,forca=.15,mancha=0,km="6B5A3C",esc2=3):
    """irregularidade fina no relevo e manchas suaves na cor e no brilho: tira a cara de plástico"""
    N=m.node_tree;b=N.nodes["Principled BSDF"];L=N.links;co=N.nodes.new("ShaderNodeTexCoord");n=N.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=escala;n.inputs["Detail"].default_value=6;L.new(co.outputs["Object"],n.inputs["Vector"])
    bu=N.nodes.new("ShaderNodeBump");bu.inputs["Strength"].default_value=forca;bu.inputs["Distance"].default_value=.01;L.new(n.outputs[0],bu.inputs["Height"]);L.new(bu.outputs[0],b.inputs["Normal"])
    if mancha:
        g=N.nodes.new("ShaderNodeTexNoise");g.inputs["Scale"].default_value=esc2;g.inputs["Detail"].default_value=8;L.new(co.outputs["Object"],g.inputs["Vector"]);r=N.nodes.new("ShaderNodeMapRange");r.inputs[1].default_value=.45;r.inputs[2].default_value=.8;r.inputs[4].default_value=mancha;L.new(g.outputs[0],r.inputs[0])
        x=N.nodes.new("ShaderNodeMix");x.data_type="RGBA";x.inputs[6].default_value=b.inputs["Base Color"].default_value;x.inputs[7].default_value=(*hx(km),1);L.new(r.outputs[0],x.inputs[0]);L.new(x.outputs[2],b.inputs["Base Color"])
    return m
def vazio(nome,loc=(0,0,0)): o=bpy.data.objects.new(nome,None);bpy.context.scene.collection.objects.link(o);o.location=loc;return o
def caixa(w,d,h,loc,m,raio=.03,pai=None,rot=(0,0,0)):
    """caixa de cantos arredondados, centrada em loc"""
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    if raio: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(raio,w/2.01,d/2.01,h/2.01),segments=5,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new("caixa");bm.to_mesh(me);bm.free();o=_obj("caixa",me,m,pai);o.location=loc;o.rotation_euler=rot;o.modifiers.new("n","WEIGHTED_NORMAL");return o
def torno(perfil,loc,m,esc=(1,1,1),n=72,pai=None,anel=False):
    """gira o perfil [(raio,z),...] em volta do eixo z (vasos, frascos, baldes, cubas)"""
    me=bpy.data.meshes.new("torno");vs=[];fs=[]
    for r,z in perfil:
        for i in range(n): a=2*math.pi*i/n;vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(perfil)-1):
        for i in range(n): k=(i+1)%n;fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if anel: z=(len(perfil)-1)*n;fs+=[(z+i,z+(i+1)%n,(i+1)%n,i) for i in range(n)]
    if not anel and perfil[0][0]>0: fs.append(tuple(reversed(range(n))))
    if not anel and perfil[-1][0]>0: fs.append(tuple((len(perfil)-1)*n+i for i in range(n)))
    me.from_pydata(vs,[],fs);me.update();o=_obj("torno",me,m,pai);o.location=loc;o.scale=esc
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();me.shade_smooth()
    return o
def curva_perfil(pts,n=8):
    """suaviza o perfil (Catmull-Rom)"""
    o=[]
    for i in range(len(pts)-1):
        p=[pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]]
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*p[1][a]+(p[2][a]-p[0][a])*t+(2*p[0][a]-5*p[1][a]+4*p[2][a]-p[3][a])*t*t+(3*p[1][a]-p[0][a]-3*p[2][a]+p[3][a])*t**3) for a in (0,1)))
    return [(max(0,r),z) for r,z in o+[pts[-1]]]
def tubo(pts,r,m,pai=None,fecha=False):
    cu=bpy.data.curves.new("tubo","CURVE");cu.dimensions="3D";cu.bevel_depth=r;cu.bevel_resolution=6;cu.use_fill_caps=True;s=cu.splines.new("NURBS");s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=min(4,len(pts));s.use_cyclic_u=fecha;o=bpy.data.objects.new("tubo",cu);bpy.context.scene.collection.objects.link(o);cu.materials.append(m)
    if pai: o.parent=pai
    return o
def tubo_pts(o,pts):
    for p,q in zip(o.data.splines[0].points,pts): p.co=(*q,1)
def bola(r,loc,m,pai=None,esc=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=18,radius=r);me=bpy.data.meshes.new("bola");bm.to_mesh(me);bm.free();o=_obj("bola",me,m,pai);o.location=loc;o.scale=esc;return o
def rosca(R,r,loc,m,esc=(1,1,1),pai=None,rot=(0,0,0)):
    me=bpy.data.meshes.new("rosca");vs=[];fs=[];n,k=96,20
    for i in range(n):
        for j in range(k):
            a=2*math.pi*i/n;b=2*math.pi*j/k;vs.append(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)))
            fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    me.from_pydata(vs,[],fs);me.update();o=_obj("rosca",me,m,pai);o.location=loc;o.scale=esc;o.rotation_euler=rot;return o
def letreiro(s,loc,tam,m,pai=None,rot=(math.pi/2,0,0),fundo=.006):
    import glob,os
    cu=bpy.data.curves.new("txt","FONT");cu.body=s;cu.size=tam;cu.align_x="CENTER";cu.align_y="CENTER";cu.extrude=fundo
    f=[p for p in glob.glob(os.path.expanduser("~/.fonts/*"))+glob.glob("/usr/share/fonts/**/*",recursive=True) if "Poppins-ExtraBold." in p]
    if f: cu.font=bpy.data.fonts.load(f[0],check_existing=True)
    cu.materials.append(m);o=bpy.data.objects.new("txt",cu);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if pai: o.parent=pai
    return o
class Agua:
    """superfície de água elíptica que ondula e faz redemoinho: a.pinta(nivel, raio, redemoinho 0-1, t)"""
    def __init__(s,loc,esc,m,pai=None,n=72,k=24):
        s.n,s.k=n,k;s.ovo=0;vs=[(0,0,0)]+[(0,0,0)]*(n*k);fs=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in range(k-1) for i in range(n)]
        me=bpy.data.meshes.new("agua");me.from_pydata(vs,[],fs);me.update();s.o=_obj("agua",me,m,pai);s.o.location=loc;s.o.scale=esc
    def pinta(s,nivel,raio,rede,t,onda=.006):
        co=[0,0,nivel-rede*.22]
        for j in range(s.k):
            q=(j+1)/s.k;r=raio*q
            for i in range(s.n):
                a=2*math.pi*i/s.n;z=nivel-rede*.22*math.exp(-(q*3.2)**2)*1+rede*.018*math.sin(3*a+q*9-t*11)*(1-q*.5)+onda*math.sin(q*16-t*5)*(1-q)
                co+=[r*math.cos(a)*(1+s.ovo*max(-1,min(1,r*math.sin(a)/.6))),r*math.sin(a),z]
        s.o.data.vertices.foreach_set("co",co);s.o.data.update()
# ---------- cena, luz e câmera
def cena(w=720,h=1280,amostras=20,ceu='interior',forca=.55):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();S=bpy.context.scene;S.render.engine="CYCLES";C=S.cycles;C.device="CPU";C.samples=amostras;C.use_adaptive_sampling=True;C.adaptive_threshold=.06
    C.use_denoising=True;C.denoiser="OPENIMAGEDENOISE";C.denoising_prefilter="FAST";C.denoising_quality="BALANCED";C.max_bounces=5;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=3
    S.render.resolution_x,S.render.resolution_y=w,h;S.render.use_persistent_data=True;S.view_settings.view_transform="AgX";S.view_settings.look="AgX - Medium High Contrast";S.view_settings.exposure=0
    wo=bpy.data.worlds.new("w");S.world=wo;wo.use_nodes=True;N=wo.node_tree;e=N.nodes.new("ShaderNodeTexEnvironment");ps=glob.glob(os.path.join(os.path.dirname(bpy.__file__),"**","world",ceu+".exr"),recursive=True)
    if ps: e.image=bpy.data.images.load(ps[0]);N.links.new(e.outputs[0],N.nodes["Background"].inputs[0])
    N.nodes["Background"].inputs[1].default_value=forca
    return S
def luz(loc,alvo,pot,tam,k=(1,1,1)):
    l=bpy.data.lights.new("l","AREA");l.energy=pot;l.size=tam;l.color=k;o=bpy.data.objects.new("l",l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(alvo)-V(loc)).to_track_quat("-Z","Y").to_euler();return o
def camera(lente=50):
    c=bpy.data.cameras.new("c");c.lens=lente;c.sensor_fit="VERTICAL";c.sensor_height=36;o=bpy.data.objects.new("c",c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;return o
def mira(cam,de,para,sy=0,foco=None,f=2.8):
    """sy>0 desce o objeto na tela (abre espaço para o título)"""
    cam.location=de;cam.rotation_euler=(V(para)-V(de)).to_track_quat("-Z","Y").to_euler();cam.data.shift_y=sy
    cam.data.dof.use_dof=True;cam.data.dof.focus_distance=(V(foco or para)-V(de)).length;cam.data.dof.aperture_fstop=f
def retalho(loc,tam,m,sem=1,amassado=.05,borda=.25,n=26,pai=None):
    """folha irregular: papel molhado, pano, poça (amassado=0)"""
    r=random.Random(sem);fa=[(r.uniform(2,6),r.uniform(0,6.28),r.uniform(.4,1)) for _ in range(6)];vs=[(0,0,0)];fs=[]
    for j in range(1,n//2+1):
        for i in range(n*2):
            a=math.pi*i/n;q=j/(n//2);R=tam*q*(1+borda*sum(g*math.sin(int(f)*a+h) for f,h,g in fa)/4)
            vs.append((R*math.cos(a),R*math.sin(a),amassado*sum(g*math.sin(f*2.2*q+h+int(f)*a) for f,h,g in fa)/3*q))
    k=n*2;fs=[(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+j*k+i,1+(j+1)*k+i,1+(j+1)*k+(i+1)%k,1+j*k+(i+1)%k) for j in range(n//2-1) for i in range(k)]
    me=bpy.data.meshes.new("ret");me.from_pydata(vs,[],fs);me.update();o=_obj("ret",me,m,pai);o.location=loc;return o
def piso_parede(par,rej,chao,lado=.42,alt=None,y=1.9,rejc=None):
    """parede e chão de azulejo com rejunte e brilho"""
    alt=alt or lado;rng=random.Random(3);caixa(9,.1,7,(0,y+.1,3.2),mat("rejunte",rej,.8),0);caixa(9,9,.1,(0,-1,-.08),mat("rejunte2",rejc or rej,.8),0)
    ms=[mat(f"az{i}",tuple(v*(.93+.05*i) for v in hx(par)),.12,coat=.5) for i in range(3)];mc=[mat(f"ch{i}",tuple(v*(.9+.08*i) for v in hx(chao)),.22,coat=.3) for i in range(3)]
    for m in mc: textura(m,14,.10,.35,"3A3732",2.2)
    for m in ms: textura(m,3,.10)
    b=caixa(lado-.018,.05,alt-.018,(0,0,-50),ms[0],.014);d=caixa(.78,.78,.05,(0,0,-50),mc[0],.012)
    def copia(o,loc,m): q=o.copy();q.data=o.data if m is None else dup(o,m);q.location=loc;bpy.context.scene.collection.objects.link(q)
    ca={}
    def dup(o,m):
        if (o,m.name) not in ca: me=o.data.copy();me.materials.clear();me.materials.append(m);ca[(o,m.name)]=me
        return ca[(o,m.name)]
    for i in range(-8,9):
        for j in range(int(5/alt)): copia(b,(i*lado+(lado/2 if alt!=lado and j%2 else 0),y+.03,alt/2+.12+j*alt),rng.choice(ms))
    for i in range(-4,5):
        for j in range(-5,3): copia(d,(i*.8,j*.8+.3,-.03),rng.choice(mc))
    caixa(9,.07,.13,(0,y-.01,.06),mat("rodape","F4F8FA",.3),.02)
