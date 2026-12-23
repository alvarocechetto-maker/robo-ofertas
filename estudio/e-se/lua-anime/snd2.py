import numpy as np,wave
D=28.5;exec(open('snd.py').read().split('n=R.standard')[0].replace('sr*14','int(sr*28.5)'))
C=[0,1.9,4.35,7.4,8.52,10.2,11.62,13.65,15.27,16.75,19.5,24.55,25.53]
ip=lambda p,v:np.interp(t,p,v)
def nz(lo,hi):
    x=R.standard_normal(N);x=lp(x,hi)-(lp(x,lo) if lo else 0);return x/x.std()
o+=nz(250,900)*.03*ip([0,1.9,4.3,10,11.6,19.4,19.5,24.5,24.6,D],[.8,1.3,1.6,1.4,.4,.8,0,0,.8,1])
o+=nz(0,70)*.07*ip([0,4,7.4,10.1,10.3,13.6,15.2,16.8,19.4,19.5,24.5,25.6,D],[.5,1,1.7,1.5,.2,1,2,.5,.3,0,0,1,.6])
o+=nz(200,2600)*.10*ip([0,4.3,4.8,6.8,7.4,8.5,10.1,10.3,D],[0,0,.6,1.6,.7,.9,.9,0,0])
def U(l):return np.arange(int(l*sr))/sr
def boom(l=1.4,f=48):u=U(l);return np.sin(2*np.pi*(f*u+22*(1-np.exp(-u*18))/3))*np.exp(-u*3.6)
def hit(l=.5,d=16):u=U(l);return R.standard_normal(len(u))*np.exp(-u*d)
for a in (0.02,1.9,4.35,7.4,10.2,11.62,13.65):add(a,boom(),.5);add(a,lp(hit(),3500),.22)
add(15.27,boom(2.4,40),1.0);add(15.27,lp(hit(1.8,3),1800),.75);add(25.53,boom(1.2,44),.8)
for a in np.arange(13.8,15.2,.11):add(a+R.random()*.04,lp(hit(.08,60),5000),.10+.12*(a-13.8))
def riser(e,l=.8,v=.12):
    u=U(l);w=R.standard_normal(len(u));w-=lp(w,1200);add(e-l,w*(u/l)**3,v)
for e in(1.9,4.35,7.4,10.2,13.65,16.75,24.55):riser(e)
riser(15.27,1.4,.2)
def kick():u=U(.28);return np.sin(2*np.pi*(52*u+9*(1-np.exp(-u*35))))*np.exp(-u*12)
def hat():x=hit(.05,90);return x-lp(x,6000)
def snare():return lp(hit(.18,26),6000)
def saw(f,l):
    u=U(l);return sum(np.sin(2*np.pi*f*k*u)/k for k in range(1,7))*np.minimum(u/.006,1)*np.exp(-u*7)
bt=60/150
b=0;i=0
seq=[(0,4.35,.55),(4.35,10.2,1),(11.62,15.2,.8),(16.75,19.5,.75)]
ch={0:55,1:43.65,2:49,3:41.2}
for a,z,v in seq:
    x=a;i=0
    while x<z-.05:
        root=ch[int((x)/(bt*4))%4]*2
        add(x,saw(root*(1 if i%4<3 else 1.5),.2),.075*v)
        if i%2==0 and v>.6 or i%4==0:add(x,kick(),.42*v)
        if i%4==2 and v>.7:add(x,snare(),.16*v)
        add(x+bt/4,hat(),.10*v);x+=bt/2;i+=1
def pad(a,l,fs,v):
    u=U(l);e=np.minimum(u/.2,1)*np.minimum((l-u)/.3,1);add(a,sum(sum(np.sin(2*np.pi*f*d*k*u)/k**1.5 for k in(1,2,3,4,5)) for f in fs for d in(.996,1.004))*e/len(fs),v)
for a,l,f in((0,2,(110,130.8,164.8)),(1.9,2.6,(87.3,130.8,174.6,220)),(4.35,3.2,(98,146.8,196,233.1)),(7.4,2.9,(110,164.8,220,261.6)),(11.62,2.1,(87.3,130.8,174.6)),(13.65,1.7,(82.4,123.5,164.8,207.7)),(16.75,1.5,(130.8,196,261.6,329.6)),(18.1,1.5,(174.6,220,261.6,349.2)),(24.55,1.1,(110,164.8,220)),(25.53,2.9,(103.8,146.8,207.7))):pad(a,l,f,.05)
def pl(f,l=.35,d=11):u=U(l);return (np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u)+.15*np.sin(6*np.pi*f*u))*np.exp(-u*d)
mel=[523,659,784,659,698,880,784,0,587,698,880,698,784,659,523,0,523,659,784,1047];x=19.5;i=0
while x<24.4:
    m=mel[i%len(mel)]
    if m:add(x,pl(m),.10)
    add(x,pl((130.8,174.6,146.8,196,130.8)[(i//4)%5]*(1 if i%2==0 else 1.5),.25),.13);i+=1;x+=.25
for i,f in enumerate((1047,1319,1568,2093,2637)):add(16.95+i*.13,pl(f,1.6,3),.07)
def ding(a):
    for f in(1568,2093):add(a,pl(f,.8,6),.10)
ding(22.25);ding(27.35);u=U(.22);add(25.35,np.sin(2*np.pi*(500*u+1500*u*u)),.16)
o*=1/np.percentile(abs(o),99.7)
cues=[(.12,0),(2.15,1),(4.5,2),(7.6,3),(10.35,4),(13.85,5),(17.0,6),(19.75,7),(24.75,8),(26.4,9)]
V=np.zeros(N)
for a,k in cues:
    x=np.load(f'/home/claude/vz/l5_{k}.npy').astype(float);x-=lp(x,85);x/=np.sqrt((x[abs(x)>.02]**2).mean());x=np.tanh(x*.55)
    f=int(.008*sr);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(a*sr);V[i:i+len(x)]+=x[:N-i]
e=lp(abs(V),6);duck=1-.45*np.clip(e/.16,0,1)
m=V*.80+np.tanh(o*.8)*.75*duck
m*=np.clip((D-t)/.06,0,1);m*=.9/abs(m).max()
print('voz/fundo dB durante fala',20*np.log10((V*.8)[e>.15].std()/(np.tanh(o*.8)*.75*duck)[e>.15].std()))
w=wave.open('b.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m*32767).astype('<i2').tobytes())
