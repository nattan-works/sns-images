"""インスタのストーリー：目標（goal）のリールをもう一度見てもらうための1枚（2026-12-21）
python3 make_story_goal.py → 1221_story_goal.jpg（本番）・1221_story_goal_guide.jpg（スタンプの置き場所の目印つき）"""
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
JP="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; JPB="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; EN="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
f=lambda p,s: ImageFont.truetype(p,s)
bg=Image.open('../2026-12-14/v15edo/ill/1220_scene.png').convert('RGB').resize((W,H),Image.LANCZOS)
def make(guide):
    im=bg.copy().convert('RGBA'); d=ImageDraw.Draw(im)
    rr=lambda b,r,fill,o=None,w=0: d.rounded_rectangle(b,r,fill=fill,outline=o,width=w)
    ct=lambda y,t,font,fill,s=0,sf=None: d.text((W/2,y),t,font=font,fill=fill,anchor='mm',stroke_width=s,stroke_fill=sf)
    rr((150,150,930,260),24,(255,214,0,255),(40,30,30,255),5); ct(205,'目標が続かない人へ',f(JP,62),(200,30,30))
    rr((310,300,770,370),35,(255,255,255,235)); ct(335,'中1英単語｜3秒クイズ',f(JPB,36),(230,70,110))
    ct(470,'「目標」',f(JP,150),(255,255,255),10,(40,30,30))
    ct(590,'って英語で言える？',f(JP,64),(255,255,255),8,(40,30,30))
    for x,ch in zip([210,390,570,750],['g','','','l']):
        if ch: rr((x,650,x+130,780),26,(255,255,255,245)); d.text((x+65,712),ch,font=f(EN,90),fill=(35,30,45),anchor='mm')
        else: rr((x,650,x+130,780),26,(255,255,255,150),(230,70,110,255),6); rr((x+30,750,x+100,760),4,(230,70,110,255))
    if guide:
        rr((140,830,940,1130),36,(255,255,255,120),(255,255,255,230),5)
        ct(950,'ここにクイズスタンプ',f(JPB,46),(90,80,100)); ct(1020,'（アプリで貼ってね）',f(JPB,34),(90,80,100))
    rr((170,1650,910,1780),40,(230,70,110,255)); ct(1715,'答えはリールで ▶ 見てね',f(JP,54),(255,255,255))
    return im.convert('RGB')
make(False).save('1221_story_goal.jpg',quality=92); make(True).save('1221_story_goal_guide.jpg',quality=92)
