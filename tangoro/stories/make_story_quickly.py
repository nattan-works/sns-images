"""インスタのストーリー：12/22 quickly のリールへ（ゲームの問題の場面＋アンケート＋リンク）
下のあいた所に、アプリでアンケートとリンクのスタンプを貼る"""
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
JP="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; f=lambda s:ImageFont.truetype(JP,s)
src=Image.open("1222_story_bg.jpg").convert("RGB")
crop=src.crop((0,240,1080,1620)); w=800; h=round(1380*w/1080); sc=crop.resize((w,h),Image.LANCZOS)
x,y=(W-w)//2,190
for guide in (0,1):
    im=Image.new("RGB",(W,H),(186,220,240)); o=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(o)
    d.rounded_rectangle((x-12,y-12,x+w+12,y+h+12),44,fill=(29,26,44,255)); im.paste(o,(0,0),o)
    m=Image.new("L",(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),34,fill=255); im.paste(sc,(x,y),m)
    d=ImageDraw.Draw(im)
    if guide:
        for b,t in (((140,1250,940,1560),"ここにアンケート\nslowly / quickly / again"),((250,1585,830,1685),"ここにリンク")):
            d.rounded_rectangle(b,34,fill="white",outline=(90,80,100),width=5); d.multiline_text((W/2,(b[1]+b[3])/2),t,font=f(44),fill=(90,80,100),anchor="mm",align="center",spacing=16)
    im.save("1222_story_quickly"+("_guide" if guide else "")+".jpg",quality=93)
