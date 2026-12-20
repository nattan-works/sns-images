"""v7（隠れない配置）の組み立て。
画面（frames_safe/<file>/*.png）＋ 動くイラスト（Higgsfield seedance の5秒動画を往復させてループ）を枠に重ね、声を合わせる。
動かない日は、場面の絵を止め絵にした tmp/boom_<file>.mp4（720x588、10秒）を作って同じように使う。
声: 問題=アプリの声で単語1回 / 正解=太郎「せいかいは、〇！」→単語2回 / 例文=例文の声
使い方（quiz.json と aud/ がある場所で）: python3 build_safe.py <file> - <out.mp4>
  - tmp/boom_<file>.mp4：720x1280 の動き（または止め絵）を y=410 から 720x588 に切り抜き、前→逆でつないだもの
  - aud/<file>_w.wav（単語）・aud/<file>_e.wav（例文）・aud/taro_A|B|C.wav（太郎「せいかいは、〇！」）
  - A の辞書（単語と例文の声の長さ）は語ごとに足す（ffprobe で測る）"""
import json, subprocess, sys, os, re
from PIL import Image, ImageDraw
f, anim, out = sys.argv[1:4]
cy = int(sys.argv[4]) if len(sys.argv)>4 else 410
A={'02_itadakimasu':(1.056,4.608),'03_oshi':(0.72,3.888),'04_senpai':(0.912,4.176),'05_onsen':(0.768,3.024),'06_mochi':(0.72,2.424),'07_jinja':(0.816,2.64)}
w=[x for x in json.load(open('quiz.json')) if x['file']==f][0]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
dw,de=A[f] if f in A else (dur(f'aud/{f}_w.wav'),dur(f'aud/{f}_e.wav'))
tp=f"aud/taro_{'ABC'[w['answer']]}.wav"; td=dur(tp)
wa=f'aud/{f}_w.wav'; ea=f'aud/{f}_e.wav'
t={'q':max(1.8,0.3+dw+0.5),'q3':1.0,'q2':1.0,'q1':1.0,'ans':max(3.2,0.3+td+0.25+dw*2+0.5+0.9),'example':max(4.0,0.3+de+1.2),'end':2.8}
names=list(t); total=sum(t.values())
st=lambda n: sum(t[k] for k in names[:names.index(n)])
os.makedirs('tmp',exist_ok=True)
boom=f'tmp/boom_{f}.mp4'
G={'main':(250,690,580,474),'ex':(280,262,520,425),'end':(215,900,650,531)}
for k,(x,y,ww,hh) in G.items():
    m=Image.new('L',(ww,hh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,ww-1,hh-1),40,fill=255); m.save(f'tmp/mask7_{k}.png')
inp=[]; fl=[]
for i,n in enumerate(names):
    inp+=['-loop','1','-t','%.2f'%t[n],'-i',f'frames_safe/{f}/{n}.png']; fl.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}]')
fl.append(''.join(f'[v{i}]' for i in range(len(names)))+f'concat=n={len(names)}:v=1:a=0[base]')
b=len(names); inp+=['-stream_loop','-1','-t','%.2f'%total,'-i',boom]
fl.append(f'[{b}:v]setpts=PTS-STARTPTS,split=3[s0][s1][s2]')
seg={'main':(0,st('example')),'ex':(st('example'),st('end')),'end':(st('end'),total)}
cur='base'
for j,(k,(x,y,ww,hh)) in enumerate(G.items()):
    mi=b+1+j; inp+=['-loop','1','-t','%.2f'%total,'-i',f'tmp/mask7_{k}.png']
    fl.append(f'[s{j}]scale={ww}:{hh}[sc{j}];[{mi}:v]format=gray,scale={ww}:{hh}[m{j}];[sc{j}][m{j}]alphamerge[al{j}]')
    a0,a1=seg[k]; nxt=f'o{j}'
    fl.append(f"[{cur}][al{j}]overlay={x}:{y}:enable='between(t,{a0:.2f},{a1-0.001:.2f})'[{nxt}]"); cur=nxt
a=st('ans')+0.3
plays=[(wa,0.3),(tp,a),(wa,a+td+0.25),(wa,a+td+0.25+dw+0.5),(ea,st('example')+0.3)]
base_idx=b+4
for k,(p,s) in enumerate(plays):
    inp+=['-i',p]; ms=int(s*1000); fl.append(f'[{base_idx+k}:a]adelay={ms}|{ms}[a{k}]')
fl.append(''.join(f'[a{k}]' for k in range(len(plays)))+f'amix=inputs={len(plays)}:normalize=0,apad,atrim=0:{total:.2f}[a]')
subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map',f'[{cur}]','-map','[a]','-t','%.2f'%total,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart',out],check=True)
print(out,'%.1fs'%total)
