"""たんごろう ショート v14 の組み立て（2026-12-13）。かんじい v8 の「大きい絵」と同じ形。
上 0〜1170 に動くたんごろう（clip）を敷き、frames_v14.js の透明な画面を重ねる。
流れ（ふつう）: q 1.3 → 3・2・1（各1.0）→ 正解 1.8 → 例文 2.6 → オチ 2.8 → q に0.5秒もどる（ループ）＝ 12.0秒
流れ（challenge）: タイトル 1.2 → 5問 ×（問題 1.4 ＋ 答え 0.8）→ オチ 2.5 → もどる 0.5 ＝ 15.2秒
使い方: python3 build_v14.py v14.json frames/ <id> out.mp4 [--bgm bgm.wav]
  clip は tangoro/higgsfield/clips-2026-12-12 の 01_hello / 02_think / 03_correct / 04_wrong、または 1224 / 1225（その週の動き）
  オチ（end）が 'clip:04_wrong' なら動き、'xxx.webp' ならスタンプをぽんと出す
  --bgm なし＝インスタ用（効果音だけ。曲は本人が Buffer で付ける）。あり＝X・スレッズ・YouTube 用"""
import subprocess, argparse, json, os, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('frames'); ap.add_argument('id'); ap.add_argument('out')
ap.add_argument('--bgm'); ap.add_argument('--z', type=float, default=0.56, help='たんごろうの大きさ（1=横いっぱい）'); ap.add_argument('--yo', type=int, default=360, help='絵を置く高さ')
a = ap.parse_args()
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{R}/../..')
CL = f'{ROOT}/tangoro/higgsfield/clips-2026-12-12'; CH = os.environ.get('CHARS', '/home/claude/work/tg/chars')
WEEK = os.path.dirname(os.path.abspath(a.data))
p = next(x for x in json.load(open(a.data)) if x['id'] == a.id)
tmp = tempfile.mkdtemp()
def run(*c): subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', *c], check=True, stdin=subprocess.DEVNULL)
def clip_path(k):
    if k in ('1224', '1225'): return f'{WEEK}/{k}_tangoro_anim_raw.mp4'
    return next(f'{CL}/{f}' for f in os.listdir(CL) if f.startswith(k))
def fit(z, yo):  # 720x1280 の動きを、ぼかした同じ絵の上に小さめに置き、上 1080x1170 を切り出す
    W = int(1080*z)//2*2; H = int(1920*z)//2*2
    # 絵のふちは 90px かけて透明にして、ぼかした背景になじませる（四角い枠に見えないように）
    return (f'scale=1080:1920,split[f][g];[g]boxblur=40:3,eq=brightness=-0.12:saturation=0.8[bg];[f]scale={W}:{H},format=rgba,'
            f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip(min(min(X,W-X),min(Y,H-Y))/90,0,1)'[fg];"
            f'[bg][fg]overlay={(1080-W)//2}:{yo},crop=1080:1170:0:0,setsar=1,format=yuv420p')
seg_cache = {}
def boom(k):  # 5秒の動きを「行って戻る」10秒に
    if k in seg_cache: return seg_cache[k]
    o = f'{tmp}/{k}.mp4'
    run('-i', clip_path(k), '-filter_complex', f'[0:v]fps=30,{fit(a.z, a.yo)},split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', o)
    seg_cache[k] = o; return o
