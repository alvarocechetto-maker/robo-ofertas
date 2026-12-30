# Desafio do Curió (Shorts desenhados em código)
Personagem em curio.js, peças comuns em lib.js, cenas em lua.js, centavo.js e mar.js (uma função por fala). Os caminhos usam /tmp/cv: copiar esta pasta para lá.
1. Voz: voz1.py <pasta> (edge-tts, só abre no GitHub Actions) gera voz.mp3 e tempos1.json.
2. python3 linha.py <ep>; python3 som.py <ep> (trilha e efeitos próprios, sem banco de som).
3. node quadro.js <ep> folha (quadros de conferência) ou node quadro.js <ep> mp4 <partes> <n>, uma chamada por parte.
4. bash monta.sh <ep> <partes>: junta, põe o botão de inscrição e o som.
5. Tema claro (pedido do dono, 29/12/2026): cada episodio define TEMA (faixa fixa no topo), META e DIAS no inicio do .js; a primeira fala diz o tema e a segunda diz o desafio.
