from PIL import Image, ImageDraw, ImageFont
W,H=1280,670
im=Image.open('background-illustration.jpg').convert('RGB').resize((1280,720),Image.LANCZOS).crop((0,20,1280,690))
d=ImageDraw.Draw(im)
P='/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
f=lambda w,s: ImageFont.truetype(P%w,s,index=0)
navy=(20,27,52); cream=(255,250,240); yel=(255,221,87)
big=f('Black',122); x=52; y=62
for t,c in [('え、',cream),('保護者会、',cream),('今日！？',yel)]:
    d.text((x,y),t,font=big,fill=c,stroke_width=9,stroke_fill=navy); y+=142
s=f('Bold',34); t='気づいたのは、始まる1時間前。'
w=d.textlength(t,font=s)
d.rounded_rectangle((x-6,y+38,x+w+38,y+38+62),14,fill=navy); d.text((x+16,y+43),t,font=s,fill=cream)
im.save('note-hogoshakai-header.png'); im.save('note-hogoshakai-header.jpg',quality=93)
im.resize((320,167),Image.LANCZOS).save('/tmp/small.png')
