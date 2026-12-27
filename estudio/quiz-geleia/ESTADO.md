# Quiz Geleia (ex-Aventuras do Zé Palito): estado do canal

- Canal: ID `UCrVRo75NT-i0ph47gI4R2CQ`, infantil (`made_for_kids: true`, sem comentários; nunca pedir comentário nem prometer prêmio).
- Pedido do dono em 26/12/2026: transformar o Zé Palito em canal de quiz no modelo que ele enviou, com nome novo, e o Claude administra
  igual ao Refúgio de Louvor: decide e publica sem perguntar, sem gastar, sem apagar vídeo antigo, sem copiar conteúdo.
- Formato: vídeo horizontal para TV, "Escolha seu...", 3 cartas (1, 2, 3), sem resposta certa, barra de tempo com a mascote Geleia.
- Nada de personagem famoso, marca ou castelo parecido com o de parque: só desenho próprio.

## Como fazer um vídeo novo
1. Imagens: uma imagem 16:9 por rodada com 3 painéis separados por branco (Suno Visuals, modelo Fast, 1 crédito do plano dele).
   Recortar em 3 cartas de 470x700 e salvar em `cartas/<tema>-1.jpg`, `-2`, `-3`. Conferir uma por uma antes de usar.
2. Roteiro em `roteiros/AAAA-MM-DD-slug.json` com `"modelo": "quiz-escolha"`, `"status": "novo"` (copiar o anterior).
3. Push na main: o workflow Estudio narra, monta e salva em `saida/`.
4. Conferir quadros e som, publicar pela função `yt-upload` com `publish_at`.

Cartas já usadas não voltam no mesmo mês. Gerador: `estudio/quiz_escolha.py`.

## Situação em 26/12/2026 (noite)
- No ar: nome Quiz Geleia, @quizgeleia, descrição nova e link de inscrição (trocados pelo Studio). Foto e banner novos também no ar.
- 1º quiz: `Y5xV9pH-e10`, agendado para 27/12 10:00. Slug em yt_uploads: `quiz-geleia/2026-12-27-escolha-seu-beliche`.
- Episódios 3, 4 e 5 do Zé Palito saíram da programação e ficaram privados (para voltar, basta reagendar). Os públicos continuam públicos.
- Capa: o canal não aceita capa própria e o dono não tem como verificar o telefone (27/12): não pedir de novo, nem usar número alheio.
  Saída: o YouTube tira as opções de capa de dentro do vídeo. O gerador (`planejar_capas`) deixa 25%, 50% e 75% com as três cartas prontas;
  a "folga das capas" impressa no log precisa ser maior que 0. Por isso as rodadas de 1/4, 1/2 e 3/4 devem ser as mais bonitas do roteiro.
  Com o computador do dono ligado, dá para escolher a melhor entre as 3 automáticas no Studio.
- Banner e descrição por API: função `quiz-canal` no Supabase, só este canal; precisa da permissão "gerenciar" (yt-oauth?gerenciar=1), ainda não dada.
- Produção: segunda, quarta e sexta à tarde, para publicar no dia seguinte às 10:00.
