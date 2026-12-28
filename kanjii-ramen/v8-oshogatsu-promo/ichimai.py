# 1/1 お正月：絵1＋パワーワードの1枚。使い方: python3 ichimai.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
M=os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')
exec(open(M).read())
SER=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',s)
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
im=Image.open(H+'e/0101_shotengai.png').convert('RGBA')
for x in range(600,930,110): im.paste(im.crop((440,988,440+min(110,930-x),1240)),(x,988))   # 文字の後ろのしめ飾りを消す（言葉を読みやすく）
d=ImageDraw.Draw(im)                       # 貼り紙（新年は1月4日から営業）
for t,y,s,c in[('謹賀新年',1284,34,(190,25,30)),('1/4',1342,58,(30,28,36)),('から営業',1396,34,(30,28,36))]: d.text((1120,y),t,font=SER(s),fill=c,anchor='mm')
z=1.04;w=round(1080*z);h=round(im.height*w/im.width);im=im.resize((w,h),Image.LANCZOS).crop(((w-1080)//2,0,(w-1080)//2+1080,1920))
o=Image.new('RGBA',(1080,1920));o.paste(im,(0,0))
RD=(222,22,30)
put(o,word('JAN 1 IN JAPAN...',F2,118,W,W,0,RD,20,RD,10,880),540,322,3)
put(o,word('WHY IS IT',F2,132,W,W,0,RD,22,RD,10,880),540,446,3)
put(o,word('CLOSED?!',F2,300,W,W,0,RD,30,RD,18,930),540,630,3)
d=ImageDraw.Draw(o)
d.text((540,862),'お正月',font=J(150),fill=(28,24,38),stroke_width=13,stroke_fill='white',anchor='mm')
d.text((540,972),'oshogatsu',font=P(50),fill=(34,58,110),stroke_width=9,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
