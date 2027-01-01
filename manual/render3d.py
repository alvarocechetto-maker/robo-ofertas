"""Renderiza os quadros 3D de um roteiro: chamado pelo render.py. python manual/render3d.py <slug> <saida> [--tempos=.5,3] [--fps=30] [--parte=0/1]"""
import sys,json,math,importlib,time
from pathlib import Path
A=Path(__file__).resolve().parent;sys.path[:0]=[str(A),str(A/"cenas3d")]
def quadros(mod,S,ts,pasta,w=720,h=1280,am=20):
    import kit3d as K, bpy
    sc=K.cena(w,h,am);T=importlib.import_module(mod);o=T.montar();cam=K.camera(46);Path(pasta).mkdir(parents=True,exist_ok=True);r=sc.render;r.image_settings.file_format="PNG" ;r.image_settings.compression=15
    for n,t in ts:
        f=Path(pasta)/f"{n:05d}.png"
        if f.exists(): continue
        i=max(k for k,s in enumerate(S) if t>=s["a"] or k==0);s=S[i];de,pa,sy=T.pose(o,s["tipo"],t-s["a"],s["d"]);m=lambda f,a:a*(math.sin(t*f)+.5*math.sin(t*f*2.3+1));K.mira(cam,(de[0]+m(1.7,.010),de[1]+m(1.3,.010),de[2]+m(1.1,.008)),(pa[0]+m(1.9,.006),pa[1],pa[2]+m(1.5,.006)),sy)  # câmera na mão
        r.filepath=str(f);t0=time.time();bpy.ops.render.render(write_still=True)
        if "--tempo" in sys.argv: print(n,round(time.time()-t0,2),file=sys.stderr)
if __name__=="__main__":  # processo separado: recebe {mod,S,ts,pasta,w,h,am}
    quadros(**json.loads(Path(sys.argv[1]).read_text()))
