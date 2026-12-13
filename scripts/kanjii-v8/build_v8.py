"""v8（約12秒・0秒目から問題・最後に「友だちに出してみて」）の組み立て。2026-12-13
画面（frames/<file>/*.png）＋ 絵（動く動画 or 止め絵）＋ 声 ＋（必要なら）BGM で mp4 にする。
使い方: python3 build_v8.py <file> <絵.png|動き.mp4> <out.mp4> [--crop Y] [--bgm bgm.wav]
  - 絵/動きは 720x1280 にして、y=Y（初期 410）から 720x588 を切り抜いて枠に入れる。動きは前→逆でつないでループ
  - 声: aud/<file>_w.wav（単語）、aud/taro_A|B|C.wav（太郎「せいかいは、〇！」）
  - --bgm を付けると BGM を小さく（-17dB）重ねる（X・スレッズ・YouTube 用）。付けないと声だけ（インスタ用）
流れ: 問題 1.3秒（単語の声）→ 3・2・1（各1秒、カチッという音）→ 答え（太郎→単語）→ 例文（例文の声）→ 最後（オチがあれば2.8秒）"""
import json, subprocess, sys, os, argparse
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--crop', type=int, default=410); ap.add_argument('--zoom', type=float, default=1.0)  # 1より大きいと広く写す（左右は背景色でのばす）
ap.add_argument('--bgm'); ap.add_argument('--endsrc', help='最後の画面（オチ）に入れる別の絵'); ap.add_argument('--endcrop', type=int, default=260); ap.add_argument('--endzoom', type=float, default=1.45); ap.add_argument('--quiz', default='quiz.json'); ap.add_argument('--frames', default='frames'); ap.add_argument('--bigzoom', type=float, default=1.0, help='大きい絵の版で、絵を少し小さく（左右はぼかした同じ絵で埋める）'); ap.add_argument('--endbigzoom', type=float, default=1.0); ap.add_argument('--endbig', type=int, default=150, help='大きい絵の版で、オチの絵を切り出す y'); ap.add_argument('--plain', action='store_true', help='v11（2026-12-13 本人「大きな画像の方が良い」「作り直そう」）：上25%が無地の壁・キャラが横一列・下は床、に作り直した絵を画面いっぱいに出す。--big / --endbig は上に持ち上げる量（キャラの足が 1165 より上に来るように）'); ap.add_argument('--square', action='store_true', help='v10（2026-12-13 本人「キャラクターが消えてるから、全部出すように」）：絵のまん中の正方形（キャラが入っている部分）を切らずに 706x706 で y 456〜1162 に置く。まわりは同じ絵のぼかし'); ap.add_argument('--full', action='store_true', help='v9（2026-12-13 本人「下の空白をなくして」）：絵を画面の下まで広げる（文字の帯は今の位置のまま）'); ap.add_argument('--big', type=int, default=None, help='大きい絵の版：動きを横1080にして、この y から 1080x1170 を上に敷く')
a = ap.parse_args(); f = a.file
w = [x for x in json.load(open(a.quiz)) if x['file'] == f][0]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
wa = f'aud/{f}_w.wav'; dw = dur(wa)
tp = f"aud/taro_{'ABC'[w['answer']]}.wav" if 'answer' in w else None; td = dur(tp) if tp else 0

SQ, SQY = 706, 456  # 上の文字（〜460）と下の帯（1170〜）の間に、キャラに文字がかからないように置く
def sqfit(tag='a'):
    """絵（9:16）のまん中の正方形（上から 21.9%〜78.1%。キャラはこの中）を SQ x SQ にして (540-SQ/2, SQY) に置く。下の帯（1170〜）にかからない"""
    return (f'scale=1080:1920,split[{tag}1][{tag}2];[{tag}2]boxblur=30:2,eq=brightness=0.04[{tag}bg];'
            f'[{tag}1]crop=1080:1080:0:420,scale={SQ}:{SQ}[{tag}s];[{tag}bg][{tag}s]overlay={(1080-SQ)//2}:{SQY},setsar=1')
