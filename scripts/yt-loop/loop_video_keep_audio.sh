#!/usr/bin/env bash
# 画面だけ作り直した動画に、前の完成版の音をそのまま付ける（最後は最初の画面へ溶けて戻る）
# 使い方: loop_video_keep_audio.sh 新しい画面.mp4 出力の頭 前の完成版1.mp4=名前1 [前の完成版2.mp4=名前2]
set -euo pipefail
IN=$1; O=$2; shift 2; T=$(mktemp -d)
N=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$IN" | tr -d ,)
ffmpeg -v error -y -i "$IN" -frames:v 1 "$T/f.png"
ffmpeg -v error -y -i "$IN" -loop 1 -framerate 30 -t 0.7 -i "$T/f.png" -filter_complex "[0:v]format=yuv420p,settb=AVTB,fps=30[a];[1:v]scale=1080:1920,format=yuv420p,settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.4:offset=$(python3 -c "print(round($N/30-0.4,3))")[v]" -map "[v]" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p "$T/v.mp4"
for x in "$@"; do ffmpeg -v error -y -i "$T/v.mp4" -i "${x%%=*}" -map 0:v -map 1:a -c copy -movflags +faststart "${O}_${x##*=}.mp4"; echo "${O}_${x##*=}.mp4 新 $(ffprobe -v error -show_entries stream=duration -of csv=p=0 "${O}_${x##*=}.mp4"|tr '\n' ' ') 前 $(ffprobe -v error -show_entries stream=duration -of csv=p=0 "${x%%=*}"|tr '\n' ' ')"; done; rm -rf "$T"
