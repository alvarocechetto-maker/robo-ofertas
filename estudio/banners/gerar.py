"""Botão de inscrição nas cores do YouTube em cima dos banners atuais (dono, 27/12/2026)."""
import sys,math
sys.path.insert(0,'estudio')  # registro de como foram feitos; lê <canal>.png (banner antigo) da pasta atual
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import botao_inscricao as B
import quiz_escolha as Q
S=3; X,Y=507,508   # canto da área que aparece em qualquer aparelho (1546 x 423)
M=str(B.FONTE)
def F(t,w=b'ExtraBold'):
    f=ImageFont.truetype(M,t); f.set_variation_by_name(w); return f
def botao(texto, alt, borda=None):
    """pílula vermelha: sininho, texto e seta para baixo (aponta para o botão de verdade do YouTube)"""
    h=alt*S; f=F(int(h*.42)); d0=ImageDraw.Draw(Image.new('L',(9,9)))
    tw=d0.textlength(texto,font=f); sino=h*.62; seta=h*.34; g=h*.13; pad=h*.36
    w=int(pad+sino+g+tw+g*1.5+seta+pad); m=int(h*.35)
    im=Image.new('RGBA',(w+2*m,h+2*m),(0,0,0,0))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((m,m+h*.07,m+w,m+h*1.07),h/2,fill=(0,0,0,150))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(h*.07))); d=ImageDraw.Draw(im)
    if borda: e=h*.075; d.rounded_rectangle((m-e,m-e,m+w+e,m+h+e*2),h/2+e,fill=borda)
    d.rounded_rectangle((m,m,m+w,m+h),h/2,fill=(255,0,0,255))
    s=B._sino((255,255,255),0); s=s.resize((int(sino),int(sino)),Image.LANCZOS)
    x=m+pad; im.alpha_composite(s,(int(x),int(m+h/2-sino/2))); x+=sino+g
    d.text((x,m+h/2),texto,font=f,fill='white',anchor='lm'); x+=tw+g*1.5
    cx=x+seta/2; cy=m+h/2; e=int(h*.075); a=seta*.62
    d.line((cx,cy-a,cx,cy+a*.85),fill='white',width=e)
    d.line((cx-seta/2,cy+a*.1,cx,cy+a*.85,cx+seta/2,cy+a*.1),fill='white',width=e,joint='curve')
    return im.resize((im.width//S,im.height//S),Image.LANCZOS)
def por(im,b,cx,cy): im.paste(b,(round(cx-b.width/2),round(cy-b.height/2)),b)
def limpar(im,x0,y0,x1,y1,modo,lim=26):
    """apaga letras: máscara do que difere do fundo e reconstrução"""
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR); r=a[y0:y1,x0:x1]
    dif=r[...,2].astype(int)>lim+cv2.erode(r[...,2],np.ones((41,41))).astype(int)  # letras claras
    m=np.zeros(a.shape[:2],np.uint8); m[y0:y1,x0:x1]=dif*255; m=cv2.dilate(m,np.ones((13,13)))
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a,m,9,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB))
def base_refugio(im):
    """mesmo fundo (brilho dourado e montanhas azuis), refeito limpo; título e cruz vêm do banner atual"""
    a=np.array(im).astype(np.float64); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float64)
    am=np.zeros((H,W),bool); am[0:760:7,0:W:7]=True; am[500:860,X+80:X+1470]=False
    P,Q_=a[am],(xx[am],yy[am]); best=None
    for cy in range(420,760,20):
        for sx in range(300,1000,50):
            for k in (1,1.3):
                g=np.exp(-((Q_[0]-1280)**2+((Q_[1]-cy)*k)**2)/(2*sx*sx)); A=np.c_[np.ones(len(g)),g]
                c,res,_,_=np.linalg.lstsq(A,P,rcond=None); e=((A@c-P)**2).mean()
                if best is None or e<best[0]: best=(e,cy,sx,k,c)
    e,cy,sx,k,c=best; print('fundo: erro medio',round(e**.5,2),cy,sx,k)
    g=np.exp(-((xx-1280)**2+((yy-cy)*k)**2)/(2*sx*sx)); f=c[0]+g[...,None]*(c[1])
    f+=np.random.default_rng(3).uniform(-.8,.8,(H,W,1))
    x=np.arange(W)
    for cor,y0,amp,T,fa in (((22,36,58),965,42,1900,.2),((17,30,48),1035,36,1500,2.2),((12,22,38),1110,40,2100,4.1)):
        al=np.clip(yy-(y0+amp*np.sin(2*np.pi*x/T+fa))+.5,0,1)[...,None]; f=f*(1-al)+np.array(cor)*al
    base=f.copy()
    for (x0,y0,x1,y1),cor in (((X+100,Y+140,X+1450,Y+285),(245,238,226)),((X+700,Y+10,X+850,Y+135),None)):
        r=a[y0:y1,x0:x1]; b=base[y0:y1,x0:x1]; cc=np.array(cor if cor else np.percentile(r.reshape(-1,3),99,axis=0),float)
        al=np.clip((r[...,0]-b[...,0]-12)/(cc[0]-b[...,0]-18),0,1)[...,None]; f[y0:y1,x0:x1]=b*(1-al)+cc*al
    return Image.fromarray(np.clip(f,0,255).astype('uint8'))
