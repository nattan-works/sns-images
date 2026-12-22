set -o pipefail
one(){ d=${1%:*}; n=${1#*:}
python3 audio_day.py $d >/dev/null && python3 rec_day.py $d r_$d.mp4 2>&1 | grep -E 'ERR|ffmpeg|False|札の確認' || { echo "$d 作り直しが必要（予約しない）"; return 1; }
for k in "mix bgm" "nobgm ig"; do set -- $k; ffmpeg -v error -y -i r_$d.mp4 -i $1_$d.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -shortest -movflags +faststart ${d}_${n}_game_$2.mp4; done
echo $d $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 ${d}_${n}_game_ig.mp4) $(ffmpeg -hide_banner -ss 4.8 -t .8 -i ${d}_${n}_game_ig.mp4 -af volumedetect -f null - 2>&1 | grep -o 'mean_volume.*'); }
for x in "$@"; do one $x; done
