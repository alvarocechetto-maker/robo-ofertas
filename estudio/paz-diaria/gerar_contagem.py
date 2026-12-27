#!/usr/bin/env python3
"""Paz Diária - cards de 12 s com "DIA 01 DE 365" (2027) e especiais animados de Natal e Ano Novo.
Uso: python3 gerar_contagem.py conteudo-2027-01.psv saida [AAAA-MM-DD ...]
YT=1 na frente do comando = versão do YouTube, com o botão de inscrição no lugar do "Siga"; sem YT = TikTok.
Linhas: data|passagem|gancho|texto"""
import sys,os,datetime,math,random,subprocess,tempfile
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(A,'base'))
sys.path.insert(0,os.path.dirname(A))
import gerar_paz_diaria as g
import botao_inscricao as B
YT=os.environ.get('YT')=='1'
import numpy as np,cv2
from PIL import Image,ImageDraw
W,H,DUR,FPS,CTA=1080,1920,12,30,8.3
CX=W//2-20
MUS=os.path.join(A,'base','musica_paz.mp3')
def camadas(dt,ref,txt,esp):
    f=g.fonte(54);L=g.quebrar(ImageDraw.Draw(Image.new('RGB',(9,9))),txt,f,760)
    alto=230+120+130+len(L)*82+60+50+78+60+40
    t=min(340 if dt.year==2026 else 250,1470-alto)
    base=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(base)
    cor=lambda c:c+(255,)
    if dt.year==2027:
        n=dt.timetuple().tm_yday
        g.centralizado(d,f'DIA {n:02d} DE 365',g.fonte(58,sans=True),CX,t+30,cor(g.GOLD_TOP),espaco=8)
        g.centralizado(d,'FELIZ ANO NOVO' if esp else dt.strftime('%d/%m/%Y'),g.fonte(34 if esp else 28,sans=True),CX,t+122,cor(g.TEXTO if esp else g.MUTED),espaco=8)
    else:
        g.centralizado(d,'FELIZ NATAL',g.fonte(58,sans=True),CX,t+30,cor(g.GOLD_TOP),espaco=12)
        g.centralizado(d,dt.strftime('%d/%m/%Y'),g.fonte(28,sans=True),CX,t+122,cor(g.MUTED),espaco=8)
    y=t+210
    g.centralizado(d,ref,g.fonte(84),CX,y,cor(g.GOLD));d.rectangle((CX-60,y+128,CX+60,y+131),fill=cor(g.GOLD))
    y+=190
    for l in L:g.centralizado(d,l,f,CX,y,cor(g.TEXTO));y+=82
    sol=y+60;s=Image.new('RGB',(W,H),g.BG);g.icone_sol(s,CX,sol,34)
    m=np.array(s).astype(int);al=((np.abs(m-np.array(g.BG)).sum(2)>12)*255).astype('uint8')
    s=s.convert('RGBA');s.putalpha(Image.fromarray(al));base.alpha_composite(s);d=ImageDraw.Draw(base)
    g.centralizado(d,'PAZ DIÁRIA',g.fonte(26,sans=True),CX,sol+50,cor(g.MUTED),espaco=10)
    c=Image.new('RGBA',(W,H),(0,0,0,0));k=ImageDraw.Draw(c);f1=g.fonte(36);c1=sol+128
    p,q='Comente o nome de ','quem precisa ler isso'
    if esp:p,q=('Deseje Feliz Natal ','a alguém nos comentários') if dt.year==2026 else ('Comente: ','dia 01, eu começo com Deus')
    lg=k.textlength(p,font=f1)+k.textlength(q,font=f1);x=CX-lg/2
    k.text((x,c1),p,font=f1,fill=cor(g.TEXTO));k.text((x+k.textlength(p,font=f1),c1),q,font=f1,fill=cor(g.GOLD))
    if not YT:g.centralizado(k,'Siga para receber a palavra de amanhã' if dt.year==2026 else 'Siga e caminhe os 365 dias com a gente',g.fonte(28,sans=True),CX,c1+60,cor(g.MUTED))
    assert c1+100<=1480,(ref,c1);assert t>=110,(ref,t)
    return base,c,c1+114
