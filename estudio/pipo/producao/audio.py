import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4);T=228;N=T*SR
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,t,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];a=(p+1)*np.pi/4;b[i:i+len(x),0]+=x*g*np.cos(a)*1.3;b[i:i+len(x),1]+=x*g*np.sin(a)*1.3
tt=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None):
    if lo and hi:s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif lo:s=butter(2,lo,'high',fs=SR,output='sos')
    else:s=butter(2,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def edge(x,a=.004,r=.02):
    n=int(a*SR);m=int(r*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
hz=lambda m:440*2**((m-69)/12)
def marimba(m,d=.8):t=tt(d);f=hz(m);return edge(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.28*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*18)+.06*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40),.002)
def box(m,d=2.2):t=tt(d);f=hz(m);return edge(np.sin(2*np.pi*f*t)*np.exp(-t*2.4)+.35*np.sin(2*np.pi*f*2*t)*np.exp(-t*4)+.16*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12),.002)*.8
_c={}
def uke(m,d=1.1):
    if (m,d) in _c:return _c[m,d]
    n=int(round(SR/hz(m)));b=filt(rng.uniform(-1,1,n*3),hi=4500)[-n:];out=np.empty(int(d*SR))
    for i in range(0,len(out),n):
        k=min(n,len(out)-i);out[i:i+k]=b[:k];b=.994*(.5*b+.5*np.roll(b,1))
    out=edge(out*np.exp(-tt(d)*1.6),.002,.05);_c[m,d]=out/np.abs(out).max();return _c[m,d]
def bass(m,d=.5):t=tt(d);f=hz(m);return edge((np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*4),.006,.04)
def pad(m,d):t=tt(d);f=hz(m);x=sum(np.sin(2*np.pi*f*q*t+p) for q,p in((1,0),(1.003,1),(.997,2),(2,.5)));return edge(x/5,min(.6,d/3),min(.8,d/3))
def whistle(m,d):t=tt(d);f=hz(m);v=5.5*np.minimum(1,t*4);ph=2*np.pi*np.cumsum(f*(1+.008*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*4)))/SR;return edge(np.sin(ph)+.08*np.sin(2*ph),.04,.08)
def shaker():t=tt(.07);return filt(rng.normal(size=len(t)),lo=6000)*np.exp(-t*60)*.35
def kick():t=tt(.2);return np.sin(2*np.pi*(55*t+6*(1-np.exp(-t*30))))*np.exp(-t*18)
def snap():t=tt(.12);return filt(rng.normal(size=len(t)),lo=1200,hi=3800)*np.exp(-t*45)
def whistle(m,d):d=max(.9,d*1.4);return .9*box(m-12,d)+.5*marimba(m-12,d)
def snap():t=tt(.06);return filt(rng.normal(size=len(t)),lo=1500,hi=4000)*np.exp(-t*80)*.6
_mar=marimba

CH={'C':(48,[60,64,67]),'F':(53,[60,65,69]),'G':(55,[59,62,67]),'Am':(57,[60,64,69]),'Dm':(50,[62,65,69]),'Em':(52,[59,64,67])}
R=None
def song(t0,t1,bpm,ch,mel,lead,beat=4,style='bounce',g=1,up=0,lg=1.):
    b=60/bpm;i=0;bar=0
    while t0+bar*beat*b<t1-.2:
        s=t0+bar*beat*b;c=CH[ch[bar%len(ch)]];end=lambda t:t<t1-.15
        if style in('bounce','sun'):
            for q in range(beat):
                if end(s+q*b):
                    if q%2==0:add(mus,bass(c[0]-12+(7 if q==2 else 0)),s+q*b,.34*g)
                    if style=='bounce' and q%2==1:
                        for n in c[1]:add(mus,marimba(n,.35),s+q*b,.085*g,-.25)
                    if bar>=1:add(mus,kick() if q%2==0 else snap(),s+q*b,(.22 if q%2==0 else .10)*g)
                for h in(0,.5):
                    if end(s+(q+h)*b):
                        add(mus,shaker(),s+(q+h)*b,(.10 if h else .05)*g,.4)
                        if style=='sun' and (h or q%2==0):
                            for k,n in enumerate(c[1]):add(mus,uke(n),s+(q+h)*b+k*.012,.09*g,-.3)
        elif style=='soft':
            add(mus,pad(c[0],beat*b*1.1),s,.12*g)
            for q in range(beat*2):
                if end(s+q*b/2):add(mus,box([c[1][0],c[1][1],c[1][2],c[1][1]][q%4],1.2),s+q*b/2,.075*g,-.25)
            for n in c[1]:add(mus,pad(n,beat*b*1.1),s,.04*g)
        bar+=1
    t=t0;k=0
    while t<t1-.6:
        m,d=mel[k%len(mel)]
        if m:add(mus,lead(m+up,d*b) if lead is whistle else lead(m+up),t,.2*g*lg,.12)
        t+=d*b;k+=1
