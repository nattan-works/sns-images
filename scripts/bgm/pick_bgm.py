#!/usr/bin/env python3
"""かんじいの曲をランダムに選ぶ（2026-12-26 本人「ランダムでいいし、ふさわしい音楽がなかったら作っていいよ」）。前の回と同じ曲は選ばない。
使い方: python3 scripts/bgm/pick_bgm.py 2026-12-29 やばい            … 選んで used_kanjii.json に記録
        python3 scripts/bgm/pick_bgm.py 2027-01-01 お正月 02 04      … 雰囲気に合う曲だけから選ぶ（番号は 01〜）"""
import json,random,sys,pathlib
D=pathlib.Path(__file__).parent;L=D/'used_kanjii.json';u=json.loads(L.read_text()) if L.exists() else []
S={p.stem.replace('bgm_kanjii','').strip('_') or '01':p.name for p in sorted(D.glob('bgm_kanjii*.wav'))}
day,word,*only=sys.argv[1:];r=next((x for x in u if x['日']==day),None)
if not r:
    last=max((x for x in u if x['日']<day),key=lambda x:x['日'],default={}).get('曲');nxt=min((x for x in u if x['日']>day),key=lambda x:x['日'],default={}).get('曲')
    c=[v for k,v in S.items() if (not only or k in only) and v not in(last,nxt)]
    if not c: sys.exit('選べる曲がない。合う曲を新しく作る')
    r={'日':day,'単語':word,'曲':random.choice(c)};u.append(r);u.sort(key=lambda x:x['日']);L.write_text(json.dumps(u,ensure_ascii=False,indent=1))
print(r['曲'])
