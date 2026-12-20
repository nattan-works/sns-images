"""12/21〜12/27 スレッズ（新しい形）の画像と本文を作る。python3 make_week.py"""
import json, random, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R='../../../scripts/'
YORI={'1221':'だらだらしても、1語だけならできる。','1222':'いそがしい日は、この1語だけでいい。',
 '1223':'冬休みの計画は「1日1語」でいい。','1224':'覚えた1語は、未来の自分へのプレゼント。',
 '1225':'休みの日も、1語なら3秒で終わる。','1226':'始めるのは3秒でいい。','1227':'1語なら、かんたん。'}
# 朝・夕方のお願い（ランダム。保存は必ず入れる）
AM=[('わかったら ♡ だけでOK','わかったら♡だけでOK🙆'),
    ('わかったら 絵文字ひとつでコメントしてね','わかったら絵文字ひとつでコメントしてね🙌'),
    ('友だちにも出してみてね','友だちにも出してみてね👀')]
PM=[('わかった人は ♡ してね','わかった人は♡してね🙆'),
    ('わかった人は 絵文字ひとつでコメントしてね','わかった人は絵文字ひとつでコメントしてね🙌'),
    ('友だちにも教えてあげてね','友だちにも教えてあげてね👀')]
rnd=random.Random(20261221)
CROP={}  # 日ごとの切り出し位置（見て調整）
CROP.update(json.load(open('crop.json')) if os.path.exists('crop.json') else {})
out={}
for d in ['1221','1222','1223','1224','1225','1226','1227']:
    f=[x for x in os.listdir('../v24call') if x.startswith(d) and x.endswith('.json')][0]
    s=json.load(open('../v24call/'+f))
    en=s['answer_big']; ja=s['q_big'].strip('「」'); n=len(en)
    blank=[en[0]]+['_']*(n-2)+[en[-1]]
    grade=s['q_badge'].split('｜')[0]
    power='意外と言えない！' if d=='1221' else s['power_word']
    # ランダムだが偏らないように順番に回す（朝と夕方は別のお願いにする）
    i=['1221','1222','1223','1224','1225','1226','1227'].index(d)
    am=AM[[0,2,1,0,2,1,0][i]]; pm=PM[[1,0,2,1,0,2,1][i]]
    sa={'callout':s['callout_pain'],'grade':grade,'power':power,'ja':ja,'blank':blank,
        'ask':am[0],'save':'わからなかったら保存 → 夕方6時半に答え合わせ','crop_top':CROP.get(d+'am',450)}
    sp={'en':en,'ja':ja,'ex_en':s['example_en'],'ex_ja':s['example_ja'],'yorisoi':YORI[d],
        'ask':pm[0],'save':'まちがえた人は保存して、明日もう1回見てね','crop_top':CROP.get(d+'pm',180)}
    json.dump(sa,open(f'{d}_am.json','w'),ensure_ascii=False,indent=1)
    json.dump(sp,open(f'{d}_pm.json','w'),ensure_ascii=False,indent=1)
    subprocess.run(['python3',R+'tangoro_threads_v2.py',f'../v22power/ill/{d}_scene.png',f'{d}-1-mondai.jpg',f'{d}_am.json'],check=True)
    subprocess.run(['python3',R+'tangoro_threads_v2_pm.py',f'../v22power/ill/{d}_ochi.png',f'{d}-2-kotae.jpg',f'{d}_pm.json'],check=True)
    hint=' '.join(blank)
    if d=='1221':
        am_txt="単語帳、つい後回しにしちゃう人へ。\n【意外と言えない】「なまけた」って英語で？\n\nヒント：l _ _ y（4文字）\n\nわかったら♡だけでOK🙆\nわからなかったら保存して、夕方6時半の答えで確認してね📌"
    else:
        am_txt=f"{s['callout_pain']}。\n【{power.rstrip('！')}】「{ja}」って英語で？\n\nヒント：{hint}（{n}文字）\n\n{am[1]}\nわからなかったら保存して、夕方6時半の答えで確認してね📌"
    pm_txt=f"今朝のクイズの答え合わせ✅\n「{ja}」は… {en} でした。\n{s['example_en']}（{s['example_ja']}）\n\n{YORI[d]}\n{pm[1]}\nまちがえた人は保存して、明日もう1回見てね📌"
    out[d]={'am':am_txt,'pm':pm_txt}
json.dump(out,open('texts.json','w'),ensure_ascii=False,indent=1)
print('done')
