import numpy as np,pyworld as pw,noisereduce as nr,subprocess,hashlib,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
SR=44100
def load(n):return wavfile.read(f'src/{n}.wav')[1].astype(float)/32768
A_=load('testeA');K_=load('k1586')
hp=lambda x,f:sosfiltfilt(butter(4,f,'high',fs=SR,output='sos'),x)
lp=lambda x,f:sosfiltfilt(butter(3,f,'low',fs=SR,output='sos'),x)
def fade(x,a=.008,r=.04):
    x=x.copy();n=int(a*SR);m=int(r*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m)**1.5;return x
def norm(x,v=.5):return x/np.abs(x).max()*v
noise=np.concatenate([K_[int(.08*SR):int(.42*SR)],K_[int(3*SR):int(3.85*SR)]])
KC=hp(nr.reduce_noise(y=K_,sr=SR,y_noise=noise,stationary=True,prop_decrease=.92,n_std_thresh_stationary=1.3),430)
cut=lambda x,s0,s1,**k:norm(fade(x[int(s0*SR):int(s1*SR)],**k))
G=dict(short=cut(A_,9.12,9.74),mid=cut(KC,8.80,9.68),long=cut(KC,13.60,14.74),hi=cut(KC,.46,1.90),)
AA=cut(A_,2.25,2.84,r=.12)
def world(a,b,f0c,d,path=None,breath=1.,src=A_):
    x=src[int(a*SR):int(b*SR)].copy(order='C');f,t=pw.harvest(x,SR,f0_floor=180,f0_ceil=1100);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR)
    n=int(d/.005);v=np.where(f>0)[0];lo,hi=v[0]+2,v[-1]-2;u=np.linspace(0,1,n)
    p=np.interp(u,np.linspace(0,1,len(path)),path) if path else u
    k=lo+(hi-lo)*p+1.5*np.sin(np.arange(n)*.21);k=np.clip(k,lo,hi);i=k.astype(int);w=(k-i)[:,None];j=np.minimum(i+1,hi)
    S=np.exp((1-w)*np.log(sp[i])+w*np.log(sp[j]));P=np.clip(((1-w)*ap[i]+w*ap[j])**(1/breath),0,1)
    rg=np.random.default_rng(1);jit=np.convolve(rg.normal(size=n),np.ones(9)/9,'same')*.02
    F=np.interp(u,np.linspace(0,1,len(f0c)),f0c)*(1+jit+.008*np.sin(np.arange(n)*.005*2*np.pi*5.5))
    e=np.sin(np.pi*u)**.5;S=S/S.sum(1,keepdims=True)*np.median(sp.sum(1))
    y=pw.synthesize(F.copy(order='C'),S.copy(order='C'),P.copy(order='C'),SR);m=len(y);return norm(fade(y*np.interp(np.linspace(0,1,m),u,e)))
_m={}
def pitch(x,st,tempo=1.):
    if abs(st)<.01 and tempo==1:return x
    key=(hashlib.md5(x.tobytes()).hexdigest(),st,tempo)
    if key not in _m:
        wavfile.write('/tmp/a.wav',SR,(x*32000).astype(np.int16));subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i','/tmp/a.wav','-af',f'rubberband=pitch={2**(st/12)}:tempo={tempo}:formant=preserved:transients=crisp','-ar',str(SR),'/tmp/b.wav'],check=True)
        _m[key]=fade(wavfile.read('/tmp/b.wav')[1]/32768.,.003,.03)
    return _m[key]
if __name__=='__main__':
    for n,(a,b,s) in dict(aa=(2.26,2.84,A_),nho=(4.1,4.43,A_),ca=(7.0,7.3,A_),g1=(9.12,9.74,A_),g3=(8.8,9.68,KC),g4=(13.6,14.74,KC),hi=(.46,1.9,KC)).items():
        x=s[int(a*SR):int(b*SR)].copy(order='C');f,_=pw.harvest(x,SR,f0_floor=180,f0_ceil=1200);v=f[f>0];print(n,len(v),np.percentile(v,[5,50,95]).round(),f[::12].round().astype(int))
