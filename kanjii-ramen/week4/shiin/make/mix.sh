#!/usr/bin/env bash
# しーんの間（2.4〜4.7秒）はBGMも声も全部止める
set -euo pipefail; cd "$(dirname "$0")"; F=${1:-/home/claude/f}; B=../../../../scripts/bgm/bgm_kanjii.wav
voice='[0]volume=1dB,adelay=150:all=1[a];[1]volume=9dB,adelay=4850:all=1[b];[2]volume=7dB,adelay=5350:all=1[c];[3]volume=6dB,adelay=7650:all=1[d];[4]adelay=10200:all=1[e];[a][b][c][d][e]amix=5:normalize=0,aresample=48000,alimiter=limit=0.85:level=0,apad,atrim=0:13[v]'
I="-i voice/n1.wav -i voice/j_w.wav -i voice/n2.wav -i voice/j_e.wav -i voice/n3.wav"
V="-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 13"
ffmpeg -v error -y $I -i $B -framerate 30 -i $F/%04d.jpg -filter_complex "$voice;[5]aresample=48000,volume=-6dB,volume='if(lt(t,2.36),1,if(lt(t,2.4),(2.4-t)/0.04,if(lt(t,4.7),0,if(lt(t,12.7),1,(13-t)/0.3))))':eval=frame,atrim=0:13[m];[v][m]amix=2:normalize=0,volume=3.4dB,alimiter=limit=0.89:level=0,aformat=channel_layouts=stereo[o]" -map 6:v -map "[o]" $V ../shiin_v1.mp4
