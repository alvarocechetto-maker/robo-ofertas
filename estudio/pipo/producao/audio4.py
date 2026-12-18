import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4);T=268;N=T*SR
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

D2=[(72,1),(76,.5),(79,.5),(81,1),(79,1),(77,.5),(76,.5),(74,1),(76,2),(74,1),(77,.5),(81,.5),(79,1),(76,1),(74,.5),(72,.5),(71,1),(72,2)]
E2=[(79,.5),(76,.5),(72,.5),(76,.5),(79,1),(81,1),(77,.5),(74,.5),(69,.5),(74,.5),(77,1),(79,1),(76,.5),(72,.5),(67,.5),(72,.5),(76,1),(74,1),(71,.5),(74,.5),(79,.5),(77,.5),(76,1),(72,1)]
J=[(72,.5),(76,.5),(79,1),(76,.5),(79,.5),(84,1),(81,.5),(79,.5),(76,1),(79,2)]
song(.2,6,126,['C','G','C','C'],J,marimba,g=1.1)
song(6.3,17.9,110,['C','F','C','G'],A,marimba,g=.85)
song(21.8,25.8,110,['C','G'],D2[:8],marimba,g=.85)
song(26.4,49.6,112,['C','F','G','C'],E2,marimba,g=.85)
song(50.3,67.4,138,['C','F','C','G','Am','F','G','C'],B+E2,whistle,style='sun',g=.95,up=12)
song(69.5,73,84,['C'],[(72,1),(76,1),(79,2)],box,style='soft',g=.9)
song(73.4,83.2,138,['C','F','C','G'],E2,whistle,style='sun',g=.95,up=12)
song(87,92.6,112,['C','F','G','C'],D2,marimba,g=.85)
song(93.4,119,108,['F','C','G','C'],A+D2,marimba,g=.85)
song(123.6,137.7,112,['C','F','G','C'],B,marimba,g=.9)
song(138.4,148,124,['Am','F','C','G'],E2,marimba,g=.8)
song(148.6,157,76,['C','Am'],[(76,1),(79,1),(76,2),(72,1),(76,1),(74,2)],box,style='soft',g=.95)
song(158.4,167,80,['F','C','G','C'],D2,box,style='soft',g=.95)
song(169,182.7,104,['C','F','G','C'],D2+A,box,style='bounce',g=.85,up=12,lg=.8)
song(183.4,206.6,112,['C','F','C','G'],A+E2,marimba,g=.85)
song(207,216.8,120,['C','Am','F','G'],B,whistle,style='sun',g=.95,up=12)
song(217,229.6,112,['C','F','G','C'],E2,marimba,g=.85)
song(230.4,244.8,108,['C','F','G','C'],D2,box,style='bounce',g=.85,up=12,lg=.8)
song(246.6,261.6,126,['C','F','C','G','Am','F','G','C'],B+A,whistle,style='sun',g=.95,up=12)
song(262.2,268,126,['C','G','C','C'],J,marimba,g=1.1)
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

# --- 17/12: o "uau" (Q.AA) terminava em "i" e soava como "ai" ~20x por episodio.
# Agora: so a parte "a" do som, e no maximo uma exclamacao dessas a cada 8 s.
_AW=Q.world(2.25,2.84,[470,640,600,540],.42,[.05,.2,.35,.45])
_YA=Q.world(2.26,2.84,[400,520,560,540,470,390,330],1.55,[.1,.2,.3,.38,.42,.45,.45],breath=1.5)
_wl=[-99.]
def wow(t,g=.22):
    if t-_wl[-1]<8:return
    _wl.append(t);add(fx,Q.pitch(_AW,var()*.6),t,.46*g/.2)
def burp(t,g=.4):
    for i in range(16):pop(t+i*.055,.26,300+45*i+rng.uniform(-40,40),rng.uniform(-.5,.5))
    for i in range(4):add(fx,Q.pitch(_SQ[3],-4+2*i),t+.1+i*.16,.4)
    add(fx,Q.pitch(_AW,2.5,1.1),t+.12,.45)
def HP(o,l):
    for a,d,h in l:hop(o+a,.10+h/4000);land(o+a+d,.13+h/3500)
