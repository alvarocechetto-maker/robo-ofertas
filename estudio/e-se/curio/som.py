import json,numpy as np,sys,wave
e=sys.argv[1];D0=f'/tmp/cv/{e}/';L=json.load(open(D0+'linha.json'));SR=44100;D=L['dur'];N=int(D*SR);S=L['seg'];P=L['palavras']
V=np.load(D0+'voz.npy')[:N];V=np.pad(V,(0,N-len(V)));M=np.zeros(N);X=np.zeros(N);rng=np.random.default_rng(4)
def w(i,t,n=0):
    q=[p[0] for p in P if p[3]==i and p[2].lower().startswith(t)];return q[n]
def add(B,s,x,g):
    a=int(s*SR)
    if a<0:x=x[-a:];a=0
    x=x[:max(0,N-a)];B[a:a+len(x)]+=g*x
u=lambda d:np.arange(int(d*SR))/SR
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def boom(f=48,d=.8):q=u(d);return np.sin(2*np.pi*(f*q+f*.05*(1-np.exp(-q*25))*4))*np.exp(-q*6)+.25*rng.normal(size=len(q))*np.exp(-q*45)
def whoosh(d=.4,k=9):x=lp(rng.normal(size=int(d*SR)),k);q=np.linspace(0,1,len(x));return x/abs(x).max()*np.sin(np.pi*q)**2
def pop(f=500,d=.12):q=u(d);return np.sin(2*np.pi*(f*q+f*2.5*q*q))*np.exp(-q*22)
def ding(f=1318,d=.9):q=u(d);return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*2.76*q))*np.exp(-q*5)
def stamp():return boom(70,.35)*.8+np.pad(rng.normal(size=1500)*np.linspace(1,0,1500)*.5,(0,int(.35*SR)-1500))
def queda(d=.7,a=1100,b=220):q=u(d);f=a*(b/a)**(q/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,(d-q)/.05)*np.minimum(1,q/.02)
def sobe(d=.6):return queda(d,260,1400)
def pluck(f,d=.32):q=u(d);return (np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)+.2*np.sin(6*np.pi*f*q))*np.exp(-q*11)*np.minimum(1,q/.004)
def tick():q=u(.04);return np.sin(2*np.pi*2100*q)*np.exp(-q*120)
def rosnado(d=1.):q=u(d);return np.sign(np.sin(2*np.pi*(58*q+3*np.sin(q*30))))*lp(rng.normal(size=len(q)),6)*3*np.sin(np.pi*q/d)
def bolh(n=7):
    o=np.zeros(int(.9*SR))
    for i in range(n):x=pop(380+rng.random()*500,.09);a=int(i*.1*SR);o[a:a+len(x)]+=x
    return o
