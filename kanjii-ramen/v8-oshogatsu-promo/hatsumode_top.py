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
put(o,word('FIRST NEW YEAR IN JAPAN',F3,70,W,W,0,K,15,K,8,900),540,292,0)
put(o,word('EVERYONE CLAPPED',F3,112,YT,YB,0,K,20,K,12,930),540,398,-2)
put(o,word('BUT YOU?!',F3,168,W,W,0,RD,26,RD,14,900),540,556,-2)
o.convert('RGB').save(sys.argv[1])
