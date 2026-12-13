"""たんごろう ショート v15 の組み立て（2026-12-13）。v14 の形のまま、単語ごとに作った絵と声を使う版。
本人の指示（2026-12-13）：「その単語に合わせた動画」「質よく指示通り」。かんじい v8 と同じ作り：
  上 0〜1170 に、その単語の場面を動かした動画（Higgsfield の絵 → 動き）。最後はその単語のオチの絵。
  声：最初に太郎「『〜』って、英語で言える？」、正解で英語の単語、例文で英語の例文（Emily）。
流れ: q 1.3 → 3・2・1（各1.0）→ 正解（声の長さで決まる）→ 例文（声の長さで決まる）→ オチ 2.5 → q に0.5秒もどる
使い方: python3 build_v15.py v14.json frames/ <id> out.mp4 [--bgm bgm.wav]
  v14.json の項目: scene（動き mp4）, ochi_img（オチの絵）, voice{q,word,ex}（wav）, sz/sy（場面の大きさ・切り出す y）, oz/oy（オチの絵）
  --bgm なし＝インスタ用（効果音と声だけ）。あり＝X・スレッズ・YouTube 用"""
import subprocess, argparse, json, os, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('frames'); ap.add_argument('id'); ap.add_argument('out'); ap.add_argument('--bgm')
a = ap.parse_args()
WEEK = os.path.dirname(os.path.abspath(a.data))
p = next(x for x in json.load(open(a.data)) if x['id'] == a.id)
W = lambda f: f if os.path.isabs(f) else f'{WEEK}/{f}'
tmp = tempfile.mkdtemp()
def run(*c): subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', *c], check=True, stdin=subprocess.DEVNULL)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def fit(z, y):  # 絵を横 1080*z に（まわりはぼかした同じ絵）、上から y の位置で 1080x1170 を切り出す
    w = int(1080*z)//2*2
    return (f'scale=1080:-2,split[f][g];[g]scale=1080:2400,boxblur=40:3,eq=brightness=-0.08[bg];[f]scale={w}:-2[fg];'
            f'[bg][fg]overlay=(W-w)/2:0,crop=1080:1170:0:{y},setsar=1,format=yuv420p')
# 声の長さで場面の長さを決める
V = {k: W(v) for k, v in p['voice'].items()}
dq, dw, de = dur(V['q']), dur(V['word']), dur(V['ex'])
t_ans = round(max(1.8, 0.1 + dw + 0.35 + dw + 0.5), 2)
t_ex = round(max(2.2, 0.25 + de + 0.6), 2)
t_q = round(max(1.3, 0.1 + dq - 0.6), 2)  # 問いかけの声が 3 の途中まで続いてもよい（3 のピッは鳴らさない）
T = [('q', t_q), ('q3', 1.0), ('q2', 1.0), ('q1', 1.0), ('ans', t_ans), ('ex', t_ex), ('end', 2.5), ('q', 0.5)]
total = round(sum(d for _, d in T), 2)
st = {}; t = 0
for n, d in T: st.setdefault(n, t); t += d
t_end = round(total - 0.5 - 2.5, 2)
# 下に敷く：場面の動き（行って戻る）を t_end まで → オチの絵（ゆっくり寄る）→ 場面の頭 0.5秒
boom = f'{tmp}/boom.mp4'
run('-i', W(p['scene']), '-filter_complex', f"[0:v]fps=30,{fit(p.get('sz', 1.0), p.get('sy', 300))},split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0", '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', boom)
endv = f'{tmp}/end.mp4'
oz, oy = p.get('oz', 1.0), p.get('oy', 300)
run('-loop', '1', '-t', '2.5', '-i', W(p['ochi_img']), '-filter_complex',
    f"[0:v]fps=30,{fit(oz, oy)},scale=w='trunc(1080*(1.0+0.05*t/2.5)/2)*2':h=-2:eval=frame,crop=1080:1170,format=yuv420p", '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', endv)
segs = []
for src, ss, d in ((boom, 0, t_end), (endv, 0, 2.5), (boom, 0, 0.5)):
    o = f'{tmp}/s{len(segs)}.mp4'; run('-ss', str(ss), '-i', src, '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', o); segs.append(o)
inp = []; fl = []
for s in segs: inp += ['-i', s]
fl.append(''.join(f'[{i}:v]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0,fps=30,pad=1080:1920:0:0:color=0xFBF6EA,setpts=PTS-STARTPTS[bg]')
k = len(segs)
for j, (n, d) in enumerate(T):
    inp += ['-loop', '1', '-t', str(d), '-i', f'{a.frames}/{a.id}/{n}.png']
    fl.append(f'[{k+j}:v]fps=30,format=rgba,setpts=PTS-STARTPTS[f{j}]')
fl.append(''.join(f'[f{j}]' for j in range(len(T))) + f'concat=n={len(T)}:v=1:a=0[fr]')
fl.append('[bg][fr]overlay=0:0:format=auto,format=yuv420p[v]')
# 効果音：3・2・1 のピッ、正解のピンポン、オチのポン
fx = []
for n in ('q2', 'q1'): s = st[n]; fx.append(f"0.22*sin(2*PI*880*(t-{s}))*exp(-30*(t-{s}))*gte(t,{s})*lt(t,{s+0.3:.2f})")
s = st['ans']; fx.append(f"0.16*(sin(2*PI*1318*(t-{s}))+sin(2*PI*1760*(t-{s})))*exp(-6*(t-{s}))*gte(t,{s})*lt(t,{s+0.8:.2f})")
s = st['end']; fx.append(f"0.35*sin(2*PI*(520-260*(t-{s}))*(t-{s}))*exp(-9*(t-{s}))*gte(t,{s:.2f})*lt(t,{s+0.5:.2f})")
ai = k + len(T)
inp += ['-f', 'lavfi', '-t', str(total), '-i', f"aevalsrc='{'+'.join(fx)}':s=44100"]
fl.append(f'[{ai}:a]aformat=channel_layouts=stereo:sample_rates=44100[fx]')
# 声：問いかけ 0.1秒、正解の単語 2回、例文
vs = [(V['q'], 0.1), (V['word'], st['ans'] + 0.1), (V['word'], st['ans'] + 0.1 + dw + 0.35), (V['ex'], st['ex'] + 0.25)]
for i, (f, at) in enumerate(vs):
    inp += ['-i', f]
    fl.append(f'[{ai+1+i}:a]aformat=channel_layouts=stereo:sample_rates=44100,adelay={int(at*1000)}|{int(at*1000)}[v{i}]')
mix = '[fx]' + ''.join(f'[v{i}]' for i in range(len(vs)))
n_in = 1 + len(vs)
if a.bgm:
    inp += ['-stream_loop', '-1', '-t', str(total), '-i', a.bgm]
    fl.append(f'[{ai+1+len(vs)}:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=-18dB,afade=t=out:st={total-0.6}:d=0.6[bg2]')
    mix += '[bg2]'; n_in += 1
fl.append(f'{mix}amix=inputs={n_in}:normalize=0:duration=first,alimiter=limit=0.95[au]')
run(*inp, '-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[au]', '-t', str(total),
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', a.out)
print(a.out, total, T)
