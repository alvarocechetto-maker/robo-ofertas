import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4);T=220;N=T*SR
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
# --- sinos e melodias originais de Natal
def sleigh(g=1):t=tt(.16);return sum(np.sin(2*np.pi*f*t+k) for k,f in enumerate((4100,5230,6170,7350)))*np.exp(-t*26)*.2*g
def bells(t0,t1,bpm,g=.07):
    b=60/bpm;k=0
    while t0+k*b/2<t1-.3:add(mus,sleigh(1 if k%2==0 else .55),t0+k*b/2,g,.35);k+=1
NA=[(72,1),(79,1),(77,.5),(76,.5),(74,1),(76,1),(81,1),(79,2),(77,.5),(76,.5),(77,.5),(81,.5),(79,1),(76,1),(74,.5),(76,.5),(71,1),(72,2)]
NB=[(76,.5),(77,.5),(79,1),(84,1),(81,1),(77,.5),(79,.5),(81,1),(79,2),(74,.5),(76,.5),(77,1),(81,.5),(79,.5),(76,1),(79,.5),(76,.5),(74,1),(72,2)]
NS=[(79,2),(76,1),(81,1),(79,3),(0,1),(77,2),(74,1),(76,1),(72,3),(0,1)]
CN=['C','F','G','C','F','C','G','C']
song(.3,2.4,120,['C'],[(60,.5),(0,.5),(64,.5),(0,.5),(67,.5),(0,.5),(71,1)],marimba,g=1.1)
song(3.2,8.2,120,['C','G'],NA[:7],marimba,g=.95);bells(3.2,8.2,120)
song(8.4,13.2,120,['Am','F'],E2[:8],marimba,g=.75)
song(13.5,23.8,126,CN,NB,box,style='bounce',g=.85,lg=.9);bells(13.5,23.8,126)
song(24.2,38.2,122,CN,NA,marimba,g=.85);bells(24.2,38.2,122,.05)
song(40.2,46,160,['C','G','Am','F'],NB,whistle,style='sun',g=.95,up=12);bells(40.2,46,160)
song(46.8,53,96,['Am','F'],[(76,1),(74,1),(72,2),(69,1),(72,1)],box,style='soft',g=.8)
song(54.8,61.8,126,CN,NA,marimba,g=.85);bells(54.8,61.8,126)
song(62.2,72,112,CN,NB,marimba,g=.8)
song(79,86.6,112,['C','F','G','C'],E2,marimba,g=.75)
song(87.3,92.4,104,['Am','F','G'],[(69,1),(72,1),(76,1),(74,1)],box,style='soft',g=.8)
song(96.4,103,116,['C','F','G'],NB,marimba,g=.85)
song(103.2,113,84,['C','F','Am','G'],[(72,1),(74,1),(76,1),(77,1),(79,1),(81,1),(83,1),(84,1)],box,style='soft',g=.85)
song(117.2,134,66,['Am','F','C','G'],[(76,2),(72,1),(74,1),(69,3),(0,1),(72,2),(71,1),(67,1),(69,3),(0,1)],box,style='soft',g=.95)
song(134.4,145,68,['F','C','Am','G'],NS,box,style='soft',g=.9)
song(146.4,154.4,126,CN,NA,box,style='bounce',g=.9,up=12,lg=.8);bells(146.4,154.4,126)
song(154.6,177.4,92,['F','C','G','Am'],NS+NA,box,style='soft',g=1.,up=0)
song(179.8,188.4,132,['C','F','C','G','Am','F','G','C'],NB+NA,whistle,style='sun',g=1.,up=12);bells(179.8,188.4,132,.09)
song(188.6,201.4,96,['F','C','G','C'],NS+NB,box,style='soft',g=.95)
song(201.6,213.6,120,CN,NA+NB,whistle,style='sun',g=.95,up=12);bells(201.6,213.6,120,.08)
song(214.2,220,126,['C','G','C','C'],J,marimba,g=1.1)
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
def ding(t,k=0):add(fx,box([84,86,88,91,93,96,88,91,96][k%9],1.1),t,.2);pop(t,.12,1200)
def rustle(t,d,g=.06):
    for q in np.arange(0,d,.09):t_=tt(.05);add(fx,filt(rng.normal(size=len(t_)),lo=4500)*np.exp(-t_*60),t+q,g,rng.uniform(-.4,.4))
