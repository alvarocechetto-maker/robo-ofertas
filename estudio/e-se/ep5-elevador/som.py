# monta voz sem pausas mortas + trilha e efeitos originais -> som.wav e linha.json
import json, subprocess, numpy as np, wave
SR=44100; fs=json.load(open('falas.json')); tp=json.load(open('tempos.json'))
def dec(i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz_{i}.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16)/32768
t=.04; ws=[]; seg=[]; blocks=[]
for i,p in enumerate(tp):
    a=dec(i); tk=fs[i].split(); assert len(tk)==len(p),(i,tk,p); ini=t
    g=[[0]]
    for k in range(1,len(p)):
        if p[k][0]-p[k-1][1]>.3: g.append([k])
        else: g[-1].append(k)
    for n,q in enumerate(g):
        s=max(0,p[q[0]][0]-.06); e=p[q[-1]][1]+.12
        x=a[int(s*SR):int(e*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f*3:]*=np.linspace(1,0,f*3)
        blocks.append((t,x))
        for k in q: ws.append([round(t+p[k][0]-s,3),round(t+p[k][1]-s,3),tk[k],i])
        t+=e-s+(.10 if n<len(g)-1 else 0)
    seg.append([round(ini,3),round(t,3)]); t+=.13
D=t+.45; N=int(D*SR); T=np.arange(N)/SR; V=np.zeros(N); M=np.zeros(N); rng=np.random.default_rng(5)
for s,x in blocks: V[int(s*SR):int(s*SR)+len(x)]+=x
json.dump(dict(dur=D,seg=seg,palavras=ws),open('linha.json','w'),ensure_ascii=False)
def w(i,txt): return next(q[0] for q in ws if q[3]==i and q[2].lower().startswith(txt))
def add(s,x,g=1):
    a=int(s*SR); x=x[:max(0,N-a)]; M[a:a+len(x)]+=g*x
def tt(d): return np.arange(int(d*SR))/SR
def hit(f=60,d=.5): q=tt(d); return np.sin(2*np.pi*(f*q+f*.9*(1-np.exp(-q*22))/22*2))*np.exp(-q*8)+.35*rng.normal(size=len(q))*np.exp(-q*38)
def beep(f,d=.13): q=tt(d); return np.sin(2*np.pi*f*q)*np.minimum(1,np.minimum(q/.008,(d-q)/.02))
def bell(f,d=1.1): q=tt(d); return sum(np.sin(2*np.pi*f*r*q)*a for r,a in((1,1),(2.76,.4),(5.4,.15)))*np.exp(-q*3.5)
def noise(d,k): x=np.convolve(rng.normal(size=int(d*SR)),np.ones(k)/k,'same'); return x/np.abs(x).max()
def whoosh(d=.35): x=noise(d,10); q=np.linspace(0,1,len(x)); return x*np.sin(np.pi*q)**2
def scr(d=.8): q=tt(d); return (np.sign(np.sin(2*np.pi*(950*q+60*np.sin(q*70))))*.25+noise(d,3)*.5)*np.exp(-q*3)
# drone de tensao ate o socorro, depois acorde claro
fim=seg[7][0]; e=np.clip(T/.2,0,1)*np.clip((fim-T)/.4,0,1)
M+=.085*e*(np.sin(2*np.pi*55*T)+.6*np.sin(2*np.pi*82.4*T+np.sin(T*2))+.35*np.sin(2*np.pi*110.6*T))
for k in np.arange(.3,fim,.5):   # pulso
    if not seg[2][0]+1<0: add(k,hit(48,.22),.16 if int(k*2)%2 else .28)
for k,n in enumerate(np.tile([220,261.6,329.6,261.6],40)):
    s=seg[2][0]+k*.25
    if s<fim: add(s,np.sin(2*np.pi*n*tt(.2))*np.exp(-tt(.2)*18),.07)
for s in np.arange(fim,D-.5,1.0):
    for k,f in enumerate((261.6,329.6,392,523.3)): add(s+k*.125,np.sin(2*np.pi*f*tt(.7))*np.exp(-tt(.7)*5),.08)
add(0,hit(50,.9),.8); add(0,scr(.5),.18)
add(seg[1][0],hit(42,.8),.9); add(w(1,'apaga'),hit(90,.2),.5); 
for q in(0,.22,.44): add(w(1,'porta')+q,hit(110,.2),.45)
for i,k in((2,'não'),(3,'também')): add(w(i,k),hit(70,.4),.8)
add(w(2,'cabine'),whoosh(.9),.25); add(seg[3][0],whoosh(1.2),.45); add(w(3,'freio'),scr(.8),.4); add(w(3,'freio')+.25,hit(45,.6),.8)
for q in np.arange(seg[4][0],seg[4][1]-.3,.62): add(q,hit(46,.25),.7); add(q+.18,hit(42,.25),.5)
add(w(4,'porta'),hit(38,1),1); add(w(5,'volta'),scr(1),.3); add(w(5,'volta'),hit(44,.7),.9)
add(w(6,'alarme'),bell(880),.2); add(w(6,'alarme')+.22,bell(880),.2); add(w(6,'interfone'),beep(620,.2),.15)
for k,f in(('um',700),('nove',850),('três',780)): add(w(6,k),beep(f),.2)
add(seg[8][0],bell(1046),.16); add(seg[8][0]+.16,bell(1318),.14)
add(D-.22,hit(50,.2),.6)
env=np.convolve(np.abs(V),np.ones(4000)/4000,'same'); M*=1-.45*np.clip(env/.06,0,1)
X=V/np.abs(V).max()*.85+M*.6; X=np.tanh(X*1.1); X/=np.abs(X).max()/.95
with wave.open('som.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((X*32767).astype(np.int16).tobytes())
print(D,seg)
