# Musica do Tonelada: melodia tradicional "Here We Go Round the Mulberry Bush" (dominio publico, impressa em 1842), letra nossa.
import json
B=.58; E=B/3
do,re,mi,sol,si_,la_,sol_=0,2,4,7,-1,-3,-5
e,q,qq=1,2,3
L1=[(do,e)]*3+[(do,e),(re,e),(mi,e),(sol,e),(sol,e),(mi,e),(do,qq)]
L2=[(re,e)]*4+[(do,e),(si_,e),(sol_,e),(la_,e),(si_,e),(sol_,qq)]
def L4(fem):return [(re,q),(re,e),(sol_,e),(la_,e),(si_,e),(do,e),(do,e),(do,e)]+([(do,q),(do,e)] if fem else [(do,qq)])
V=[(["Lá vem o bra-ço mais|for-te que há!","Le-va pa-ti-nhos|pra lá e pra cá!","Se um ce-lei-ro|co-me-ça_a vo-ar,","To-ne-la-da|se-gu-ra no bra-ço!"],True,0),
   (["Bo-ca gi-gan-te|que quer me mor-der!","Mas To-ne-la-da|não vai se_es-con-der!","Fa-ça ca-re-ta|do jei-to que der,","To-ne-la-da|se-gu-ra vo-cê!"],False,0),
   (["Vem um ro-bô|do ta-ma-nho do céu!","Mas To-ne-la-da|nem ti-ra_o cha-péu!","Po-de ca-ir|que_e-le vai se-gu-rar,","To-ne-la-da|não dei-xa tom-bar!"],False,2)]
linhas=[];notas=[];bt=2
def linha(txt,mel,t,tom):
    ws=[];k=0;rows=txt.split('|');out=[]
    for r in rows:
        row=[]
        for w in r.split(' '):
            s=w.split('-');row.append([w.replace('-','').replace('_',' '),t+sum(d for _,d in mel[:k])*E]);k+=len(s)
        out.append(row)
    assert k==len(mel),(txt,k,len(mel))
    x=t
    for m,d in mel:notas.append([round(x,4),m+tom,d*E]);x+=d*E
    linhas.append(dict(t0=t,t1=x,rows=out))
for ls,fem,tom in V:
    for i,l in enumerate(ls):linha(l,[L1,L2,L1,L4(fem)][i],bt*B,tom);bt+=4
    linha("Só no|BRA-ÇO!",[(sol,q),(sol,e),(do+12,q),(do+12,e)],bt*B,tom);linhas[-1]['tag']=1;bt+=2
FIM=bt*B;DUR=(bt+6.4)*B
json.dump(dict(linhas=linhas,notas=notas,fim=FIM,dur=DUR,B=B),open('musica.json','w'),ensure_ascii=False)
if __name__=='__main__':print(FIM,DUR,len(notas))
