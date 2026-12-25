# 今の予約の設定をそのまま使い、絵・色だけ新しくする（文字・声・時間は変えない）
import json,os
R={'1228_konbini':'../week3/v14save/1228_konbini','1229_yabai':'../week3/v14save/1229_yabai','1231_omisoka':'../week3/omisoka/1231_omisoka','0101_oshogatsu':'../week3/v14save/1230_oshogatsu','0104_kohai':'../week2/v14save/1223_kohai'}
for n,src in R.items():
    d=os.path.dirname(src)
    for kind in('ig','yt'):
        s=json.load(open(f'{src}_{kind}.json'));f=lambda p:os.path.normpath(os.path.join(d,p))
        s['ex_overlay_dir']=f(s['ex_overlay_dir']);s['bgm']=f(s['bgm']);s['voices']=[[f(v[0]),*v[1:]] for v in s['voices']]
        s.update(scene=f'scene/{n}.mp4',ochi_img=f'scene/{n}_ochi.mp4',scene_shift=0,light=True,accent='#223A6E')
        json.dump(s,open(f'{n}_{kind}.json','w'),ensure_ascii=False,indent=1)
        for v in s['voices']: assert os.path.exists(v[0]),v
        assert os.path.exists(s['bgm']) and os.path.isdir(s['ex_overlay_dir'])
