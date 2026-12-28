from somkit import *
import somkit
o=somkit.o
A0,C0,F0,G0,K0,H0=0,9.6,16.4,21.4,25.6,28.6
END=31.8
def birds(t,L):
    for i in range(int(L*1.3)):
        s=t+i*.77+g.random()*.3;q=tt(.12);f=2600+900*np.sin(2*np.pi*14*q);add(s,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.04),.03)
def clicks(t,n=6,v=.18):  # formiga: tec-tec das patinhas
    for i in range(n):q=tt(.03);add(t+i*.09,flt(nz(.03),4000,'high')*np.exp(-q*120),v)
def hiss(t,L=.4,v=.12):add(t,ease(flt(nz(L),2500,'high'),.02,.15),v)
def gush(t,L,v=.16):
    q=tt(L);x=flt(nz(L),1800)*.7+flt(nz(L),400)*.6;add(t,ease(x*(.85+.15*np.sin(2*np.pi*7*q)),.15,.4),v)
def drip(t,v=.3):q=tt(.25);f=900*np.exp(-q*9)+300;add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.005,.1),v)
def fall(t,L=.6,v=.1):q=tt(L);f=np.linspace(1800,500,len(q));add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.02,.05),v)
def steps(t,n,d=.13):
    for i in range(n):q=tt(.06);add(t+i*d,flt(nz(.06),600)*np.exp(-q*50),.3)
def miau(t,p=1,L=.7,v=.22):  # miado sintetizado (formantes)
    q=tt(L);f0=p*(420+260*np.sin(np.pi*q/L)**.6)-p*120*q/L;src=np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f0)/R))
    fm=900+900*np.sin(np.pi*np.minimum(1,q/L*1.3));x=sum(sosfilt(butter(2,[fc*.7,fc*1.3],'band',fs=R,output='sos'),src)*w for fc,w in((1100,1),(2600,.5)))
    add(t,ease(x*np.sin(np.pi*q/L)**.5,.03,.15),v)
def purr(t,L,v=.12):
    q=tt(L);x=flt(nz(L),250)*(.5+.5*np.sign(np.sin(2*np.pi*24*q)));add(t,ease(x,.1,.3),v)
def buzz(t,L,v=.06):q=tt(L);add(t,ease(flt(np.sign(np.sin(2*np.pi*(190+20*np.sin(2*np.pi*9*q))*q)),1500),.05,.1),v)
def dizzy(t):
    q=tt(1.1);f=900*np.exp(-q*1.6)+200+80*np.sin(2*np.pi*7*q);add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.2),.12)
def squeak(t,p=1,v=.2):
    q=tt(.14);f=p*(1500+900*np.sin(np.pi*q/.14));add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.05),v)
def sneaky(t0,t1,b=.3):  # tema do Bigode: pizzicato de vilao comico
    seq=[45,None,48,None,50,51,52,None,45,None,48,None,50,48,45,None];i=0
    while t0+i*b/2<t1:
        m=seq[i%16]
        if m is not None:pluck(t0+i*b/2,m,.22,.25,6);bass(t0+i*b/2,m-12,.12,.12)
        if i%4==0:hat(t0+i*b/2,.05)
        i+=1
birds(0,F0)
# A: formiga
engine(0,1.1,[0,.8,1.1],[110,70,50]);chase(0,8.2,3,.36);clicks(.2,8);hiss(.5);sweep(1.0,.4,500,2200,.25);boing(1.05,300,700,.1)
clicks(1.5,6,.22);kick(2.0,.9);boom(2.0,.6);brass(2.0,55,.5,.09);brass(2.0,62,.5,.07);riser(2.0,.5,110,250,.05)
for i in range(5):pluck(2.4+i*.1,67+[0,4,7,4,12][i],.12,.25)
clicks(2.6,10,.12)
fall(3.35,.6,.12);splash(3.95,.45);brass(3.65,50,.35,.08);brass(3.65,53,.35,.07);sweep(4.0,1.2,300,1500,.18)
gush(4.15,2.7,.18);steps(4.95,7);clicks(4.5,8,.12)
squeak(5.9,.7,.18);riser(5.95,.45,120,280,.05);kick(6.4,.9);boom(6.4,.7);brass(6.4,55,.5,.09);brass(6.4,62,.5,.07);drip(6.9);drip(7.25,.2)
fan(7.0,0)
drone(8.3,3,.42);purr(8.3,1.4,.1)
# C: Bigode
miau(C0+.1,1,.8,.24);sneaky(C0+.2,C0+.8,.28);sweep(C0+.8,.6,300,2500,.35);sweep(C0+1.05,.35,500,2000,.2)
kick(C0+1.4,1.0);boom(C0+1.4,1.1);brass(C0+1.4,48,1.0,.11);brass(C0+1.4,55,1.0,.09);brass(C0+1.4,60,1.0,.07)
drone(C0+1.75,3,.42)
sweep(C0+3.0,.7,300,3000,.4);miau(C0+3.05,1.5,.6,.22);riser(C0+3.0,1.2,140,400,.05)
kick(C0+4.4,.9);boom(C0+4.4,.8);dizzy(C0+4.45);twink(C0+4.7);fan(C0+4.75,2)
for i in range(4):boing(C0+5.6+i*.12,600+i*80,300+i*60,.08)
# F: a carga
for t in(F0+.1,F0+.3,F0+.5):q=tt(.12);add(t,(np.sin(2*np.pi*170*q)+flt(nz(.12),900))*np.exp(-q*28),.3)
for t in(F0+.75,F0+.87):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(F0+.95+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
squeak(F0+1.15,1.2);squeak(F0+1.45,1.4);miau(F0+2.7,1.1,.6,.12)
for i in range(6):pluck(F0+2.6+i*.2,60+[0,4,7,11,7,4][i],.13,.6)
# musica final
ch=[[62,66,69,74],[59,62,66,71],[67,71,74,79],[69,73,76,81]];t=F0+3.0;i=0
while t<END:
    if K0-.05<t<H0-.05:t+=.23;i+=1;continue
    fast=t>H0-.02;cc=ch[(i//8)%4];pluck(t,cc[[0,2,1,3,2,1,3,2][i%8]],.14,.5)
    if i%2==0:bass(t,cc[0]-24,.16,.15);hat(t,.04)
    if fast:
        pluck(t,cc[[3,2,3,1,2,3,2,1][i%8]]+12,.06,.3)
        if i%4==0:kick(t,.4);brass(t,cc[0],.22,.04);brass(t,cc[2],.22,.035)
        if i%4==2:snare(t,.14)
    t+=.18 if fast else .23;i+=1
buzz(G0,1.1);buzz(G0+1.0,.95,.04);twink(G0+1.9);twink(G0+2.2)
quack(G0+2.3,1.1);quack(G0+2.55,1.25);quack(G0+2.8,1.0)
# K: gancho
sneaky(K0,H0-.1,.3);miau(K0+.3,.8,.9,.2);purr(K0+1.2,1.4,.08)
sweep(H0-.12,.3,500,3500,.3);fan(H0,0);kick(H0+.7,.6);boom(H0+.7,.4)
o*=np.interp(np.arange(N)/R,[0,F0,F0+.3,END+.2],[1,1,1.25,1.25]);o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-2500:]*=np.linspace(1,0,2500)
wavfile.write('ep5.wav',R,(o*32767).astype(np.int16))
