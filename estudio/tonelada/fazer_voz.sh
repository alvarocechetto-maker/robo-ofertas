#!/bin/bash
# uso: bash fazer_voz.sh [tempos]   precisa de alinhamento.json; com voz.wav presente, junta o som
set -e; cd "$(dirname "$0")"; mkdir -p q v saida; rm -f q/* v/*
python3 letra_voz.py
for n in 2 3 4 6; do cat base.js cenas_ep$n.js voz_clip.js > _m$n.cjs; done
if [ -n "$1" ]; then for n in 2 3 4 6; do node _m$n.cjs $n stills $1; done; N=$(ls q | wc -l); ffmpeg -y -v error -pattern_type glob -i 'q/*.jpg' -vf "tile=9x$(((N+8)/9))" -frames:v 1 quadros_voz.jpg; exit; fi
for n in 2 3 4 6; do node _m$n.cjs $n video & done; wait
for f in $(ls v/*.mp4 | sort -V); do echo "file '$f'"; done > _l.txt
ffmpeg -y -loglevel error -f concat -i _l.txt -c copy video_mudo.mp4; ffprobe -v error -show_entries stream=duration -of csv video_mudo.mp4
