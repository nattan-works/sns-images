"""起・承は ../kijitsu-techo/koma4.html の手帳の絵（b.html）、転・結は a.html"""
b=open('../kijitsu-techo/koma4.html').read()
for a in('a1.jpg','a2.jpg','a3.jpg','a4.jpg','a5.jpg','a6.jpg'):b=b.replace(f'src="e/{a}"',f'src="../kijitsu-techo/e/{a}"')
b=b.replace('src="icon-talk.png"','src="../kijitsu-techo/icon-talk.png"')
i=b.index("const C=[[");j=b.index("];",i)
b=b[:i]+"const C=[[0,1.72,'去年の手帳、<br><b>3月で止まってた。</b>',114],[1.72,99,'このあと、<br><b>ずっと、まっしろ。</b>',114]"+b[j:]
b=b.replace("i>1?' bl'","1?' bl'").replace('映像はAIで作ったイメージです','AIで作ったイメージです')
b=b.replace('</style>','.cp{top:270px!important;-webkit-text-stroke-width:15px!important}.pill{top:196px!important}.pill span{font-size:32px!important}</style>',1)
assert "E2=[[6,2,'チョコ']]" in b;b=b.replace("E2=[[6,2,'チョコ']]","E2=[[6,4,'チョコ']]")
open('b.html','w').write(b)

# 転：スマホの空の入力画面（../kijitsu-teuchi/reel.html から）
c=open('../kijitsu-teuchi/reel.html').read()
def r(a,b):
    global c
    assert c.count(a)==1,(a,c.count(a)); c=c.replace(a,b)
r('src="tsukue.jpg"','src="../kijitsu-teuchi/tsukue.jpg"');r('src="te-sumaho.jpg"','src="../kijitsu-teuchi/te-sumaho.jpg"')
r('<small>学校からのお知らせ</small><p>保護者会　1/15（金）<u>8:30</u>〜</p>','<small>予約票</small><p>歯医者　1/15（金）<u>15:00</u></p>')
i=c.index("const C=[[");j=c.index("];",i);c=c[:i]+"const C=[[0,99,'スマホにしても、<br><b>入れるのを忘れる。</b>',112]"+c[j:]
r("function render(t){","function render(R){const t=4.2;")
r("const blank=t>=4,","const blank=true,");r("Math.floor(t*2)%2","Math.floor(R*2.5)%2==0")
r("$('p0').style.display=t<4.25?'block':'none';$('p0').style.transform=`translate(${-1200*cl((t-4)/.25)}px,0) rotate(${-2}deg) scale(${1+.006*Math.sin(t*3)})`;","$('p0').style.transform=`translateY(${-300*(1-back((R+.12)/.25))}px) rotate(-2deg)`;$('p0').style.opacity=1;$('p0').style.zIndex=3;")
r("d.style.transform=`scale(${i?.86+.14*Math.min(1.03,back((t-c[0])/.18)):1})`","d.style.transform=`scale(${.86+.14*Math.min(1.03,back(R/.18))})`")
r("translate(-12px,${360+hit*16+(t>=4?345*u:0)}px)","translate(-12px,${360+500*(1-back(R/.25))}px)")
c=c.replace('AIで作ったイメージです（画面は再現）','AIで作ったイメージです').replace('.pill{position:absolute;left:0;width:1080px;top:200px','.pill{position:absolute;left:0;width:1080px;top:196px').replace('.pill span{font-size:28px;color:#6b2436;background:#f3bcc8;border-radius:24px;padding:5px 26px','.pill span{font-size:32px;color:#6b2436;background:#f3bcc8;border-radius:24px;padding:5px 28px')
i=c.index('<div class="hd">');j=c.index('<div id="ok">')
import calendar
cells=''.join(f'<span>{x}</span>' for x in '日月火水木金土')+'<em></em>'*5+''.join(f'<em{" id=d15" if d==15 else ""}>{d}</em>' for d in range(1,32))
c=c[:i]+f'<div style="padding:92px 34px 18px;font-size:54px;font-weight:900">2027年 1月</div><div id="gr">{cells}</div><div style="display:none"><b id="ti"></b><b id="dt"></b><b id="tm"></b><b id="en"></b><b id="nt"></b><b id="cr"></b><b id="sv"></b></div>'+c[j:]
r('</style>','#sc{background:#fff!important}#gr{display:grid;grid-template-columns:repeat(7,1fr);padding:0 16px;text-align:center}#gr span{font-size:28px;color:#8a909c;font-weight:700;padding-bottom:12px}#gr em{font-style:normal;font-size:40px;font-weight:700;height:128px;padding-top:10px;border-top:2px solid #e4e7ed;position:relative}#d15:after{content:"";position:absolute;left:-10px;right:-10px;top:-4px;height:128px;border:9px solid #d6291f;border-radius:34px}</style>')
r("$('p0').style.zIndex=3;","$('p0').style.zIndex=3;document.getElementById('d15').style.setProperty('--x',0);")
open('c.html','w').write(c)
