import numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as p
from scipy.io import wavfile
import real as Q
exec(open('ovr.py').read().split('_SQ=')[0].split('import real as Q')[1])
f,a=p.subplots(3,4,figsize=(20,11));a=a.ravel()
L=dict(Q.G,AA=Q.AA,OO=_OO,OO2=_OO2,YAWN=_YA,MM=_MM,HUM=_HU)
for i,(n,x) in enumerate(L.items()):a[i].specgram(x,NFFT=1024,Fs=44100,noverlap=900,vmin=-120,cmap='magma');a[i].set_ylim(0,7000);a[i].set_title(f'{n} {len(x)/44100:.2f}s')
sr,m=wavfile.read('mix.wav');_,v=wavfile.read('voz.wav');h=sr//5
E=lambda x:20*np.log10(np.sqrt((x.astype(float)[:len(x)//h*h].mean(1).reshape(-1,h)**2).mean(1))/32768+1e-5)
a[10].plot(np.arange(len(E(m)))/5,E(m),lw=.7);a[10].plot(np.arange(len(E(v)))/5,E(v),lw=.5);a[10].set_ylim(-50,0)
p.tight_layout();p.savefig('spec.png',dpi=70)
