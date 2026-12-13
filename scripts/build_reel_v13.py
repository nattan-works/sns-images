"""たんごろう リール v13 の組み立て（2026-12-13）。約11.5秒。
流れ: 問題（open 2.0秒）→ 3・2・1（各1秒）。この5秒のあいだ、枠（x240,y870,600角）で動くイラスト（5秒）を流す
      → 答え 2.0秒（ピンポン）→ 例文 2.5秒 → 最後「友だちにも出してみて」2.0秒
使い方: python3 build_reel_v13.py frames/<id> 動き.mp4 out.mp4 [--bgm bgm.wav] [--y 280]
  - frames/<id>_open/_open3/_open2/_open1/_ans/_ex/_end.png は reel_v13.js で作る
  - 動き.mp4 は 720x1280 の5秒（Higgsfield の動画、または tangoro/higgsfield/clips-2026-12-12 の保存クリップ）。y から720角を切って600角に
  - --bgm なし＝インスタ用（効果音だけ）。あり＝X・スレッズ・YouTube 用（BGM を -16dB で重ねる）"""
import subprocess, argparse
ap = argparse.ArgumentParser(); ap.add_argument('fr'); ap.add_argument('anim'); ap.add_argument('out')
ap.add_argument('--bgm'); ap.add_argument('--y', type=int, default=280); ap.add_argument('--mask', default=None)
a = ap.parse_args()
import os; S = os.path.dirname(os.path.abspath(__file__)); mask = a.mask or f'{S}/tangoro_open_mask600.png'
T = [('open',2.0),('open3',1.0),('open2',1.0),('open1',1.0),('ans',2.0),('ex',2.5),('end',2.0)]
total = sum(d for _,d in T)
inp = []; fl = []
for i,(n,d) in enumerate(T):
    inp += ['-loop','1','-t',str(d),'-i',f'{a.fr}_{n}.png']; fl.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}]')
fl.append(''.join(f'[v{i}]' for i in range(len(T)))+f'concat=n={len(T)}:v=1:a=0[base]')
k = len(T)
inp += ['-i',a.anim,'-loop','1','-t','5','-i',mask]
fl.append(f"[{k}:v]fps=30,crop=720:720:0:{a.y},scale=600:600,trim=0:5,setpts=PTS-STARTPTS,format=rgba[c];[{k+1}:v]format=gray,scale=600:600[m];[c][m]alphamerge[cm]")
fl.append("[base][cm]overlay=240:870:enable='lt(t,5)':eof_action=pass,format=yuv420p[v]")
# 効果音（数式で作った音）：3,2,1 のピッ（2.0,3.0,4.0秒）、答えのピンポン（5.0秒）
fx = "0.25*sin(2*PI*880*(t-2.0))*exp(-30*mod(t-2.0,1.0))*gte(t,2.0)*lt(t,5.0)+0.22*(sin(2*PI*1318*(t-5))+sin(2*PI*1760*(t-5)))*exp(-4*(t-5.0))*gte(t,5.0)*lt(t,7.0)"
inp += ['-f','lavfi','-t',str(total),'-i',f"aevalsrc='{fx}':s=44100"]
fl.append(f'[{k+2}:a]aformat=channel_layouts=stereo[fx]')
if a.bgm:
    inp += ['-stream_loop','-1','-t',str(total),'-i',a.bgm]
    fl.append(f'[{k+3}:a]aformat=channel_layouts=stereo,volume=-16dB,afade=t=out:st={total-0.6}:d=0.6[bg];[fx][bg]amix=inputs=2:normalize=0[au]')
else:
    fl.append('[fx]afade=t=out:st=%.1f:d=0.5[au]' % (total-0.5))
subprocess.run(['ffmpeg','-nostdin','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map','[v]','-map','[au]','-t',str(total),
    '-c:v','libx264','-preset','veryfast','-crf','20','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',a.out], check=True)
print(a.out, total)