A=[(67,1),(64,.5),(67,.5),(72,1.5),(0,.5),(69,1),(65,.5),(69,.5),(67,1.5),(0,.5),(67,.5),(69,.5),(67,.5),(64,.5),(62,1),(67,1),(64,1),(62,.5),(64,.5),(60,1.5),(0,.5)]
B=[(72,.5),(72,.5),(76,1),(74,.5),(72,.5),(69,1),(69,.5),(72,.5),(69,.5),(65,.5),(67,1.5),(0,.5),(64,.5),(67,.5),(72,.5),(71,.5),(69,1),(74,1),(71,.5),(74,.5),(79,.5),(74,.5),(72,1.5),(0,.5)]
song(.2,6,126,['C','G','C','C'],[(72,.5),(76,.5),(79,1),(76,.5),(79,.5),(84,1),(81,.5),(79,.5),(76,1),(79,2)],marimba,g=1.1)
song(6.6,15.1,72,['C','Am','F','G'],[(76,1),(79,1),(84,2),(81,1),(79,1),(76,2)],box,style='soft',g=.95)
song(16.6,30.8,104,['C','F','G','C'],A,marimba,style='bounce',g=.9)
song(31.2,105.6,116,['C','F','C','G','Am','F','G','C'],A+B,marimba,style='bounce',g=.85)
song(111.5,118.8,116,['C','F','G','C'],B,marimba,style='bounce',g=.95)
song(119.3,149.6,122,['C','F','C','G'],A+B,whistle,style='sun',g=.85,up=12,lg=.95)
song(153.8,160.8,122,['F','G','C','C'],B,whistle,style='sun',g=.85,up=12,lg=.95)
song(161.3,194.7,108,['F','C','G','C'],B+A,box,style='bounce',g=.8,up=12,lg=.7)
song(195.6,227,66,['C','Am','F','G'],[(76,1.5),(74,.5),(72,1),(67,3),(69,1.5),(72,.5),(74,1),(67,3)],box,beat=3,style='soft',g=1.0,lg=1.1)
# --- efeitos
def vox(ps,d,vow=(800,1300),amp=None,br=.0):
    t=tt(d);f=np.interp(t,np.linspace(0,d,len(ps)),ps)*(1+.012*np.sin(2*np.pi*6.5*t));ph=2*np.pi*np.cumsum(f)/SR;x=np.zeros_like(t)
    F=vow if isinstance(vow[0],tuple) else (vow,vow)
    f1=np.interp(t,[0,d],[F[0][0],F[1][0]]);f2=np.interp(t,[0,d],[F[0][1],F[1][1]])
    for h in range(1,14):
        fh=f*h;w=np.exp(-((fh-f1)/260)**2)+.55*np.exp(-((fh-f2)/330)**2)+.12*np.exp(-((fh-3300)/600)**2)+(.5 if h==1 else 0);x+=w*np.sin(h*ph)/h**.35
    x+=br*filt(rng.normal(size=len(t)),lo=1500,hi=5000);e=np.sin(np.pi*np.clip(t/d,0,1))**.55;return x*e*.4
AH,OH,EH,UH=(950,1500),(560,950),(620,2200),(420,850)
def giggle(t,n=5,g=.2,b=560):
    for i in range(n):
        p=b*(1+.10*np.sin(i*1.7))*(1.08-.03*i);add(fx,vox([p*1.2,p*1.05,p*.85],.115,EH if i%2 else AH,br=.12),t+i*.165,g*(1-.07*i))
