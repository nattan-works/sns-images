from PIL import Image,ImageDraw,ImageFont
S='/home/claude/sns-images/kanjii-ramen/character-v2/scenes/'
P=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s)
J=lambda s,b='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{b}.ttc',s)
D=(28,24,38);N=(34,58,110);Y=(255,212,59);W='white'
def base(f):
    im=Image.open(f).convert('RGB');h=round(im.height*1086/im.width);im=im.resize((1086,h),Image.LANCZOS)
    o=Image.new('RGB',(1080,1920));o.paste(im,(-3,1920-h));return o,ImageDraw.Draw(o)
def pill(d,y,t,f,fill,c,ol=None,h=70,r=34,cx=540):
    w=d.textlength(t,font=f)+60;d.rounded_rectangle((cx-w/2,y-h/2,cx+w/2,y+h/2),r,fill=fill,outline=ol,width=4);d.text((cx,y),t,font=f,fill=c,anchor='mm')
def word(d,y=480): d.text((540,y),'たまごサンド',font=J(160),fill=D,stroke_width=9,stroke_fill=W,anchor='mm')
def power(d): pill(d,224,'Tourists go CRAZY for this!',P(60),Y,D,D,88,18)
def choice(d,on=None):
    for i,t in enumerate(['Rice ball','Egg sandwich','Steamed bun']):
        y=735+i*108;off=on is not None and i!=on;hit=i==on
        d.rounded_rectangle((190,y-46,890,y+46),46,fill=N if hit else (222,222,226) if off else W,outline=None if off or hit else D,width=4)
        d.ellipse((204,y-32,268,y+32),fill=W if hit else (160,160,165) if off else D);d.text((236,y),'ABC'[i],font=P(36),fill=N if hit else W,anchor='mm')
        d.text((300,y),t,font=P(54),fill=W if hit else (130,130,136) if off else D,anchor='lm')
def sub(d,t,c): d.text((540,622),t,font=P(66),fill=c,stroke_width=7,stroke_fill=W,anchor='mm')
KA=S+'1228_tamagosando_kakushi.png';AK=S+'1228_tamagosando.png';F=[]
o,d=base(KA);power(d);pill(d,326,'3-sec quiz',P(40),N,W);word(d);F.append(o)
o,d=base(KA);power(d);pill(d,326,'3-sec quiz',P(40),N,W,cx=480);d.ellipse((650,284,734,368),fill=W,outline=N,width=8);d.text((692,326),'2',font=P(50),fill=N,anchor='mm');word(d);sub(d,'tamago sando is...?',D);choice(d);F.append(o)
o,d=base(AK);pill(d,326,'Next: How do you use it?',P(40),W,N,N);word(d);sub(d,'= egg sandwich',N);choice(d,1);F.append(o)
o,d=base(AK);d.text((540,370),'たまごサンド',font=J(96),fill=D,stroke_width=7,stroke_fill=W,anchor='mm')
d.rounded_rectangle((60,460,1020,660),24,fill=(250,247,236));f=J(50,'Bold');a,b='コンビニでたまごサン','ドを買いました。';x=540-(d.textlength(a,font=f)+d.textlength(b,font=f))/2
d.text((x,545),a,font=f,fill=(205,30,30),anchor='lm');x+=d.textlength(a,font=f);d.text((x,545),b,font=f,fill=D,anchor='lm')
d.text((x+d.textlength('ドを',font=f)+25,503),'か',font=J(24,'Bold'),fill=D,anchor='mm');d.text((540,612),'I bought an egg sandwich at a konbini.',font=P(38),fill=(90,90,105),anchor='mm');F.append(o)
o,d=base('/tmp/ochi_tamago.png');d.rounded_rectangle((110,280,970,610),30,fill=(252,252,252))
for t,y,f,c in[('Went in for 1 sando…',345,P(58),D),('came out with ALL of them!',425,P(58),D),('Send this to a friend going to Japan',500,P(38),N),("Didn't get it? Watch it again!",558,P(38),(80,80,90))]: d.text((540,y),t,font=f,fill=c,anchor='mm')
F.append(o)
w,h=470,836;cap=190;g=22;TW=3*w+4*g;T=Image.new('RGB',(TW,2*(h+cap)+3*g),(246,245,241));d=ImageDraw.Draw(T)
C=[('1','0〜1秒','「これは何？」','答えは箱の中'),('2','1〜4秒','3択＋3・2・1','れんげちゃんが質問'),('3','4〜6秒','箱が開いて答え！','大きなたまごサンド'),('4','6〜8秒','例文で使い方','声に合わせて色が変わる'),('5','8〜11.5秒','オチ（絵は下書き）','1つのつもりが全部買う'),('↺','くり返し','最初に戻る','もう一度見たくなる')]
for i,(n,t,a,b) in enumerate(C):
    x=g+(i%3)*(w+g);y=g+(i//3)*(h+cap+g)
    if i<5: T.paste(F[i].resize((w,h),Image.LANCZOS),(x,y))
    else:
        T.paste(Image.blend(F[0],Image.new('RGB',F[0].size,W),.6).resize((w,h),Image.LANCZOS),(x,y));d.text((x+w/2,y+h/2),'↺',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',220),fill=N,anchor='mm')
    d.rounded_rectangle((x,y+h+12,x+d.textlength(t,font=J(30))+36,y+h+58),23,fill=N);d.text((x+18,y+h+35),t,font=J(30),fill=W,anchor='lm')
    d.text((x,y+h+92),a,font=J(42),fill=D,anchor='lm');d.text((x,y+h+145),b,font=J(31,'Bold'),fill=(90,90,105),anchor='lm')
T.save('tamagosando_nagare.png');print(T.size)
