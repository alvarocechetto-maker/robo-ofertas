import subprocess
E='/home/claude/robo-ofertas/estudio/pipo/episodios/'
V={1:E+'Pipo_Ep1_Frutas_Coloridas.mp4',2:E+'Pipo_Ep2_Poca_de_Lama.mp4',3:E+'v2/Pipo_Ep3_Arco_Iris.mp4',4:E+'v2/Pipo_Ep4_Supermercado.mp4',5:E+'v2/Pipo_Ep5_Estrela_de_Natal_v3.mp4'}
A={1:('n_mix',0),2:('n_mix',113),3:('mix3',0),4:('mix4',0),5:('e5',0)}
# ep, ini, fim, fade video entrada, saida, cor
S=[(3,172,175,0,0,'white'),(4,121.4,123.6,0,0,'white'),(1,108.6,111.6,0,.2,'white'),(4,1.2,261.9,.2,.25,'white'),(3,1.2,231.9,.25,.25,'white'),(2,1.2,105.6,.25,.7,'black'),(1,6,118.9,.7,.25,'white'),(5,0,220,.25,0,'white')]
inp,fl,caps,t=[],[],[],0
for i,(e,a,b,fi,fo,c) in enumerate(S):
    d=b-a;w,off=A[e]
    inp+=['-ss',str(a),'-t',str(d),'-i',V[e]]
v=''
n=len(S)
for i,(e,a,b,fi,fo,c) in enumerate(S):
    d=b-a;w,off=A[e]
    if e==2: # vinheta usa o som do ep3 (igual), o resto usa o mix
        inp+=['-ss',str(a),'-t',str(6-a),'-i','snd/mix3.f.wav','-ss',str(6+off),'-t',str(b-6),'-i','snd/n_mix.f.wav']
    else: inp+=['-ss',str(a+off),'-t',str(d),'-i',f'snd/{w}.f.wav']
k=n
for i,(e,a,b,fi,fo,c) in enumerate(S):
    d=b-a
    x=f'[{i}:v]fps=30,setpts=PTS-STARTPTS'
    if fi:x+=f',fade=in:st=0:d={fi}:color={c if e!=1 else "black"}'
    if fo:x+=f',fade=out:st={d-fo:.3f}:d={fo}:color={c}'
    fl.append(x+f'[v{i}]')
    af=f'afade=in:d=0.06,afade=out:st={d-max(.15,fo):.3f}:d={max(.15,fo)}'
    if e==2: fl.append(f'[{k}:a][{k+1}:a]concat=n=2:v=0:a=1,{af}[a{i}]');k+=2
    else: fl.append(f'[{k}:a]{af}[a{i}]');k+=1
    caps.append((round(t,1),e));t+=d
fl.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
print(caps,t)
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-stats_period','30']+inp+['-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-tune','animation','-crf','24.5','-maxrate','1500k','-bufsize','6000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','comp.mp4'],check=True)
