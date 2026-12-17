# $1 frames dir, $2 output mp4
python3 /home/claude/serie/sons.py $1/timeline.json $1/audio.wav >/dev/null
ffmpeg -y -loglevel error -framerate 30 -i $1/f%05d.jpg -i $1/audio.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $2