def ooh(t,g=.2,b=470):add(fx,vox([b*.85,b*1.35,b*1.25],.42,UH),t,g)
def wow(t,g=.22):add(fx,vox([420,700,520],.75,(UH,AH)),t,g)
def yawn(t,g=.17,d=1.7):add(fx,vox([420,640,600,380,300],d,(OH,AH),br=.15),t,g)
def mm(t,g=.13):add(fx,vox([430,520,450],.35,(330,900)),t,g)
def hop(t,g=.16):t_=tt(.26);add(fx,edge(np.sin(2*np.pi*np.cumsum(260+620*(t_/.26)**1.4)/SR)*np.exp(-t_*5)),t,g)
def land(t,g=.2):t_=tt(.3);f=170+70*np.sin(2*np.pi*13*t_);add(fx,edge(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t_*13)+.25*filt(rng.normal(size=len(t_)),hi=700)*np.exp(-t_*30)),t,g)
def boing(t,g=.2):t_=tt(.7);f=230*(1+.35*np.exp(-t_*3)*np.sin(2*np.pi*11*t_));ph=2*np.pi*np.cumsum(f)/SR;add(fx,edge((np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*np.exp(-t_*4.5)),t,g)
def pop(t,g=.25,f=700,p=0):t_=tt(.07);add(fx,edge(np.sin(2*np.pi*np.cumsum(f*(1+2*t_/.07))/SR)*np.exp(-t_*45),.001),t,g,p)
def gulp(t,g=.3):
    t_=tt(.2);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.09,.2],[420,170,360]))/SR)*np.sin(np.pi*t_/.2)),t,g)
def munch(a,b,g=.16):
    for t in np.arange(a,b,.24):
        t_=tt(.11);add(fx,filt(rng.normal(size=len(t_))*(rng.random(len(t_))>.6),lo=500,hi=2800)*np.exp(-t_*28),t,g*2);
def magic(t,g=.11,ms=(72,76,79,84,88,91,96)):
    for i,m in enumerate(ms):add(fx,box(m,1.3),t+i*.075,g,(-.5+i/6))
def rise(t,d,g=.1):t_=tt(d);add(fx,edge(np.sin(2*np.pi*np.cumsum(250*2**(1.7*t_/d)*(1+.03*np.sin(2*np.pi*9*t_)))/SR),.1,.1),t,g)
def whoosh(t,d=.5,g=.12):t_=tt(d);add(fx,filt(rng.normal(size=len(t_)),lo=500,hi=2500)*np.sin(np.pi*t_/d)**2,t,g*2)
def splash(t,g=.4,d=1.1):
    t_=tt(d);add(fx,filt(rng.normal(size=len(t_)),lo=350,hi=4200)*np.exp(-t_*5)*np.minimum(1,t_*60),t,g)
    for i in range(14):pop(t+.1+rng.random()*.8,.07,rng.uniform(400,1100),rng.uniform(-.7,.7))
def roll(t,d,g=.07):t_=tt(d);add(fx,filt(rng.normal(size=len(t_)),hi=260)*(1+.6*np.sin(2*np.pi*7*t_))*np.sin(np.pi*t_/d)**.5,t,g*4)
def squeak(t,g=.13):
    for k in(0,.16):t_=tt(.13);add(fx,edge(sum(np.sin(2*np.pi*q*np.cumsum(np.interp(t_,[0,.05,.13],[900,1500,1100]))/SR)/q for q in(1,2,3))*np.sin(np.pi*t_/.13)),t+k,g)
def snore(t,g=.10):t_=tt(1.1);add(fx,edge(np.sin(2*np.pi*np.cumsum(300+190*np.sin(np.pi*t_/1.1))/SR)*np.sin(np.pi*t_/1.1)+.3*filt(rng.normal(size=len(t_)),lo=300,hi=900)*np.sin(np.pi*t_/1.1),.05,.1),t,g)
def burp(t,g=.4):
    t_=tt(1.5);f=np.interp(t_,[0,.3,1,1.5],[120,170,140,100])*(1+.12*np.sin(2*np.pi*23*t_));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(k*ph)/k**.7 for k in range(1,9));add(fx,filt(x,lo=120,hi=1500)*np.sin(np.pi*t_/1.5)**.4*(.75+.25*np.sin(2*np.pi*17*t_)),t,g*.55)
def rumble(t,d,g=.25):t_=tt(d);f=85+30*np.sin(2*np.pi*3*t_);add(fx,edge((np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(4*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*12*t_)),.1,.2),t,g)
def HP(o,l):
    for a,d,h in l:hop(o+a,.10+h/4000);land(o+a+d,.13+h/3500)
