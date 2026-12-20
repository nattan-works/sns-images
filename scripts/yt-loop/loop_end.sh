#!/usr/bin/env bash
# YouTube ショート用：最後に最初の画面へ溶けて戻る終わり方を付ける（くり返し再生でつながる）
# 使い方: loop_end.sh 入力.mp4 出力.mp4 [溶ける秒=0.4] [最後に止める秒=0.3]
set -euo pipefail
IN=$1; OUT=$2; X=${3:-0.4}; H=${4:-0.3}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
W=$(ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$IN")
IFS=, read -r WD HT FR <<<"$W"
TMP=$(mktemp -d)
ffmpeg -v error -y -i "$IN" -frames:v 1 "$TMP/first.png"
L=$(python3 -c "print($X+$H)")
ffmpeg -v error -y -loop 1 -t "$L" -framerate "$FR" -i "$TMP/first.png" -vf "scale=$WD:$HT,format=yuv420p" "$TMP/tail.mp4"
OFF=$(python3 -c "print(round($D-$X,3))")
ffmpeg -v error -y -i "$IN" -i "$TMP/tail.mp4" -filter_complex \
 "[0:v]format=yuv420p,settb=AVTB,fps=$FR[a];[1:v]settb=AVTB,fps=$FR[b];[a][b]xfade=transition=fade:duration=$X:offset=$OFF[v];[0:a]apad=pad_dur=$H,afade=t=out:st=$(python3 -c "print(round($D-0.3,3))"):d=0.3[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
rm -rf "$TMP"
echo "$OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")"
