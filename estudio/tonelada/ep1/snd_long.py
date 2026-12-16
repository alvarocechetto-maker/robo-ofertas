import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
R=44100;N=int(R*41.5);o=np.zeros(N);g=np.random.default_rng(4)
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
MA=[[0,0],[8.9,8.9],[9.4,9.3],[10.4,10.2],[11.5,12.4],[13.8,14.7]];MC=[[0,0],[2.2,2.8],[3.9,5.2],[6.3,8.1],[11.7,13.5]]
A=lambda v:inv(MA,v)
B0,C0,D0=13.6,19.2,30.9
CC=lambda v:C0+inv(MC,v)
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
# A ponte
engine(0,8.6,[0,3,3.7,5.2,6.9,7.05,8.5],[62,66,64,104,112,150,95]);chase(0,8.3)
for i in range(1,9):q=tt(.07);add(i,np.sin(2*np.pi*(1500 if i<6 else 2100)*q)*np.exp(-q*60),.22)
for t in(.15,.5):q=tt(.26);add(t,ease(np.tanh(2*(np.sin(2*np.pi*233*q)+np.sin(2*np.pi*294*q))),.01,.05),.12)
for i in range(15):crack(6.2+i*.135)
sweep(7,1.4,300,1800,.6);boom(8.5,.75)
for t in(8.9,9.8,10.6,11.2):creak(t)
for t in np.arange(8.95,11.5,.45):kick(t,.5);kick(t+.15,.3)
riser(A(10.5),A(13.6)-A(10.5));roll(A(12.2),A(13.6));boom(A(13.65),.5);fan(A(13.9))
# B pedra
engine(B0,2.1,[0,2],[84,108]);chase(B0,B0+2,3)
q=tt(3.2);add(B0,ease(flt(nz(3.2),160)*(1+.5*np.sin(2*np.pi*5*q)),.1,.05)*np.linspace(.5,1.2,len(q)),1.1)
riser(B0+2,1.2,130,400);roll(B0+2.2,B0+3.2);sweep(B0+3,.25,400,3000,.5)
boom(B0+3.25,1.1);crack(B0+3.25,.6);crack(B0+3.3,.5)
q=tt(1.1);add(B0+3.45,flt(nz(1.1),1300)*np.exp(-q*3.5),.45)
for i in range(12):crack(B0+3.6+g.random()*1.0,.12)
q=tt(.16);add(B0+4.75,np.sin(2*np.pi*820*q)*np.exp(-q*28),.4)
for k in(60,64,67):brass(B0+4.2,k,.35)
pluck(B0+5.2,72,.2);pluck(B0+5.32,79,.2)
# C vulcao
L=11.7;q=tt(L);add(C0,ease(flt(nz(L),130)*(1+.4*np.sin(2*np.pi*.9*q)),.1,.3),.7);boom(C0,.9)
engine(C0,6.0,[0,2.2,3.9,4.6,5.6],[90,108,120,92,50]);chase(C0,CC(7.2),5,.37)
q=tt(.6);add(CC(6.7),ease(np.sin(2*np.pi*(1250-260*q)*q+2*np.sin(2*np.pi*70*q)),.03,.2),.07)
for i in range(22):q=tt(.12);add(C0+g.random()*11,np.sin(2*np.pi*(180+500*q/.12*.5)*q)*np.exp(-q*20),.16)
riser(CC(8.1),1.4,100,360);roll(CC(8.3),CC(9.4));kick(CC(9.45),.7)
for k in(50,57,62):brass(CC(9.45),k,.4,.09)
for i,h in enumerate([9.5,10.2,10.9,11.6]):
    sweep(CC(h),.5,300,1500,.35);boom(CC(h)+.57 if i<3 else CC(12.4),.45 if i<3 else .9)
    for j in range(4):
        t=CC(h)+j*.175;kick(t,.4);hat(t+.087,.08);bass(t,38+i*2,.13);pluck(t,74+i*2+[0,3,7,3][j],.09,.25)
boom(CC(12.9),.4);fan(CC(12.95),2)
# D patinhos
for t in(D0+.7,D0+.85):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(D0+1+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
quack(D0+1.4,1.1);quack(D0+1.62,1.2);quack(D0+2.2,1.1)
ch=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]];t=D0+.1;i=0
while t<41.3:
    fast=t>D0+2.5;c=ch[(i//8)%4];pluck(t,c[[0,2,1,3,2,1,3,2][i%8]],.15,.5)
    if i%2==0:bass(t,c[0]-24,.16,.15);hat(t,.04)
    if fast:
        if i%4==0:kick(t,.35)
        if i%4==2:snare(t,.12)
    t+=.18 if fast else .24;i+=1
for i in range(1,17):
    td=D0+2.5+3*(1-(1-(i-1)/15)**1.5);quack(td,.95+g.random()*.6);q=tt(.12);add(td,np.sin(2*np.pi*(300+2600*q)*q)*np.exp(-q*18),.14)
for t in np.arange(D0+5.9,41.2,.31):quack(t+g.random()*.1,.95+g.random()*.5)
for t in(B0-.15,C0-.15,D0-.15,2.85,5.25):sweep(t,.3,500,3500,.4)
o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-1500:]*=np.linspace(1,0,1500)
wavfile.write('long.wav',R,(o*32767).astype(np.int16))
