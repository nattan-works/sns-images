set -e
B=../../../scripts/quiz-min/build_min.py; L=../../../scripts/yt-loop/loop_end.sh
one(){ d=$1
 [ $d = 1224_arigato ] || python3 $B ${d}_ig.json ${d}_kanjii_ig_v14save.mp4 --no-bgm
 python3 $B ${d}_yt.json ${d}_kanjii_bgm_v14save.mp4
 [ $d = 1224_arigato ] || bash $L ${d}_kanjii_bgm_v14save.mp4 ${d}_kanjii_yt_v14save.mp4
 echo DONE $d; }
for d in "$@"; do one $d; done
