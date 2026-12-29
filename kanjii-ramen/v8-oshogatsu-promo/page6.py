# 1/1 初もうで：6ページ目「4 二礼二拍手一礼」。python3 page6.py 出力.png 1|2|3  （1=おじぎ2回 2=拍手2回 3=おじぎ1回）
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'page3.py').read().replace("__name__=='__main__'","False"))
n=int(sys.argv[2]);J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
o=Image.open(H+'e/'+('0101_hakushu.png' if n==2 else '0101_rei.png')).convert('RGB').resize((1080,1920),Image.LANCZOS).convert('RGBA')
put(o,word(('BOW TWICE!','CLAP TWICE!','BOW ONCE!')[n-1],F3,104,W,W,0,K,20,K,11,790),592,290,0);badge(o,4,122,290)
d=ImageDraw.Draw(o);k,y,r=[('二礼','にれい','nirei'),('二拍手','にはくしゅ','nihakushu'),('一礼','いちれい','ichirei')][n-1]      # 言葉は1つだけ、大きく
f=J(84);g=P(60);a=d.textlength(k,font=f);b=d.textlength(r,font=g);x=540-(a+b+34)/2
d.rounded_rectangle((x-46,380,x+a+b+80,524),40,fill='white',outline=INK,width=9);d.text((x,506),k,font=f,fill=RD,anchor='ls');d.text((x+a/2,410),y,font=J(30),fill=RD,anchor='mm');d.text((x+a+34,464),r,font=g,fill=INK,anchor='lm')
if n==2:                                                    # 手をたたいた線（かんじい・ぐる・れんげ）
    for cx,cy,r in((542,1248,66),(286,1432,40),(797,1432,40)):
        for s in(-1,1):
            for g in(-32,0,32):
                t=math.radians(g);u,v=s*math.cos(t),math.sin(t);q=[(cx+u*r*1.0,cy+v*r),(cx+u*r*1.6,cy+v*r*1.6)]
                d.line(q,fill=(60,20,20),width=int(r*.24)+4);d.line(q,fill=(255,226,60),width=int(r*.15)+1)
o.convert('RGB').save(sys.argv[1])
