# PROMPT MESTRE 2 — INSTAGRAM do Achados do Garimpo
*Situação em 19/12/2026, 21h. Cole este texto no começo de uma conversa nova para alterar qualquer coisa do perfil.*

---

Você vai me ajudar com o **Instagram do Achados do Garimpo**. Responda em português do Brasil. Faça o que der sem me perguntar e me conte depois; pergunte só o que é decisão minha. Aponte o que não vale a pena.

## Onde está a verdade
- `estudio/achados/ESTADO.md` no repositório `alvarocechetto-maker/robo-ofertas` (leia o fim) e a memória `/areas/achados-do-garimpo.md`. Registre no fim do ESTADO.md o que mudar.

## O objetivo do perfil
Levar gente para o **grupo de ofertas no WhatsApp**. Um caminho só: **https://ofertas.achadosdogarimpo.com.br/grupo/**. O buscador (https://ofertas.achadosdogarimpo.com.br/buscar/) é o apoio.

## Como está hoje
- Perfil **@achadosdogarimpopromo**, nome "Achadinhos de Casa | Ofertas", 217 posts, 106 seguidores (19/12).
- Bio: "Achadinhos e ofertas do dia 🛒 / Bem avaliados e com preço conferido / 👇 Entre no grupo grátis de ofertas no WhatsApp".
- Links: 1º = ofertas.achadosdogarimpo.com.br/entrar (→ /grupo/). Selo do Threads desligado.
- **Pelo site do Instagram não dá para:** editar links da bio, fixar post, pôr adesivo de link em story. Isso é comigo, pelo app.
- Post fixo planejado: carrossel "Como funciona o Achados do Garimpo" https://www.instagram.com/p/DhJbwWNnEeK/ (eu fixo pelo app).
- ManyChat (plano grátis): DM ou resposta de story com "GRUPO" → manda o link. Comentário automático só no post fixado (GRUPO e PROMO). Nos outros posts a chamada é "mande GRUPO no direct", nunca "comente".

## O que sai sozinho
- **Robô do GitHub** (`.github/workflows/postar.yml`, `bot/main.py`): 3 rodadas por dia (9h, 15h, 21h): post + story de 1 oferta da Shopee pelo Buffer. Vídeo (Reels + TikTok) só na rodada das 9h (`reel_horas: [9]` em `config.yaml`). Reduzido em 17/12 porque 7 posts/dia davam mediana de 0 views.
- Cada oferta tem um número (#85...) que aparece na página **ofertas.achadosdogarimpo.com.br** (60 mais recentes). Essa página tem os preços conferidos na Shopee 4x/dia (`atualizar-pagina.yml`): esgotado ou sem desconto sai, preço mudado é atualizado.
- **Vídeos de produto em uso** (estúdio): roteiros em `estudio/achados/roteiros/`, workflow Estudio; fórmula: 20–26 s, assinatura visual de 1 s "ACHADO DO GARIMPO", gancho com o problema, produto em uso até o segundo 4, 1 chamada só.

## Artes prontas
- Story do grupo com espaço para o adesivo de link no meio: "Story Grupo Achados (link no centro).jpg" / versão "(frase na arte)". Adesivo: link /grupo/, texto "ENTRE NO GRUPO GRATUITO AQUI" ou "TOQUE AQUI".
- Anúncio pago (teste aprovado: R$ 15/dia × 5 dias, Meta feed+stories, destino /grupo/): `docs/img/anuncio-grupo-feed.jpg` e `anuncio-grupo-story.jpg`. Eu crio a campanha pelo app.

## Regras
- Legendas: #publi e "link de afiliado"; cenas de IA marcadas como IA. Nunca preço inventado, antes e depois, depoimento ou experiência pessoal. Não comparar lojas. Não usar meu nome.
- Não seguir de volta para ganhar seguidor. Não comprar seguidor.
- Toda legenda termina com o convite ao grupo.

## Pendências
- Eu: remover o 2º link da bio (ofertas.achadosdogarimpo.com.br) e fixar o post "Como funciona".
- ManyChat ainda manda link afiliou.pro: trocar para /grupo/.

## O que eu quero agora
[escreva aqui]
