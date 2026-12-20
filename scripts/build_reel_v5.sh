#!/bin/bash
# usage: build_reel_v5.sh frames/ID out.mp4   (v5: 17.5秒、問いかけ→3,2,1→答え→例文→ひとこと→終わり)
f=$1; out=$2
ffmpeg -v error -y \
 -loop 1 -t 1.5 -i ${f}_cover.png -loop 1 -t 1 -i ${f}_q3.png -loop 1 -t 1 -i ${f}_q2.png -loop 1 -t 1 -i ${f}_q1.png \
 -loop 1 -t 2.5 -i ${f}_ans.png -loop 1 -t 4 -i ${f}_ex.png -loop 1 -t 2.5 -i ${f}_msg.png -loop 1 -t 4 -i ${f}_end.png \
 -f lavfi -t 17.5 -i "aevalsrc='0.25*sin(2*PI*880*(t-1.5))*exp(-30*mod(t-1.5,1))*gte(t,1.5)*lt(t,4.5)+0.22*(sin(2*PI*1318*t)+sin(2*PI*1760*t))*exp(-4*(t-4.5))*gte(t,4.5)*lt(t,6.5)':s=44100" \
 -filter_complex "[0][1][2][3][4][5][6][7]concat=n=8:v=1:a=0,fps=30,format=yuv420p[v];[8]aformat=channel_layouts=stereo,afade=t=out:st=17:d=0.5[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 20 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -shortest $out
