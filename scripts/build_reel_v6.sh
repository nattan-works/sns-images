#!/bin/bash
# usage: build_reel_v6.sh frames/ID out.mp4   (v6: 約11.5秒、問いかけ1.0→3,2,1(各1.0。2026-12-12に0.6→1.0へ直した：早すぎたため)→答え2.0→例文3.0→終わり2.5)
f=$1; out=$2
ffmpeg -v error -y \
 -loop 1 -t 1.0 -i ${f}_cover.png -loop 1 -t 1.0 -i ${f}_q3.png -loop 1 -t 1.0 -i ${f}_q2.png -loop 1 -t 1.0 -i ${f}_q1.png \
 -loop 1 -t 2.0 -i ${f}_ans.png -loop 1 -t 3.0 -i ${f}_ex.png -loop 1 -t 2.5 -i ${f}_end.png \
 -f lavfi -t 11.5 -i "aevalsrc='0.25*sin(2*PI*880*(t-1.0))*exp(-30*mod(t-1.0,1.0))*gte(t,1.0)*lt(t,4.0)+0.22*(sin(2*PI*1318*t)+sin(2*PI*1760*t))*exp(-4*(t-4.0))*gte(t,4.0)*lt(t,6.0)':s=44100" \
 -filter_complex "[0][1][2][3][4][5][6]concat=n=7:v=1:a=0,fps=30,format=yuv420p[v];[7]aformat=channel_layouts=stereo,afade=t=out:st=11.0:d=0.5[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -shortest $out
