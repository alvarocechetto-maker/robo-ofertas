import math, cairo
W,H=1080,1920
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
BR=(1,1,1);AM=hx("FFC93C");ESC=hx("0A2E3D");VM=hx("F0524B");VD=hx("3CCB7F");AZ=hx("4FC3F7");AZ2=hx("1E88C7");CZ=hx("CFD8DC");CZ2=hx("90A4AE");CZ3=hx("546E7A");GR=hx("37474F");MR=hx("8D5A35");MR2=hx("5D3A20");PAR=hx("E9DCC3");TJ=hx("C8704A");RX=hx("D6409F")
def cor(c,k): c.set_source_rgba(*k) if len(k)==4 else c.set_source_rgb(*k)
def ease(t,a,b): 
    x=max(0,min(1,(t-a)/(b-a))); return x*x*(3-2*x)
V2={"on":False,"pill":None}  # visual 2 (01/01/2027): ligado pelo render.py; volume nos desenhos e etiquetas grandes por cima
def _tom(k,q): return tuple(max(0,min(1,v+(1-v)*q if q>0 else v*(1+q))) for v in k[:3])
def pinta(c,f=None,s=None,lw=6):
    if f and V2["on"] and (len(f)==3 or f[3]>.97):
        x1,y1,x2,y2=c.path_extents()
        if min(x2-x1,y2-y1)>34:  # luz de cima à esquerda, sombra embaixo à direita e um fio de brilho na borda
            g=cairo.LinearGradient(x1,y1,x1+(x2-x1)*.55,y2);g.add_color_stop_rgb(0,*_tom(f,.28));g.add_color_stop_rgb(.45,*f[:3]);g.add_color_stop_rgb(1,*_tom(f,-.24))
            P=c.copy_path();c.set_source(g);c.fill_preserve()
            c.save();c.clip();c.translate(lw*.9,lw*1.1);c.append_path(P);c.set_source_rgba(1,1,1,.34);c.set_line_width(lw*1.5);c.stroke();c.restore();c.append_path(P)
            if s: cor(c,s);c.set_line_width(lw);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
            c.new_path();return
    if f: cor(c,f); c.fill_preserve() if s else c.fill()
    if s: cor(c,s);c.set_line_width(lw);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
    c.new_path()
def rr(c,x,y,w,h,r,f=None,s=None,lw=6):
    r=min(r,w/2,h/2);c.new_path();P=math.pi;c.arc(x+w-r,y+r,r,-P/2,0);c.arc(x+w-r,y+h-r,r,0,P/2);c.arc(x+r,y+h-r,r,P/2,P);c.arc(x+r,y+r,r,P,1.5*P);c.close_path();pinta(c,f,s,lw)
def circ(c,x,y,r,f=None,s=None,lw=6): c.new_path();c.arc(x,y,max(r,.1),0,2*math.pi);pinta(c,f,s,lw)
def poli(c,p,f=None,s=None,lw=6):
    c.new_path();[c.line_to(*q) for q in p];c.close_path();pinta(c,f,s,lw)
def linha(c,p,k,lw=8,dash=None):
    c.new_path();c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_dash(dash or []);[c.line_to(*q) for q in p];cor(c,k);c.set_line_width(lw);c.stroke();c.set_dash([])
def seta(c,x1,y1,x2,y2,k=AM,lw=16):
    a=math.atan2(y2-y1,x2-x1);L=lw*2.6;linha(c,[(x1,y1),(x2-L*.7*math.cos(a),y2-L*.7*math.sin(a))],k,lw)
    poli(c,[(x2,y2)]+[(x2-L*math.cos(a+d),y2-L*math.sin(a+d)) for d in(.55,-.55)],k,k,4)
def gira(c,x,y,r,t,k=AM,lw=14,sent=-1):
    b=t*3*sent;c.new_path();c.set_line_cap(cairo.LINE_CAP_ROUND)
    (c.arc_negative if sent<0 else c.arc)(x,y,r,b,b+sent*4.2);cor(c,k);c.set_line_width(lw);c.stroke()
    e=b+sent*4.2;px,py=x+r*math.cos(e),y+r*math.sin(e);d=e+sent*math.pi/2
    poli(c,[(px+lw*2*math.cos(d),py+lw*2*math.sin(d)),(px+lw*1.5*math.cos(e),py+lw*1.5*math.sin(e)),(px-lw*1.5*math.cos(e),py-lw*1.5*math.sin(e))],k)
def fonte(c,s,f="Poppins ExtraBold"):
    c.select_font_face(f,0,1 if f=="Poppins" else 0);c.set_font_size(s)
def larg(c,s,z,f="Poppins ExtraBold"): fonte(c,z,f);return c.text_extents(s).x_advance
def txt(c,s,x,y,z,k=BR,al="l",f="Poppins ExtraBold"):
    w=larg(c,s,z,f);c.move_to(x-(w/2 if al=="c" else 0),y);cor(c,k);c.show_text(s);c.new_path()
def ajusta(c,s,z,m): return min(z,z*m/larg(c,s,z))
def quebra(c,s,z,m):
    L=[];cur=""
    for w in s.split():
        if cur and larg(c,cur+" "+w,z)>m: L.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    return L+[cur]
def pill(c,s,x,y,k=AM,tk=ESC,z=40):
    if V2["on"] and V2["pill"] is not None and y>=1230: V2["pill"].append((s,k,tk));return
    w=larg(c,s,z)+50;rr(c,x-w/2,y-z*.95,w,z*1.9,z,k);txt(c,s,x,y+z*.36,z,tk,"c")
def certo(c,x,y,r=70,p=1):
    if p<=0:return
    r*=p;circ(c,x,y,r,VD,BR,6);linha(c,[(x-r*.45,y+r*.02),(x-r*.1,y+r*.38),(x+r*.48,y-r*.35)],BR,r*.2)
def errado(c,x,y,r=70,p=1):
    if p<=0:return
    r*=p;circ(c,x,y,r,VM,BR,6);q=r*.36;linha(c,[(x-q,y-q),(x+q,y+q)],BR,r*.2);linha(c,[(x-q,y+q),(x+q,y-q)],BR,r*.2)
def gota(c,x,y,r,k=AZ):
    c.new_path();c.move_to(x,y-r*1.7);c.curve_to(x+r*.5,y-r*.8,x+r,y-r*.4,x+r,y);c.arc(x,y,r,0,math.pi);c.curve_to(x-r,y-r*.4,x-r*.5,y-r*.8,x,y-r*1.7);pinta(c,k)
def relogio(c,x,y,r,v):
    circ(c,x,y,r,BR,ESC,14)
    for i in range(12):
        a=i*math.pi/6;linha(c,[(x+r*.8*math.cos(a),y+r*.8*math.sin(a)),(x+r*.88*math.cos(a),y+r*.88*math.sin(a))],CZ3,8)
    a=v*2*math.pi-math.pi/2;c.new_path();c.move_to(x,y);c.arc(x,y,r*.72,-math.pi/2,a);c.close_path();pinta(c,(*AM,.6));linha(c,[(x,y),(x+r*.7*math.cos(a),y+r*.7*math.sin(a))],VM,14);circ(c,x,y,16,ESC)
def brilho(c,x,y,r,t):
    r*=.7+.3*math.sin(t*5+x);poli(c,[(x+(r if i%2==0 else r*.25)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.25)*math.sin(i*math.pi/4)) for i in range(8)],AM)
