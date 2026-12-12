#!/bin/bash
# たんごろう：動くイラスト入りの予約動画（v9など）の最初の3秒と、新しい本編（表紙の1秒を飛ばす）をつなぐ（2026-12-12）
# usage: tangoro_join_open.sh 動くイラスト入りの動画.mp4 新しい本編.mp4 out.mp4
open=$1; main=$2; out=$3
ffmpeg -nostdin -y -v error -i "$open" -i "$main" -filter_complex \
"[0:v]trim=0:3,setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[a];[1:v]trim=start=1.0,setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];\
[0:a]atrim=0:3,asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[x];[1:a]atrim=start=1.0,asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[y];[x][y]concat=n=2:v=0:a=1[au]" \
-map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -profile:v high -c:a aac -b:a 160k -movflags +faststart "$out"
