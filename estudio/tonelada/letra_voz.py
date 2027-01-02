# Versao CANTADA (Suno, exportada pelo Studio): monta musica.json com os tempos reais de cada palavra.
import json,re
LET=["Lá vem o braço mais|forte que há!","Leva patinhos|pra lá e pra cá!","Se um celeiro|começa a voar,","Tonelada|segura no braço!","Só no|BRAÇO!",
"Boca gigante|que quer me morder!","Mas Tonelada|não vai se esconder!","Faça careta|do jeito que der,","Tonelada|segura você!","Só no|BRAÇO!",
"Vem um robô|do tamanho do céu!","Mas Tonelada|nem tira o chapéu!","Pode cair|que ele vai segurar,","Tonelada|não deixa tombar!","Só no|BRAÇO!"]
n=lambda s:re.sub(r'[^\wÀ-ú]','',s).lower()
ch=[]
for w in json.load(open('alinhamento.json'))['words']:
    k=n(w['word'])
    for i,c in enumerate(k):ch.append((c,w['start_s']+(w['end_s']-w['start_s'])*i/len(k),w['end_s']))
i=0;L=[]
for l in LET:
    rows=[]
    for r in l.split('|'):
        row=[]
        for w in r.split(' '):
            k=n(w);assert ''.join(c for c,_,_ in ch[i:i+len(k)])==k,(w,ch[i:i+len(k)])
            row.append([w,ch[i][1]]);e=ch[i+len(k)-1][2];i+=len(k)
        rows.append(row)
    L.append(dict(t0=rows[0][0][1],t1=e+.35,rows=rows,**({'tag':1} if 'BRAÇO' in l else {})))
for a,b in zip(L,L[1:]):a['t1']=min(a['t1'],b['t0']-.02)
assert i==len(ch)
json.dump(dict(linhas=L,fim=37.75,dur=42.2,B=1),open('musica.json','w'),ensure_ascii=False)
