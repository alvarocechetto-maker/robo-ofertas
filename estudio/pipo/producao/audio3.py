import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4);T=238;N=T*SR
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
song(.2,6,126,['C','G','C','C'],[(72,.5),(76,.5),(79,1),(76,.5),(79,.5),(84,1),(81,.5),(79,.5),(76,1),(79,2)],marimba,g=1.1)
song(6.3,14.6,112,['C','F','G','C'],D2,marimba,g=.85)
song(15.6,38,104,['Am','F','C','G'],[(69,.5),(72,.5),(76,1),(74,.5),(72,.5),(74,1),(72,1),(67,.5),(71,.5),(74,2)],marimba,g=.75)
song(38.6,56,84,['F','C','Dm','G'],[(77,1),(76,.5),(74,.5),(72,2),(74,1),(72,.5),(69,.5),(67,2)],box,style='soft',g=1.)
song(57,67.6,96,['C','F','C','G'],D2,box,style='soft',g=1.1)
song(68.3,81.2,116,['C','F','G','C'],A,marimba,g=.85)
song(82,86.6,66,['Am','Dm'],[(76,1),(74,1),(72,2)],box,style='soft',g=.9)
song(87,99.6,120,['C','F','C','G'],B,marimba,g=.85)
song(102.6,122.6,122,['C','F','C','G','Am','F','G','C'],D2+B,marimba,g=.85)
song(123.4,129,66,['Am','Dm'],[(76,1),(74,1),(72,2)],box,style='soft',g=.9)
song(129.6,153.2,80,['F','C','Dm','G'],[(81,1),(79,1),(77,1),(76,1),(74,1.5),(76,.5),(79,2)],box,style='soft',g=1.1)
song(154.6,167.8,88,['C','Am','F','G'],D2,box,style='soft',g=1.05)
song(168.5,196.6,136,['C','F','C','G','Am','F','G','C'],B+D2,whistle,style='sun',g=.95,up=12,lg=1.)
song(200,218.4,92,['C','F','C','G'],D2,box,style='soft',g=1.05)
song(218.7,231.5,124,['C','F','G','C'],B+A,whistle,style='sun',g=.95,up=12,lg=1.)
song(232.2,238,126,['C','G','C','C'],[(72,.5),(76,.5),(79,1),(76,.5),(79,.5),(84,1),(81,.5),(79,.5),(76,1),(79,2)],marimba,g=1.1)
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
intro(0)
o=6
HP(o,[(.4,.5,120),(1,.5,120),(1.6,.5,110),(50.2,.5,110),(51.2,.5,110)]);giggle(o+1.4,4,.15)
plim(o+6.2,86);ooh(o+6.35,.2);plim(o+7.5,88);mm(o+7.8);plim(o+8.5,91)
noise(o+8.8,40,900,6500,.05,2.5,4)
for i in range(70):pop(o+9.5+rng.random()*38,.035,rng.uniform(900,1900),rng.uniform(-.8,.8))
wow(o+9.2);
for i in range(14):gulp(o+10.4+i*.66,.12)
rise(o+10.5,9,.05);giggle(o+14.5,4,.13);ooh(o+20.2,.24);boing(o+21.4,.12);giggle(o+22.6,7,.2,480);boing(o+23.6,.12);mm(o+25.6,.16)
whoosh(o+26.6,.6,.2);noise(o+26.6,3.4,600,4000,.16,.1,2);wow(o+26.8,.26);giggle(o+28.4,6);giggle(o+30.4,7)
whoosh(o+33,.4);pop(o+33.7,.25,380);mm(o+34);giggle(o+34.8,4,.13)
steps(o+36.4,6);mm(o+38.2);ooh(o+39.4,.15);whoosh(o+40.6,.6,.08);giggle(o+42.3,6,.18);squeak(o+43.6,.08);mm(o+45.2);giggle(o+46.4,4,.14)
whoosh(o+50,.5);ooh(o+50.3,.17);magic(o+51.6,.12);magic(o+53,.1,(76,79,83,86,91,95,98));wow(o+52.2,.26);giggle(o+55.4,6);magic(o+57.5,.08);giggle(o+58.6,5)
o=68
wow(o+.6,.2);giggle(o+1.6,4,.15)
HP(o,[(3.4,.7,230),(5.6,.8,330),(8.2,1,470),(53.8,.4,60)])
for a in(3.5,5.7,8.3):push(o+a,.5)
boing(o+9.2,.2);mm(o+11);add(fx,Q.pitch(_HU,-2,.8),o+13.6,.34);add(fx,Q.pitch(_MM,-3,.7),o+15.6,.34)
ooh(o+17.4,.22,600);giggle(o+18.1,4,.15)
for i,a in enumerate((19.6,21.4,23.2,25)):roll(o+a-.9,.8,.06);hop(o+a-.25);land(o+a+.35,.25);add(fx,marimba(67+i*4),o+a+.1,.25);(giggle(o+a+.6,4,.13) if i%2 else mm(o+a+.6))
push(o+27.8,1.2);ooh(o+29.3,.17);push(o+30.4,1.1);wow(o+32.2,.3)
for i in range(4):land(o+32.5+i*.13,.3);pop(o+32.5+i*.13,.2,300+60*i)
boing(o+32.8,.3);ooh(o+33.1,.15);giggle(o+34.6,7,.2)
roll(o+37.6,1.4,.06);mm(o+38.3);hop(o+39);boing(o+39.5,.2)
for i,(a,d) in enumerate(((39.8,1.),(41.1,1.3),(42.7,1.7),(44.7,2.6))):hop(o+a,.2);whoosh(o+a,.5,.06+.03*i);boing(o+a+d,.26);(wow(o+a+.2,.2) if i>1 else giggle(o+a+.1,3,.15))
pop(o+45.9,.2,420);land(o+47.9,.2);mm(o+48.6);ooh(o+49.6,.2);giggle(o+51.1,5);whoosh(o+51.8,.6);giggle(o+53,4,.15)
add(fx,Q.pitch(_HU,-2,.8),o+55.6,.3);steps(o+56.2,4);squeak(o+59.6,.09);mm(o+60.2)
rise(o+61.6,4.2,.07);ooh(o+62.6,.18);wow(o+65.2,.2);pop(o+66,.2,260);giggle(o+66.8,6);magic(o+67.4,.09);giggle(o+70.4,5,.14)
o=142
whoosh(o+1,1.4,.06);giggle(o+2.4,4,.14);wow(o+4.2,.18)
for i in range(5):t_=tt(.11);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.05,.11],[2100,2700,2300]))/SR)*np.sin(np.pi*t_/.11)),o+6.6+i*.7+(.15 if i%2 else 0),.06,-.6+i*.3)
ooh(o+6.9,.16);giggle(o+9,4,.14)
pop(o+11.6,.5,520);ooh(o+11.7,.25,600);boing(o+12.05,.28);giggle(o+13,4,.15);ooh(o+14.3,.18);magic(o+16,.1);rise(o+16.2,7,.07);wow(o+17,.2);giggle(o+20.2,7,.2);magic(o+23.4,.12);ooh(o+24.6,.2);push(o+25.3,.8)
wow(o+26.6,.3);noise(o+26.6,27,500,2600,.05,1.5,2)
for a in(28.6,31.4,35.6,41.4,47.4):giggle(o+a,7,.2)
for a,d in((33,1.1),(39,1.2),(44.5,1.2)):hop(o+a,.2);wow(o+a+.1,.26);land(o+a+d,.3);boing(o+a+d,.16);magic(o+a+d,.06)
whoosh(o+39,1.,.16);wow(o+49.6,.22);whoosh(o+51,1.2,.2);wow(o+51.2,.3)
o=198
wow(o+.3,.22);land(o+1.5,.5);boing(o+1.5,.3);magic(o+1.6,.13);HP(o,[(1.55,.5,170),(6.2,.45,80),(22.4,.6,170),(23.6,.6,170),(24.8,.6,170),(26,.6,170)])
for i in range(18):pop(o+1.9+i*.1,.1,600+50*i,rng.uniform(-.7,.7))
giggle(o+2.8,6);steps(o+3.8,4.6);ooh(o+5.5,.16);mm(o+9.4);giggle(o+11,4,.13);rise(o+11.6,3,.07)
for i in range(14):pop(o+12.2+i*.2,.09,800+50*i)
magic(o+14.7,.13);squeak(o+15.5,.1);wow(o+16.2,.2);giggle(o+17.8,7,.2);magic(o+20.8,.14);magic(o+21.6,.1,(76,79,83,86,91,95,98));giggle(o+22.6,7);squeak(o+24.4,.08);giggle(o+26.2,6);giggle(o+29.6,5,.16)
intro(232)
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
wavfile.write('mix3.wav',SR,(m*30000).astype(np.int16));print('ok', 'uau mantidos:',len(_wl)-1)
