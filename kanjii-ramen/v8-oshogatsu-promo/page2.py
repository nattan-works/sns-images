# 1/1 初もうで：2ページ目「はつもうで = first shrine visit of the year」。python3 page2.py 出力.png
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
J=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',n)
P=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',n)
s=Image.open(H+'e/0101_hatsumode_1.png').convert('RGB');k=s.width/1000
w=780;x0=505-w/2;h=w*16/9;y0=1692-h                              # トップの絵をかんじいに寄せる
o=s.crop([round(v*k) for v in(x0,y0,x0+w,y0+h)]).resize((1080,1920),Image.LANCZOS)
g=Image.new('L',(1,1920));[g.putpixel((0,y),int(150*max(0,min(1,(900-y)/260)))) for y in range(1920)]
o=Image.composite(Image.new('RGB',o.size,(255,248,232)),o,g.resize(o.size)).convert('RGBA')      # 文字の後ろを明るく
d=ImageDraw.Draw(o);INK=(28,24,38);RD=(214,20,34)
def jinja(o,y,s,red,W0=540):                          # 神社で初もうで（ふりがなつき）
    d=ImageDraw.Draw(o);f=J(s);T=[('神社','じんじゃ'),('で',''),('初','はつ'),('もうで','')];INK_=(28,24,38);x0=W0-sum(d.textlength(t,font=f) for t,_ in T)/2
    for sw in(max(12,s//8),0):
        x=x0
        for t,r in T:
            w=d.textlength(t,font=f);c=red if (red and t!='で') else INK_
            d.text((x,y),t,font=f,fill=c,stroke_width=sw,stroke_fill='white',anchor='ls')
            if r:d.text((x+w/2,y-s*1.02),r,font=J(int(s*.33)),fill=c,stroke_width=sw*2//3,stroke_fill='white',anchor='mm')
            x+=w
jinja(o,398,134,RD)
put(o,word('FIRST SHRINE VISIT',F3,96,W,W,0,K,18,K,10,900),540,500,0)
put(o,word('OF THE YEAR!',F3,96,W,W,0,K,18,K,10,900),540,612,0)
d=ImageDraw.Draw(o);d.rounded_rectangle((130,690,950,778),48,fill=(255,222,40),outline=INK,width=8)
d.text((540,733),'No wrong way. Good to know!',font=P(45),fill=INK,anchor='mm')
o.convert('RGB').save(sys.argv[1])
