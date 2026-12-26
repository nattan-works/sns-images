exec(open('/tmp/moji.py').read())
R1,R2=(255,70,60),(205,10,20)
o=Image.open('/tmp/yb.png').convert('RGB').crop((3,0,1083,1920)).convert('RGBA')
# 爆発マーク（黄）＋縦長の太い文字（白＋赤ふち）
def st(cx,cy,sx,sy,n,col,j=0):
    import random;random.seed(7);S=2;im=Image.new('RGBA',(1080*S,1920*S),(0,0,0,0));p=[]
    for i in range(2*n):
        r=(1+j if i%2 else .80+j)*(random.uniform(.93,1.06) if i%2 else 1);a=math.pi*i/n;p.append(((cx+sx*r*math.cos(a))*S,(cy+sy*r*math.sin(a))*S))
    ImageDraw.Draw(im).polygon(p,fill=col);return im.resize((1080,1920),Image.LANCZOS)
o.alpha_composite(st(540,445,525,262,17,K+(255,),.03));o.alpha_composite(st(540,445,525,262,17,(255,214,20,255)))
put(o,word('ANIME CHARACTERS',F1,104,W,W,0,K,17,K,10,760),540,352,-3)
put(o,word('SCREAM THIS!',F1,190,W,(255,236,236),0,R2,22,(222,18,28),18,790),540,500,-3)
d=ImageDraw.Draw(o);f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',210)
d.text((540,805),'やばい',font=f,fill=(28,24,38),stroke_width=12,stroke_fill='white',anchor='mm')
o.convert('RGB').save('yabai_1byoume.png')
