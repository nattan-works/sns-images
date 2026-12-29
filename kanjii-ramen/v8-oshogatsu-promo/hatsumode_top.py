# 1/1 初もうで：最初の1枚。python3 hatsumode_top.py 出力.png
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
s=Image.open(H+'e/0101_hatsumode_1.png').convert('RGBA');s=s.resize((1080,round(s.height*1080/s.width)),Image.LANCZOS)
SH=110                                         # 絵を下げて、文字の場所を空ける（足りない空は上だけのばす）
o=Image.new('RGBA',(1080,1920));o.paste(s.crop((0,0,1080,330)).resize((1080,330+SH),Image.LANCZOS),(0,0));o.paste(s.crop((0,330,1080,1920-SH)),(0,330+SH))
d2=Image.new('RGBA',(2160,3840),(0,0,0,0));d=ImageDraw.Draw(d2)
for cx,cy,r in[(56,1424,1),(279,1545,.9),(801,1540,.9),(1024,1370,1)]:   # 手をたたく線（指先の上）
    for a in(-150,-120,-90,-60,-30):
        t=math.radians(a);p=[(cx+q*r*1.1*math.cos(t))*2 for q in(30,62)],[(cy+q*r*math.sin(t))*2 for q in(16,46)]
        for w,c in((20,(60,20,20,255)),(11,(255,226,60,255))): d.line([(p[0][0],p[1][0]),(p[0][1],p[1][1])],fill=c,width=w)
o.alpha_composite(d2.resize((1080,1920),Image.LANCZOS))
RD=(214,20,34)
put(o,word('FIRST NEW YEAR IN JAPAN',F3,64,W,W,0,K,14,K,8,860),540,284,0)
put(o,word('EVERYONE CLAPPED',F3,106,YT,YB,0,K,18,K,10,900),540,380,-2)
put(o,word('BUT YOU?!',F3,142,W,W,0,RD,22,RD,12,860),540,514,-2)
J=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',n)
P=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',40)
d=ImageDraw.Draw(o);a,b='はつもうで','（初詣）';fa,fb=J(122),J(78)
wa,wb=d.textlength(a,font=fa),d.textlength(b,font=fb);x=540-(wa+wb-30)/2      # はつもうで（初詣）
for t,f,xx in((a,fa,x),(b,fb,x+wa-18)): d.text((xx,706),t,font=f,fill=(28,24,38),stroke_width=14,stroke_fill='white',anchor='ls')
for t,f,xx in((a,fa,x),(b,fb,x+wa-18)): d.text((xx,706),t,font=f,fill=(28,24,38),anchor='ls')
d.text((540,752),'hatsumode',font=P,fill=(34,58,110),stroke_width=8,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
