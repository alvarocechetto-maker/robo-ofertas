from somkit import *
import somkit
o=somkit.o
A0,B0,C0,D0,E0,F0,G0,H0=0,1.1,3.0,6.4,12.2,19.4,24.6,27.6
def wind(t,L,v=.18):
    q=tt(L);x=flt(nz(L),700)*(.55+.45*np.sin(2*np.pi*.35*q+1)*np.sin(2*np.pi*.13*q+2))
    f=650+180*np.sin(2*np.pi*.21*q)+60*np.sin(2*np.pi*1.3*q);x+=.12*np.sin(2*np.pi*np.cumsum(f)/R)*(.5+.5*np.sin(2*np.pi*.4*q))
    add(t,ease(x,.3,.4),v)
def growl(t,L=.9,v=.3):
    q=tt(L);f=55+12*np.sin(2*np.pi*3*q);add(t,ease(flt(np.tanh(2.5*np.sin(2*np.pi*np.cumsum(f)/R))+.6*nz(L),400),.08,.3),v)
def bleat(t,p=1,v=.32):
    q=tt(.42);f=p*(420+40*np.sin(2*np.pi*9*q))*(1-.15*q);x=np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/R))
    x=sosfilt(butter(2,[500*p,2400*p],'band',fs=R,output='sos'),x)*(1+.5*np.sin(2*np.pi*30*q));add(t,ease(x,.02,.12),v)
def dizzy(t):
    q=tt(1.1);f=900*np.exp(-q*1.6)+200+80*np.sin(2*np.pi*7*q);add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.2),.12)
# vento do tornado
wind(0,F0+.3,.2);wind(B0,E0+5.5-B0,.08)
# A: flash
boom(0,.9);kick(0,.8);brass(0,50,.9,.1);brass(0,57,.9,.08);brass(0,62,.9,.06);creak(.3)
# B
sweep(B0-.12,.3,500,3500,.4);engine(B0,C0-B0+.2,[0,1,2.1],[80,104,110]);growl(B0+.1,1.4,.25);chase(B0,D0-.1,2,.36)
for t in(B0+.5,B0+.9,B0+1.3,B0+1.7):sweep(t,.35,300,1400,.12)
# C
sweep(C0+.05,.8,250,1600,.35);kick(C0+.85,.8);boom(C0+.85,.7);brass(C0+.85,55,.5,.09);brass(C0+.85,62,.5,.07)
for i in range(5):pluck(C0+1.1+i*.1,67+[0,4,7,4,12][i],.12,.25)
sweep(C0+2.45,.6,400,2600,.35);boing(C0+3.0,700,240,.14)
# D
sweep(D0-.12,.3,500,3500,.35);growl(D0+.1,1.1,.3);riser(D0+.2,1.0,90,200,.05)
for t in np.arange(D0+1.3,D0+4.0,.55):creak(t)
riser(D0+1.3,2.7,90,300,.07);drone(D0+3.0,3,.33);roll(D0+3.4,D0+4.0)
kick(D0+4.4,.9);boom(D0+4.4,.8);fan(D0+4.55,0)
# E
sweep(E0-.12,.3,500,3500,.35);growl(E0+.05,1.2,.35);sweep(E0+.6,.6,200,900,.25)
for i in range(4):sweep(E0+.6+i*.15,.3,600,2400,.08)
sweep(E0+1.2,.8,250,1500,.4);riser(E0+1.2,.8,120,300,.05)
kick(E0+2.0,1.0);boom(E0+2.0,1.1);brass(E0+2.0,48,1.0,.11);brass(E0+2.0,55,1.0,.09);brass(E0+2.0,60,1.0,.07)
drone(E0+2.5,4,.32)
for t in(E0+2.6,E0+3.2):creak(t)
fan(E0+3.75,2)
sweep(E0+4.3,.7,300,3000,.4);kick(E0+5.0,.8);boom(E0+5.0,.7);dizzy(E0+5.05);twink(E0+5.3);twink(E0+5.7)
for i in range(4):boing(E0+6.0+i*.12,600+i*80,300+i*60,.08)
twink(E0+6.2)
# F
for t in(F0+.1,F0+.3,F0+.5):q=tt(.12);add(t,(np.sin(2*np.pi*170*q)+flt(nz(.12),900))*np.exp(-q*28),.3)
for t in(F0+.75,F0+.87):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(F0+.95+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
bleat(F0+1.15,1);bleat(F0+1.7,1.15)
for i in range(6):pluck(F0+2.2+i*.2,60+[0,4,7,11,7,4][i],.13,.6)
twink(F0+2.4);bleat(F0+3.4,1.25,.25)
# musica final
ch=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]];t=F0+3.0;i=0
while t<30.7:
    fast=t>H0-.02;cc=ch[(i//8)%4];pluck(t,cc[[0,2,1,3,2,1,3,2][i%8]],.14,.5)
    if i%2==0:bass(t,cc[0]-24,.16,.15);hat(t,.04)
    if fast:
        pluck(t,cc[[3,2,3,1,2,3,2,1][i%8]]+12,.06,.3)
        if i%4==0:kick(t,.4);brass(t,cc[0],.22,.04);brass(t,cc[2],.22,.035)
        if i%4==2:snare(t,.14)
    t+=.18 if fast else .23;i+=1
sweep(G0-.12,.3,500,3500,.3);quack(G0+.7,1.1);quack(G0+.95,1.25);quack(G0+1.2,1.0)
sweep(H0-.12,.3,500,3500,.3);fan(H0,0);kick(H0+.7,.6);boom(H0+.7,.4)
o*=np.interp(np.arange(N)/R,[0,F0,F0+.3,30.8],[1,1,1.25,1.25]);o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-2500:]*=np.linspace(1,0,2500)
wavfile.write('ep3.wav',R,(o*32767).astype(np.int16))