def stamp(f, d):  # スタンプを紺の上にぽんと出す
    o = f'{tmp}/end.mp4'
    run('-f', 'lavfi', '-t', str(d), '-i', 'color=c=0x2B2A55:s=1080x1170:r=30', '-loop', '1', '-t', str(d), '-i', f'{CH}/{f}',
        '-filter_complex', "[1:v]format=rgba,scale=w='trunc(760*min(1\\,0.55+0.45*t/0.22+0.05*sin(min(t\\,0.5)*12.6))/2)*2':h=-2:eval=frame[s];[0:v][s]overlay=x='(W-w)/2':y='640-h/2':eval=frame,format=yuv420p",
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', o)
    return o
# 場面（名前, 秒）と、うしろに敷く動き
if p.get('kind') == 'challenge':
    T = [('c0', 1.2)] + [x for i in range(5) for x in ((f'cq{i}', 1.4), (f'ca{i}', 0.8))] + [('end', 2.5), ('q', 0.5)]
    G = [('01_hello', 1.2)] + [('02_think', 1.4) if i % 2 == 0 else ('03_correct', 0.8) for i in range(10)] + [('END', 2.5), ('01_hello', 0.5)]
    T[-1] = ('c0', 0.5)
else:
    T = [('q', 1.3), ('q3', 1.0), ('q2', 1.0), ('q1', 1.0), ('ans', 1.8), ('ex', 2.6), ('end', 2.8), ('q', 0.5)]
    G = [(p['qclip'], 4.3), ('03_correct', 4.4), ('END', 2.8), (p['qclip'], 0.5)]
total = round(sum(d for _, d in T), 2)
# 下に敷く動きをつなぐ
segs = []
for k, d in G:
    if k == 'END':
        e = p['end']
        if e.startswith('clip:'):
            o = f'{tmp}/endclip.mp4'; run('-i', boom(e[5:]), '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', o); segs.append(o)
        else: segs.append(stamp(e, d))
    else:
        o = f'{tmp}/s{len(segs)}.mp4'; run('-i', boom(k), '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', o); segs.append(o)
inp = []; fl = []
for i, s in enumerate(segs): inp += ['-i', s]
fl.append(''.join(f'[{i}:v]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0,fps=30,pad=1080:1920:0:0:color=0xFBF6EA,setpts=PTS-STARTPTS[bg]')
k = len(segs)
for j, (n, d) in enumerate(T):
    inp += ['-loop', '1', '-t', str(d), '-i', f'{a.frames}/{a.id}/{n}.png']
    fl.append(f'[{k+j}:v]fps=30,format=rgba,setpts=PTS-STARTPTS[f{j}]')
fl.append(''.join(f'[f{j}]' for j in range(len(T))) + f'concat=n={len(T)}:v=1:a=0[fr]')
fl.append('[bg][fr]overlay=0:0:format=auto,format=yuv420p[v]')
# 効果音：3・2・1 のピッ、正解のピンポン、オチのポン
st = {}; t = 0
for n, d in T: st.setdefault(n, t); t += d
fx = []
if p.get('kind') == 'challenge':
    t = 0
    for n, d in T:
        if n.startswith('ca'): fx.append(f"0.22*(sin(2*PI*1318*(t-{t:.2f}))+sin(2*PI*1760*(t-{t:.2f})))*exp(-6*(t-{t:.2f}))*gte(t,{t:.2f})*lt(t,{t+0.6:.2f})")
        if n.startswith('cq'): fx.append(f"0.2*sin(2*PI*880*(t-{t:.2f}))*exp(-30*(t-{t:.2f}))*gte(t,{t:.2f})*lt(t,{t+0.3:.2f})")
        t += d
else:
    for n in ('q3', 'q2', 'q1'): s = st[n]; fx.append(f"0.25*sin(2*PI*880*(t-{s}))*exp(-30*(t-{s}))*gte(t,{s})*lt(t,{s+0.3:.2f})")
    s = st['ans']; fx.append(f"0.22*(sin(2*PI*1318*(t-{s}))+sin(2*PI*1760*(t-{s})))*exp(-4*(t-{s}))*gte(t,{s})*lt(t,{s+1.5:.2f})")
s = st['end']; fx.append(f"0.35*sin(2*PI*(520-260*(t-{s}))*(t-{s}))*exp(-9*(t-{s}))*gte(t,{s:.2f})*lt(t,{s+0.5:.2f})")
inp += ['-f', 'lavfi', '-t', str(total), '-i', f"aevalsrc='{'+'.join(fx)}':s=44100"]
ai = k + len(T)
fl.append(f'[{ai}:a]aformat=channel_layouts=stereo[fx]')
if a.bgm:
    inp += ['-stream_loop', '-1', '-t', str(total), '-i', a.bgm]
    fl.append(f'[{ai+1}:a]aformat=channel_layouts=stereo,volume=-16dB,afade=t=out:st={total-0.6}:d=0.6[bg2];[fx][bg2]amix=inputs=2:normalize=0[au]')
else:
    fl.append('[fx]anull[au]')
run(*inp, '-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[au]', '-t', str(total),
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', a.out)
print(a.out, total)
