"""たんごろう X 夜7時の動画：インスタ版（v25voice の _ig.json）をもとに、YouTube と同じ形にする。
最後の声は「わからなかったら、もう1回見てね！」で固定、BGMあり、最初の画面へ戻るループ。12/22 は v27quickly の yt 版をそのまま使う。
使い方: python3 make_x_video.py（v25voice フォルダから相対で動く）"""
import json, subprocess, os, glob
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(here,'../v25voice'))
S='../../../scripts/'
for f in sorted(glob.glob('12*_ig.json')):
    d=f[:4]
    if d=='1222': continue
    s=json.load(open(f))
    fix=lambda v: ('../v25voice/'+v) if isinstance(v,str) and v.startswith('voice/') else v
    s['voices']=[[fix(a),b] for a,b in s['voices']]
    vt=s['voices'][-1][1]
    s['voices'][-1]=['../v25voice/voice/1221_end_hochan.wav',vt]
    s['send']=[s['send'][0],'わからなかったら もう1回見てね 🔁']
    s['request']='rewatch_voice'
    s['T']['end']=round(vt+2.79+0.55,2)
    xs=f'../x/{d}_x.json'; json.dump(s,open(xs,'w'),ensure_ascii=False,indent=1)
    raw=f'../x/{d}_x_raw.mp4'
    subprocess.run(['python3',S+'quiz-min/build_min.py',xs,raw],check=True)
    subprocess.run(['bash',S+'yt-loop/loop_end.sh',raw,f'../x/{d}_tangoro_x.mp4'],check=True)
    os.remove(raw)
print('done')