# ---- vozes reais do Pipo
import real as Q
_OO=Q.world(4.1,4.43,[430,600,640,560],.40,[.35,.7,.8,.75]);_OO2=Q.world(4.1,4.43,[560,640,500,420],.5,[.3,.6,.9])
_YA=Q.world(2.26,2.84,[400,520,560,540,470,390,330],1.55,[.15,.4,.5,.55,.6,.8,.95],breath=1.5)
_MM=Q.lp(Q.world(4.1,4.43,[430,540,470],.34,[.5,.8,.9]),1500);_HU=Q.lp(Q.world(4.1,4.43,[380,440,480,430,500],1.0,[.4,.6,.7,.6,.8]),1900)
_SQ=[Q.cut(Q.KC,9.84,9.99,a=.003,r=.02),Q.cut(Q.KC,9.97,10.09,a=.003,r=.02),Q.cut(Q.KC,10.09,10.22,a=.003,r=.02),Q.cut(Q.KC,10.2,10.4,a=.003,r=.03)]
_HI=Q.cut(Q.A_,9.24,9.335,a=.004,r=.02)
_n=[0];PV=[0,1.5,-1,.7,2.2,-.5,1]
def var(g=0):_n[0]+=1;return PV[_n[0]%len(PV)]+g
def giggle(t,n=5,g=.2,b=560):
    up=1 if b>600 else (-2 if b<500 else 0)
    if n<=4:L=[('short',0)]
    elif n<=5:L=[('mid',0)] if _n[0]%2 else [('short',0),('short',.66)]
    elif n<=6:L=[('mid',0),('short',.95)] if _n[0]%2 else [('hi',0)]
    else:L=[('long',0),('mid',1.2)] if _n[0]%2 else [('mid',0),('long',.95)]
    for k,d in L:add(fx,Q.pitch(Q.G[k],var(up),1.03),t+d,.62*g/.2)
def ooh(t,g=.2,b=470):add(fx,Q.pitch(_OO if _n[0]%2 else _OO2,var(1 if b>550 else 0)*.7),t,.42*g/.2)
def wow(t,g=.22):add(fx,Q.pitch(Q.AA,var()*.6),t,.46*g/.2)
def yawn(t,g=.17,d=1.7):add(fx,Q.pitch(_YA,0,1.55/d),t,.40*g/.17)
def mm(t,g=.13):add(fx,Q.pitch(_MM,var()*.6),t,.34*g/.13)
def hop(t,g=.16):add(fx,Q.pitch(_SQ[_n[0]%3],[0,1,2,-1][int(t*7)%4]),t,.30*g/.16)
def boing(t,g=.2):
    for i in range(3):add(fx,Q.pitch(_SQ[i],-2+i),t+i*.1,(.42-.11*i)*g/.2)
def land(t,g=.2):t_=tt(.2);add(fx,edge(np.sin(2*np.pi*np.cumsum(150+60*np.exp(-t_*20))/SR)*np.exp(-t_*20)),t,g*.8)
def munch(a,b,g=.16):
    for i,t in enumerate(np.arange(a,b,.25)):
        pop(t,.10,[430,520,380,470][i%4]);t_=tt(.07);add(fx,filt(rng.normal(size=len(t_)),lo=700,hi=2200)*np.exp(-t_*45),t+.02,.10)
def rise(t,d,g=.1):
    sc=[60,62,64,67,69,72,74,76,79,81,84];n=max(4,int(d/.17))
    for i in range(n):add(fx,marimba(sc[min(10,int(i*11/n))]+12,.5),t+i*d/n,g*(.5+.5*i/n))
def snore(t,g=.10):add(fx,Q.lp(Q.pitch(_MM,-3,.4),1100),t,2.2*g)
def squeak(t,g=.13):
    for k in(0,.17):t_=tt(.12);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.05,.12],[850,1250,1000]))/SR)*np.sin(np.pi*t_/.12)),t+k,g*.8)
def rumble(t,d,g=.25):
    for i,q in enumerate(np.arange(0,d,.17)):pop(t+q,.17*g/.25,[180,240,210,300,170][i%5])
def burp(t,g=.4):
    for i in range(16):pop(t+i*.055,.26,300+45*i+rng.uniform(-40,40),rng.uniform(-.5,.5))
    for i in range(4):add(fx,Q.pitch(_SQ[3],-4+2*i),t+.1+i*.16,.4)
    add(fx,Q.pitch(Q.AA,2.5,1.1),t+.12,.45)
