from somkit import *
import somkit
o=somkit.o
A0,C0,F0,G0,H0=0,9.6,16.4,21.4,28.0
END=31.2
def beep(t,f=1200,L=.08,v=.12):q=tt(L);add(t,ease(np.sign(np.sin(2*np.pi*f*q))*.5,.003,.02),v)
def bips(t,n=3,f=1500,v=.1):
    for i in range(n):beep(t+i*.14,f+(i%2)*300,.07,v)
def servo(t,L=.5,a=300,z=900,v=.1):
    q=tt(L);f=np.linspace(a,z,len(q))+30*np.sin(2*np.pi*40*q);add(t,ease(flt(np.sign(np.sin(2*np.pi*np.cumsum(f)/R)),2500),.03,.08),v)
def clang(t,v=.25):
    q=tt(1.0);x=sum(np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,d in((523,4),(1187,6),(1873,8),(2690,10)));add(t,x*.35+flt(nz(1.0),3000)*np.exp(-q*30),v)
def stomp(t,v=.6):kick(t,v);boom(t,v*.9)
def sob(t,L=1.2,v=.08):
    q=tt(L);f=700+200*np.sin(2*np.pi*3*q)-150*q;add(t,ease(np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*.4,.05,.2),v)
def whoosh(t,L=.5,v=.2):sweep(t,L,300,3000,v)
def steps(t,n,d=.13):
    for i in range(n):q=tt(.06);add(t+i*d,flt(nz(.06),600)*np.exp(-q*50),.3)
def city(t,L,v=.03):add(t,ease(flt(nz(L),900),.3,.3),v)
city(0,F0,.04)
# A
engine(0,1.2,[0,.9,1.2],[110,70,50]);chase(0,9.4,2,.36)
servo(.1,.5,400,800,.07);bips(.6,2,1300,.08)
bips(1.0,3,900,.1);whoosh(1.05,.5,.18);clang(1.55,.3);stomp(1.55,.5)
boing(1.6,300,700,.1);servo(1.65,.4,600,300,.05)
riser(1.95,.5,110,260,.05);kick(2.45,.9);boom(2.45,.6);brass(2.45,55,.5,.09);brass(2.45,62,.5,.07)
for i in range(5):pluck(2.8+i*.1,67+[0,4,7,4,12][i],.12,.25)
servo(3.4,1.2,200,900,.12);bips(3.5,3,1800,.1);brass(3.9,50,.35,.08);brass(3.9,53,.35,.07);sweep(3.9,.5,500,2200,.2)
whoosh(4.6,.6,.25);boing(4.65,500,250,.1);steps(5.0,5)
whoosh(5.55,.25,.25);clang(5.75,.35);stomp(5.75,.8);brass(5.75,48,.7,.11);brass(5.75,55,.7,.09)
drone(6.4,3,.42);riser(7.0,.5,140,300,.05);fan(7.6,0)
servo(8.6,.8,300,500,.06)
# C
bips(C0+.1,4,2000,.12);riser(C0+.2,1.0,110,420,.07);roll(C0+.3,C0+1.2)
kick(C0+1.25,1.0);boom(C0+1.25,.9);brass(C0+1.25,48,1.0,.11);brass(C0+1.25,55,1.0,.09);brass(C0+1.25,60,1.0,.07);whoosh(C0+1.25,.6,.3)
servo(C0+1.5,1.0,900,200,.12);bips(C0+2.0,5,700,.1);sweep(C0+2.4,.6,3000,200,.3)
stomp(C0+3.0,1.0);clang(C0+3.0,.3);boom(C0+3.1,.8);fan(C0+3.3,2)
for i in range(4):boing(C0+4.4+i*.12,600+i*80,300+i*60,.08)
sob(C0+4.8,1.2,.08);bips(C0+5.6,2,1500,.1);bips(C0+6.1,2,1500,.1)
# F: a carga
for t in(F0+.1,F0+.3,F0+.5):beep(t,1600,.08,.12)
for t in(F0+.75,F0+.87):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(F0+.95+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
bips(F0+1.2,3,2400,.08);bips(F0+2.0,2,2600,.07)
for i in range(6):pluck(F0+2.6+i*.2,60+[0,4,7,11,7,4][i],.13,.6)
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
bips(G0+.3,2,2000,.07);boing(G0+.75,300,800,.12);bips(G0+1.4,3,2600,.08);servo(G0+1.8,1.0,300,600,.06);twink(G0+2.2);twink(G0+2.6)
quack(G0+3.1,1.1);quack(G0+3.35,1.25);quack(G0+3.6,1.0)
sweep(H0-.12,.3,500,3500,.3);fan(H0,0);kick(H0+.7,.6);boom(H0+.7,.4)
o*=np.interp(np.arange(N)/R,[0,F0,F0+.3,END+.2],[1,1,1.25,1.25]);o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-2500:]*=np.linspace(1,0,2500)
wavfile.write('ep6.wav',R,(o*32767).astype(np.int16))