def noise(t,d,lo,hi,g,fi=.8,fo=.8):t_=tt(d);add(fx,filt(rng.normal(size=len(t_)),lo=lo,hi=hi)*np.clip(np.minimum(t_/fi,(d-t_)/fo),0,1),t,g)
def plim(t,m=88):add(fx,box(m,.9),t,.2);pop(t,.15,1100)
def steps(t,d,g=.05):
    for i,q in enumerate(np.arange(0,d,.42)):pop(t+q,g,[300,360][i%2])
def intro(o):
    HP(o,[(.5,.8,220),(3.2,.5,40),(3.8,.5,40)])
    for i in range(4):pop(o+1.45+i*.18,.25,500+110*i)
    whoosh(o+2.35);giggle(o+4.4)

def door(t,o=1):whoosh(t,.4,.10);add(fx,box(79 if o else 72,.9),t,.14);add(fx,box(84 if o else 67,.9),t+.16,.14)
def piu(t,g=.12,n=2):
    for i in range(n):t_=tt(.12);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.04,.12],[2300,3000,2500]))/SR)*np.sin(np.pi*t_/.12)),t+i*.17,g)
def bip(t,m=88,g=.2):t_=tt(.16);add(fx,edge(np.sin(2*np.pi*hz(m)*t_)+.25*np.sin(4*np.pi*hz(m)*t_),.004,.03),t,g)
def check(t):add(fx,box(84,.8),t,.2);add(fx,box(91,1.2),t+.14,.22)
def wheels(t,d,g=.05):roll(t,d,g);[pop(t+q,.04,900) for q in np.arange(0,d,.24)]
intro(0)
o=6
HP(o,[(.4,.5,110),(1,.5,110),(3,.45,80),(5.2,.4,60),(6.9,.4,60),(8.4,.35,50),(9.5,.35,50),(11.3,.8,190),(16.4,.4,70),(17.2,.4,70),(18,.4,70)])
door(o+3.3);ooh(o+3.7,.2);door(o+5.5,0);mm(o+6.1);door(o+7.2);giggle(o+7.5,4,.15);door(o+8.6,0);mm(o+9);door(o+9.8);giggle(o+10,3,.13);door(o+10.4,0)
wow(o+11.4,.2);whoosh(o+12,.3,.14);boing(o+12.3,.3);ooh(o+12.6,.2,600);push(o+13.5,1.4);rise(o+13.6,1.5,.07);pop(o+15.15,.5,330);boing(o+15.5,.2);magic(o+15.3,.1);giggle(o+16.2,7,.2);door(o+15.8,0)
o=26
HP(o,[(.4,.5,120),(1,.5,120),(9.4,.45,90),(14,.8,300)]);wow(o+1.8,.22);whoosh(o+3.2,.4);pop(o+3.5,.22,500);mm(o+4)
for i in range(3):add(fx,box(76+4*i),o+4.7+i*1.3,.2);(giggle if i==2 else mm)(o+5.1+i*1.3)
giggle(o+9.5,5);wheels(o+10.8,1.8);ooh(o+12,.18);giggle(o+12.8,4,.14);land(o+14.8,.3);boing(o+14.8,.2);giggle(o+15.2,6);push(o+17.1,.6);push(o+18.1,.6);wheels(o+18.8,5,.08);ooh(o+19.4,.2);wow(o+20.6,.26)
o=50
wheels(o+.2,17.3,.06);wow(o+.8,.24);giggle(o+3.6,7,.2);wow(o+6,.2);ooh(o+7.6,.2);whoosh(o+8.2,.6);hop(o+8.3);land(o+9.4,.3);check(o+10.6);giggle(o+10.9,6,.18);giggle(o+13,5,.16);wow(o+14.9,.3);wow(o+16.4,.32)
for i in range(16):t_=tt(.35);add(fx,edge((np.sin(2*np.pi*(620+i*47)*t_)+.5*np.sin(2*np.pi*(1580+i*61)*t_))*np.exp(-t_*16),.002),o+17.7+abs(rng.normal())*.55,.12,rng.uniform(-.6,.6))
land(o+17.7,.5);boing(o+17.8,.3);ooh(o+18.1,.16);pop(o+18.9,.3,420);mm(o+19.4);ooh(o+20.2,.15);giggle(o+21.3,6,.2);wheels(o+22.8,10.5,.07);wow(o+23.2,.24);whoosh(o+24.6,.5);whoosh(o+25,3,.16);wow(o+25.2,.28);wow(o+26.6,.25);ooh(o+28.6,.17);mm(o+29.6);wow(o+31.2,.34)
for i in range(14):pop(o+33.4+i*.05,.22,220+rng.random()*160,rng.uniform(-.6,.6))
land(o+33.4,.5);mm(o+34.6);pop(o+36.2,.5,300);whoosh(o+36.2,.6,.16);boing(o+36.6,.26);ooh(o+36.9,.22,600);giggle(o+38,7,.22);whoosh(o+40.2,.9);giggle(o+41,5,.16)
o=93
HP(o,[(.4,.5,120),(1,.5,120),(11,.7,300),(22.2,.55,120),(23.4,.6,190),(24.7,.65,280),(33.2,.5,70),(41,.45,90),(41.8,.45,90),(42.6,.5,90)])
ooh(o+2.2,.2);giggle(o+4,4,.13);whoosh(o+4,.5,.07);land(o+5,.2);add(fx,box(79),o+5.1,.2);ooh(o+5.5,.15);giggle(o+6.6,5,.16);mm(o+8.6);whoosh(o+10,.5,.07);giggle(o+10.2,4,.13);boing(o+11.7,.28);add(fx,box(67),o+11.8,.2);ooh(o+12.2,.2)
push(o+13.7,1.1);rise(o+13.6,2.6,.08);push(o+15.2,1.1);pop(o+16.7,.2,260);whoosh(o+17.1,.6);ooh(o+17.6,.2,620);giggle(o+19.2,5,.17);giggle(o+21.6,4,.16)
for a,m in((22.75,72),(24,76),(25.35,79)):boing(o+a,.26);add(fx,box(m),o+a,.22)
wow(o+23.5,.2);wow(o+24.8,.24);boing(o+26,.4);whoosh(o+26.05,.9,.2);wow(o+26.1,.34);t_=tt(.9);add(fx,edge(np.sin(2*np.pi*np.cumsum(1200-700*t_/.9)/SR),.1,.05),o+28.6,.03);land(o+29.5,.5);boing(o+29.55,.36);ooh(o+30,.15);pop(o+30.5,.3,420);mm(o+30.9);magic(o+32,.12);giggle(o+32.4,7,.2);giggle(o+35.4,5,.16);whoosh(o+38.2,.8,.08);check(o+39.4);giggle(o+40,6);wheels(o+42.6,1.2)
o=138
HP(o,[(.4,.5,120),(1,.5,120),(6,.4,60),(7,.4,60),(8,.4,60),(35,.45,110),(35.9,.45,110),(36.8,.45,110),(42,.45,100),(42.8,.45,100),(43.6,.5,100)])
mm(o+1.8);roll(o+2.2,1.9,.05);ooh(o+2.7,.2);wow(o+4.2,.28);pop(o+5,.2,500)
roll(o+5,4.6,.07)
for a in(5.4,6.6,7.8,8.8):ooh(o+a,.16,600 if a>7 else 470)
whoosh(o+9.6,.6,.1);pop(o+10.4,.22,460);mm(o+11);ooh(o+12.6,.12);mm(o+14.2);ooh(o+15.8,.15);ooh(o+17.4,.2,600);wow(o+18.9,.3);gulp(o+19.9,.45);boing(o+20,.22);mm(o+20.8,.16);giggle(o+21.6,6,.18)
for i in range(9):pop(o+24.1+i*.28,.14,600+30*i)
ooh(o+24.6,.2);ooh(o+26,.2,600);pop(o+26.6,.45,340);land(o+27.3,.2)
for a in(27.6,28.1,28.5,28.8,29.1,29.35):pop(o+a,.22,1300)
pop(o+29.6,.4,700);magic(o+29.7,.13);piu(o+30.4,.12,3);wow(o+30.9,.22);piu(o+31.9,.1);giggle(o+32.3,7,.2);piu(o+33.9,.1,3);piu(o+35.4,.1);giggle(o+36,5,.17);piu(o+37,.1);whoosh(o+37.6,.9,.09);check(o+39);giggle(o+39.6,7,.21);piu(o+41,.1,3);wheels(o+42.6,2)
o=183
roll(o+.5,37,.025)
for a in(1.2,3.4,5.6):land(o+a+.4,.12);bip(o+a+1200/330);pop(o+a+1900/330,.2,300)
whoosh(o+10.4,.5);hop(o+10.4,.2);land(o+11.2,.28);giggle(o+11.5,3,.13);ooh(o+12.6,.2);mm(o+13.6)
for i in range(22):pop(o+13.5+i*.285,.10,[360,430][i%2])
ooh(o+15,.18);push(o+16.2,.8);push(o+17.6,.9);wow(o+19.2,.24);ooh(o+21,.2);ooh(o+22.6,.16)
for i,a in enumerate((24,26,28,30,32)):bip(o+a,[84,88,91,96,100][i],.2);magic(o+a+.1,.07);(wow if i==0 else giggle)(o+a+.35)
piu(o+33.9,.1,2);giggle(o+34.6,4,.14);bip(o+36.2,96,.2);piu(o+36.5,.13,4);giggle(o+36.9,6,.18);wow(o+38.2,.28);land(o+39.4,.35);piu(o+39.3,.1,3);pop(o+40.4,.4,330);boing(o+40.8,.2);ooh(o+41,.16);giggle(o+41.8,7,.22);piu(o+43.6,.1,2);giggle(o+44.6,5,.15)
o=230
for a in(.6,1.4,2.2):whoosh(o+a,.5,.07);land(o+a+.8,.2);pop(o+a+.8,.2,380)
giggle(o+.4,4,.13);piu(o+1.8,.08)
for i in range(13):pop(o+3.4+i*.16,.13,420+18*i)
mm(o+3.6);rise(o+3.6,1.9,.09);pop(o+5.6,.5,300);magic(o+5.65,.16);wow(o+6,.28);giggle(o+7.4,6);HP(o,[(7.6,.45,100),(20.4,.5,130),(21.6,.5,130),(22.8,.5,130),(24,.5,130),(25.2,.5,130)]);piu(o+8.8,.09)
for a in(10.6,12.2,13.8):whoosh(o+a-.7,.4,.06);gulp(o+a,.35);munch(o+a+.15,o+a+.95,.15);mm(o+a+.5,.12)
rise(o+15,1.8,.07);ooh(o+15.2,.2);magic(o+17,.14);wow(o+16.8,.2);giggle(o+17.8,7,.21)
for a in(18.6,21,23.4,26.4):piu(o+a,.1,3)
giggle(o+20.6,6);giggle(o+23,7);giggle(o+26.8,6,.18)
intro(262)
# reverb leve
n=int(.9*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*6)[:,None];ir/=np.sqrt((ir**2).sum(0))
def wet(b,w):return b+w*np.stack([fftconvolve(filt(b[:,c],hi=5500),ir[:,c])[:N] for c in(0,1)],1)
env=np.abs(fx).max(1);k=int(.12*SR);env=fftconvolve(env,np.ones(k)/k,'same');duck=1/(1+2.2*np.clip(env,0,.5))
wavfile.write('voz.wav',SR,(np.clip(fx,-1,1)*30000).astype(np.int16));MU=wet(mus,.24)*duck[:,None]*.40;FX=wet(fx,.12)
h=SR//5;r=lambda x:np.sqrt((x[:N//h*h].mean(1).reshape(-1,h)**2).mean(1))+1e-6
v=r(FX)>.03;print('voz-musica dB (mediana):',np.median(20*np.log10(r(FX)[v]/r(MU)[v])).round(1))
m=MU+FX
f=np.ones(N);f[-int(2.5*SR):]=np.linspace(1,0,int(2.5*SR));m*=f[:,None]
m=np.tanh(m/np.percentile(np.abs(m),99.8)*.85)
wavfile.write('mix4.wav',SR,(m*30000).astype(np.int16));print('ok', 'uau mantidos:',len(_wl)-1)
