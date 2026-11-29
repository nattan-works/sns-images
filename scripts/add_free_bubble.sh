#!/bin/bash
# 既存の動画の終わり画面に「2週間無料」吹き出しをポンと出す
# usage: add_free_bubble.sh in.mp4 out.mp4 bubble.png T0(秒) CX CY
in=$1; out=$2; bub=$3; T0=$4; CX=$5; CY=$6
S="if(lt(t,$T0),0.02,if(lt(t,$T0+0.22),0.02+1.13*(t-$T0)/0.22,if(lt(t,$T0+0.38),1.15-0.15*(t-$T0-0.22)/0.16,1+0.035*sin(2*PI*1.4*(t-$T0-0.38)))))"
ffmpeg -v error -y -i "$in" -loop 1 -i "$bub" \
 -f lavfi -i "aevalsrc='0.35*sin(2*PI*(500+900*(t-$T0))*(t-$T0))*exp(-14*(t-$T0))*gte(t,$T0)':s=44100:d=20" \
 -filter_complex "[1:v]format=rgba,scale=w='trunc(iw*($S)/2)*2':h=-2:eval=frame[b];[0:v][b]overlay=x='$CX-overlay_w/2':y='$CY-overlay_h/2':enable='gte(t,$T0)':shortest=1:eval=frame,format=yuv420p[v];[2:a]aformat=channel_layouts=stereo[p];[0:a][p]amix=inputs=2:duration=first:normalize=0[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 20 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$out"
