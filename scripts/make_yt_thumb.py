import json,sys
d=json.load(open('/home/claude/sns-images/tangoro/2026-12-14/data.json'))
st={'1214':('e-thinking.webp','owl-iko.webp','覚えた？'),'1215':('mumu.webp','owl-iko.webp','思い出せる？'),'1216':('oyasumi.webp','owl.webp','起きて〜！'),'1217':('mumu.webp','owl-iko.webp','大丈夫ホー'),'1218':('okaeri.webp','owl.webp','また来たね'),'1219':('yururi.webp','owl-kyou.webp','ゆっくりでいいホー'),'1220':('iza.webp','owl-iko.webp','いざ！')}
secs=[]
for x in d:
  q=x['meaning'].split('、')[0]; w=x['word']
  hint=' '.join([w[0]]+['_']*(len(w)-1))
  a,o,say=st[x['id']]
  fs=230 if len(q)<=2 else (190 if len(q)<=3 else (150 if len(q)<=4 else 125))
  secs.append(f'''<section id="t{x['id']}"><div class="hook">{x['hook']}</div>
<div class="q" style="font-size:{fs}px">「{q}」</div><div class="q2">って英語で<em>言える？</em></div>
<div class="hint">{hint}</div>
<img class="tan" src="{a}"><img class="owl" src="{o}"><div class="bub">{say}</div>
<div class="brand">たんごろう英単語　今日の1語 {x['n']}/7</div></section>''')
css='''body{margin:0}section{width:1080px;height:1920px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 70%,#3b3a78,#24234d 70%);font-family:"Zen Maru Gothic";color:#fff}
.hook{position:absolute;top:150px;left:50%;transform:translateX(-50%);white-space:nowrap;background:#ffffff1a;border:3px solid #ffffff55;border-radius:99px;padding:20px 50px;font-weight:900;font-size:52px}
.hook em{font-style:normal;color:#ff8fb0}
.q{position:absolute;top:290px;left:0;right:0;text-align:center;font-weight:900;color:#ff8fb0;white-space:nowrap;text-shadow:0 8px 0 #0003}
.q2{position:absolute;top:560px;left:0;right:0;text-align:center;font-weight:900;font-size:96px}
.q2 em{font-style:normal;color:#ffd36b}
.hint{position:absolute;top:720px;left:50%;transform:translateX(-50%);background:#fff;color:#2c2b5a;font-family:Poppins;font-weight:800;font-size:90px;letter-spacing:14px;padding:14px 50px 14px 64px;border-radius:30px;white-space:nowrap}
.tan{position:absolute;left:40px;bottom:250px;width:690px}
.owl{position:absolute;right:20px;bottom:470px;width:380px;transform:rotate(6deg)}
.bub{position:absolute;right:50px;bottom:900px;background:#fff;color:#2c2b5a;font-weight:900;font-size:52px;padding:22px 34px;border-radius:30px;line-height:1.2;text-align:center;white-space:nowrap}
.brand{position:absolute;bottom:110px;left:0;right:0;text-align:center;font-weight:700;font-size:40px;opacity:.75}'''
open('t.html','w').write(f'<html><head><style>{css}</style></head><body>{"".join(secs)}</body></html>')
