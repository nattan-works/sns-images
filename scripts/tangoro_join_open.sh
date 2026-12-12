#!/bin/bash
# たんごろう：動くイラスト（Higgsfield の5秒の動画）を最後まで流してから、本編（問いかけ→3,2,1）へつなぐ（2026-12-12）
# 本人の指摘：3秒で切ると動きの途中でぶつっと切れ、焦ってカウントダウンする感じになる → 最後まで起き上がってから 3,2,1 のテンポにする
# usage: tangoro_join_open.sh 前の版の動画(v9など、背景用) 動くイラストの元動画(960角,5秒) 新しい本編.mp4 out.mp4
#  - 背景：前の版の2.9秒の画面（単語・ヒントの箱など）
#  - 動くイラスト：600角にして x240,y870 に置く（角の丸みは scripts/tangoro_open_mask600.png）
#  - 0.4秒かけて本編の問いかけ画面に溶け込ませる（本編は表紙から。表紙の「3秒で答えてね」が少し見えてから 3,2,1）
old=$1; anim=$2; main=$3; out=$4; S=$(dirname "$0"); t=$(mktemp -d)
ffmpeg -nostdin -y -v error -ss 2.9 -i "$old" -frames:v 1 $t/plate.png
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$anim"); O=$(python3 -c "print(round($D-0.4,3))")
ffmpeg -nostdin -y -v error -loop 1 -i $t/plate.png -i "$anim" -loop 1 -i $S/tangoro_open_mask600.png -i "$main" -filter_complex \
"[1:v]fps=30,scale=600:600,format=rgba[c];[2:v]format=gray,scale=600:600[m];[c][m]alphamerge[cm];[0:v]fps=30,format=rgba[p];[p][cm]overlay=240:870:shortest=1,format=yuv420p,setsar=1[a];\
[3:v]fps=30,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=0.4:offset=$O,format=yuv420p[v];\
[1:a]aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur=$D,afade=t=out:st=$(python3 -c "print($D-0.8)"):d=0.8[x];[3:a]aformat=sample_rates=44100:channel_layouts=stereo[y];[x][y]acrossfade=d=0.4:c1=nofade:c2=nofade[au]" \
-map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -profile:v high -c:a aac -b:a 160k -movflags +faststart "$out"
rm -rf $t
