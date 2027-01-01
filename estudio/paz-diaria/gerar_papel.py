#!/usr/bin/env python3
"""Paz Diária - TESTE "papel claro": versículo literal com marca-texto, 12 s, tudo no 1º quadro.
Uso: python3 gerar_papel.py conteudo-papel.psv saida [AAAA-MM-DD ...]
Linhas: data|passagem|versículo literal (ACF)|aplicação|trecho da aplicação sublinhado
TT=1: versão TikTok (sem o botão do YouTube; "Siga @paz_diaria01" no lugar, e tudo acima da legenda do TikTok)."""
import sys,os,datetime,random,subprocess,tempfile
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageChops,ImageFilter
A=os.path.dirname(os.path.abspath(__file__))
W,H,DUR,CTA=1080,1920,12,8.3
TT=os.environ.get('TT')=='1'   # versão TikTok (dono, 28/12/2026)
X0,LARG=96,800   # margem direita livre para os botões do Shorts
sys.path.insert(0,os.path.dirname(A));import botao_inscricao as B  # botão padrão do YouTube (dono, 27/12/2026)
MUS=os.path.join(A,'base','musica_paz.mp3')
TINTA,SUAVE,CANETA,MARCA=(28,24,20),(120,104,84),(190,38,38),(255,232,74)
def F(t,p=400,it=False):
    f=ImageFont.truetype(os.path.join(A,'base','fonte.ttf'),t)
    try:f.set_variation_by_axes([p])
    except Exception:pass
    return f
def quebrar(d,t,f,l):
    r,a=[],''
    for p in t.split():
        if d.textlength((a+' '+p).strip(),font=f)<=l:a=(a+' '+p).strip()
        else:r.append(a);a=p
    return r+[a]
