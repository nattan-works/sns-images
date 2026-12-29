# 1/1 初もうで：7ページ目。python3 page7.py 出力.png 1|2|3 [カラオケの色が変わった文字数]  （1=ご縁がありますように 2=おち 3=保存のお願い）
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(H+'page3.py').read().replace("__name__=='__main__'","False"))
n=int(sys.argv[2]);J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
o=Image.open(H+'e/'+{1:'0101_hakushu.png',2:'0101_hitori.png',3:'0101_kizuku.png'}[n]).convert('RGB')
if n in(2,3):                                              # かんじいに寄る
    w=1180;h=w*16//9;x0=760-w//2;y0=2440-h;o=o.crop((x0,y0,x0+w,y0+h))
o=o.resize((1080,1920),Image.LANCZOS).convert('RGBA');d=ImageDraw.Draw(o)
if n==1:
    k=int(sys.argv[3]) if len(sys.argv)>3 else 6;T='ご縁がありますように。'
    d.rounded_rectangle((40,250,1040,560),44,fill='white',outline=INK,width=9);f=J(86);W0=d.textlength(T,font=f);x=540-W0/2+20
    for i,c in enumerate(T):
        cw=d.textlength(c,font=f);col=RD if i<k else INK
        if c=='縁':d.text((x+cw/2,288),'えん',font=J(34),fill=col,anchor='mm')
        d.text((x,404),c,font=f,fill=col,anchor='ls');x+=cw
    d.text((540,452),'Go-en ga arimasu yō ni.',font=P(42),fill=(34,58,110),anchor='mm');d.text((540,512),'May good connections find you!',font=P(48),fill=INK,anchor='mm')
if n==2: put(o,word('STILL BOWING...',F3,100,W,W,0,K,20,K,11,900),540,330,0)
if n==3: put(o,word('OOPS!',F3,150,W,W,0,RD,24,RD,13,700),540,330,-3)
o.convert('RGB').save(sys.argv[1])
