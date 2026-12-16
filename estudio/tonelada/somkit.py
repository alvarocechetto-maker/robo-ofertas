# kit de som: D = duracao em segundos (env DUR)
import os
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
R=44100;D=float(os.environ.get('DUR','31'));N=int(R*D);o=np.zeros(N);g=np.random.default_rng(4)
def add(t,x,v=1):
    i=int(t*R);x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
tt=lambda d:np.arange(int(d*R))/R
def flt(x,f,k='low'):return sosfilt(butter(2,f,k,fs=R,output='sos'),x)
nz=lambda d:g.standard_normal(int(d*R))
def ease(x,a=.01,b=.05):
    n=len(x);e=np.ones(n);p,q=int(a*R),int(b*R);e[:p]=np.linspace(0,1,p);e[-q:]=np.linspace(1,0,q);return x*e
def kick(t,v=.5):d=tt(.22);add(t,np.sin(2*np.pi*(48*d+9*(1-np.exp(-d*32))))*np.exp(-d*15),v)
def snare(t,v=.2):d=tt(.16);add(t,(flt(nz(.16),1400,'high')+.5*np.sin(2*np.pi*190*d))*np.exp(-d*24),v)
def hat(t,v=.05):d=tt(.05);add(t,flt(nz(.05),7000,'high')*np.exp(-d*80),v)
hz=lambda m:440*2**((m-69)/12)
def pluck(t,m,v=.14,l=.5,br=3):
    d=tt(l);add(t,sum(np.sin(2*np.pi*hz(m)*k*d)/k**1.4*np.exp(-d*(5+k*br)) for k in range(1,6)),v)
def brass(t,m,l,v=.07):
    d=tt(l);add(t,ease(flt(sum(np.sin(2*np.pi*hz(m)*k*d*(1+0))/k for k in range(1,9)),2600),.02,.12),v)
def bass(t,m,l=.18,v=.2):d=tt(l);add(t,ease(flt(np.sign(np.sin(2*np.pi*hz(m)*d))*.6,500),.004,.04),v)
def sweep(t,l,a,z,v):
    x=nz(l);n=len(x);out=np.zeros(n);
    for k in range(12):
        fr=a*(z/a)**(k/11);w=np.clip(1-abs(np.arange(n)/n*11-k),0,1);out+=sosfilt(butter(1,[fr*.6,fr*1.5],'band',fs=R,output='sos'),x)*w
    add(t,out*np.sin(np.linspace(0,np.pi,n)),v)
def boom(t,v):q=tt(.8);add(t,np.sin(2*np.pi*(38*q+8*(1-np.exp(-q*14))))*np.exp(-q*5)+flt(nz(.8),900)*np.exp(-q*9)*.8,v)
def quack(t,p=1):
    q=tt(.17);f=p*(560-900*q);x=np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R));x=sosfilt(butter(2,[700*p,2100*p],'band',fs=R,output='sos'),x);add(t,ease(x,.01,.05),.4)
def inv(M,v):return float(np.interp(v,[p[1] for p in M],[p[0] for p in M]))
def engine(t,L,xs,fs,v=.17):
    d=tt(L);f=np.interp(d,xs,fs);ph=2*np.pi*np.cumsum(f)/R
    add(t,ease(flt(np.tanh(2*np.sin(ph)+1.2*np.sin(ph*.5)+.6*np.sin(ph*2)),700)+.25*flt(nz(L),380),.03,.25),v)
def chase(t0,t1,key=0,b=.4):
    r=[38,38,41,36];i=0
    while t0+i*b<t1:
        t=t0+i*b;kick(t);hat(t);hat(t+b/2,.07)
        if i%2:snare(t)
        m=r[(i//4)%4]+key;bass(t,m);bass(t+b/2,m+(12 if i%2 else 0));pluck(t,m+36,.07,.3);pluck(t+b/2,m+(43 if i%2 else 39),.07,.3);i+=1
def fan(t,up=0):
    for dt,m,l in((0,60,.14),(.16,64,.14),(.32,67,.14),(.48,72,.6)):
        for k in(0,-5,-12):brass(t+dt,m+k+up,l)
    kick(t);kick(t+.48,.6);snare(t+.48,.25)
def riser(t,L,a=110,z=330,v=.07):
    q=tt(L);f=np.linspace(a,z,len(q));add(t,ease(flt(sum(np.sin(2*np.pi*np.cumsum(f*k)/R) for k in(1,1.5,2)),1800)*np.linspace(.2,1,len(q))*(1+.3*np.sin(2*np.pi*12*q)),.1,.06),v)
def roll(t0,t1):
    n=int((t1-t0)/.08)
    for i in range(n):snare(t0+i*.08,.03+.16*i/n)
def creak(t):
    q=tt(.5);f=260+70*np.sin(2*np.pi*1.4*q)+30*np.sin(2*np.pi*23*q);add(t,ease(flt(np.sign(np.sin(2*np.pi*np.cumsum(f)/R)),1500),.1,.2),.045)
def crack(t,v=.28):q=tt(.14);add(t,(flt(nz(.14),1600)+np.sin(2*np.pi*(170+g.random()*130)*q))*np.exp(-q*32),v)

def rain(t,L,v=.05):add(t,ease(flt(nz(L),2500,'high'),.2,.3),v)
def splash(t,v=.35):q=tt(.7);add(t,flt(nz(.7),2600)*np.exp(-q*6)*np.minimum(1,q*40),v);boom(t,v*.5)
def chomp(t,v=.3):
    q=tt(.07);add(t,flt(nz(.07),3000)*np.exp(-q*50),v);add(t,np.sin(2*np.pi*(300-1800*q)*q)*np.exp(-q*40),v)
def boing(t,a=220,z=640,v=.16):q=tt(.22);add(t,ease(np.sin(2*np.pi*np.cumsum(np.linspace(a,z,len(q)))/R),.005,.08),v)
def twink(t):
    for i,m in enumerate((96,100,103)):pluck(t+i*.045,m,.08,.5)
def drone(t,n=4,d=.4):  # batida de coracao com baixo descendo
    for i in range(n):
        kick(t,.6);kick(t+.13,.35);bass(t,41-i,.3,.22);brass(t,53-i,.3,.07);t+=d
