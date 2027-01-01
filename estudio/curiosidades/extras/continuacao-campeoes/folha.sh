cd /tmp/w; ffmpeg -loglevel error -y -i $1.mp4 -vf "fps=2/3,scale=300:-1,tile=7x3" -frames:v 1 folha_$2.jpg
for t in 0 0.5 1; do ffmpeg -loglevel error -y -ss $t -i $1.mp4 -frames:v 1 -vf scale=420:-1 i_$2_$t.jpg; done
ffmpeg -loglevel error -y -i i_$2_0.jpg -i i_$2_0.5.jpg -i i_$2_1.jpg -i $1_capa.jpg -filter_complex "[3]scale=420:-1[c];[0][1][2][c]hstack=4" ini_$2.jpg
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 $1.mp4; ls -la $1*
