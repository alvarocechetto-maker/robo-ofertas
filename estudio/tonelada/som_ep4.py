from somkit import *
import somkit
o=somkit.o
A0,B0,C0,D0,E0,F0,G0,H0=0,1.1,3.0,7.2,12.6,19.8,25.0,28.4
END=31.4
def wind(t,L,v=.15):
    q=tt(L);x=flt(nz(L),900)*(.55+.45*np.sin(2*np.pi*.27*q+1)*np.sin(2*np.pi*.11*q+2))
    f=900+250*np.sin(2*np.pi*.19*q)+80*np.sin(2*np.pi*1.1*q);x+=.08*np.sin(2*np.pi*np.cumsum(f)/R)*(.5+.5*np.sin(2*np.pi*.33*q))
    add(t,ease(x,.3,.4),v)
def grunt(t,p=1,v=.3):  # "hmpf" do boneco de neve
    q=tt(.35);f=p*(130-50*q);add(t,ease(flt(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R))+.4*nz(.35),900),.02,.12),v)
def crunch(t,v=.3):
    for i in range(3):q=tt(.06);add(t+i*.05,flt(nz(.06),2500)*np.exp(-q*40),v)
def rumble(t,L,v=.35):
    q=tt(L);add(t,ease(flt(nz(L),160)*(.4+.6*np.minimum(1,q/.6))+.5*np.sin(2*np.pi*(36+6*np.sin(2*np.pi*3*q))*q),.2,.4),v)
def slide(t,L,v=.12):
    q=tt(L);f=1600+600*np.sin(2*np.pi*2.2*q);add(t,ease(flt(nz(L),3000,'high')*.6+.3*np.sin(2*np.pi*np.cumsum(f)/R),.05,.15),v)
def squeak(t,p=1,v=.22):
    q=tt(.14);f=p*(1500+900*np.sin(np.pi*q/.14));add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.05),v)
def chew(t,n=6):
    for i in range(n):q=tt(.05);add(t+i*.16,flt(nz(.05),2000)*np.exp(-q*60),.25)
def dizzy(t):
    q=tt(1.1);f=900*np.exp(-q*1.6)+200+80*np.sin(2*np.pi*7*q);add(t,ease(np.sin(2*np.pi*np.cumsum(f)/R),.01,.2),.12)
wind(0,F0+.3,.14)
# A: flash
boom(0,.9);kick(0,.8);brass(0,50,.9,.1);brass(0,57,.9,.08);brass(0,62,.9,.06);creak(.3)
# B
sweep(B0-.12,.3,500,3500,.4);engine(B0,C0-B0+.2,[0,1,2.1],[80,104,110]);grunt(B0+.2,1);chase(B0,D0-.1,1,.36)
for t in(B0+.4,B0+.9,B0+1.4):sweep(t,.35,500,2000,.12)
# C
sweep(C0+.05,.5,600,2000,.25);crunch(C0+.55,.4);boom(C0+.95,.6);crack(C0+.6);crack(C0+.75)
boing(C0+1.0,300,700,.12);crunch(C0+1.45,.35);riser(C0+1.8,.45,110,260,.06)
kick(C0+2.25,.8);boom(C0+2.25,.7);brass(C0+2.25,55,.5,.09);brass(C0+2.25,62,.5,.07)
for i in range(5):pluck(C0+2.5+i*.1,67+[0,4,7,4,12][i],.12,.25)
sweep(C0+3.2,.6,400,2600,.35);boom(C0+3.8,.3)
# D
sweep(D0-.12,.3,500,3500,.35);grunt(D0+.1,.8,.3);sweep(D0+.1,1.0,1500,4000,.18);twink(D0+.6)
slide(D0+.9,.9,.14);riser(D0+.9,.9,120,260,.06);kick(D0+1.8,.9);boom(D0+1.8,.7);crunch(D0+1.9,.35)
for t in np.arange(D0+2.0,D0+3.4,.5):creak(t)
for t in np.arange(D0+3.4,D0+4.6,.3):crunch(t,.18)
fan(D0+4.6,0)
# E
sweep(E0-.12,.3,500,3500,.35);grunt(E0+.1,1,.35);grunt(E0+.55,1.2,.3);boom(E0+.9,.5)
rumble(E0+1.0,1.6,.4);riser(E0+1.2,1.2,90,300,.06);sweep(E0+2.0,.4,300,1500,.3)
kick(E0+2.4,1.0);boom(E0+2.4,1.1);brass(E0+2.4,48,1.0,.11);brass(E0+2.4,55,1.0,.09);brass(E0+2.4,60,1.0,.07)
drone(E0+2.9,4,.32)
for t in(E0+3.0,E0+3.6):creak(t)
fan(E0+4.15,2)
sweep(E0+4.6,.7,300,3000,.4);crunch(E0+5.3,.5);boom(E0+5.3,.6);dizzy(E0+5.35);twink(E0+5.6);twink(E0+6.0)
for i in range(4):boing(E0+6.2+i*.12,600+i*80,300+i*60,.08)
# F
for t in(F0+.1,F0+.3,F0+.5):q=tt(.12);add(t,(np.sin(2*np.pi*170*q)+flt(nz(.12),900))*np.exp(-q*28),.3)
for t in(F0+.75,F0+.87):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(F0+.95+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
squeak(F0+1.15,1);squeak(F0+1.45,1.2);chew(F0+2.45,10)
for i in range(6):pluck(F0+2.4+i*.2,60+[0,4,7,11,7,4][i],.13,.6)
twink(F0+3.3)
# musica final
ch=[[62,66,69,74],[59,62,66,71],[67,71,74,79],[69,73,76,81]];t=F0+3.0;i=0
while t<END:
    fast=t>H0-.02;cc=ch[(i//8)%4];pluck(t,cc[[0,2,1,3,2,1,3,2][i%8]],.14,.5)
    if i%2==0:bass(t,cc[0]-24,.16,.15);hat(t,.04)
    if fast:
        pluck(t,cc[[3,2,3,1,2,3,2,1][i%8]]+12,.06,.3)
        if i%4==0:kick(t,.4);brass(t,cc[0],.22,.04);brass(t,cc[2],.22,.035)
        if i%4==2:snare(t,.14)
    t+=.18 if fast else .23;i+=1
sweep(G0-.12,.3,500,3500,.3);boing(G0+.35,300,800,.12);squeak(G0+1.15,1.3);twink(G0+1.2);grunt(G0+1.3,1.6,.15)
boing(G0+1.55,300,800,.1);quack(G0+2.3,1.1);quack(G0+2.55,1.25);quack(G0+2.8,1.0)
sweep(H0-.12,.3,500,3500,.3);fan(H0,0);kick(H0+.7,.6);boom(H0+.7,.4)
o*=np.interp(np.arange(N)/R,[0,F0,F0+.3,END+.2],[1,1,1.25,1.25]);o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-2500:]*=np.linspace(1,0,2500)
wavfile.write('ep4.wav',R,(o*32767).astype(np.int16))
