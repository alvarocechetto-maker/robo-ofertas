# Pipo — código de produção (eps. 1 a 4, base do ep. 5)

Episódios prontos em `../episodios`, capas em `../capas`. Nada aqui publica nada sozinho.
Todos os comandos rodam de dentro desta pasta (os caminhos são relativos). Precisa de Node, Python 3 e ffmpeg com rubberband.

    npm ci
    pip install -r requirements.txt

## Arquivos
- `lib.js`: desenho (personagem `pipo()`, objetos, linha do tempo `K()`). Canvas 1920x1080, 30 fps.
- `scenes.js`: cenas s0–s5, `i2` e `fim` (eps. 1 e 2); carrega `ep3.js` (r0–r4) e `ep4.js` (m0–m7).
- `render.js`: `node render.js m3` gera `m3.mp4`; `node render.js m3 sheet 1,5,10` gera a folha de quadros `sh_m3.jpg`.
- `real.py`: VOZ DO PIPO, recortada e ressintetizada das gravações em `src/`. `audio4.py` é o modelo de trilha e efeitos mais recente.
- `audio.py` (eps. 1 e 2), `audio3.py`, `audio4.py`: geram `mix*.wav`. `thumb*.js`: capas.
- `src/testeA.wav` é a voz oficial (Kling); `src/k1586.wav` são as risadas. Os outros (`arco`, `song`, `sopra`) são referência.

## Episódio 5
1. Criar `ep5.js` no molde de `ep4.js` e carregá-lo no fim de `scenes.js`.
2. Conferir com `sheet` e renderizar cada cena.
3. Copiar `audio4.py` para `audio5.py`, trocar os tempos e rodar.
4. Juntar (a cena `fim` é reaproveitada; `fim.mp4` já está aqui):

        ffmpeg -nostdin -y -i mix5.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:linear=true -ar 44100 mix5f.wav
        ffmpeg -nostdin -y -f concat -i l.txt -i mix5f.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart ../episodios/Pipo_Ep5_Nome.mp4

   `l.txt` tem uma linha `file 'x0.mp4'` por cena, na ordem.
5. Cada mp4 precisa ficar abaixo de 100 MB (limite do GitHub).

Tema, duração e abertura: seguir os AJUSTES DA SEMANA em `../ESTADO.md`.
