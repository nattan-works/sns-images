for x in 1223:plan 1224:gift 1225:vacation 1226:start; do d=${x%:*}; n=${x#*:}
python3 audio_day.py $d >/dev/null && python3 rec_day.py $d r_$d.mp4 2>/dev/null | tail -1
ffmpeg -v error -y -i r_$d.mp4 -i mix_$d.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -shortest -movflags +faststart ${d}_${n}_game.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 ${d}_${n}_game.mp4
i=0; for t in 0 0.4 2.6 5.1 8.2 10.5 12.7; do ffmpeg -v error -y -ss $t -i ${d}_${n}_game.mp4 -frames:v 1 -vf scale=360:-1 s${d}_$i.jpg; i=$((i+1)); done; done
montage s122[3-6]_[0-6].jpg -tile 7x4 -geometry 280x+4+4 m.jpg; echo DONE
