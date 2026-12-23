# 使い方: sh all.sh 試作版フォルダ node_modules
set -e
python3 rec.py $1 $2 /tmp/r.mp4 && python3 audio.py
for k in "mix bgm" "nobgm ig"; do set -- $k; ffmpeg -v error -y -i /tmp/r.mp4 -i /tmp/$1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -shortest -movflags +faststart ../telescope_gattai_$2.mp4; done
