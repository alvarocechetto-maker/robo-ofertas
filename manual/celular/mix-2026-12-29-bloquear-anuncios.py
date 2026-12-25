import numpy as np,soundfile as sf,json
from math import gcd
from scipy.signal import resample_poly,butter,sosfilt
T=json.load(open('t.json'));at=lambda i,f=0:T[i][0]+f*(T[i][1]-T[i][0]);R=48000
v,sr=sf.read('voz.wav');v=resample_poly(v,R,sr);D=T[-1][1]+.02;n=int(D*R);v=np.pad(v,(0,max(0,n-len(v))))[:n]
m=np.zeros(n);fx=np.zeros(n);rng=np.random.default_rng(1)
def add(b,t,s):
    i=int(t*R)
    if i<n: s=s[:n-i];b[i:i+len(s)]+=s
tt=lambda d:np.arange(int(d*R))/R
def kick():x=tt(.22);return np.sin(2*np.pi*(48*x+9*(1-np.exp(-x*30))))*np.exp(-x*16)
def hat():x=tt(.05);return rng.standard_normal(len(x))*np.exp(-x*90)*.25
def pl(f):x=tt(.3);return (np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x))*np.exp(-x*11)
bars=round(D/2);b=D/(bars*4)   # batida fecha exata no loop
N=[220,261.6,329.6,261.6,174.6,220,261.6,220]
for i in range(bars*4):
    add(m,i*b,kick()*.8);add(m,(i+.5)*b,hat());add(m,i*b,pl(N[i%8])*.35);add(m,(i+.5)*b,pl(N[(i+2)%8]*2)*.16)
def pop(f):x=tt(.12);return np.sin(2*np.pi*(f*x+f*2*x*x))*np.exp(-x*30)
def click():x=tt(.05);return np.sin(2*np.pi*1500*x)*np.exp(-x*110)
w=sosfilt(butter(2,[500,3500],'band',fs=R,output='sos'),rng.standard_normal(int(.3*R)))*np.hanning(int(.3*R))
add(fx,.02,kick()*1.1);add(fx,.05,pl(880)*.4);add(fx,.15,pl(1318)*.4)
for i in range(4): add(fx,.05+i*.15,pop(380+i*120)*.6)
for a in(at(1),at(2),at(3),at(4),at(5),at(6),at(7),at(8)):add(fx,max(0,a-.05),w*.8)
for i in range(4): add(fx,at(1,.4)+i*.12,pop(900-i*120)*.5)
for a in(at(2,.75),at(3,.25),at(3,.7),at(4,.3),at(5,.3),at(6,.55),at(7,.6)):add(fx,a,click()*.8)
for k in range(19): add(fx,at(4,.5)+k*.9*(at(4,1)-at(4,.5))/19,click()*.35)
add(fx,at(1,.4)+.6,kick()*1.1);add(fx,at(5,.3)+.3,kick()*1.1);add(fx,at(5,.3)+.3,pl(880)*.4);add(fx,at(5,.3)+.4,pl(1318)*.4)
sf.write('mix.wav',np.stack([v*.9+m*.13+fx*.3]*2,1),R)
