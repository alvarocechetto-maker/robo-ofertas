"""Visual realista do Manual do Dia a Dia (pedido do dono, 01/01/2027: "algo mais condizente com a realidade").
Cada cena do roteiro é uma lista de planos em "planos": {"0":[[0.45,"3d"],[1,{"pexels":854680,"ini":2,"x":0.5}]], ...}; o número é até que fração da cena o plano vai.
Plano "3d" = cena realista de manual/cenas3d/<tema>.py (o que não existe filmado); plano com "pexels" = filmagem real gratuita (ini = segundo inicial, x = 0 a 1 corte lateral, y, zoom, vel = velocidade)."""
import json, subprocess, sys
from pathlib import Path
import cairo, numpy as np
from PIL import Image
A=Path(__file__).resolve().parent;W,H=1080,1920;FPS3=15
def _clipe(i):
    d=Path("/tmp/pexels");d.mkdir(exist_ok=True);f=d/f"{i}.mp4"
    if not f.exists(): subprocess.run(["curl","-fsSL","-m","180","-A","Mozilla/5.0","-o",str(f),f"https://www.pexels.com/download/video/{i}/"],check=True)
    return f
def prepara(r,S,tema,pasta,amostras=8,so=None):
    """devolve lista de planos [(t0,t1,leitor)]; so = tempos para prévia. Quadros já prontos na pasta são aproveitados: se parar no meio, é só rodar de novo"""
    pasta=Path(pasta);pasta.mkdir(parents=True,exist_ok=True);P=[]
    for i,s in enumerate(S):
        a=s["a"]
        for ate,f in r["planos"][str(i)]: b=s["a"]+s["d"]*ate;P.append([a,b,f]);a=b
    ts=[]
    for a,b,f in P:
        if f=="3d": ts+=[(k,k/FPS3) for k in range(int(a*FPS3),int(b*FPS3)+2)]
    if so is not None: ts=[(int(t*FPS3),int(t*FPS3)/FPS3) for t in so if any(a<=t<b and f=="3d" for a,b,f in P)]
    SS=[{k:s[k] for k in ("tipo","a","d")} for s in S]
    # o quadro na borda do plano usa a pose da cena a que ele pertence
    q=pasta/"3d";j=pasta/"pedido.json";j.write_text(json.dumps(dict(mod=tema,S=SS,ts=sorted(set(ts)),pasta=str(q),w=608,h=1080,am=amostras)))
    if ts: subprocess.run([sys.executable,str(A/"render3d.py"),str(j)],check=True,stdout=subprocess.DEVNULL)
    return P,q
def _le(f): return np.asarray(Image.open(f).convert("RGB"))
class Fonte:
    """entrega o quadro (H,W,3) de cada instante, em ordem"""
    def __init__(s,P,q,pasta,dur): s.P,s.q,s.i,s.p=P,q,-1,None;s.rng=np.random.default_rng(1);s.grao=[(s.rng.normal(0,1.8,(H//2,W//2,1)).repeat(2,0).repeat(2,1)).astype(np.float32) for _ in range(5)];s.n=0;yy,xx=np.mgrid[0:H,0:W];s.vin=(1-.18*np.clip(np.hypot((xx-540)/760,(yy-900)/1180)-.45,0,1))*(1-.28*np.clip((520-yy)/520,0,1)-.22*np.clip((yy-1320)/380,0,1));s.vin=s.vin[...,None].astype(np.float32)
    def _abre(s,a,b,f):
        if f=="3d":
            k0=int(a*FPS3);n=int(b*FPS3)+2-k0;vf=f"minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale={W}:{H}:flags=lanczos,unsharp=5:5:.45,eq=gamma=1.12:contrast=1.06:saturation=1.05";e=["-framerate",str(FPS3),"-start_number",str(k0),"-i",str(s.q/"%05d.png"),"-frames:v",str(n*2)];e=["-framerate",str(FPS3),"-start_number",str(k0),"-i",str(s.q/"%05d.png")]
            s.t0=k0/FPS3
        else:
            z=f.get("zoom",1);v=f.get("vel",1);vf=f"setpts=(PTS-STARTPTS)/{v},fps=30,scale={int(W*z)}:{int(H*z)}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{f.get('x',.5)}:(ih-{H})*{f.get('y',.5)}"+(","+f["cor"] if f.get("cor") else "");e=["-ss",str(f.get("ini",0)),"-i",str(_clipe(f["pexels"]))];s.t0=a
        if s.p: s.p.stdout.close();s.p.kill();s.p.wait()
        s.p=subprocess.Popen(["ffmpeg","-v","error",*e,"-vf",vf,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL);s.lido=-1;s.q0=None
    def pega(s,t):
        i=next((k for k,(a,b,f) in enumerate(s.P) if a<=t+1e-6<b),len(s.P)-1)
        if i!=s.i: s.i=i;s._abre(*s.P[i])
        alvo=max(0,round((t-s.t0)*30))
        while s.lido<alvo:
            x=s.p.stdout.read(W*H*3)
            if len(x)<W*H*3: break
            s.q0=np.frombuffer(x,np.uint8).reshape(H,W,3);s.lido+=1
        s.n+=1;im=np.clip(s.q0*s.vin+s.grao[s.n%5],0,255).astype(np.uint8);return im
def superficie(im):
    o=np.full((H,W,4),255,np.uint8);o[...,:3]=im[...,::-1];s=cairo.ImageSurface.create_for_data(o,cairo.FORMAT_RGB24,W,H);return s,o
def etiquetas(tema):
    """lê só a função etiqueta do tema (sem carregar o Blender)"""
    import ast
    x=ast.parse((A/"cenas3d"/f"{tema}.py").read_text());g={};exec(compile(ast.Module([n for n in x.body if isinstance(n,ast.FunctionDef) and n.name=="etiqueta"],[]),tema,"exec"),g);return g["etiqueta"]
