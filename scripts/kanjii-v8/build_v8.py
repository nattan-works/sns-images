"""v8（約12秒・0秒目から問題・最後に「友だちに出してみて」）の組み立て。2026-12-13
画面（frames/<file>/*.png）＋ 絵（動く動画 or 止め絵）＋ 声 ＋（必要なら）BGM で mp4 にする。
使い方: python3 build_v8.py <file> <絵.png|動き.mp4> <out.mp4> [--crop Y] [--bgm bgm.wav]
  - 絵/動きは 720x1280 にして、y=Y（初期 410）から 720x588 を切り抜いて枠に入れる。動きは前→逆でつないでループ
  - 声: aud/<file>_w.wav（単語）、aud/taro_A|B|C.wav（太郎「せいかいは、〇！」）
  - --bgm を付けると BGM を小さく（-17dB）重ねる（X・スレッズ・YouTube 用）。付けないと声だけ（インスタ用）
流れ: 問題 1.3秒（単語の声）→ 3・2・1（各1秒、カチッという音）→ 答え（太郎→単語）→ 例文 2.4秒（単語もう1回）→ 最後 2.0秒"""
import json, subprocess, sys, os, argparse
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--crop', type=int, default=410); ap.add_argument('--zoom', type=float, default=1.0)  # 1より大きいと広く写す（左右は背景色でのばす）
ap.add_argument('--bgm'); ap.add_argument('--quiz', default='quiz.json')
a = ap.parse_args(); f = a.file
w = [x for x in json.load(open(a.quiz)) if x['file'] == f][0]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
wa = f'aud/{f}_w.wav'; dw = dur(wa)
tp = f"aud/taro_{'ABC'[w['answer']]}.wav"; td = dur(tp)
t = {'q':1.3,'q3':1.0,'q2':1.0,'q1':1.0,'ans':round(0.1+td+0.15+dw+0.45,2),'example':2.4,'end':2.0}
names = list(t); total = sum(t.values()); st = lambda n: sum(t[k] for k in names[:names.index(n)])
os.makedirs('tmp', exist_ok=True)
# 絵 → 720x588 のループ素材
boom = f'tmp/boom8_{f}.mp4'
W = int(720*a.zoom)//2*2; H = int(588*a.zoom)//2*2
fit = f'crop=720:588:0:{a.crop}' if a.zoom == 1.0 else f'pad={W}:1280:{(W-720)//2}:0:color=0xF8EFE6,crop={W}:{H}:0:{a.crop},scale=720:588'
if a.src.endswith('.mp4'):
    subprocess.run(['ffmpeg','-y','-v','error','-i',a.src,'-filter_complex',
        f'[0:v]scale=720:1280,{fit},fps=30,split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0',
        '-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',boom], check=True)
else:
    subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-t','10','-i',a.src,'-vf',
        f'scale=720:1280,{fit},fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',boom], check=True)
G = {'main':(250,690,580,474),'ex':(280,262,520,425),'end':(215,900,650,531)}
for k,(x,y,ww,hh) in G.items():
    m = Image.new('L',(ww,hh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,ww-1,hh-1),40,fill=255); m.save(f'tmp/mask7_{k}.png')
inp = []; fl = []
for i,n in enumerate(names):
    inp += ['-loop','1','-t','%.2f'%t[n],'-i',f'frames/{f}/{n}.png']; fl.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}]')
fl.append(''.join(f'[v{i}]' for i in range(len(names)))+f'concat=n={len(names)}:v=1:a=0[base]')
b = len(names); inp += ['-stream_loop','-1','-t','%.2f'%total,'-i',boom]
fl.append(f'[{b}:v]setpts=PTS-STARTPTS,split=3[s0][s1][s2]')
seg = {'main':(0,st('example')),'ex':(st('example'),st('end')),'end':(st('end'),total)}
cur = 'base'
for j,(k,(x,y,ww,hh)) in enumerate(G.items()):
    mi = b+1+j; inp += ['-loop','1','-t','%.2f'%total,'-i',f'tmp/mask7_{k}.png']
    fl.append(f'[s{j}]scale={ww}:{hh}[sc{j}];[{mi}:v]format=gray,scale={ww}:{hh}[m{j}];[sc{j}][m{j}]alphamerge[al{j}]')
    a0,a1 = seg[k]; nxt = f'o{j}'
    fl.append(f"[{cur}][al{j}]overlay={x}:{y}:enable='between(t,{a0:.2f},{a1-0.001:.2f})'[{nxt}]"); cur = nxt
an = st('ans')+0.1
plays = [(wa,0.15),(tp,an),(wa,an+td+0.15),(wa,st('example')+0.25)]
ai = b+4
for k,(p,s) in enumerate(plays):
    inp += ['-i',p]; ms = int(s*1000); fl.append(f'[{ai+k}:a]aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]')
# 3・2・1 のカチッという音（数式で作った短い音）
q3 = st('q3')
inp += ['-f','lavfi','-t','%.2f'%total,'-i',f"aevalsrc='0.18*sin(2*PI*1200*(t-{q3}))*exp(-40*mod(t-{q3},1.0))*gte(t,{q3})*lt(t,{q3+3.0})':s=44100"]
fl.append(f'[{ai+len(plays)}:a]aformat=channel_layouts=stereo[tk]'); mixin = ''.join(f'[a{k}]' for k in range(len(plays)))+'[tk]'; nmix = len(plays)+1
if a.bgm:
    inp += ['-stream_loop','-1','-t','%.2f'%total,'-i',a.bgm]
    fl.append(f'[{ai+len(plays)+1}:a]aformat=channel_layouts=stereo,volume=-17dB,afade=t=out:st={total-0.6:.2f}:d=0.6[bg]'); mixin += '[bg]'; nmix += 1
fl.append(f'{mixin}amix=inputs={nmix}:normalize=0,apad,atrim=0:{total:.2f}[a]')
subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map',f'[{cur}]','-map','[a]','-t','%.2f'%total,
    '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart',a.out], check=True)
print(a.out, '%.1fs' % total)
