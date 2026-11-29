#!/bin/bash
# usage: build_reel.sh frames/ID out.mp4
f=$1; out=$2
ffmpeg -v error -y \
 -loop 1 -t 1.2 -i ${f}_cover.png -loop 1 -t 1 -i ${f}_q3.png -loop 1 -t 1 -i ${f}_q2.png -loop 1 -t 1 -i ${f}_q1.png -loop 1 -t 2.5 -i ${f}_ans.png -loop 1 -t 3.8 -i ${f}_ex.png -loop 1 -t 2.8 -i ${f}_end.png \
 -f lavfi -t 13 -i "aevalsrc='0.25*sin(2*PI*880*(t-1.2))*exp(-30*mod(t-1.2,1))*gte(t,1.2)*lt(t,4.2)+0.22*(sin(2*PI*1318*t)+sin(2*PI*1760*t))*exp(-4*(t-4.2))*gte(t,4.2)*lt(t,6.2)':s=44100" \
 -filter_complex "[0][1][2][3][4]concat=n=5:v=1:a=0,fps=30,format=yuv420p[a];[5]fps=30,format=yuv420p[b];[6]fps=30,format=yuv420p[c];[a][b]xfade=transition=fade:duration=0.3:offset=6.4[ab];[ab][c]xfade=transition=fade:duration=0.4:offset=9.9,format=yuv420p[v];[7]aformat=channel_layouts=stereo,afade=t=out:st=12.2:d=0.5[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 20 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -shortest $out
