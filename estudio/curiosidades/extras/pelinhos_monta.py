import sys,json,subprocess
sys.path.insert(0,'/tmp/w/est/estudio')
import render_short as rs
from PIL import Image
r=json.load(open('rot.json'));m=json.load(open('meta.json'));lim=[tuple(x) for x in m['tempos']]
pal=[];it=iter(m['palavras'])
import bisect
ini=[a for a,b in lim]
for w,s in m['palavras']: pal.append({'text':w,'start':s,'frase':bisect.bisect_right(ini,s)-1})
leg=rs.Legendas(r,pal,lim,m['duracao'])
F0,F1,FIM=217,777,957
W,H=1080,1920;fs=W*H*3
rd=lambda a:subprocess.Popen(['ffmpeg','-loglevel','error','-i',a,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
o,a=rd('/tmp/z/z.mp4'),rd('anim.mp4')
e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/tmp/z/z.mp4','-map','0:v','-map','1:a','-af','afade=t=out:st=31.5:d=0.4','-t','31.9','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','44100','-movflags','+faststart','/home/claude/entrega/zumbido-no-ouvido.mp4'],stdin=subprocess.PIPE)
for k in range(FIM):
    raw=o.stdout.read(fs)
    if F0<=k<F1: raw=leg.desenhar(Image.frombytes('RGB',(W,H),a.stdout.read(fs)),k/30,None).tobytes()
    e.stdin.write(raw)
e.stdin.close();e.wait();o.kill();a.kill()
