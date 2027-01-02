#!/bin/bash
# uso: bash fazer_musica.sh            -> saida/musica.mp4
#      bash fazer_musica.sh 1,5,9.5    -> so quadros de conferencia em quadros_musica.jpg
set -e; cd "$(dirname "$0")"; mkdir -p q v saida; rm -f q/* v/*
[ -d node_modules/@napi-rs/canvas ] || npm i --no-save --silent @napi-rs/canvas
python3 letra.py
for n in 2 3 4 6; do cat base.js cenas_ep$n.js musica_clip.js > _m$n.cjs; done
if [ -n "$1" ]; then for n in 2 3 4 6; do node _m$n.cjs $n stills $1; done; N=$(ls q | wc -l); ffmpeg -y -v error -pattern_type glob -i 'q/*.jpg' -vf "tile=8x$(((N+7)/8))" -frames:v 1 quadros_musica.jpg; exit; fi
python3 som_musica.py
for n in 2 3 4 6; do node _m$n.cjs $n video & done; wait
for f in $(ls v/*.mp4 | sort); do echo "file '$f'"; done > _l.txt
ffmpeg -y -loglevel error -f concat -i _l.txt -i musica.wav -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.2 -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart saida/musica.mp4
rm -rf v q _l.txt _m*.cjs musica.wav; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv saida/musica.mp4; ls -la saida/musica.mp4
