#!/usr/bin/env python3
"""かんじい ショート（世界の版）を組み立てる。2026-12-17 試作
場面の動画（5秒・9:16）を画面いっぱいに敷き、行き来（往復）でつないで全体の長さにのばす。
その上に frames_world.js の透明な画面を時間で切り替えて重ね、声を置く。

usage: python3 build_world.py <frames_dir> <scene.mp4> <voice_dir> <out.mp4> [--bgm bgm.wav]
voice_dir: w.wav（単語）, e.wav（例文）, taro_A|B|C.wav（せいかいは〜）
"""
import subprocess, sys, os, json
fr, scene, vd, out = sys.argv[1:5]
bgm = sys.argv[sys.argv.index('--bgm')+1] if '--bgm' in sys.argv else None
ans = sys.argv[sys.argv.index('--ans')+1] if '--ans' in sys.argv else 'A'
# 画面の時間割（秒）
T = [('q',0,2.5),('q3',2.5,3.5),('q2',3.5,4.5),('q1',4.5,5.5),('ans',5.5,8.0),('ex',8.0,12.5),('end',12.5,15.0)]
DUR = 15.0
# 声（ファイル, 始まり）
V = [('w.wav',0.4),(f'taro_{ans}.wav',5.6),('w.wav',7.5),('e.wav',8.3)]
# voice_dir に plan.json があれば、時間割と声をそちらで決める
# 例 {"dur":16,"T":[["q",0,3.5],...],"V":[["guru_q.wav",0.3],...]}
pj = os.path.join(vd,'plan.json')
if os.path.exists(pj):
    P = json.load(open(pj)); DUR = P['dur']; T = [tuple(x) for x in P['T']]; V = [tuple(x) for x in P['V']]
KA = None
if os.path.exists(pj): KA = json.load(open(pj)).get('karaoke')  # {"voice":"renge_e.wav","at":9.6}

def karaoke_times(wav, U):
    """例文の声の無音で声のかたまりに分け、かたまりの中は読み（かな）の数で時間を割る。各単位の読み始め（秒）を返す"""
    import re
    de = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
    log = subprocess.run(['ffmpeg','-nostdin','-v','info','-i',wav,'-af','silencedetect=n=-40dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    ch = []; cur = 0.0
    for a, b in zip(ss, se):
        if a - cur > 0.15: ch.append((cur, a))
        cur = b
    if de - cur > 0.15: ch.append((cur, de))
    P = set('、。「」！？!?')
    def wt(u):
        if u['t'] in P: return 0
        r = u.get('rt') or u['t']
        return sum(0.5 if c in 'ゃゅょっャュョッー' else 1 for c in r)
    G = [[]]
    for i, u in enumerate(U):
        if u['t'] == '「' and G[-1]: G.append([])
        G[-1].append(i)
        if u['t'] in '、」' and i < len(U)-1: G.append([])
    G = [g for g in G if g]
    if len(G) != len(ch): G = [list(range(len(U)))]; ch = [(ch[0][0], ch[-1][1])] if ch else [(0, de)]
    st = [0.0]*len(U)
    for g, (c0, c1) in zip(G, ch):
        W = sum(wt(U[i]) for i in g) or 1; t = c0
        for i in g: st[i] = t; t += (c1-c0)*wt(U[i])/W
    return st

if KA is None and os.path.exists(os.path.join(vd,'e.wav')): KA = {'voice':'e.wav','at':8.3}
if not KA or not os.path.exists(os.path.join(fr,'karaoke.json')):
    sys.exit('止めました：例文のカラオケ（文字追いかけ）は必須です。plan.json に "karaoke": {"voice": 例文の声, "at": 始まり秒} を書き、frames_world.js で ex_kNN.png を作ってください')
if KA:  # 例文のカラオケ（必須）：ex を ex_kNN.png の並びに置きかえる
    U = json.load(open(os.path.join(fr,'karaoke.json')))
    st = karaoke_times(os.path.join(vd, KA['voice']), U)
    ex = [x for x in T if x[0]=='ex'][0]; T = [x for x in T if x[0]!='ex']
    seq = [(ex[1], 'ex')] + [(KA['at']+st[k], f'ex_k{k+1:02d}') for k in range(len(U))]
    for j,(t0,n) in enumerate(seq):
        t1 = seq[j+1][0] if j+1 < len(seq) else ex[2]
        if t1 > t0: T.append((n, t0, min(t1, ex[2])))
    T.sort(key=lambda x: x[1])
inp = ['-stream_loop','-1','-i','/tmp/_pp.mp4']
# 往復の動画を先に作る（端で跳ばないように）
subprocess.run(['ffmpeg','-v','error','-y','-i',scene,'-filter_complex',
  '[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[v]',
  '-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','18','/tmp/_pp.mp4'],check=True)
for s,_,_ in T: inp += ['-loop','1','-i',os.path.join(fr,s+'.png')]
for f,_ in V: inp += ['-i',os.path.join(vd,f)]
if bgm: inp += ['-stream_loop','-1','-i',bgm]
fc = '[0:v]trim=0:%s,setpts=PTS-STARTPTS[b0];' % DUR
last='b0'
for i,(s,a,b) in enumerate(T):
    fc += f"[{i+1}:v]format=rgba[o{i}];[{last}][o{i}]overlay=0:0:enable='between(t,{a},{b-0.001})'[b{i+1}];"
    last=f'b{i+1}'
fc += f'[{last}]format=yuv420p[v];'
n0 = 1+len(T); al=[]
for j,(f,t) in enumerate(V):
    fc += f'[{n0+j}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)},volume=1.3[a{j}];'; al.append(f'[a{j}]')
if bgm:
    fc += f'[{n0+len(V)}:a]aresample=44100,aformat=channel_layouts=stereo,volume=-17dB,atrim=0:{DUR},afade=t=out:st={DUR-1}:d=1[bg];'; al.append('[bg]')
fc += ''.join(al)+f'amix=inputs={len(al)}:normalize=0:duration=longest,atrim=0:{DUR}[a]'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(DUR),
  '-c:v','libx264','-preset','veryfast','-crf','20','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
print('ok', out)