def buzz(t,d,g=.05,f=230):t_=tt(d);add(fx,edge(sum(np.sin(2*np.pi*k*np.cumsum(f*(1+.06*np.sin(2*np.pi*3*t_)))/SR)/k for k in(1,2,3))*(.7+.3*np.sin(2*np.pi*21*t_)),.15,.2),t,g)
def fz(t,g=.13,n=2,b=1500):
    for i in range(n):t_=tt(.13);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.06,.13],[b,b*1.35,b*1.15]))/SR)*np.sin(np.pi*t_/.13)),t+i*.18,g)
def fsad(t,g=.12):t_=tt(.5);add(fx,edge(np.sin(2*np.pi*np.cumsum(np.interp(t_,[0,.5],[1350,820])*(1+.02*np.sin(2*np.pi*7*t_)))/SR)*np.sin(np.pi*t_/.5)),t,g)
def fizz(t):
    for i in range(4):pop(t+i*.08,.11,900-120*i)
def sad(t,g=.36):add(fx,Q.pitch(Q.world(4.1,4.43,[470,450,380,320],.9,[.4,.6,.7,.6]),0),t,g)
# --- 19/12: o dono ainda ouvia "ai, ai, ai". Regra nova: a VOZ do Pipo fica so com risadinha,
# "hum", "ooo", bocejo e ronco. Espanto, esforco e tristeza viram sons de desenho, sem voz.
def _glide(t,d,f0,f1,g):
    t_=tt(d);f=np.interp(t_,[0,d],[f0,f1]);add(fx,edge(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t_/d)),t,g)
def wow(t,g=.22):_wl.append(t);_glide(t,.32,650,1300,g*.32);magic(t+.06,.05)
def push(t,d=1.):_glide(t,max(.3,d*.8),180,260,.05);pop(t+max(.3,d*.8),.12,520)
def sad(t,g=.36):_glide(t,.7,900,450,.09)
def burp(t,g=.4):
    for k in range(16):pop(t+k*.055,.26,300+45*k+rng.uniform(-40,40),rng.uniform(-.5,.5))
    pop(t+.95,.3,250)
