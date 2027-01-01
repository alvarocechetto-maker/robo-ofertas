import sys,json,subprocess,bisect
sys.path.insert(0,'/home/user/robo-ofertas/estudio')
import render_short as rs
from capas import compor
from PIL import Image
n,slug=sys.argv[1:3];B='/home/user/robo-ofertas/estudio/curiosidades/'
r=json.load(open(B+f'roteiros/{slug}.json'));m=json.load(open(n+'.json'));lim=[tuple(x) for x in m['tempos']];ini=[a for a,b in lim]
pal=[{'text':w,'start':s,'frase':bisect.bisect_right(ini,s+.05)-1} for w,s in m['palavras']]
leg=rs.Legendas(r,pal,lim,m['duracao']);ct=r['cta'];W,H=1080,1920;fs=W*H*3;N=int(m['duracao']*30)
pr=['-f','rawvideo','-pix_fmt','rgb24']
open(f'l_{n}.txt','w').write(''.join(f"file 'p_{n}_{i}.mp4'\n" for i in range(4)))
d=subprocess.Popen(['ffmpeg','-loglevel','error','-f','concat','-i',f'l_{n}.txt',*pr,'-'],stdout=subprocess.PIPE)
enc={}
for k,(suf,t,bt,ft) in {'y':('',ct['youtube'],ct['botao']['youtube'],'INSCRITO'),'t':('_tiktok',ct['tiktok'],ct['botao']['tiktok'],'SEGUINDO')}.items():
    enc[k]=({'texto':t,'sub':ct['sub'],'tam':90,'botao':{'texto':bt,'feito':ft}},subprocess.Popen(['ffmpeg','-y','-loglevel','error',*pr,'-s','1080x1920','-r','30','-i','-','-i',f'a_{n}.mp4','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','24' if n.startswith('saara') else '20','-pix_fmt','yuv420p','-c:a','copy','-t',str(m['duracao']),'-movflags','+faststart',f'/tmp/q/{slug}{suf}.mp4'],stdin=subprocess.PIPE))
for k in range(N):
    raw=d.stdout.read(fs)
    if len(raw)<fs:print('curto',k,N);break
    if k==0:compor(Image.open(f'capa_{n}.jpg') if __import__('os').path.exists(f'capa_{n}.jpg') else Image.frombytes('RGB',(W,H),raw),r['capa'],f'/tmp/q/{slug}_capa.jpg')
    for c,e in enc.values():e.stdin.write(leg.desenhar(Image.frombytes('RGB',(W,H),raw),k/30,c).tobytes())
for c,e in enc.values():e.stdin.close();e.wait()
