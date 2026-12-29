import json,subprocess,numpy as np,sys
e=sys.argv[1];SR=44100;D0=f'/tmp/cv/{e}/';fs=json.load(open(D0+'falas.json'));P=json.load(open(D0+'tempos1.json'));EX=json.load(open('/tmp/cv/pausas.json')).get(e,{})
A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D0+'voz.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16)/32768
tk=[(w,i) for i,f in enumerate(fs) for w in f.split()];assert len(tk)==len(P),(len(tk),len(P),[(a[0],b[2]) for a,b in zip(tk,P) if a[0].strip('.,:?!').lower()!=b[2].strip('.,:?!').lower()][:5])
t=.05;ws=[];seg=[];bl=[];i=-1;k=0
while k<len(P):
    g=[k]
    while g[-1]+1<len(P) and tk[g[-1]+1][1]==tk[k][1] and P[g[-1]+1][0]-P[g[-1]][1]<=.2:g.append(g[-1]+1)
    if tk[k][1]!=i:
        if i>=0:seg[-1][1]=round(t-.09,3);t+=.05+EX.get(str(i),0)
        i=tk[k][1];seg.append([round(t,3),0])
    ant=P[k-1][1] if k else 0;prox=P[g[-1]+1][0] if g[-1]+1<len(P) else 1e9
    s=max(ant,P[k][0]-.06);z=min(prox,P[g[-1]][1]+.16);x=A[int(s*SR):int(z*SR)].copy();f=int(.01*SR);x[:f]*=np.linspace(0,1,f);x[-3*f:]*=np.linspace(1,0,3*f);bl.append((t,x))
    for q in g:ws.append([round(t+P[q][0]-s,3),round(t+P[q][1]-s,3),tk[q][0],i])
    t+=z-s+(.32 if tk[g[-1]][0].endswith('...') else .06);k=g[-1]+1
seg[-1][1]=round(t,3);D=t+EX.get('fim',.5);V=np.zeros(int(D*SR)+1)
for s,x in bl:a=int(s*SR);V[a:a+len(x)]+=x[:len(V)-a]
np.save(D0+'voz.npy',V);json.dump(dict(dur=D,seg=seg,palavras=ws),open(D0+'linha.json','w'),ensure_ascii=False);print(e,round(D,1),seg)