def estrela(im,x,y,r,a):
    """estrela de quatro pontas com brilho"""
    b=np.zeros((H//4,W//4,3),np.uint8);c=(int(x/4),int(y/4));col=(128*a,212*a,240*a)
    for dx,dy in((1,0),(0,1.5)):
        R=r/4
        pts=np.array([[c[0]-dx*R-dy*.0,c[1]-dy*R],[c[0]+(dy>0)*R*.07,c[1]-(dx>0)*R*.07],[c[0]+dx*R,c[1]+dy*R],[c[0]-(dy>0)*R*.07,c[1]+(dx>0)*R*.07]])
        cv2.fillConvexPoly(b,(pts*16).astype(np.int32),col,cv2.LINE_AA,4)
    gl=cv2.GaussianBlur(b,(0,0),5);gl=cv2.addWeighted(gl,1.6,cv2.GaussianBlur(b,(0,0),22),2.2,0)
    return cv2.add(im,cv2.resize(cv2.add(b,gl),(W,H),interpolation=cv2.INTER_CUBIC))
def fundo_especial(dt,i,P):
    t=i/FPS;im=np.full((H,W,3),8,np.uint8)
    if dt.year==2026:
        im=estrela(im,CX,190,76+6*math.sin(t*1.6),.85+.15*math.sin(t*2.1))
    else:
        # nascer do sol no rodapé, crescendo devagar
        b=np.zeros((H//8,W//8,3),np.uint8);r=int(40+14*t/DUR)
        cv2.circle(b,(CX//8,H//8+12),r,(40,120,185),-1,cv2.LINE_AA)
        im=cv2.add(im,cv2.resize(cv2.GaussianBlur(b,(0,0),16),(W,H),interpolation=cv2.INTER_CUBIC))
    pt=np.zeros_like(im)
    for x,y,v,r,f in P:
        yy=(y+(v if dt.year==2026 else -v)*t)%H;a=.5+.35*math.sin(t*f+x)
        cv2.circle(pt,(int((x+14*math.sin(t*.6+y))*8),int(yy*8)),int(r*8),(80*a,175*a,212*a),-1,cv2.LINE_AA,3)
    return cv2.add(im,pt)
def main():
    arq,saida,so=sys.argv[1],sys.argv[2],sys.argv[3:];os.makedirs(saida,exist_ok=True)
    for l in open(arq,encoding='utf-8'):
        if not l.strip():continue
        ds,ref,gan,txt=l.rstrip('\n').split('|')
        if so and ds not in so:continue
        dt=datetime.date.fromisoformat(ds);esp=ds in('2026-12-25','2027-01-01')
        base,cta,by=camadas(dt,ref,txt,esp);dst=os.path.join(saida,ds+'.mp4')
        off=(dt.toordinal()//7*16)%50
        au=['-ss',str(off),'-i',MUS];af='volume=1.1,afade=t=in:st=0:d=0.3,afade=t=out:st=10.5:d=1.5'
        enc=['-t',str(DUR),'-c:v','libx264','-pix_fmt','yuv420p','-r','30','-preset','medium','-crf','20','-c:a','aac','-b:a','160k','-movflags','+faststart',dst]
        with tempfile.TemporaryDirectory() as T:
            cta.save(T+'/c.png')
            if not esp:
                im=Image.new('RGB',(W,H),g.BG);im.paste(base,(0,0),base);im.save(T+'/b.png')
                ent=['-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/b.png']
            else:
                base.save(T+'/t.png');random.seed(7)
                P=[(random.uniform(0,W),random.uniform(0,H),random.uniform(12,40),random.uniform(1.2,3.2),random.uniform(.8,2.2)) for _ in range(70)]
                a=np.array(base);al=cv2.merge([a[...,3]]*3);rgb=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR);pre=cv2.multiply(rgb,al,scale=1/255);inv=255-al
                v=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','ultrafast','-crf','10',T+'/b.mp4'],stdin=subprocess.PIPE)
                for i in range(DUR*FPS):v.stdin.write(cv2.add(cv2.multiply(fundo_especial(dt,i,P),inv,scale=1/255),pre).tobytes())
                v.stdin.close();v.wait();ent=['-i',T+'/b.mp4']
            bot,ov=[],''
            if YT:
                B.video(T+'/bt.mov',440,DUR-CTA);q=B.quadro(0,440);bot=['-itsoffset',str(CTA),'-i',T+'/bt.mov']
                ov=f'[u];[u][3:v]overlay={round(CX-q.width/2)}:{round(by-q.height/2)}:eof_action=pass'
            subprocess.run(['ffmpeg','-v','error','-y',*ent,'-loop','1','-framerate','30','-t',str(DUR),'-i',T+'/c.png',*au,*bot,'-filter_complex',
              f'[1:v]format=rgba,fade=t=in:st={CTA}:d=0.7:alpha=1[c];[0:v][c]overlay=0:0{ov},fade=t=out:st={DUR-.8}:d=0.8,format=yuv420p[v];[2:a]{af}[a]','-map','[v]','-map','[a]',*enc],check=True)
        print(ds,ref,flush=True)
main()
