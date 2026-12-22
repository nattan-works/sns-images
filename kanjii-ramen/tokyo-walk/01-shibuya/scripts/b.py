from playwright.sync_api import sync_playwright
import os
css='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Poppins,"Noto Sans CJK JP";font-weight:700;color:#222}
.bg{position:absolute;inset:0;width:1080px;height:1920px}.c{position:absolute;left:0;width:1080px;text-align:center}
.tag{display:inline-block;background:#FFD43B;border:5px solid #222;border-radius:16px;padding:6px 26px;font-size:52px}
.pin{display:inline-block;background:#fff;border-radius:40px;padding:8px 30px;font-size:38px}
.ol{color:#fff;-webkit-text-stroke:18px #26324a;paint-order:stroke fill}
.jp{font-family:"Noto Sans CJK JP";font-weight:900}
.ch{display:block;width:560px;margin:0 auto 14px;background:#fff;border:5px solid #26324a;border-radius:50px;font-size:44px;text-align:left;padding:4px 22px}
.ch b{display:inline-block;width:56px;height:56px;line-height:56px;border-radius:50%;background:#26324a;color:#fff;text-align:center;font-size:34px;margin-right:20px}
.ok{background:#E53935;color:#fff}.card{display:inline-block;background:rgba(255,255,255,.95);border-radius:28px;padding:22px 40px}
.red{color:#E53935}.n{display:inline-block;background:#FFD43B;border:5px solid #26324a;border-radius:24px;padding:10px 30px;font-size:42px;line-height:1.3}.n small{font-size:34px;font-weight:600}
.ar{color:#FFD43B;-webkit-text-stroke:10px #26324a;paint-order:stroke fill;font-size:64px;line-height:58px}img.p{position:absolute;filter:drop-shadow(0 0 5px #fff) drop-shadow(0 8px 10px rgba(0,0,0,.45))}'''
def trio(k): return f'<img class=p src=g_yay.png style="left:30px;top:1500px;width:310px"><img class=p src=r_nice.png style="left:745px;top:1480px;height:500px"><img class=p src={k}.png style="left:315px;top:1390px;width:450px">'
pin=lambda t:f'<span class=pin>📍 {t}</span>'
def note(top,up,t,x=0):
    a='<div class=ar>'+('▲' if up else '▼')+'</div>'
    return f'<div class=c style="top:{top}px;left:{x}px">'+(a if up else '')+f'<div class=n>{t}</div>'+('' if up else a)+'</div>'
N={1:note(935,1,"Mt. Fuji 🗻<br><small>Japan's tallest mountain</small>",-60),2:note(1195,1,"Shibuya Scramble Crossing<br><small>Early morning = almost empty. Rare!</small>"),3:note(985,0,"Miyashita Park<br><small>A rooftop park young people love</small>")}
def ex(bg,ja,en,where,n): return bg,f'''<div class=c style="top:262px">{pin(where)}</div>
<div class=c style="top:370px"><div class="card"><div class=jp style="font-size:66px">{ja}</div><div style="font-size:40px;margin-top:6px">{en}</div></div></div>{N[n]}{trio('k_ok')}'''
F=[('fuji',f'''<div class=c style="top:258px"><span class=tag>A FREE view in Tokyo!</span></div><div class=c style="top:362px">{pin("Shibuya Hikarie 11F")}</div>
<div class="c ol jp" style="top:462px;font-size:138px;line-height:1.05"><ruby>みえる<rt style="font-size:54px;-webkit-text-stroke:11px #26324a;letter-spacing:14px">見える</rt></ruby></div><div class="c ol" style="top:690px;font-size:62px">mieru means...?</div>
<div class=c style="top:985px"><span class=ch><b>A</b>To climb</span><span class=ch><b>B</b>Can be seen</span><span class=ch><b>C</b>To be hidden</span></div>{trio('k_ho')}'''),
('fuji',f'''<div class=c style="top:275px">{pin("Shibuya Hikarie 11F")}</div><div class="c ol jp" style="top:385px;font-size:155px;line-height:1.05"><ruby>みえる<rt style="font-size:54px;-webkit-text-stroke:11px #26324a;letter-spacing:14px">見える</rt></ruby></div><div class="c ol" style="top:640px;font-size:74px">= can be seen</div>
<div class=c style="top:985px"><span class=ch style="opacity:.55"><b>A</b>To climb</span><span class="ch ok"><b>B</b>Can be seen</span><span class=ch style="opacity:.55"><b>C</b>To be hidden</span></div>{trio('k_ok')}'''),
ex('fuji','<ruby>ふじさん<rt>富士山</rt></ruby>が <ruby class=red>みえる<rt>見える</rt></ruby>','You can see Mt. Fuji.','From Hikarie 11F  (1/3)',1),
ex('cross','<ruby>こうさてん<rt>交差点</rt></ruby>が <ruby class=red>みえる<rt>見える</rt></ruby>','You can see the crossing.','From Hikarie 11F  (2/3)',2),
ex('park','<ruby>こうえん<rt>公園</rt></ruby>が <ruby class=red>みえる<rt>見える</rt></ruby>','You can see the park.','From Hikarie 11F  (3/3)',3),
('fuji',f'''<div class=c style="top:300px"><div class=card style="font-size:54px;line-height:1.35">Mt. Fuji? Crossing?<br>Kanjii only sees lunch. 🍜<div class=red style="font-size:38px;margin-top:14px">Going to Shibuya? Save this 📌</div></div></div>{trio('k_ho')}''')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for i,(bg,h) in enumerate(F,1):
        open('t.html','w').write(f'<meta charset=utf8><style>{css}ruby{{ruby-align:center}}.card rt{{font-size:36px;letter-spacing:4px}}</style><img class=bg src={bg}.jpg>{h}')
        g.goto('file://'+os.path.abspath('t.html'));g.wait_for_timeout(300);g.screenshot(path=f's{i}.png')
from PIL import Image
o=Image.new('RGB',(3*600+80,2*1067+60),'white')
for i in range(6): o.paste(Image.open(f's{i+1}.png').convert('RGB').resize((600,1067),Image.LANCZOS),(20+(i%3)*620,20+(i//3)*1087))
o.save('TokyoWalk_01_hiragana_mihon.png')
