from somkit import *
import somkit
o=somkit.o
A0,B0,C0,D0,E0,F0,F2=0,3.2,5.8,11.6,18.2,21.3,23.8
rain(0,21.3)
# A
engine(0,5.8,[0,3,5.8],[72,96,110]);chase(0,5.6,0,.36);chomp(.02,.35);chomp(.55,.3);splash(1.02,.4);splash(1.35,.3);chomp(2.05,.25);splash(2.6,.35)
for t in(.15,.5):q=tt(.26);add(t,ease(np.tanh(2*(np.sin(2*np.pi*233*q)+np.sin(2*np.pi*294*q))),.01,.05),.12)
# B
q=tt(.5);add(B0+.25,ease(flt(nz(.5),500)*np.sin(np.linspace(0,3.1,len(q))),.05,.1),.8);boing(B0+.5,500,180,.14)
for i in range(5):chomp(B0+.62+i*.17,.13)
kick(B0+1.35,.6);brass(B0+1.35,50,.5,.1);brass(B0+1.35,57,.5,.08)
# C
chase(C0,C0+1.0,5,.33);sweep(C0+.15,1,300,1600,.4);splash(C0+.1,.3);kick(C0+1.15,.8);boom(C0+1.15,.6);boing(C0+1.2,700,260,.12)
for i in range(6):pluck(C0+1.35+i*.1,62+[0,3,7,3,7,10][i],.12,.25)
splash(C0+1.8,.25);sweep(C0+1.8,.7,300,1500,.35)
t=C0+2.5;i=0
while t<C0+4.45: # circo
    if i%2==0:kick(t,.4);bass(t,43 if i%4==0 else 38,.14,.2)
    else:hat(t,.08);snare(t,.08)
    pluck(t,[79,83,86,83,78,81,86,81][i%8],.13,.2);pluck(t+.085,[78,82,85,82,77,80,85,80][i%8],.08,.15);boing(t,300+i%3*90,620+i%3*120,.07);t+=.17;i+=1
for i in range(3):sweep(C0+4.5+i*.1,.6,500,3200,.35);twink(C0+5.3+i*.1)
fan(C0+4.95,2)
# D
drone(D0+.05,4,.42);q=tt(1.9);add(D0,ease(flt(nz(1.9),120),.3,.1)*np.linspace(.3,1.2,len(q)),1.0);riser(D0+.7,1.05,80,240,.06)
splash(D0+1.8,.8);boom(D0+1.85,1.0)
q=tt(1.0);f=70+50*np.exp(-q*3)+6*np.sin(2*np.pi*27*q);add(D0+1.85,ease(flt(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R)),900)+.3*flt(nz(1.0),900),.04,.4),.35)
kick(D0+2.5,.8);boom(D0+2.5,.6)
for t in np.arange(D0+2.9,D0+5.4,.4):kick(t,.5);kick(t+.14,.3);bass(t,38,.2,.12)
for t in(D0+2.7,D0+3.5,D0+4.3):creak(t)
riser(D0+3.3,2.1,100,330,.07);roll(D0+4.3,D0+5.45)
for t in(D0+5.55,D0+5.8,D0+6.2,D0+6.4):q=tt(.12);add(t,(np.sin(2*np.pi*150*q)+flt(nz(.12),800))*np.exp(-q*28),.35)
# E
for t in(E0+.1,E0+.3,E0+.5):q=tt(.12);add(t,(np.sin(2*np.pi*170*q)+flt(nz(.12),900))*np.exp(-q*28),.3)
for t in(E0+.7,E0+.82):q=tt(.2);add(t,flt(nz(.2),700)*np.exp(-q*22),.6)
for i in range(8):pluck(E0+.95+i*.05,79+[0,4,7,12,16,19,24,28][i],.06,.5)
for t,a,z in((E0+1.2,900,1300),(E0+1.45,1000,1500),(E0+2.2,900,1400)):
    q=tt(.16);add(t,ease(np.sin(2*np.pi*np.cumsum(np.linspace(a,z,len(q)))/R),.02,.06),.1)
for i in range(6):pluck(E0+1.75+i*.2,60+[0,4,7,11,7,4][i],.14,.6)
brass(E0+2.5,55,.55,.06);brass(E0+2.5,59,.55,.06)
# F
splash(F0+.05,.25);twink(F0+.45);ch=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]];t=F0;i=0
while t<30.5:
    fast=t>F2-.02;c=ch[(i//8)%4];pluck(t,c[[0,2,1,3,2,1,3,2][i%8]],.15,.5)
    if i%2==0:bass(t,c[0]-24,.16,.15);hat(t,.04)
    if fast:
        pluck(t,c[[3,2,3,1,2,3,2,1][i%8]]+12,.06,.3)
        if i%4==0:kick(t,.4);brass(t,c[0],.22,.04);brass(t,c[2],.22,.035)
        if i%4==2:snare(t,.14)
    t+=.18 if fast else .23;i+=1
fan(F2,0);splash(F2+.05,.4)
for t in(F2+1.2,F2+2.9,F2+4.5,F2+6.0):splash(t,.16)
quack(F2+2.15,1.1);quack(F2+2.4,1.25);quack(F2+2.65,1.0)
for t in(B0-.15,C0-.15,D0-.15,E0-.15,F0-.15):sweep(t,.3,500,3500,.35)
o*=np.interp(np.arange(N)/R,[0,13.2,13.35,14.4,14.6,17.0,17.4,23.7,23.8,30.8],[1,1,.7,.7,1.1,1.1,1.9,1.9,1.35,1.35]);o=np.tanh(o*1.2);o*=.9/abs(o).max();o[-2500:]*=np.linspace(1,0,2500)
wavfile.write('ep2.wav',R,(o*32767).astype(np.int16))