def plainfit(dy, tag='a'):
    """絵を 1080x1920 にして dy だけ上に持ち上げる。下にできたすき間は、絵のいちばん下（床）を引きのばしてうめる"""
    h = 1920 - dy
    return (f'scale=1080:1920,crop=1080:{h}:0:{dy},split[{tag}3][{tag}4];[{tag}4]crop=1080:120:0:{h-120},scale=1080:{dy+120},boxblur=10:1[{tag}ex];'
            f'[{tag}3]pad=1080:1920:0:0[{tag}p];[{tag}p][{tag}ex]overlay=0:{h-120},setsar=1') if dy > 0 else 'scale=1080:1920,setsar=1'
def bigfit(z, y, tag='a'):
    if a.plain: return plainfit(y, tag)
    if a.square: return sqfit(tag)
    if a.full: return fullfit(z, y, tag)
    return bigfit0(z, y)
def fullfit(z, y, tag='a'):
    """bigfit と同じ位置で、上から y を切り落とし、下は 1920 まで絵の続き（足りない分は絵のいちばん下をぼかしてのばす）
    オチの絵（tag='e'）は下がクリーム色の余白なので、絵の 80% の高さで切って、その下を絵の色のぼかしでのばす"""
    w = int(1080*min(z,1.0))//2*2
    base = f'scale=1080:1920,split[{tag}1][{tag}2];[{tag}2]boxblur=30:2,eq=brightness=0.04[{tag}bg];[{tag}1]scale={w}:-2[{tag}s];[{tag}bg][{tag}s]overlay={(1080-w)//2}:{(1920-w*16//9)//2}' if z < 1.0 else 'scale=1080:1920'
    h = 1920 - y
    if tag == 'e':
        hz = 1920 if z >= 1.0 else (1920-w*16//9)//2 + w*16//9
        h = min(h, int(hz*0.80) - y) if z >= 1.0 else min(h, (1920-w*16//9)//2 + int(w*16//9*0.80) - y)
    return (f'{base},crop=1080:{h}:0:{y},split[{tag}3][{tag}4];[{tag}4]crop=1080:160:0:{h-160},scale=1080:{1920-h+160},boxblur=24:2[{tag}ex];'
            f'[{tag}3]pad=1080:1920:0:0[{tag}p];[{tag}p][{tag}ex]overlay=0:{h-160},setsar=1')
def bigfit0(z, y):
    """横1080の絵を z 倍にして中央に置き、左右はぼかした同じ絵で埋め、y から 1080x1170 を切り出す"""
    if z >= 1.0: return f'scale=1080:-2,crop=1080:1170:0:{y}'
    w = int(1080*z)//2*2
    return f'scale=1080:-2,split[fa][fb];[fb]boxblur=30:2,eq=brightness=0.04[fbg];[fa]scale={w}:-2[fs];[fbg][fs]overlay={(1080-w)//2}:{(1920-w*16//9)//2},crop=1080:1170:0:{y}'
say = w.get('kind') == 'say'
if say:  # 「In Japan, we say…」：問いかけ 2.6秒 → 答え（単語2回）→ 例文 → オチ
    t = {'q':2.6,'ans':round(0.2+dw+0.4+dw+0.6,2),'example':2.4,'end':2.0}
else:
    t = {'q':1.3,'q3':1.0,'q2':1.0,'q1':1.0,'ans':round(0.1+td+0.15+dw+0.45,2),'example':2.4,'end':2.0}
ea = f'aud/{f}_e.wav'; de = dur(ea)
t['example'] = round(0.25+de+0.5, 2)  # 例文は声で読む（2026-12-13 本人「例文読むのはやめないで」）
if w.get('ochi'): t['end']=2.8  # オチを読む時間
if a.big is not None and not say: t['tail']=0.5  # 最後に問題の画面へ一瞬もどして、くり返し見やすくする（2026-12-13）
names = list(t); total = sum(t.values()); st = lambda n: sum(t[k] for k in names[:names.index(n)])
os.makedirs('tmp', exist_ok=True)
# 絵 → 720x588 のループ素材
boom = f'tmp/boom8_{f}.mp4'
W = int(720*a.zoom)//2*2; H = int(588*a.zoom)//2*2
fit = f'crop=720:588:0:{a.crop}' if a.zoom == 1.0 else f'split[f][g];[g]scale={W}:-2,crop={W}:1280,boxblur=30:2,eq=brightness=0.04[bg];[bg][f]overlay={(W-720)//2}:0,crop={W}:{H}:0:{a.crop},scale=720:588'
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
    mov = f"{a.frames}/{f}/example.mov"
    if n == 'example' and os.path.exists(mov):  # 例文はカラオケの動画（karaoke.py で作る）
        inp += ['-t','%.2f'%t[n],'-i',mov]
    else:
        inp += ['-loop','1','-t','%.2f'%t[n],'-i',f"{a.frames}/{f}/{'q' if n=='tail' else n}.png"]
    fl.append(f'[{i}:v]fps=30,scale=1080:1920,setsar=1,format=rgba,setpts=PTS-STARTPTS[v{i}]')
fl.append(''.join(f'[v{i}]' for i in range(len(names)))+f'concat=n={len(names)}:v=1:a=0'+('[fr]' if a.big is not None else ',format=yuv420p[base]'))
b = len(names); inp += ['-stream_loop','-1','-t','%.2f'%total,'-i',boom]
endboom = None
if a.endsrc and a.big is None:  # 大きい絵の版ではこの小さい枠は使わない
    endboom = f'tmp/boom8_{f}_end.mp4'
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-loop','1','-t','10','-i',a.endsrc,'-vf',(lambda W,H: f'scale=720:1280,split[f][g];[g]scale={W}:-2,crop={W}:1280,boxblur=30:2,eq=brightness=0.04[bg];[bg][f]overlay={(W-720)//2}:0,crop={W}:{H}:0:{a.endcrop},scale=720:588,fps=30,format=yuv420p')(int(720*a.endzoom)//2*2,int(588*a.endzoom)//2*2),'-c:v','libx264','-preset','veryfast','-crf','18',endboom], check=True)
fl.append(f'[{b}:v]setpts=PTS-STARTPTS,split=3[s0][s1][s2]' if a.big is None else f'[{b}:v]nullsink')
seg = {'main':(0,0.001) if a.big is not None else (0,st('example')),'ex':(st('example'),st('end')),'end':(st('end'),total)}
cur = 'base'
for j,(k,(x,y,ww,hh)) in enumerate(G.items()):
    mi = b+1+j; inp += ['-loop','1','-t','%.2f'%total,'-i',f'tmp/mask7_{k}.png']
    if a.big is not None: continue  # 大きい絵の版では小さい枠を使わない（入力の番号をそろえるため読み込みだけする）
    fl.append(f'[s{j}]scale={ww}:{hh}[sc{j}];[{mi}:v]format=gray,scale={ww}:{hh}[m{j}];[sc{j}][m{j}]alphamerge[al{j}]')
    a0,a1 = seg[k]; nxt = f'o{j}'
    fl.append(f"[{cur}][al{j}]overlay={x}:{y}:enable='between(t,{a0:.2f},{a1-0.001:.2f})'[{nxt}]"); cur = nxt
an = st('ans')+0.1
plays = [(wa,st('ans')+0.2),(wa,st('ans')+0.2+dw+0.4),(ea,st('example')+0.25)] if say else [(wa,0.15),(tp,an),(wa,an+td+0.15),(ea,st('example')+0.25)]
ai = b+4
for k,(p,s) in enumerate(plays):
    inp += ['-i',p]; ms = int(s*1000); fl.append(f'[{ai+k}:a]aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]')
# 3・2・1 のカチッという音（数式で作った短い音）
q3 = st('q3') if not say else 999
te = st('end') if w.get('ochi') else 999
# オチの「ポン！」（音が下がる短い音＋キラッ）。数式だけで作るオリジナルの音（2026-12-13）
pon = f"+0.35*sin(2*PI*(620*(t-{te})-900*(t-{te})*(t-{te})))*exp(-14*(t-{te}))*gte(t,{te})*lt(t,{te}+0.35)+0.12*sin(2*PI*2093*(t-{te}-0.1))*exp(-10*(t-{te}-0.1))*gte(t,{te}+0.1)*lt(t,{te}+0.6)"
inp += ['-f','lavfi','-t','%.2f'%total,'-i',f"aevalsrc='0.18*sin(2*PI*1200*(t-{q3}))*exp(-40*mod(t-{q3},1.0))*gte(t,{q3})*lt(t,{q3+3.0}){pon}':s=44100"]
fl.append(f'[{ai+len(plays)}:a]aformat=channel_layouts=stereo[tk]'); mixin = ''.join(f'[a{k}]' for k in range(len(plays)))+'[tk]'; nmix = len(plays)+1
if a.bgm:
    inp += ['-stream_loop','-1','-t','%.2f'%total,'-i',a.bgm]
    fl.append(f'[{ai+len(plays)+1}:a]aformat=channel_layouts=stereo,volume=-17dB,afade=t=out:st={total-0.6:.2f}:d=0.6[bg]'); mixin += '[bg]'; nmix += 1
fl.append(f'{mixin}amix=inputs={nmix}:normalize=0,apad,atrim=0:{total:.2f}[a]')
if a.big is not None:
    bi = len([x for x in inp if x=='-i'])
    bigboom = f'tmp/bigboom_{f}' + ('_pl' if a.plain else '_sq' if a.square else '_full' if a.full else '') + '.mp4'
    if a.src.endswith('.mp4'):
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',a.src,'-filter_complex',f'[0:v]fps=30,{bigfit(a.bigzoom,a.big,"s")},split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',bigboom], check=True)
    else:
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-loop','1','-t','10','-i',a.src,'-filter_complex',f'[0:v]fps=30,{bigfit(a.bigzoom,a.big)},format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',bigboom], check=True)
    inp += ['-stream_loop','-1','-t','%.2f'%total,'-i',bigboom]
    bgf = f'[{bi}:v]setpts=PTS-STARTPTS[bv0]'
    if a.endsrc:  # 最後の場面はオチの絵に切りかえる
        inp += (['-stream_loop','-1','-t','%.2f'%total,'-i',a.endsrc] if a.endsrc.endswith('.mp4') else ['-loop','1','-t','%.2f'%total,'-i',a.endsrc])  # オチも動く絵にできる（mp4）
        bgf += f";[{bi+1}:v]fps=30,"+(f"setpts=PTS-STARTPTS+{st('end'):.2f}/TB," if a.endsrc.endswith('.mp4') else '')+f"{bigfit(a.endbigzoom,a.endbig,'e')}[eb];[bv0][eb]overlay=0:0:enable='between(t,{st('end'):.2f},{(st('tail') if 'tail' in t else total)-0.001:.2f})'[bv]"
        endboom = None
    else:
        bgf += ';[bv0]null[bv]'
    fl.append(bgf+f";color=c=0xFBF2E9:s=1080x1920:d={total:.2f}:r=30[cv];[cv][bv]overlay=0:0:shortest=0[bb];[bb][fr]overlay=0:0,format=yuv420p[base]")
subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map',f'[{cur}]','-map','[a]','-t','%.2f'%total,
    '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart',a.out], check=True)
print(a.out, '%.1fs' % total)
# オチの絵：最後の画面の枠だけ別の絵に差し替える（2回目の書き出し）
if endboom:
    x,y,ww,hh = G['end']; a0 = st('end'); tmpo = a.out + '.tmp.mp4'; os.replace(a.out, tmpo)
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',tmpo,'-stream_loop','-1','-i',endboom,'-loop','1','-i','tmp/mask7_end.png','-filter_complex',
        f"[1:v]setpts=PTS-STARTPTS+{a0}/TB,scale={ww}:{hh}[e];[2:v]format=gray,scale={ww}:{hh}[m];[e][m]alphamerge[em];[0:v][em]overlay={x}:{y}:enable='gte(t,{a0:.2f})':eof_action=pass[v]",
        '-map','[v]','-map','0:a','-t','%.2f'%total,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',a.out], check=True)
    os.remove(tmpo); print('end image replaced')
