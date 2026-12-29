# 1/1 初もうで：6ページ目「4 二礼二拍手一礼」。python3 page6.py 出力.png 1|2|3  （1=おじぎ2回 2=拍手2回 3=おじぎ1回）
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'page3.py').read().replace("__name__=='__main__'","False"))
n=int(sys.argv[2]);J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
o=Image.open(H+'e/'+('0101_hakushu.png' if n==2 else '0101_rei.png')).convert('RGB').resize((1080,1920),Image.LANCZOS).convert('RGBA')
put(o,word(('BOW TWICE!','CLAP TWICE!','BOW ONCE!')[n-1],F3,104,W,W,0,K,20,K,11,790),592,290,0);badge(o,4,122,290)
d=ImageDraw.Draw(o);S=[('BOW ×2','二礼',300,'にれい'),('CLAP ×2','二拍手',330,'にはくしゅ'),('BOW ×1','一礼',300,'いちれい')];x=45
for i,(a,b,w,y) in enumerate(S):
    on=i==n-1;d.rounded_rectangle((x,374,x+w,520),30,fill=(255,222,40) if on else 'white',outline=INK,width=9 if on else 5);c=INK if on else (120,116,128)
    d.text((x+w/2,405),a,font=P(44),fill=c,anchor='mm');d.text((x+w/2,443),y,font=J(24),fill=RD if on else c,anchor='mm');d.text((x+w/2,484),b,font=J(44),fill=RD if on else c,anchor='mm');x+=w+30
    if i<2:d.polygon([(x-25,430),(x-25,458),(x-5,444)],fill='white',outline=INK)
if n==2:                                                    # 手をたたいた線（かんじい・ぐる・れんげ）
    for cx,cy,r in((542,1248,66),(286,1432,40),(797,1432,40)):
        for s in(-1,1):
            for g in(-32,0,32):
                t=math.radians(g);u,v=s*math.cos(t),math.sin(t);q=[(cx+u*r*1.0,cy+v*r),(cx+u*r*1.6,cy+v*r*1.6)]
                d.line(q,fill=(60,20,20),width=int(r*.24)+4);d.line(q,fill=(255,226,60),width=int(r*.15)+1)
o.convert('RGB').save(sys.argv[1])
