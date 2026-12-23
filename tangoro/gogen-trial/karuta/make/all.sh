# 使い方: [DAY=days/transport.json] bash all.sh 試作版フォルダ node_modules（出力の名前は day の out。なければ telescope）
set -e; O=$(python3 -c "import json,os;print(json.load(open(os.environ.get('DAY','day.json'))).get('out','../telescope_karuta'))")
python3 rec.py $1 $2 /tmp/r.mp4 && python3 audio.py
for k in "mix bgm" "nobgm ig"; do set -- $k; ffmpeg -v error -y -i /tmp/r.mp4 -i /tmp/$1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -shortest -movflags +faststart ${O}_$2.mp4; done
# 最後に最初の画面へ0.4秒で溶けて戻す（くり返し再生でつながる。2026-12-23 本人「最初に戻るようにしたらOK」。インスタ用にも付ける）
for k in bgm ig; do f=${O}_$k.mp4; bash ../../../../scripts/yt-loop/loop_end.sh $f /tmp/loop_$k.mp4 && mv /tmp/loop_$k.mp4 $f; done