def caixa():q=u(.6);return ding(1975,.6)+np.pad(ding(2637,.5),(int(.07*SR),0))[:0+len(q)] if 0 else ding(1975,.6)
# trilha: baixo + pizzicato cômico, 118 bpm; (ini,fim,modo,vol)
ET={'lua':lambda:[(0,S[1][0],'t',1),(S[1][0],S[4][0],'f',.9),(S[4][0],S[7][0],'t',.8),(S[8][0],S[9][0],'f',.6),(S[9][0],S[10][0],'t',1),(S[10][0],S[11][0],'c',.7),(S[11][0],w(12,'três'),'t',1.1),(S[13][0]+.5,D,'f',1)],
'centavo':lambda:[(0,S[2][0],'f',1),(S[2][0],S[6][0],'c',.9),(S[6][0],S[7][0],'t',1),(S[8][0],w(10,'passou'),'t',1.2),(w(10,'passou'),S[13][0],'f',1.2),(S[13][0],w(13,'golpe'),'t',.7),(S[14][0],D,'f',1)],
'mar':lambda:[(0,S[1][0],'t',1),(S[1][0],S[3][0],'f',.9),(S[3][0],S[5][0],'t',.7),(S[5][0],S[6][0],'c',.9),(w(6,'dentes'),S[7][0],'t',1.3),(S[7][0],S[9][0],'f',.7),(S[9][0],S[10][0],'t',.9),(S[10][0],S[11][0],'c',.9),(S[11][0],w(12,'sacola')-.3,'t',.7),(w(14,'pilha')-.2,D,'t',1.1)]}[e]()
b=60/118/2
CH={'f':([261.6,329.6,392,523.3],[65.4*2,87.3,98,65.4*2]),'t':([220,261.6,329.6,311.1],[55*2,55*2,51.9*2,58.3*2]),'c':([293.7,370,440,587.3],[73.4,98,110,73.4*2])}
for a,z,m,g in ET:
    mel,bx=CH[m];x=a;i=0
    while x<z-.05:
        r=bx[(i//8)%4];tr={'f':[1,1.335,1.5,1][(i//8)%4],'c':[1,1.335,1.5,1][(i//8)%4],'t':1}[m]
        if i%4==0:add(M,x,pluck(r,.45),.5*g);add(M,x,boom(52,.2),.28*g)
        if i%4==2:add(M,x,lp(rng.normal(size=3500),3)*np.exp(-np.arange(3500)/600),.16*g)
        if i%2==1 or m=='t':add(M,x,pluck(mel[[0,1,2,1,3,2,1,2][i%8]]*tr*(1 if m=='t' else 1),.3),.17*g)
        add(M,x,lp(rng.normal(size=1200),2)*np.exp(-np.arange(1200)/200),.05*g);x+=b;i+=1
# tensão grave
def dr(a,z,g,f=55):q=u(z-a);en=np.minimum(1,q/.3)*np.minimum(1,(z-a-q)/.2);add(M,a,(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.5*q+np.sin(q*2)))*en,g)
for i in range(1,len(S)):add(X,S[i][0]-.16,whoosh(.32),.28);add(X,S[i][0],pop(620),.12)
F=lambda i,t,x,g,n=0,dt=0:add(X,w(i,t,n)+dt,x,g)
bt=None
if e=='lua':
    dr(0,S[1][0],.10);add(X,0,boom(50),.8);add(X,.02,queda(.5,900,500),.10)
    F(1,'soltar',stamp(),.8);F(2,'ar',pop(300,.2),.4);F(3,'parab',ding(),.25);F(3,'parab',ding(1568),.2,dt=.1);F(3,'espaço',stamp(),.7);F(4,'quase',queda(.4,1200,300),.3);F(4,'quase',boom(),.8,dt=.36)
    F(5,'estação',whoosh(1.6,16),.6,dt=-.3);F(5,'você,',stamp(),.7);F(6,'caindo',stamp(),.5);F(6,'pend',stamp(),.6);dr(S[7][0],w(7,'abre'),.12,60);F(7,'cai',ding(1046,1.4),.22)
    F(8,'puxa',queda(.4,700,300),.18,dt=-.3);F(8,'joga',sobe(.4),.18,dt=-.3);F(8,'cancela',stamp(),.6);F(9,'inverte',whoosh(.7,14),.7,dt=-.2);F(9,'cai',sobe(.9),.25);F(10,'cadê',pop(420,.2),.4);dr(S[11][0],S[12][0],.12)
    F(11,'ela',whoosh(S[11][1]-w(11,'ela'),22)**1,.5);F(11,'cem',stamp(),.7)
    for t in('três','dois'):F(12,t,boom(60,.4),.8);F(12,t,ding(880,.4),.2)
    F(12,'um',boom(60,.4),.8,1);F(12,'um',ding(880,.4),.2,1);F(12,'pula',ding(1760,.5),.2);F(12,'pula',whoosh(.7,12),.8);add(X,S[13][0],queda(w(13,'volta')-S[13][0],1300,200),.25);F(13,'volta',boom(42,.9),1.1,dt=-.05);bt=w(13,'inscreve');add(X,D-.55,whoosh(.55,10),.6)
if e=='centavo':
    add(X,0,boom(50),.7);add(X,.02,ding(1568),.25)
    for k in range(5):F(1,'dobra',ding(900*1.19**k,.4),.16,dt=k*.42)
    F(1,'não',stamp(),.8);F(2,'não',whoosh(.4,6),.3);F(2,'bala',stamp(),.6);h=u(.18);ho=(np.sign(np.sin(2*np.pi*392*h))+np.sign(np.sin(2*np.pi*494*h)))*.3
    F(3,'quem',ho,.35,dt=.35);F(3,'quem',ho,.35,dt=.6);F(3,'quem',whoosh(1.4,18),.5,dt=.1);F(4,'cento',queda(.5,500,260),.18,dt=.4);F(5,'falta',boom(),.6,1 if len([p for p in P if p[3]==5 and p[2].lower().startswith('falta')])>1 else 0)
    F(6,'cinquenta',stamp(),.7);F(6,'cinquenta',ding(1975,.6),.18);dr(S[6][0],S[7][1],.12)
    for k in range(6):add(X,S[6][1]-.4+k*.35,tick(),.4)
    F(7,'não',boom(44,1.1),1.1)
    for i in(8,9,10):
        for k in range(int((S[i][1]-S[i][0])/.13)):add(X,S[i][0]+k*.13,lp(rng.normal(size=2600),2)*np.sin(np.pi*np.arange(2600)/2600),.07+.03*(i-8))
    F(10,'passou',boom(42,1.2),1.1)
    for k,f in enumerate((1046,1318,1568,2093)):F(10,'passou',ding(f,1.),.16,dt=k*.07)
    F(11,'mesmo',boom(),.5);F(11,'mesmo',ding(1318),.2,dt=.45);add(X,S[12][0],ding(1568,1.2),.18);F(12,'ganhou',stamp(),.6);F(13,'golpe',boom(38,1.),1.2,dt=-.02);bt=w(14,'inscreve')
    for k in range(3):add(X,w(14,'inscreve')+.1+k*1.3,ding(2093,.3),.08)
if e=='mar':
    dr(0,S[1][0],.13,49);add(X,0,rosnado(1.2),.22);add(X,0,boom(46),.8)
    for i in(1,2,3,7,9,11):add(X,S[i][0]+.1,bolh(),.12)
    F(1,'três',pop(500),.4)
    for k in range(3):F(1,'três',pop(600+150*k),.4,dt=.25+k*.22)
    F(2,'aperta',lp(rng.normal(size=16000),3)*(np.sin(np.arange(16000)*.02)>0)*np.linspace(1,0,16000),.22);F(2,'dobro',stamp(),.6);F(3,'acende',tick(),1.2);F(3,'acende',ding(1318,.5),.15);F(4,'primeira',queda(.5,500,150),.35)
    for k in range(7):add(X,S[5][0]+.2+k*.36,ding([1318,1568,1760,2093][k%4],.8),.07)
    dr(S[6][0],w(6,'dentes')-.12,.14,52);F(6,'dentes',boom(38,1.2),1.2,dt=-.12);F(6,'dentes',rosnado(1.),.4,dt=-.1);F(6,'dentes',queda(.6,1500,700),.14,dt=-.1)
    F(7,'chão',boom(50),.7);F(7,'chão',ding(),.2);F(7,'não',queda(.5,500,220),.25);F(7,'profundidade',stamp(),.6);F(8,'fossa',stamp(),.5);add(X,S[8][1]-.5,queda(.6,900,150),.3)
    dr(S[9][0],S[9][1],.12,46);F(9,'só',queda(.5,500,150),.35);F(10,'um',sobe(.4),.18);F(10,'mais',stamp(),.5);F(10,'mais',ding(1568),.15);add(X,S[11][0]+.75,boom(40,1),.9);dr(S[11][0],w(12,'sacola')-.3,.12,44)
    F(12,'sacola',ding(523,1.6),.16);F(13,'apaga',queda(.35,700,80),.4,dt=.05);F(13,'apaga',tick(),1,dt=.1);dr(w(13,'apaga')+.2,w(14,'pilha')-.3,.06,41);F(14,'pilha',tick(),1.3,dt=-.28);F(14,'pilha',boom(40,1),1.1,dt=-.24);F(14,'pilha',rosnado(D-w(14,'pilha')+.2),.12,dt=-.2);bt=w(14,'inscreve')
add(X,bt+1.15,tick(),.9);add(X,bt+1.15,pop(700),.3)
for f in(1568,2093):add(X,bt+1.8,ding(f,.7),.13)
en=lp(np.abs(V),3500);k=np.clip(en/.05,0,1)
Y=V/np.percentile(abs(V),99.9)*.85+M*.42*(1-.55*k)+X*.55*(1-.3*k);Y=np.tanh(Y*1.05);Y/=abs(Y).max()/.95
f=int(.03*SR);Y[-f:]*=np.linspace(1,0,f)
with wave.open(D0+'som.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((Y*32767).astype(np.int16).tobytes())
json.dump(bt,open(D0+'botao.json','w'));print(e,round(D,1),'botao',bt)
