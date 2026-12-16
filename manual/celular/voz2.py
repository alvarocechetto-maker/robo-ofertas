import subprocess,numpy as np,soundfile as sf,json
B='/home/claude/robo-ofertas/manual/voz/2026-12-17-virus-propaganda';R=48000;out=[];t=0;T=[]
for i in range(10):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{B}-{i:02d}.mp3','-filter:a','atempo=1.06','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32);nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-600):nz[-1]+2500]
    g=int(R*(.09 if i<9 else .02));T.append([round(t/R,3),round((t+len(a))/R,3)]);out+=[a,np.zeros(g)];t+=len(a)+g
v=np.concatenate(out);sf.write('voz.wav',v/abs(v).max()*.9,R);json.dump(T,open('t.json','w'));print(T,t/R)
