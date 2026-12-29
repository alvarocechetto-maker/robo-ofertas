e=$1; fim=$(python3 -c "import json;print(json.load(open('/tmp/cv/$1/linha.json'))['dur']-.3)"); cd /tmp/cv/$e; b=$(cat botao.json); n=$2
for i in $(seq 0 $((n-1))); do echo "file p$i.mp4"; done > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -itsoffset $b -i /home/user/robo-ofertas/estudio/botao-inscricao/botao_pt.mov -i som.wav -filter_complex "[1:v]scale=800:-1[b];[0:v][b]overlay=100:940:eof_action=pass:enable='between(t,$b,$fim)'[v];[2:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact final.mp4