def papel(seed):
    r=np.random.default_rng(seed)
    b=np.full((H,W,3),(250,244,230),np.float32)
    for s,k in((1,6),(3,5),(60,7)):
        n=r.standard_normal((H//s+2,W//s+2)).astype(np.float32)
        n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
        if s==1:n=cv2.GaussianBlur(n,(0,0),.8)*2
        b+=(n*k*.16)[...,None]
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    v=((x/W-.5)**2*1.1+(y/H-.5)**2*1.1);b*=(1-.24*v)[...,None]
    return Image.fromarray(np.clip(b,0,255).astype('uint8'))
def marcar(im,x,y,w,h,rng):
    """faixa de marca-texto, multiplicada sobre o papel"""
    m=Image.new('RGB',im.size,(255,255,255));d=ImageDraw.Draw(m);n=14
    top=[(x-14+(w+28)*i/n,y+rng.uniform(-3,3)) for i in range(n+1)]
    bot=[(x-10+(w+24)*i/n,y+h+rng.uniform(-3,3)) for i in range(n,-1,-1)]
    d.polygon(top+bot,fill=MARCA)
    return ImageChops.multiply(im,m.filter(ImageFilter.GaussianBlur(1.2)))
def espacado(d,t,f,x,y,c,e):
    for ch in t:d.text((x,y),ch,font=f,fill=c);x+=d.textlength(ch,font=f)+e
def card(ds,ref,ver,apl,sub):
    dt=datetime.date.fromisoformat(ds);rng=random.Random(ds)
    im=papel(dt.toordinal());d=ImageDraw.Draw(im)
    ver='“'+ver+'”';tv=74
    while True:
        fv=F(tv,700);LV=quebrar(d,ver,fv,LARG);ev=int(tv*1.36)
        fa=F(48,500);LA=quebrar(d,apl,fa,LARG);ea=68
        if TT:
            if 190+62+148+len(LV)*ev+46+len(LA)*ea+40+64+132<=1470:break
        elif len(LV)*ev<=600:break
        tv-=2
    alto=70+130+len(LV)*ev+50+len(LA)*ea+70+240
    y=max(190,int(200+((1420 if TT else 1500)-200-alto)/2));topo=y
    cab=f'DIA {dt.timetuple().tm_yday:02d} DE 365' if dt.year==2027 else dt.strftime('%d/%m/%Y')
    espacado(d,cab,F(40 if dt.year==2027 else 32,700),X0,y-(8 if dt.year==2027 else 0),(176,120,20) if dt.year==2027 else SUAVE,5);y+=62
    d.text((X0,y),ref,font=F(92,700),fill=TINTA);y+=148
    for l in LV:
        w=d.textlength(l,font=fv);im=marcar(im,X0,y+int(tv*.16),w,int(tv*1.12),rng);d=ImageDraw.Draw(im);y+=ev
    y-=len(LV)*ev
    for l in LV:d.text((X0,y),l,font=fv,fill=TINTA);y+=ev
    y+=46
    # sublinhado de caneta: o trecho pode atravessar linhas
    pos=apl.index(sub);fim=pos+len(sub);c=0
    for l in LA:
        a,b=max(pos,c)-c,min(fim,c+len(l))-c
        if b>a and l[a:b].strip():
            xa=X0+d.textlength(l[:a],font=fa);xb=X0+d.textlength(l[:b],font=fa)
            d.line([(xa+(xb-xa)*i/8,y+62+rng.uniform(-2,2)) for i in range(9)],fill=CANETA,width=5,joint='curve')
        d.text((X0,y),l,font=fa,fill=TINTA);y+=ea;c+=len(l)+1
    y+=40;r=20
    d.pieslice((X0,y+2,X0+2*r,y+2+2*r),180,360,fill=(200,150,40));d.line((X0-6,y+2+r,X0+2*r+6,y+2+r),fill=(200,150,40),width=3)
    espacado(d,'PAZ DIÁRIA',F(28,600),X0+2*r+22,y-2,SUAVE,6)
    k=Image.new('RGBA',(W,H),(0,0,0,0));q=ImageDraw.Draw(k);y+=64
    by=y+44
    if TT:
        q.text((X0,y+10),'Siga @paz_diaria01',font=F(52,700),fill=CANETA+(255,))
        q.text((X0,y+82),'e receba a palavra de amanhã',font=F(40,700),fill=TINTA+(255,))
        assert y+132<=1480,(ds,y)
    else:
        q.text((X0,y+122),'Não perca a palavra de amanhã',font=F(40,700),fill=TINTA+(255,))
    assert y+172<=1560,(ds,y);print(ds,'topo',topo,'fim',y+172,'fonte',tv,flush=True)
    return im,k,by
def main():
    arq,saida,so=sys.argv[1],sys.argv[2],sys.argv[3:];os.makedirs(saida,exist_ok=True)
    for l in open(arq,encoding='utf-8'):
        if not l.strip():continue
        p=l.rstrip('\n').split('|')
        if so and p[0] not in so:continue
        im,k,by=card(*p);dst=os.path.join(saida,p[0]+'.mp4')
        off=(datetime.date.fromisoformat(p[0]).toordinal()//7*16)%50
        with tempfile.TemporaryDirectory() as T:
            im.save(T+'/b.png');k.save(T+'/c.png')
            if TT:
                subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/b.png','-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/c.png','-ss',str(off),'-i',MUS,'-filter_complex',
                 f'[1:v]format=rgba,fade=t=in:st={CTA}:d=0.7:alpha=1[c];[0:v][c]overlay=0:0,format=yuv420p[v];[2:a]volume=1.1,afade=t=in:st=0:d=0.3,afade=t=out:st=10.5:d=1.5[a]','-map','[v]','-map','[a]','-t',str(DUR),'-c:v','libx264','-preset','medium','-tune','stillimage','-crf','19','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',dst],check=True)
                continue
            LB=460;B.video(T+'/b.mov',LB,DUR-CTA)
            bq=B.quadro(0,LB);bx,yy=round(X0+LB/2-bq.width/2),round(by-bq.height/2)
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/b.png','-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/c.png','-ss',str(off),'-i',MUS,'-itsoffset',str(CTA),'-i',T+'/b.mov','-filter_complex',
             f'[1:v]format=rgba,fade=t=in:st={CTA}:d=0.7:alpha=1[c];[0:v][c]overlay=0:0[u];[u][3:v]overlay={bx}:{yy}:eof_action=pass,format=yuv420p[v];[2:a]volume=1.1,afade=t=in:st=0:d=0.3,afade=t=out:st=10.5:d=1.5[a]','-map','[v]','-map','[a]','-t',str(DUR),'-c:v','libx264','-preset','medium','-tune','stillimage','-crf','19','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',dst],check=True)
main()
