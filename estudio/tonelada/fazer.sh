#!/bin/bash
# uso: bash fazer.sh ep3 31            -> saida/ep3.mp4 (compacto, pronto para enviar)
#      bash fazer.sh ep3 31 0,2,5,9    -> so quadros de conferencia em quadros_ep3.jpg
set -e; cd "$(dirname "$0")"; E=$1; export DUR=$2
[ -d node_modules/@napi-rs/canvas ] || npm i --no-save --silent @napi-rs/canvas
python3 -c "import scipy" 2>/dev/null || pip install -q --break-system-packages numpy scipy
cat base.js cenas_$E.js fim.js > /tmp/x.cjs; cp /tmp/x.cjs ./_$E.cjs
if [ -n "$3" ]; then node _$E.cjs stills $3 quadros_$E.jpg; exit; fi
python3 som_$E.py
F=$(python3 -c "print(round($DUR*30))"); H=$((F/2))
node _$E.cjs 0 $H _1.mp4 & A=$!; node _$E.cjs $H $F _2.mp4; wait $A
printf "file '_1.mp4'\nfile '_2.mp4'\n" > _l.txt
ffmpeg -y -loglevel error -f concat -i _l.txt -i $E.wav -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.2 -ar 48000 -c:a aac -b:a 128k -shortest -movflags +faststart saida/$E.mp4
rm -f _1.mp4 _2.mp4 _l.txt $E.wav; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv saida/$E.mp4; ls -la saida/$E.mp4
