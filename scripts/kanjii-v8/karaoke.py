"""例文のカラオケ（読み上げに合わせて色が変わる）を 1 本の透明動画 example.mov にする（2026-12-13 本人の希望）。
frames/<file>/example.png（色なし）と example_kNN.png（NN 個目まで色つき）、karaoke.json（文字の単位）を使う。
声 aud/<file>_e.wav の無音（、や「」の間）で声のかたまりに分け、かたまりの中は読みの長さ（かなの数）で時間を割る。
usage: python3 karaoke.py <file> [frames_dir]  → frames_dir/<file>/example.mov（長さは build_v8 の例文の長さと同じ）"""
import sys, json, subprocess, re, os
f = sys.argv[1]; FR = sys.argv[2] if len(sys.argv) > 2 else 'frames'
d = f'{FR}/{f}'; U = json.load(open(f'{d}/karaoke.json')); wav = f'aud/{f}_e.wav'
de = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
T = round(0.25 + de + 0.5, 2); V0 = 0.25  # build_v8 と同じ：例文の画面の 0.25 秒後に声
log = subprocess.run(['ffmpeg','-nostdin','-v','info','-i',wav,'-af','silencedetect=n=-40dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
chunks = []; cur = 0.0
for a, b in zip(ss, se):
    if a - cur > 0.15: chunks.append((cur, a))
    cur = b
if de - cur > 0.15: chunks.append((cur, de))
P = set('、。「」！？!?')
def wt(u):
    if u['t'] in P: return 0
    if u.get('rt'): return sum(0.5 if c in 'ゃゅょっャュョッー' else 1 for c in u['rt'])
    return 0.5 if u['t'] in 'ゃゅょっャュョッー' else 1
# 文をかたまりに分ける（、 のあと / 「 の前 / 」 のあと）
groups = [[]]
for i, u in enumerate(U):
    if u['t'] == '「' and groups[-1]: groups.append([])
    groups[-1].append(i)
    if u['t'] in '、」' and i < len(U) - 1: groups.append([])
groups = [g for g in groups if g]
if len(groups) != len(chunks):  # 合わないときは全部を1つのかたまりとして割る
    groups = [list(range(len(U)))]; chunks = [(chunks[0][0], chunks[-1][1])] if chunks else [(0, de)]
start = [None] * len(U)
for g, (c0, c1) in zip(groups, chunks):
    W = sum(wt(U[i]) for i in g) or 1; t = c0
    for i in g:
        start[i] = t; t += (c1 - c0) * wt(U[i]) / W
# k 枚目（k 個目まで色）は、k 個目の単位が読まれ始めたときから
ev = [(0.0, 'example.png')] + [(V0 + start[k-1], f'example_k{k:02d}.png') for k in range(1, len(U) + 1)]
ev.sort(key=lambda x: x[0])
lines = []
for j, (t0, fn) in enumerate(ev):
    t1 = ev[j+1][0] if j + 1 < len(ev) else T
    if t1 - t0 <= 0.001: continue
    lines += [f"file '{os.path.abspath(d)}/{fn}'", f'duration {t1-t0:.3f}']
lines.append(f"file '{os.path.abspath(d)}/{ev[-1][1]}'")
open(f'{d}/karaoke.txt', 'w').write('\n'.join(lines) + '\n')
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',f'{d}/karaoke.txt','-vf','fps=30,format=rgba','-t',str(T),'-c:v','png',f'{d}/example.mov'], check=True)
print(f, 'chunks', len(chunks), 'groups', len(groups), 'T', T)
