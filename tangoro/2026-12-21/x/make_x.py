"""たんごろう X 朝7:30 の画像（スレッズの新しい形と同じ見た目。答えは夜7時のリールなので帯の時間だけ変える）。python3 make_x.py"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R='../../../scripts/'
SRC={'1221':('../threads-v2/1221_am.json','../v22power/ill/1221_scene.png'),
     '1222':('../v27quickly/threads/quickly_am.json','../v27quickly/ill/quickly_scene.png')}
for d in ['1223','1224','1225','1226','1227']:
    SRC[d]=(f'../threads-v2/{d}_am.json',f'../v22power/ill/{d}_scene.png')
for d,(sp,sc) in SRC.items():
    s=json.load(open(sp)); s['save']='わからなかったら保存 → 夜7時に答え合わせ'
    json.dump(s,open(f'{d}_x_am.json','w'),ensure_ascii=False,indent=1)
    subprocess.run(['python3',R+'tangoro_threads_v2.py',sc,f'{d}-x-mondai.jpg',f'{d}_x_am.json'],check=True)
print('done')
