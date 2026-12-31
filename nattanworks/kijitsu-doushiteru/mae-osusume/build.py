"""手打ちの版（../kijitsu-teuchi/reel.html）と手帳の版（../kijitsu-techo/koma4.html）の絵を使って、4場面にする → a.html（起・転・結） b.html（承）"""
s=open('../kijitsu-teuchi/reel.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('src="tsukue.jpg"','src="../kijitsu-teuchi/tsukue.jpg"');r('src="te-sumaho.jpg"','src="../kijitsu-teuchi/te-sumaho.jpg"')
i=s.index("const C=[[");j=s.index("];",i)
s=s[:i]+"""const C=[[0,2,'予定、<br><b>また忘れてた。</b>',134],[2,4,'',10],[4,6,'スマホは、<br><b>打つのがめんどう。</b>',108],[6,99,'みんな、どうしてる？<br><b>おすすめ教えてね。</b>',98]"""+s[j:]
r("function render(t){","""function render(R){const t=R<4?2:R<6?2+(R-4)*.7:3.4;
 const s1=R<2,s4=R>=6;$('ph').style.visibility=s1||s4?'hidden':'visible';$('yo').style.display=s1?'block':'none';$('yo').style.transform=`rotate(-3deg) scale(${1.02+.012*R})`;
 $('ha').style.transform=`rotate(-10deg) scale(${1+.09*Math.exp(-Math.pow((R-.5)/.12,2))})`;
 document.querySelectorAll('.mt').forEach((d,i)=>{const a=6.25+i*.3;d.style.opacity=cl((R-a)/.05);d.style.transform=`rotate(${[-2.5,2,1.5,-2][i]}deg) scale(${.7+.3*back((R-a)/.2)+(i==3?.03*Math.sin(R*6):0)})`});""")
r("d.style.opacity=t>=c[0]&&t<c[1]?1:0;d.style.transform=`scale(${i?.86+.14*Math.min(1.03,back((t-c[0])/.18)):1})`","d.style.opacity=R>=c[0]&&R<c[1]?1:0;d.style.transform=`scale(${i?.86+.14*Math.min(1.03,back((R-c[0])/.18)):1})`")
r("$('p0').style.display=t<4.25?","$('p0').style.display=R>=4&&R<6?")
r("$('cr').style.display=t<2.7?" if "$('cr').style.display=t<2.7?" in s else "$('cr').style.display=t<2.2?","$('cr').style.display=t<0?")
r("</style>","""#yo{position:absolute;left:130px;top:760px;width:820px;height:560px;background:linear-gradient(165deg,#fffef8,#f1ead9);border-radius:14px;box-shadow:0 26px 60px #0006;padding:60px 64px;font-weight:900}#yo small{display:block;font-size:44px;color:#7d7468}#yo p{font-size:104px;line-height:1.35;margin-top:24px}#yo hr{border:0;border-top:4px dashed #cfc5b2;margin:30px 0}
#ha{position:absolute;right:30px;bottom:44px;font-size:104px;color:#d6291f;border:12px solid #d6291f;border-radius:26px;padding:6px 34px 12px;mix-blend-mode:multiply}
.mt{position:absolute;width:440px;height:330px;background:linear-gradient(165deg,#fffef8,#f1ead9);border-radius:16px;box-shadow:0 18px 40px #0005;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:58px;font-weight:900;gap:14px;letter-spacing:-1px}.mt svg{width:130px;height:130px}</style>""")
S='<svg viewBox="0 0 100 100" fill="none" stroke="#1d2b4f" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
M=[(80,700,'手帳',S+'<rect x="20" y="10" width="60" height="80" rx="6" fill="#f3bcc8"/><path d="M34 10v80M48 32h20M48 48h20"/></svg>'),
(560,690,'スマホ',S+'<rect x="28" y="6" width="44" height="88" rx="9" fill="#bcd3f3"/><path d="M44 82h12"/></svg>'),
(80,1070,'冷蔵庫に貼る',S+'<rect x="24" y="6" width="52" height="88" rx="6" fill="#d8ecd9"/><path d="M24 38h52M34 20v8M34 50v14"/><rect x="48" y="48" width="20" height="24" fill="#fff" stroke-width="4"/></svg>'),
(560,1060,'？','')]
r('<div class="pill">',f'<div id="yo"><small>予約票</small><p>歯医者<br>15:00</p><div id="ha">きのう</div></div>'+''.join(f'<div class="mt" style="left:{x}px;top:{y}px{";font-size:190px;color:#c93a5e" if t=="？" else ""}">{g}{t}</div>' for x,y,t,g in M)+'<div class="pill">')
open('a.html','w').write(s)
b=open('../kijitsu-techo/koma4.html').read()
for a in('e/a1.jpg','e/a2.jpg','e/a3.jpg','e/a4.jpg','e/a5.jpg','e/a6.jpg','icon-talk.png'):b=b.replace(f'src="{a}"',f'src="../kijitsu-techo/{a}"')
a="'去年の手帳、<br><b>3月で止まってた。</b>',114";assert b.count(a)==1;b=b.replace(a,"'手帳は、<br><b>3月で止まった。</b>',128")
b=b.replace("i>1?' bl'","1?' bl'").replace('映像はAIで作ったイメージです','AIで作ったイメージです（画面は再現）')
b=b.replace('</style>','.cp{top:270px!important;-webkit-text-stroke-width:15px!important}.pill{top:200px!important}</style>',1)
open('b.html','w').write(b)
