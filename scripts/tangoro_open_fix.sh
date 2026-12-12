#!/bin/bash
# たんごろう：最初の3秒（動くイラスト）が右のボタン・下の文字の範囲にかからないように直して、本編とつなぐ（2026-12-12）
# usage: tangoro_open_fix.sh 今の予約動画.mp4 新しい本編.mp4 out.mp4
#  - 動くイラストの枠（元は x90,y860 の900角）を 600角にして x240,y870 に置く
#  - ヒントの箱（y688〜858）は幅760に縮めて x160 に置く
#  - 本編は最初の1秒（表紙）を飛ばしてつなぐ。合計 3秒＋9.3秒
old=$1; new=$2; out=$3; t=$(mktemp -d)
ffmpeg -nostdin -y -v error -ss 2.9 -i "$old" -frames:v 1 $t/last.png
python3 - $t/last.png $t/plate.png <<'PY'
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); px=im.load()
for y in range(685,1775):
    c=px[20,y]
    for x in range(60,1020): px[x,y]=c
im.save(sys.argv[2])
PY
ffmpeg -nostdin -y -v error -loop 1 -framerate 30 -t 3 -i $t/plate.png -i "$old" -i "$new" -filter_complex \
"[1:v]trim=0:3,setpts=PTS-STARTPTS,fps=30,split=3[s1][s2][s3];[s1]crop=900:900:90:860,scale=600:600[c];[s3]crop=950:170:65:688,scale=760:136[h];[0:v]crop=1080:1090:0:685[p];[s2][p]overlay=0:685[bg];[bg][h]overlay=160:705[bg2];[bg2][c]overlay=240:870,format=yuv420p,setsar=1[o];[2:v]trim=start=1.0,setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[b];[o][b]concat=n=2:v=1:a=0[v];[1:a]atrim=0:3,asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[x];[2:a]atrim=start=1.0,asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[y];[x][y]concat=n=2:v=0:a=1[au]" \
-map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -profile:v high -c:a aac -b:a 160k -movflags +faststart "$out"
rm -rf $t
