# 1/1 初もうで：お賽銭の場面（100円玉と5円玉）。python3 osaisen.py 出力.png [1|2]  1=100円だけ、2=両方
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(os.environ.get('MOJI','/home/claude/kj/kanjii-ramen/v4-konbini-food/moji.py')).read())
import io
import cairocffi as C      # moji.py のあとで読む（同じ名前 C があるため）
J=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',n)
SR=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',n)
P=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',n)
def coin(r,cols,hole=0):                       # 本物をまねた細かい絵にはせず、色・穴・数字だけの絵にする
    lt,md,dk,ln=cols;S=2*r+40;s=C.ImageSurface(C.FORMAT_ARGB32,S,S);c=C.Context(s);m=S/2;T=2*math.pi
    def ring(rad,fill):
        c.new_path();c.arc(m,m,rad,0,T)
        if hole: c.new_sub_path();c.arc_negative(m,m,hole,T,0)
        c.set_source(fill) if isinstance(fill,C.Pattern) else c.set_source_rgb(*fill);c.fill()
    ring(r,ln);ring(r-7,dk)
    g=C.LinearGradient(m-r,m-r,m+r,m+r);g.add_color_stop_rgb(0,*lt);g.add_color_stop_rgb(.55,*md);g.add_color_stop_rgb(1,*dk);ring(r-20,g)
    c.set_line_width(5);c.set_source_rgba(*ln,.55);c.arc(m,m,r-30,0,T);c.stroke()
    if hole:
        c.set_line_width(8);c.set_source_rgb(*ln);c.arc(m,m,hole+3,0,T);c.stroke();c.set_line_width(5);c.set_source_rgba(*ln,.5);c.arc(m,m,hole+20,0,T);c.stroke()
    b=io.BytesIO();s.write_to_png(b);b.seek(0);return Image.open(b).convert('RGBA')
G=((1,.93,.6),(.93,.75,.27),(.74,.53,.12),(.33,.21,.04));V=((.98,.98,1),(.8,.82,.86),(.58,.61,.67),(.2,.22,.28))
def emb(im,xy,t,f,c): ImageDraw.Draw(im).text(xy,t,font=f,fill=c,anchor='mm')
c100=coin(185,V);m=c100.width/2;emb(c100,(m,m-12),'100',P(150),(45,49,60));emb(c100,(m,m+98),'YEN',P(44),(45,49,60))
c5=coin(210,G,52);m=c5.width/2;emb(c5,(m,m-124),'五円',SR(84),(84,54,10));emb(c5,(m,m+122),'5 YEN',P(62),(84,54,10))
bg=Image.open(H+'e/0101_kakuu_jinja.png').convert('RGB').crop((560,1130,860,1663)).resize((1080,1920),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
bg=Image.blend(bg,Image.new('RGB',bg.size,(255,246,226)),.42);o=bg.convert('RGBA');st=sys.argv[2] if len(sys.argv)>2 else '2'
def drop(im,x,y,rot=0):
    im=im.rotate(rot,Image.BICUBIC);sh=Image.new('RGBA',o.size,(0,0,0,0));a=Image.new('RGBA',im.size,(40,20,0,120));a.putalpha(im.getchannel('A').point(lambda v:v*.42))
    sh.alpha_composite(a,(int(x-im.width/2+10),int(y-im.height/2+20)));o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)));o.alpha_composite(im,(int(x-im.width/2),int(y-im.height/2)))
put(o,word('MANY PEOPLE GIVE',F3,74,W,W,0,K,15,K,8,880),540,300,0)
if st=='1':
    put(o,word('¥100'.replace('¥','')+' YEN',F3,170,W,W,0,K,24,K,14,880),540,444,-2);drop(c100.resize((520,520),Image.LANCZOS),540,900,-6)
else:
    put(o,word('100 YEN',F3,110,W,W,0,K,18,K,10,880),540,404,0);drop(c100.resize((330,330),Image.LANCZOS),230,650,-8)
    put(o,word('BUT 5 YEN',F3,104,YT,YB,0,RD:=(214,20,34),20,RD,10,600),690,590,-3);put(o,word('IS SPECIAL!',F3,86,YT,YB,0,RD,18,RD,9,600),690,708,-3)
    drop(c5,540,1000,6)
    d=ImageDraw.Draw(o);d.rounded_rectangle((90,1240,990,1478),40,fill=(255,255,255),outline=(28,24,38),width=8)
    d.text((540,1284),'5 yen = go-en',font=P(46),fill=(28,24,38),anchor='mm')
    f=J(104);w=d.textlength('ご縁',font=f);d.text((330,1386),'ご縁',font=f,fill=(214,20,34),anchor='mm');d.text((330+w*.25,1326),'えん',font=J(28),fill=(214,20,34),anchor='mm')
    d.text((455,1364),'= a good',font=P(50),fill=(28,24,38),anchor='lm');d.text((455,1420),'   connection',font=P(50),fill=(28,24,38),anchor='lm')
d=ImageDraw.Draw(o);d.text((540,1530 if st=='2' else 1290),'Any amount is OK!',font=P(44),fill=(28,24,38),stroke_width=9,stroke_fill='white',anchor='mm')
o.convert('RGB').save(sys.argv[1])
