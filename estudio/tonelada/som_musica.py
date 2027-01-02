import os,json
M=json.load(open('musica.json'));os.environ['DUR']=str(M['dur'])
from somkit import *
import somkit
o=somkit.o;B=M['B'];E=B/3;FIM=M['fim']
def assobio(t,m,l,v=.11):
    d=tt(l);f=hz(m)*(1+.006*np.sin(2*np.pi*5.5*d)*np.minimum(1,d*5)-.03*np.exp(-d*60));p=2*np.pi*np.cumsum(f)/R
    add(t,ease(np.sin(p)+.18*np.sin(2*p)+.05*np.sin(3*p)+.02*flt(nz(l)[:len(d)],3000,'high'),.018,.05),v)
def sanfona(t,ms,l,v=.03):
    d=tt(l);x=sum(np.sin(2*np.pi*hz(m)*k*d*a)/k for m in ms for k in range(1,7) for a in(1,1.004));add(t,ease(flt(x,2200),.015,.04),v)
def palma(t,v=.16):
    for dt in(0,.011,.022):q=tt(.09);add(t+dt,flt(flt(nz(.09),900,'high'),3800)*np.exp(-q*55),v)
K=72
# melodia
for t,m,l in M['notas']:
    assobio(t,K+m,l*.95,.12);pluck(t,K+m,.17,.45,2)
# base 6/8: bum-tcha-tcha
AC={'C':(36,[60,64,67]),'G':(31,[59,62,67])}
def base(t0,ch,tom,n,cheio=True):
    b,c=AC[ch]
    for i in range(n):
        t=t0+i*B;bass(t,b+tom+(7 if i%2 and ch=='C' else 0)+(0 if i%2==0 or ch=='C' else 7),.2,.26);kick(t,.42)
        for k in(1,2):sanfona(t+k*E,[x+tom for x in c],E*.7,.022 if k==1 else .03)
        hat(t+E,.03);hat(t+2*E,.06)
        if i%2:palma(t) if cheio else None;snare(t,.08)
beat=2
fan(0,0)
for v in range(3):
    tom=2 if v==2 else 0
    for ln,chs in enumerate(['CCCC','GGGG','CCCC','GGCC']):
        for i,ch in enumerate(chs):base((beat+i)*B,ch,tom,1)
        if v and ln>1: # segunda voz
            pass
        beat+=4
    # Só no BRAÇO!
    t=beat*B;kick(t,.8);brass(t,48+tom,.3,.08);brass(t,55+tom,.3,.07)
    kick(t+B,1.);boom(t+B,.8);snare(t+B,.25)
    for m in(48,55,60,64):brass(t+B,m+tom,.5,.07)
    beat+=2
# segunda voz (terca acima/abaixo) nas estrofes 2 e 3
for t,m,l in M['notas']:
    if t>20*B-.01:
        g3={0:-5,2:-3,4:0,7:4,-1:-5,-3:-7,-5:-10,12:7}
        tom=2 if t>=38*B-.01 else 0;k=m-tom
        if k in g3:pluck(t,K+g3[k]+tom,.07,.4,2)
# efeitos
for i in range(4):quack((6+i)*B+2*E,1.+.1*(i%3))
sweep(9.6*B,.5,200,1800,.16);sweep(19.6*B,.4,300,2600,.2);splash(20*B,.2);chomp(24*B,.3);sweep(31.6*B,.4,300,2600,.18)
sweep(37.6*B,.4,300,2600,.2);boom(44*B,.25);boom(50*B-.0,.3);sweep(FIM-.25,.4,400,3200,.25)
# final
t=FIM
for i in range(4):
    ch='CGCC'[i];base(t+i*B,ch,0,1)
for i,(m,d) in enumerate([(7,1),(7,1),(4,1),(0,1),(2,1),(4,1),(2,1),(-1,1),(-5,1),(0,3)]):
    assobio(t+i*E,K+m,E*d*.95,.1);pluck(t+i*E,K+m,.15,.4,2)
pluck(t+1.15+.45,91,.2,.7);pluck(t+1.8+.45,96,.16,.8)   # clique e sininho
T=t+4*B;kick(T,.8);boom(T,.5)
for m in(48,55,60,64,72):brass(T,m,.25,.05)
T=t+5*B;kick(T,.8);snare(T,.2)
for m in(48,55,60,64,72):brass(T,m,.6,.055)
twink(T)
o[:]=np.tanh(o*1.15);o*=.9/abs(o).max();o[-3000:]*=np.linspace(1,0,3000)
wavfile.write('musica.wav',R,(o*32767).astype(np.int16))
