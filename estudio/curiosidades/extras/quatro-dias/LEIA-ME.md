Shorts de 07, 10, 12 e 14/01/2027. Copiar a pasta para /tmp/q (os caminhos dos scripts apontam para lá).
Ordem: saida/<slug>.mp4 da Action (narração) vira a_<n>.mp4 e o .json vira <n>.json; `tudo.sh <n>` gera os quadros; `anima.py <n> c <desce> <t>` gera a base da capa com o bicho abaixo do texto; `monta.py <n> <slug> 0` junta tudo; `folha.sh <slug> <n>` faz a folha de conferência.
Fundos do Saara (não guardados, pesam): Pexels vídeos 19745259 (bg/duna), 31574274 (bg/mata) e 32679329 (bg/chuva), 15 quadros por segundo, 1080x1920.
Nunca usar c.filter dentro de laço de drawImage: o trem levava 10 minutos, com a foto filtrada uma vez só leva 1.

## Versão 2 (01/01/2027), a que está programada
- Histórias mais detalhadas. Cenas: trem2, tuba2, saara2 e gosma2 (.js, .html, .json com os tempos reais).
- `lote3.sh` gera os quadros, monta e faz as folhas de conferência dos quatro. Montagem: `monta.py <nome> <slug> 0`.
- No .js, `PT('palavra')` devolve a hora em que a palavra é dita, para a cena acompanhar a fala.
