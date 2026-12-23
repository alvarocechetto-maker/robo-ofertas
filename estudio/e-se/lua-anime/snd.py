import numpy as np,wave
sr=44100;N=sr*14;t=np.arange(N)/sr;R=np.random.default_rng(3);o=np.zeros(N)
def lp(x,f):
    F=np.fft.rfft(x);k=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(F/(1+(k/f)**4),len(x))
def add(at,x,v):
    i=int(at*sr);x=x[:N-i];o[i:i+len(x)]+=x*v
n=R.standard_normal(N);wind=lp(n,900)-lp(n,250);wind/=wind.std()
o+=wind*.035*(1+.6*np.sin(t*1.7))*np.clip(t/2,.3,1)
rum=lp(R.standard_normal(N),70);rum/=rum.std();o+=rum*.07*np.interp(t,[0,2.4,6,9.3,10.2,14],[.3,.6,1.2,1.7,1.7,.3])
def boom(l=1.4,f=48):
    u=np.arange(int(l*sr))/sr;return np.sin(2*np.pi*(f*u+22*(1-np.exp(-u*18))/3))*np.exp(-u*3.6)
def hit():
    u=np.arange(int(.5*sr))/sr;return R.standard_normal(len(u))*np.exp(-u*16)
for a in (.35,2.4,6.0,9.3,10.2):add(a,boom(),.6);add(a,lp(hit(),3500),.3)
b=.5
while b<9.2:add(b,boom(.35,62),.28);b+=.5 if b>2.4 else .6
u=np.arange(int(.9*sr))/sr
for a in (1.5,5.1,8.4):
    w=R.standard_normal(len(u));w=w-lp(w,1200);add(a,w*(u/.9)**3,.13)
sea=lp(R.standard_normal(N),2600);sea/=sea.std();o+=sea*.09*np.interp(t,[0,5.9,6.3,8.8,9.4,14],[0,0,.6,1.5,0,0])
def pad(a,l,fs,v):
    u=np.arange(int(l*sr))/sr;e=np.minimum(u/.25,1)*np.minimum((l-u)/.4,1)
    add(a,sum(sum(np.sin(2*np.pi*f*d*k*u)/k**1.6 for k in(1,2,3,4)) for f in fs for d in(.997,1.003))*e/len(fs),v)
for a,l,f in((0,2.5,(110,130.8,164.8)),(2.4,3.7,(87.3,130.8,174.6)),(6,3.4,(98,146.8,196)),(9.3,1.0,(82.4,123.5,164.8)),(10.2,3.8,(110,164.8,220,277.2)))  :pad(a,l,f,.07)
for i,f in enumerate((880,1108.7,1318.5,1760,2217)):
    u=np.arange(int(1.6*sr))/sr;add(10.75+i*.16,np.sin(2*np.pi*f*u)*np.exp(-u*3),.08)
o*=np.clip((14-t)/.35,0,1);o=np.tanh(o*1.25);o*=.89/abs(o).max()
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
