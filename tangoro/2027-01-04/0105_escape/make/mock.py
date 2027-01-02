import glob,re
from playwright.sync_api import sync_playwright
CH=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
from PIL import Image
g=Image.open('g_foes.png').convert('RGB')
n=g.copy(); # 敵を消す：右側の雪原を、何もない所でおおう
pat=g.crop((0,1440,1080,1920)); 
import numpy as np
a=np.array(n); 
col=a[1700:1701,600:601].copy()
t,b_=np.median(a[850],axis=0),np.median(a[1650],axis=0)
for y in range(840,1640):
    a[y,368:1080]=t+(b_-t)*min(1,max(0,(y-850)/800))
n=Image.fromarray(a); n.save('g_clean.png')
H=lambda L:'<div id=hook><div class=t>中3の英単語</div>'+''.join(f'<div class=b style="font-size:{z}px;-webkit-text-stroke-width:{min(15,z*.25)}px">'+re.sub(r'\*(.+?)\*',r'<b>\1</b>',x)+'</div>' for x,z in L)+'</div>'
KEY='<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px;border-radius:26px;background:#2b2b3a;border:5px solid #14121f;box-shadow:0 12px 0 #14121f"><div style="position:absolute;inset:8px 10px 20px;border-radius:18px;background:linear-gradient(#5b5c72,#45465a);color:#fff;font:800 {f}px/1 \'M PLUS Rounded 1c\';padding:{p}px">Esc</div></div>'
HAND='<svg viewBox="0 0 60 72" style="position:absolute;left:{x}px;top:{y}px;width:{w}px"><path d="M14 9a6.5 6.5 0 0 1 13 0v22l3-1a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 3l1 0a5 5 0 0 1 6 5v11c0 11-7 18-18 18-9 0-13-4-17-11L5 43c-3-5 3-10 7-6l2 2z" fill="#fff" stroke="#1d1a2c" stroke-width="3.5"/><path d="M30 33v8M37 36v7" stroke="#1d1a2c" stroke-width="2.5"/></svg>'
bub=lambda s:f'<div class=bub style="left:20px;top:250px">{s}</div>'
M={'a':('g_clean.png',H([('単語やるはずが、',40),('今、*ここ*。',66)])+bub('拙者もでござる…')),
'b':('g_clean.png',H([('パソコンの左上に、',34),('なぜ*「逃げる」*？',39)])+KEY.format(x=150,y=300,w=180,f=62,p=18)),
'c':('g_foes.png',H([('*英単語*で、',62),('逃げきれ！',66)])+HAND.format(x=258,y=505,w=66)),
'd':('g_clean.png',H([('この*Esc*って、',48),('何の略？',66)])+KEY.format(x=150,y=300,w=180,f=62,p=18))}
css=re.search(r'<style>\s*html,body.*?</style>',open('site/yukigassen/index.html').read(),re.S).group(0)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH);pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    import os
    for k,(bg,h) in M.items():
        open(f'm_{k}.html','w').write(f'<meta charset=utf8><link rel=stylesheet href="node_modules/@fontsource/mochiy-pop-one/index.css"><link rel=stylesheet href="node_modules/@fontsource/m-plus-rounded-1c/800.css">{css}<body style="margin:0"><img src={bg} style="width:360px;height:640px;position:fixed;left:0;top:0"><div id=ov>{h}</div>')
        pg.goto('file://'+os.path.abspath(f'm_{k}.html'));pg.evaluate("document.fonts.ready");pg.wait_for_timeout(500);pg.screenshot(path=f'm_{k}.jpg',type='jpeg',quality=90)
    b.close()
m=Image.new('RGB',(4*370,640),'white')
for i,k in enumerate('abcd'): m.paste(Image.open(f'm_{k}.jpg').resize((360,640)),(i*370,0))
m.save('kurabe.jpg',quality=90)