def hic(t,s=2):add(fx,Q.pitch(_HI,s),t,.55)
def push(t,d=1.):add(fx,Q.pitch(_HU,.5,1./d),t,.36)
# s0
HP(0,[(.5,.8,220),(3.2,.5,40),(3.8,.5,40)])
for i in range(4):pop(1.45+i*.18,.25,500+110*i)
whoosh(2.35);giggle(4.4)
o=6
for i in range(3):snore(o+.1+i*1.5*2.0/1.0*.99,.09)
rise(o+5.2,3.6,.05);pop(o+8.9,.45,520);ooh(o+9.25,.25,560);HP(o,[(9.25,.65,210)]);mm(o+11.3);giggle(o+12.6,4,.16);yawn(o+14.6);boing(o+17.1,.14);rumble(o+17.9,1.5);ooh(o+18.1,.14);pop(o+18.6,.2,600);magic(o+19,.06,(79,84,88));giggle(o+20.4,5);HP(o,[(21.6,.5,120),(22.2,.55,130),(22.85,.55,130),(23.5,.5,130)])
o=31
HP(o,[(.5,.55,130),(1.15,.55,130),(12.2,.5,110),(12.8,.5,110),(29,.5,90),(44.2,.35,60),(45.1,.35,70),(46,.35,60),(61.6,.6,150),(84,.5,120),(84.6,.5,120),(85.2,.5,100)])
roll(o+2.6,1.6);boing(o+4.2,.12);ooh(o+4.3,.18);mm(o+5.1);giggle(o+5.5,4,.16);hop(o+6.9);gulp(o+7.95);munch(o+8.1,9.4+o);rise(o+8.6,2.2,.06);wow(o+9.6);magic(o+11.1);giggle(o+11.6,6)
t_=tt(.85);add(fx,edge(np.sin(2*np.pi*np.cumsum(1300-900*t_/.85)/SR),.05,.05),o+16.65,.035);boing(o+17.5,.3);ooh(o+17.6,.22,600);mm(o+19.1);whoosh(o+20.6);boing(o+21.4,.1);giggle(o+21.5,4,.16);hop(o+23.1);gulp(o+23.95);munch(o+24.1,o+25.5);rise(o+25.1,2.2,.06);ooh(o+25.8);rise(o+27.2,.7,.12);magic(o+27.4);giggle(o+27.8,7,.2,620);boing(o+31.2,.14)
for i in range(3):roll(o+33.4+i*.35,1.2,.04);pop(o+34.7+i*.35,.12,420)
ooh(o+34);giggle(o+35.7,5,.17)
for i,b in enumerate((38.2,40.4,42.6)):hop(o+b-.7);gulp(o+b);munch(o+b+.15,o+b+1.05,.13);box_=(76,79,84)[i];add(fx,box(box_),o+b+.9,.14)
for a in(44.2,45.1,46):hic(o+a,{44.2:0,45.1:2,46:4}[a]);pop(o+a+.1,.16,900)
magic(o+46.6);giggle(o+47,6)
roll(o+49.2,1.8,.13);land(o+51,.3);wow(o+51);
push(o+52);roll(o+52.4,.9,.08);whoosh(o+53.5,.8);boing(o+54.4,.22);ooh(o+54.4,.2,600);giggle(o+55.5,4,.15);rise(o+56.6,.6,.08);whoosh(o+57.2,.7,.16);gulp(o+58.1,.5);munch(o+58.3,o+59.3);rise(o+59,2.2,.06);ooh(o+59.6);magic(o+61.3);giggle(o+61.8,7,.2,480)
roll(o+65.6,1.6,.08);wow(o+66.9,.26);giggle(o+68.2,4,.16)
for i in range(13):hop(o+69.4+i*.28,.07);gulp(o+69.95+i*.28,.2)
rumble(o+73.9,4.4,.3);rise(o+75,3.35,.12);mm(o+75.2,.15)
burp(o+78.4,.6)
for i in range(60):pop(o+78.6+rng.random()*2.6,.09,rng.uniform(500,1500),rng.uniform(-.8,.8))
for i in range(26):pop(o+82.6+rng.random()*4.6,.05,rng.uniform(900,1800),rng.uniform(-.8,.8))
ooh(o+80.7,.2);magic(o+82.4);giggle(o+83,8,.22)
o=119
HP(o,[(.3,.5,120),(.9,.5,120),(1.5,.5,110),(18.6,.45,90),(28.2,.55,130),(28.9,.55,130),(37.9,.4,60)])
for i,a in enumerate((4.6,6.2,8,10.1)):boing(o+a,.24);add(fx,marimba(72+i*4),o+a,.2)
giggle(o+4.9,3,.16);giggle(o+6.5,3,.16);giggle(o+8.4,4,.16);ooh(o+10.4,.2)
t_=tt(1.3);add(fx,edge(np.sin(2*np.pi*np.cumsum(1250-850*t_/1.3)/SR),.1,.05),o+11.3,.03)
gulp(o+12.6,.5);boing(o+12.7,.2);wow(o+13.4,.2);push(o+15.1,1.5);rise(o+15,1.9,.08);pop(o+17,.6,320);whoosh(o+17.05,.9,.14);boing(o+17.1,.16);ooh(o+17.3);giggle(o+18.6,7)
for i in range(10):add(fx,box(84+[0,4,7,12][i%4],.6),o+21.4+i*.28,.05,-.6+.1*i)
wow(o+24.5,.16);giggle(o+25.7,4,.13,620);giggle(o+28.3,5)
rise(o+29.9,.5,.12);splash(o+30.85,.55);land(o+30.85,.35);ooh(o+31,.22,600);mm(o+33);giggle(o+36.2,7,.21);ooh(o+40.2,.14)
o=161
hop(o+.5,.16);splash(o+1.4,.5,1.4);wow(o+1.7,.2);pop(o+1.95,.25,500);squeak(o+2.2);giggle(o+5.2,4,.16);squeak(o+6.8)
for i in range(13):t_=tt(.22);add(fx,filt(rng.normal(size=len(t_)),lo=1800,hi=6000)*np.sin(np.pi*t_/.22)**2,o+8.2+i*.35,.09,-.4 if i%2 else .4)
giggle(o+9,6,.17);ooh(o+13,.18);giggle(o+15,6)
for i,(a,k) in enumerate(((17,1),(17.4,1.15),(17.8,1.3))):add(fx,Q.pitch(Q.cut(Q.A_,2.27,2.47,r=.07),i*1.6),o+a,.38)
add(fx,Q.pitch(Q.cut(Q.A_,9.13,9.34),1),o+18.25,.75);whoosh(o+18.25,.5,.22)
for i in range(12):pop(o+18.4+rng.random(),.1,rng.uniform(500,1300))
ooh(o+18.8,.16)
t_=tt(5);add(fx,filt(rng.normal(size=len(t_)),lo=1200,hi=7000)*np.clip(np.minimum(t_*3,(5-t_)*2),0,1),o+20.2,.07)
giggle(o+21.4,6,.18);magic(o+25.2);giggle(o+27.2,5);squeak(o+29.2,.1);magic(o+30,.07)
for i in range(16):pop(o+5+i*1.7+4.9,.05,1200,rnd:=rng.uniform(-.6,.6)) if o+10+i*1.7<o+33.5 else None
o=195
HP(o,[(.5,.55,110),(1.15,.55,110),(1.9,.65,150)]);giggle(o+1,3,.12);yawn(o+4.6,.16,1.9);mm(o+7.2,.1);yawn(o+10.5,.15,2.1);mm(o+14.2,.09)
for i in range(3):snore(o+16.8+i*3.7,.055)
# reverb leve
n=int(.9*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*6)[:,None];ir/=np.sqrt((ir**2).sum(0))
def wet(b,w):return b+w*np.stack([fftconvolve(filt(b[:,c],hi=5500),ir[:,c])[:N] for c in(0,1)],1)
env=np.abs(fx).max(1);k=int(.12*SR);env=fftconvolve(env,np.ones(k)/k,'same');duck=1/(1+2.2*np.clip(env,0,.5))
wavfile.write('voz.wav',SR,(np.clip(fx,-1,1)*30000).astype(np.int16));MU=wet(mus,.24)*duck[:,None]*.40;FX=wet(fx,.12)
h=SR//5;r=lambda x:np.sqrt((x[:N//h*h].mean(1).reshape(-1,h)**2).mean(1))+1e-6
v=r(FX)>.03;print('voz-musica dB (mediana):',np.median(20*np.log10(r(FX)[v]/r(MU)[v])).round(1))
for n,q0,q1 in(('abertura',0,6),('manha',6,31),('cozinha',31,119),('quintal',119,161),('banho',161,195),('noite',195,226)):
    i=slice(q0*5,q1*5);w=v[i];print(n,'musica',(20*np.log10(np.median(r(MU)[i]))).round(1),'efeitos',(20*np.log10(np.median(r(FX)[i][w])) if w.any() else 0))
m=MU+FX
f=np.ones(N);f[-int(2.5*SR):]=np.linspace(1,0,int(2.5*SR));m*=f[:,None]
m=np.tanh(m/np.percentile(np.abs(m),99.8)*.85)
wavfile.write('mix.wav',SR,(m*30000).astype(np.int16));print('ok')
