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
