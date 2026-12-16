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
def whistle(m,d):d=max(.9,d*1.4);return .9*box(m-12,d)+.5*marimba(m-12,d)
def snap():t=tt(.06);return filt(rng.normal(size=len(t)),lo=1500,hi=4000)*np.exp(-t*80)*.6
_mar=marimba
