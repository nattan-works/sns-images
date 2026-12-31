"""起・承は ../kijitsu-techo/koma4.html の手帳の絵（b.html）、転・結は a.html"""
b=open('../kijitsu-techo/koma4.html').read()
for a in('a1.jpg','a2.jpg','a3.jpg','a4.jpg','a5.jpg','a6.jpg'):b=b.replace(f'src="e/{a}"',f'src="../kijitsu-techo/e/{a}"')
b=b.replace('src="icon-talk.png"','src="../kijitsu-techo/icon-talk.png"')
i=b.index("const C=[[");j=b.index("];",i)
b=b[:i]+"const C=[[0,1.72,'去年の手帳、<br><b>3月で止まってた。</b>',114],[1.72,99,'このあと、<br><b>ずっと、まっしろ。</b>',114]"+b[j:]
b=b.replace("i>1?' bl'","1?' bl'").replace('映像はAIで作ったイメージです','AIで作ったイメージです')
b=b.replace('</style>','.cp{top:270px!important;-webkit-text-stroke-width:15px!important}.pill{top:196px!important}.pill span{font-size:32px!important}</style>',1)
assert "E2=[[6,2,'チョコ']]" in b;b=b.replace("E2=[[6,2,'チョコ']]","E2=[[6,4,'チョコ']]")
# やりたいこともあるワーママの1月：仕事・学校と家・自分の楽しみ
for x,y in(("[1,2,'ヨガ']","[1,2,'会議']"),("[2,3,'提出物']","[2,3,'シフト']"),("[6,1,'ランチ']","[6,1,'提出物']"),("[4,3,'部活']","[4,3,'締切']"),("[4,5,'実家']","[4,5,'推し活']")):
    assert b.count(x)==1,x;b=b.replace(x,y)
open('b.html','w').write(b)

# 転：スマホの空の入力画面（../kijitsu-teuchi/reel.html から）
c=open('../kijitsu-teuchi/reel.html').read()
def r(a,b):
    global c
    assert c.count(a)==1,(a,c.count(a)); c=c.replace(a,b)
r('src="tsukue.jpg"','src="../kijitsu-teuchi/tsukue.jpg"');r('src="te-sumaho.jpg"','src="../kijitsu-teuchi/te-sumaho.jpg"')
r('<small>学校からのお知らせ</small><p>保護者会　1/15（金）<u>8:30</u>〜</p>','<small>予約票</small><p>歯医者　1/15（金）<u>15:00</u></p>')
i=c.index("const C=[[");j=c.index("];",i);c=c[:i]+"const C=[[0,1.2,'スマホにしたら、<br><b>「あとで入れよう」</b>',112],[1.2,99,'その「あとで」が、<br><b>まだ来ない。</b>',106]"+c[j:]
r("function render(t){","function render(R){const t=4.2;")
r("const blank=t>=4,","const blank=true,");r("Math.floor(t*2)%2","Math.floor(R*2.5)%2==0")
r("$('p0').style.display=t<4.25?'block':'none';$('p0').style.transform=`translate(${-1200*cl((t-4)/.25)}px,0) rotate(${-2}deg) scale(${1+.006*Math.sin(t*3)})`;","$('p0').style.transform=`translateY(${-300*(1-back((R+.12)/.25))}px) rotate(-2deg)`;$('p0').style.opacity=1;$('p0').style.zIndex=3;")
r("d.style.opacity=t>=c[0]&&t<c[1]?1:0","d.style.opacity=R>=c[0]&&R<c[1]?1:0")
r("d.style.transform=`scale(${i?.86+.14*Math.min(1.03,back((t-c[0])/.18)):1})`","d.style.transform=`scale(${.86+.14*Math.min(1.03,back((R-c[0])/.18))})`")
r("translate(-12px,${360+hit*16+(t>=4?345*u:0)}px)","translate(-12px,${360+500*(1-back(R/.25))}px)")
c=c.replace('AIで作ったイメージです（画面は再現）','AIで作ったイメージです').replace('.pill{position:absolute;left:0;width:1080px;top:200px','.pill{position:absolute;left:0;width:1080px;top:196px').replace('.pill span{font-size:28px;color:#6b2436;background:#f3bcc8;border-radius:24px;padding:5px 26px','.pill span{font-size:32px;color:#6b2436;background:#f3bcc8;border-radius:24px;padding:5px 28px')
i=c.index('<div class="hd">');j=c.index('<div id="ok">')
MK={d:f'<s style="background:{k}">{t}</s>' for d,t,k in((2,'実家','#3f7ac4'),(5,'会議','#d98a1f'),(9,'ヨガ','#2f8f5b'))}
cells=''.join(f'<span>{x}</span>' for x in '日月火水木金土')+'<em></em>'*5+''.join(f'<em{" id=d15" if d==15 else ""}>{d}{MK.get(d,"")}</em>' for d in range(1,32))
c=c[:i]+f'<div style="padding:92px 34px 18px;font-size:54px;font-weight:900">2027年 1月</div><div id="gr">{cells}</div><div style="display:none"><b id="ti"></b><b id="dt"></b><b id="tm"></b><b id="en"></b><b id="nt"></b><b id="cr"></b><b id="sv"></b></div>'+c[j:]
r('</style>','#sc{background:#fff!important}#gr{display:grid;grid-template-columns:repeat(7,1fr);padding:0 16px;text-align:center}#gr span{font-size:28px;color:#8a909c;font-weight:700;padding-bottom:12px}#gr em{font-style:normal;font-size:40px;font-weight:700;height:128px;padding-top:10px;border-top:2px solid #e4e7ed;position:relative}#gr s{position:absolute;left:3px;right:3px;top:66px;color:#fff;font-size:27px;line-height:44px;border-radius:9px;text-decoration:none;letter-spacing:-1px;white-space:nowrap}#d15:after{content:"";opacity:var(--o,0);position:absolute;left:-10px;right:-10px;top:-4px;height:128px;border:9px solid #d6291f;border-radius:34px}#kr{position:absolute;left:520px;top:1388px;z-index:4;background:#d6291f;color:#fff;font-size:62px;font-weight:900;border-radius:18px;padding:4px 26px 10px;box-shadow:0 10px 24px #0005}#kr:before{content:"";position:absolute;left:184px;top:-22px;border:14px solid transparent;border-bottom:16px solid #d6291f;border-top:0;border-width:0 16px 24px 16px}</style>')
r("$('p0').style.zIndex=3;","$('p0').style.zIndex=3;$('kr').style.opacity=cl((R-1.32)/.05);$('kr').style.transform=`rotate(-4deg) scale(${1.7-.7*back((R-1.32)/.2)})`;const y=cl((R-1.1)/.3);$('d15').style.setProperty('--o',cl((R-1.32)/.05));document.querySelector('img').style.filter=`brightness(${1-.66*y}) saturate(${1-.45*y}) hue-rotate(${-14*y}deg)`;document.querySelector('#ph img').style.filter=`brightness(${1-.32*y})`;")
r('<div class="pp" id="p0"','<div id="kr">「あとで」待ち</div><div class="pp" id="p0"')
open('c.html','w').write(c)
