# Sunset Lounge Music — Estado e fórmula de produção

> Leia também estudio/REGRAS_GERAIS.md (vale para todos os canais; AJUSTES DA SEMANA deste canal vale acima dela).

## AJUSTES DA SEMANA (16/12) — quem produzir (pessoa ou tarefa) segue isto ACIMA das outras instruções
Amostra ainda pequena (5 dias de Analytics, 224 views): são hipóteses a testar, não certezas.

1. **Duração: 80 a 100 min por mix; nunca abaixo de 60.**
   Dado: Vol. 1 (88 min) deu 679 min em 60 views (11,3 min/view); Balearic Vol. 2 (54 min) deu 12 min em 13 views. No concorrente Sunset Lounge House, o mix mais visto (9.996 views) tem 92 min.
2. **Abertura: a melhor faixa com voz começa em até 5 s**, imagem já no pôr do sol; sem vinheta, sem fade longo, sem tela de título.
   Dado: no Vol. 1 só 42% seguem aos ~1:46; no Balearic Vol. 2, 30% aos ~1:05 e 10% aos ~1:37.
3. **Estilo: vocal deep house é a linha principal; bossa nova lounge/house é a segunda linha, para busca.** Pausar o balearic até a abertura nova ser testada. Testar 1 mix com toque afro house.
   Dado: deep house = 75% dos minutos por vídeo (679 de 900); 6 das 8 views com termo de busca identificado são de bossa nova; os mixes "Afro House" do concorrente Sunset Lounge (9.000 inscritos) têm de 769 a 4.145 views.
4. **Título em inglês**, estilo + ano + momento primeiro, "Vol. N" no fim. Português no 2º parágrafo da descrição e nos Shorts de bossa.
   Dado: o Brasil aparece com 77 de 224 views (34%) e 349 de 1.064 min (33%); o YouTube não revelou o país do resto.
   - `Vocal Deep House Mix 2026 🌅 Beach Sunset Lounge | Vol. N`
   - `Bossa Nova Lounge 2026 🌴 Relaxing Brazilian Sunset Music | Vol. N`
5. **Miniatura: laranja/rosa quente, espaço de lounge à beira-mar, 2 a 4 palavras enormes + ano.** O estilo musical na palavra grande; nada cinza; legível na TV.
   Dado: TV = 32 views (15%) mas 236 min (23%), 7,4 min/view contra 4,2 no celular. Sem CTR ainda: o estilo vem dos dois mixes longos mais vistos do Sunset Lounge House. Blue Hour saiu acinzentada e sem "hora azul".

### Padrão fixo
- Locais: 4K real de praia, pôr do sol filmado até o crepúsculo, 6 a 10 tomadas variadas por mix. Só citar praia/cidade se a imagem for mesmo de lá.
- Descrição: 1ª linha com estilo + uso (beach house, dinner, friends, sunset); 2º parágrafo em português ("música para pôr do sol, casa de praia, jantar com amigos, salão de beleza"); **tracklist com minutagem real** começando em 00:00; link do próximo mix; 3 hashtags.
- Termos reais de quem já chegou: bossa nova lounge, bossa nova house, bossa nova remix, musica bossa nova, musica por do sol, musicas para salão de beleza.
- Playlists: "Vocal Deep House Sunset Mixes", "Bossa Nova Lounge", "Beach Chillout & Balearic". Tela final sempre para outro mix longo.
- Shorts de bossa: continuar, com "Vídeo relacionado" = mix de bossa. O feed de Shorts não conta para as 4.000 h.
- Músicas próprias (Suno Pro). Cada mix com faixas, imagens e ordem diferentes: conteúdo repetitivo em massa não monetiza.

## Próximo vídeo sugerido
"Vocal Deep House Mix 2026 🌅 Beach Sunset Lounge | Vol. 2", ~90 min, continuação do vencedor.

## Produção automática (desde 16/12, pedido do dono: "faça tudo sozinho, sem perder qualidade")
**A TAREFA SEMANAL AINDA NÃO EXISTE**: a criação foi bloqueada em 16/12 e espera a aprovação do dono. Proposta: sexta 10:18 de Brasília, com o computador ligado só por causa do Suno. Processo:
1. **Músicas:** 15 a 16 faixas NOVAS no Suno Pro (nunca reusar as de outro mix). Baixar em WAV. Nunca comprar créditos.
2. **Imagens:** `clipes.txt` = IDs do Pexels aprovados, do dourado ao crepúsculo. Trocar ou acrescentar pelo menos 5 por semana; o push gera `clipes_folha.jpg` e `clipes_info.txt` (só clipes com largura >= 2160, sem marca, sem rosto reconhecível). Pexels não é acessível pelo GitHub para trazer o clipe: baixar em https://www.pexels.com/download/video/ID/ .
3. **Montagem:** `python3 mix_longo.py projeto.json` (formato no topo do script). Sai 2560x1440 a 24 fps, áudio AAC 320k codificado uma vez, só ganho linear, crossfade de 6 s, capítulos e capa. Testado em 16/12 com material sintético; ainda não com um mix real.
4. **Envio:** vidIQ `vidiq_video_upload` com `localFile` (até 4.000 MB; precisa do domínio storage.googleapis.com liberado na rede do Claude). Grátis para YouTube.
5. **Publicação:** sábado 16:00 de Brasília, programada, com aviso ao dono na véspera.

### Acessos que só o dono pode liberar
- [ ] Canal Sunset Lounge conectado ao vidIQ (conferir com `vidiq_social_account_list`: UCZUxgWGQeW_1sQoLHMdDyxw com canPublish).
- [ ] Domínios liberados em Configurações > Recursos: storage.googleapis.com, www.pexels.com, videos.pexels.com.
- O app do Painel (Supabase) só tem permissão de leitura: não serve para editar nem enviar.

### Mixes publicados e faixas usadas
(a tarefa acrescenta aqui: data, título, link, faixas, clipes)

## Histórico de ajustes
- 16/12: primeira fórmula (mix de 80–100 min, abertura em 5 s, deep house + bossa, título em inglês, miniatura quente).
- 16/12 (tarde): montagem na nuvem criada e testada; tarefa semanal proposta, aguardando aprovação do dono.