o=0
rumble(.05,.35,.2);ooh(.65,.18);mm(1.3);pop(2.45,.5,330);whoosh(2.45,.7,.16);wow(2.5,.28);magic(2.6,.1);land(3.25,.4);boing(3.3,.24);giggle(3.6,4,.17);ooh(4.4,.15)
whoosh(5.4,.6);hop(5.4);land(6.1,.2);wow(5.9,.24);giggle(6.9,5,.17);hop(7.9);land(8.3,.15);hop(8.35,.22);whoosh(8.4,.6);land(9.1,.3);boing(9.15,.2);giggle(9.3,3,.13)
rumble(10.1,3,.22);rustle(10,3.1)
for i,a in enumerate((10.2,10.7,11.2,11.7,12.2,12.6)):pop(a,.35,380+40*i);whoosh(a,.5,.06);ding(a+.85,i)
mm(10.9,.12);mm(12,.12);pop(13.3,.5,320);rustle(13.3,.7,.09);boing(13.4,.22);ooh(13.8,.2);giggle(14.9,7,.22);rustle(15,3.6,.04);giggle(17.1,6,.2);hop(18.9,.2);whoosh(18.9,.5);land(19.6,.35);giggle(19.9,5,.17);HP(0,[(20.6,.5,130),(21.6,.5,130),(22.6,.5,130)]);giggle(22,5,.16)
o=24
HP(o,[(.5,.45,90),(1.9,.4,70),(3.2,.4,70),(4.5,.4,70),(32.6,.45,110),(33.4,.45,110)])
for i,a in enumerate((2,3.3,4.6)):whoosh(o+a,.5,.10);ding(o+a+.75,i);(giggle(o+a+.5,3,.12) if i!=1 else mm(o+a+.5))
push(o+5.1,.8);whoosh(o+5.85,.4,.12);boing(o+6.35,.24);ooh(o+6.5,.2,600);pop(o+7,.4,300);boing(o+7.05,.22)
for a in(7.55,8.1,8.65,9.2):pop(o+a,.24,360+60*(a-7.5))
giggle(o+8.6,4,.16)
for i,a in enumerate((10,10.8,11.6,12.4,13.2,14)):pop(o+a,.36,360+30*i);ding(o+a+.6,i+3)
giggle(o+10.9,3,.13);giggle(o+12.6,4,.15);wow(o+14.1,.2);whoosh(o+14.7,.6);rustle(o+15.4,.5,.09);giggle(o+15.5,3,.14)
rustle(o+16.2,6,.06)
for q in np.arange(16.3,22.2,.35):pop(o+q,.09,[320,390][int(q*10)%2])
wow(o+17,.2);giggle(o+18.6,5,.17);wow(o+20.4,.24);whoosh(o+22,.8,.18);boing(o+22.3,.24);ooh(o+23,.16);mm(o+24.7);ooh(o+25.5,.14);plim(o+26.4,91);plim(o+27.6,88);mm(o+28.6,.12);giggle(o+29.3,6,.21);rustle(o+29.4,1.5,.1);pop(o+30.9,.5,330);whoosh(o+30.9,.7,.16);magic(o+31.7,.13);giggle(o+32,6,.2);whoosh(o+33.2,.7,.08);land(o+34,.22);magic(o+34.9,.08);ooh(o+34.8,.2,600);pop(o+36,.4,420);magic(o+36.05,.14);wow(o+36.4,.26)
o=62
ooh(o+.8,.18);hop(o+1.8);land(o+2.2,.15);giggle(o+2.2,5,.17);steps(o+4,1);mm(o+5);hop(o+6,.22);land(o+6.6,.28);mm(o+6.9);hop(o+7.7,.24);push(o+7.75,.7);land(o+8.4,.32);ooh(o+8.5,.14);rise(o+9,1.2,.09);push(o+9.1,1.1);boing(o+10.2,.34);wow(o+10.2,.3);magic(o+10.9,.1);boing(o+10.95,.36);whoosh(o+11,1.2,.2);wow(o+11.1,.3);land(o+12.3,.35)
HP(o,[(13.2,.45,90),(13.9,.45,90),(14.6,.4,70)]);ooh(o+13.3,.12);sad(o+15.3);plim(o+17.2,91);wow(o+17.3,.22);whoosh(o+18.2,.5);push(o+19,.6);push(o+19.8,.6);roll(o+18.8,1.7,.06)
for a,e,g in((20.8,21.4,.16),(21.4,22.2,.2),(22.2,23.2,.26),(23.2,24.4,.3)):boing(o+a,g);whoosh(o+a,.4,.06)
giggle(o+21.5,3,.15);wow(o+22.4,.2);wow(o+23.4,.28);push(o+24.35,.5);boing(o+24.9,.4);whoosh(o+24.9,.6,.2);wow(o+24.95,.32);land(o+25.5,.55);boing(o+25.6,.26);ooh(o+26,.17);ooh(o+27.2,.16);mm(o+28.2)
for i,q in enumerate(np.arange(27.6,30.9,.3)):pop(o+q,.11,700-35*i)
ooh(o+29.4,.17,600);pop(o+31.05,.45,300);wow(o+31.1,.28);land(o+31.55,.55);boing(o+31.6,.34);mm(o+32.8);mm(o+33.6);pop(o+34.4,.45,360);boing(o+34.5,.26);giggle(o+34.8,6,.2);whoosh(o+36.1,.7,.08);HP(o,[(36.6,.45,90),(37.3,.45,90),(38,.45,90)])
rise(o+39.4,1.6,.09);push(o+39.4,1.4);mm(o+41.4);rise(o+41.9,1.5,.09);push(o+41.9,1.4);ooh(o+43.5,.17,600);rise(o+44.3,2.1,.09);push(o+44.4,1.8);ooh(o+46.8,.14);push(o+47.6,1.4);push(o+49.2,1.6)
for i,q in enumerate(np.arange(46.6,51.1,.22)):pop(o+q,.07,520+(i%2)*70)
boing(o+51.2,.4);whoosh(o+51.2,.7,.16);wow(o+51.2,.26);land(o+51.5,.45);boing(o+52.5,.22);land(o+52.6,.25);plim(o+52.6,86);plim(o+53.05,83);plim(o+53.5,81);ooh(o+53.8,.15)
for i,m in enumerate((84,81,77,74,70)):add(fx,box(m,1.2),o+55.2+i*.42,.12)
sad(o+57.6);sad(o+61,.28)
o=126
buzz(o+.3,7.6,.022);fsad(o+2);fizz(o+4.4);fizz(o+6);fsad(o+6.8,.09);pop(o+8,.16,500);ooh(o+8.8,.18);mm(o+10.3);fizz(o+11.4);fizz(o+11.9);fz(o+12.5,.07,1,1100);fizz(o+13.2);fizz(o+13.8);fsad(o+14.5,.14);sad(o+14.9,.2);plim(o+15.7,91);add(fx,box(96,1),o+15.85,.14);wow(o+15.9,.22);mm(o+17.4,.15);rise(o+18.3,1.1,.07);magic(o+19.4,.17);fz(o+19.8,.14,3);wow(o+20.2,.24);giggle(o+21.2,6,.21);buzz(o+20.8,8,.03,300);fz(o+22.3,.12,3);whoosh(o+23.2,.7,.07);giggle(o+24.3,7,.21);fz(o+25.6,.12,2);whoosh(o+26.2,.6,.07);giggle(o+27,4,.15);fz(o+28.6,.15,4,1700);ooh(o+30.2,.2)
for i in range(13):add(fx,box([84,86,88,91,93,96][i%6],1),o+29.9+i*.42,.10,rng.uniform(-.7,.7));fz(o+30.1+i*.42,.05,1,1500+90*(i%5))
buzz(o+30,11.8,.02,340);wow(o+32.2,.24);giggle(o+35,6,.2);mm(o+36.8);HP(o,[(38,.4,80),(39,.4,80),(40,.4,80)]);giggle(o+38.4,7,.2);fz(o+40.6,.1,3)
o=168
buzz(o+.1,10,.022,340);fz(o+.9,.1,2);push(o+1.2,1.2);HP(o,[(2.2,.4,70),(3.4,.4,70),(4.8,.45,90),(6,.45,90)]);giggle(o+2.8,4,.15);wow(o+4.2,.18);rise(o+5.5,3.6,.10);ooh(o+7,.2);ooh(o+8.5,.18,600)
add(fx,box(96,2.5),o+9.8,.3);add(fx,box(84,2.5),o+9.8,.25);magic(o+9.85,.2);wow(o+10,.34)
for i in range(16):add(fx,box([72,76,79,84,88,91,96,100][i%8],1.3),o+10.4+i*.15,.10,-.6+1.2*(i%5)/4)
HP(o,[(a,.5,150) for a in(12.6,13.5,14.4,15.3,16.2,17.1,18)]);giggle(o+12.7,7,.22);fz(o+14.6,.1,3);giggle(o+15.4,6,.2);fz(o+17,.1,3);giggle(o+17.8,7,.21)
pop(o+20.1,.35,420);mm(o+20.8,.15);whoosh(o+21,.8,.07);land(o+22,.2);fz(o+22.6,.14,2);giggle(o+23.2,3,.13);rumble(o+24.4,1.1,.2);pop(o+25.6,.45,360);magic(o+25.65,.16);fz(o+25.9,.15,3,1700);ooh(o+26.2,.15);whoosh(o+26.8,.5,.06);pop(o+27.4,.3,600);plim(o+27.5,96);fz(o+28,.15,4,1700);giggle(o+28.6,7,.22);mm(o+31,.16);giggle(o+32,5,.17)
HP(o,[(33.6,.45,90),(34.5,.45,90)]);buzz(o+33.3,2.2,.03,300);pop(o+35.6,.2,500);magic(o+36.6,.16);wow(o+36.9,.24);giggle(o+38.6,7,.2);fz(o+40.2,.11,3);mm(o+41.6,.16);mm(o+43.6,.13)
intro(214)
# reverb leve
n=int(.9*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*6)[:,None];ir/=np.sqrt((ir**2).sum(0))
def wet(b,w):return b+w*np.stack([fftconvolve(filt(b[:,c],hi=5500),ir[:,c])[:N] for c in(0,1)],1)
env=np.abs(fx).max(1);k=int(.12*SR);env=fftconvolve(env,np.ones(k)/k,'same');duck=1/(1+2.2*np.clip(env,0,.5))
wavfile.write('voz5.wav',SR,(np.clip(fx,-1,1)*30000).astype(np.int16));MU=wet(mus,.24)*duck[:,None]*.40;FX=wet(fx,.12)
h=SR//5;r=lambda x:np.sqrt((x[:N//h*h].mean(1).reshape(-1,h)**2).mean(1))+1e-6
v=r(FX)>.03;print('voz-musica dB (mediana):',np.median(20*np.log10(r(FX)[v]/r(MU)[v])).round(1))
m=MU+FX
f=np.ones(N);f[-int(2.5*SR):]=np.linspace(1,0,int(2.5*SR));m*=f[:,None]
m=np.tanh(m/np.percentile(np.abs(m),99.8)*.85)
wavfile.write('mix5.wav',SR,(m*30000).astype(np.int16));print('ok', 'uau mantidos:',len(_wl)-1)
