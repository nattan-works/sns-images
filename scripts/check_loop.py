# 動画の最後が最初の画面に戻っているか確かめる。使い方：python3 scripts/check_loop.py 動画.mp4 [...]
# 見せる前・予約の前に毎回。×なら直してから見せる（2026-12-31 本人「いつも言ってる」）
import subprocess,sys,numpy as np
def fr(f,a):
    r=subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-vf','scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    n=108*192;return np.frombuffer(r[len(r)//n*n-n:] if a else r[:n],np.uint8).astype(int)
bad=0
for f in sys.argv[1:]:
    d=abs(fr(f,[])-fr(f,['-sseof','-0.2'])).mean();ok=d<6;bad|=not ok
    print('○ 戻っている' if ok else '× 戻っていない',f'差{d:.1f}',f)
sys.exit(bad)