def tampar(im,x0,y0,x1,y1):
    """fundo quase liso: interpola na vertical entre as bordas"""
    a=np.array(im).astype(float); t=np.linspace(0,1,y1-y0)[:,None,None]
    a[y0:y1,x0:x1]=a[y0-2,x0:x1][None]*(1-t)+a[y1+2,x0:x1][None]*t
    a[y0:y1,x0:x1]+=np.random.default_rng(1).normal(0,.7,(y1-y0,x1-x0,1))
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def L(n):
    im=Image.open(n+'.png').convert('RGB'); return im if im.width==2560 else im.resize((2560,1440),Image.LANCZOS)
PT,EN='INSCREVA-SE','SUBSCRIBE'
R={}
im=tampar(L('curiosidades'),X+945,Y+302,X+1385,Y+412); b=botao(PT,88); por(im,b,X+1366-(b.width-2*int(88*.35))/2,Y+357); R['curiosidades']=im
im=tampar(L('puramente'),X+600,Y+346,X+945,Y+432); por(im,botao(PT,68),1280,Y+385); R['puramente']=im
im=L('refugio'); im=base_refugio(im); d=ImageDraw.Draw(im); d.text((1280,Y+318),'Quiz bíblico novo todo dia, às 19h',font=F(44,b'Medium'),fill=(214,176,104),anchor='mm'); por(im,botao(PT,64),1280,Y+388); R['refugio']=im
im=L('quiz'); fz=Q.fundo((124,77,255)).resize((2560,1440),Image.LANCZOS); bx=(X+525,Y+282,X+1325,Y+400); im.paste(fz.crop(bx),bx[:2])
s=Q.letreiro([('ESCOLHA 1, 2 OU 3!','white')],560,76); im.paste(s,(X+505,Y+290),s); b=botao(PT,72); por(im,b,X+1290,Y+344); R['quiz-geleia']=im
im=tampar(L('manual'),X+570,Y+325,X+975,Y+425); por(im,botao(PT,82),1280,Y+376)
R['manual']=im
im=L('tonelada'); b=botao(PT,86,(26,28,44,255)); por(im,b,X+1054,Y+364); R['tonelada']=im
im=L('pipo'); b=botao(PT,72); por(im,b,X+481+(b.width-2*int(72*.35))/2,Y+381); R['pipo']=im
im=L('midnight'); por(im,botao(EN,76),1280,Y+384); R['midnight-blues']=im
for k,v in R.items(): v.save('novo_'+k+'.png')
def paz():
    W,H=2560,1440; yy,xx=np.mgrid[0:H,0:W].astype(np.float64)
    g=np.exp(-(((xx-1280)/900)**2+((yy-720)/420)**2)); f=np.array([8,8,8.])+g[...,None]*np.array([16,12,4.])+np.random.default_rng(2).uniform(-.7,.7,(H,W,1))
    im=Image.fromarray(np.clip(f,0,255).astype('uint8')).convert('RGBA')
    k=2; w=Image.new('RGBA',(420*k,300*k),(0,0,0,0)); d=ImageDraw.Draw(w)
    gr=np.linspace(0,1,150*k)[:,None]*np.array([[184-240,134-208,34-122]])+np.array([[240,208,122]]); sol=Image.fromarray(np.repeat(gr[:,None],300*k,1).astype('uint8'))
    m=Image.new('L',sol.size,0); ImageDraw.Draw(m).ellipse((0,0,300*k-1,300*k-1),fill=255); w.paste(sol,(60*k,0),m)
    d.rectangle((0,150*k,420*k,155*k),fill=(214,170,70,255))
    for i,(l,a) in enumerate(((280,150),(180,105),(90,60))): d.rectangle(((210-l/2)*k,(180+i*28)*k,(210+l/2)*k,(184+i*28)*k),fill=(214,170,70,a))
    w=w.resize((370,264),Image.LANCZOS); im.alpha_composite(w,(X+90,Y+85)); d=ImageDraw.Draw(im)
    def esp(t,f,x,y,c,e):
        for ch in t: d.text((x,y),ch,font=f,fill=c,anchor='ls'); x+=d.textlength(ch,font=f)+e
        return x
    esp('PAZ DIÁRIA',F(104,b'Light'),X+560,Y+185,(245,238,222),16)
    esp('Uma palavra de Deus para cada manhã, às 6h',F(33,b'Medium'),X+566,Y+248,(200,168,96),1.2)
    b=botao(PT,86); im=im.convert('RGB'); por(im,b,X+562+(b.width-2*int(86*.35))/2,Y+340); return im
paz().save('novo_paz-diaria.png')
