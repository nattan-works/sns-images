from PIL import Image,ImageDraw,ImageFont
P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';JP='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
F=lambda s:ImageFont.truetype(P,s);J=lambda s:ImageFont.truetype(JP,s);INK=(38,38,46);NAVY=(34,58,110)
i=Image.open('/home/claude/sns-images/kanjii-ramen/character-v2/scenes/1227_sushi_scene_v2.png').convert('RGB').resize((1080,1910),Image.LANCZOS)
o=Image.new('RGB',(1080,1920),i.getpixel((20,20)));o.paste(i,(0,150));d=ImageDraw.Draw(o)
def m(t,y,f,c): d.text((540,y),t,font=f,fill=c,anchor='mm')
d.rounded_rectangle((110,190,970,272),24,fill=(255,214,60));m('Must-know before visiting Japan!',231,F(46),INK)
d.rounded_rectangle((420,288,660,340),26,fill=NAVY);m('3-sec quiz',314,F(32),'white')
m('寿司',420,J(150),INK);m('sushi is...?',525,F(56),INK)
W=[('A','Noodle soup'),('B','Rice with fish'),('C','Sweet bean cake')]
for k,(a,t) in enumerate(W):
    y=572+k*76;d.rounded_rectangle((290,y,790,y+66),33,fill='white',outline=INK,width=4);d.ellipse((299,y+7,351,y+59),fill=INK);d.text((325,y+32),a,font=F(30),fill='white',anchor='mm');d.text((372,y+33),t,font=F(38),fill=INK,anchor='lm')
o.save('/tmp/sushi_new.png')
