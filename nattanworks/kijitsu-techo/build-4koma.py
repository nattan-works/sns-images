"""12/31 本人「詰め込みすぎかも」「起承転結で4コマかな」→ 4場面・9秒の版。reel.html から作る。python3 build-4koma.py && python3 render-4koma.py"""
s=open('reel.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
i=s.index("const C=[[");j=s.index("];",i)
s=s[:i]+"""const C=[[0,2.5,'去年の手帳、<br><b>3月で止まってた。</b>',114],[2.5,4,'で、予定も<br><b>忘れる。</b>',122],[4,5.75,'今年は、前の日の夜、<br><b>LINEが教えてくれる。</b>',101],[5.75,99,'お知らせを撮って、<br><b>送るだけ。</b>',114]"""+s[j:]
r("i>3?' bl'","i>1?' bl'")
r("const a=2.5+i*.2;","const a=2.5+i*.4;")
r("function render(t){","""const T=t=>t<2.5?t:t<4?Math.min(t,3.49):t<4.8?t+.5:t<5.75?5.3+(t-4.8)*.3:t<6.5?t:6.5+(t-6.5)*.07;
function render(R){const t=T(R);""")
i=s.index(" C.forEach((c,i)=>");j=s.index("}\nrender(0)",i)
s=s[:i]+""" $('gd').style.display='none';C.forEach((c,i)=>{const d=$('k'+i);d.style.opacity=R>=c[0]&&R<c[1]?1:0;d.style.transform=`scale(${i?.86+.14*Math.min(1.03,back((R-c[0])/.18)):1})`});
 $('nm').style.opacity=cl((R-7.2)/.1);$('nm').style.transform=`translateY(${40*(1-back((R-7.2)/.2))}px)`;"""+s[j:]
r("$('z1').style.opacity=cl((t-7.78)/.06);$('z2').style.opacity=cl((t-7.95)/.06);",'')
r("</style>","#pr{top:200px!important;height:300px!important;overflow:hidden}#ok{top:540px!important}#ng .nt:nth-child(3){display:none}#ng .nt{font-size:80px!important;padding:46px 44px!important;left:100px!important;width:880px!important}#ng .nt i{top:26px!important;font-size:72px!important}#nm{position:absolute;left:0;width:1080px;top:1272px;text-align:center;z-index:6}#nm span{display:inline-block;background:#fff;border-radius:34px;padding:20px 48px 24px;box-shadow:0 14px 34px #0005;font-weight:900;font-size:76px;line-height:1.2;color:#c93a5e}#nm small{display:block;font-size:48px;color:#2a2420}</style>")
r('top:930px">9月','top:980px">9月')
r('<div id="cs"></div>','<div id="cs"></div><div id="nm"><span>先におしえるね<small>今は無料・プロフィールから</small></span></div>')
s=s.replace('icon.png','icon-talk.png')
r('width:62px;border-radius:17px','width:104px;border-radius:26px');r('width:86px;border-radius:26px','width:128px;border-radius:30px')
r('padding:16px 36px">入りました！','padding:16px 30px;font-size:58px;line-height:1.25">提出物と集金、<br>入りました！')
open('koma4.html','w').write(s)
x=s.replace('プロフィールから','返信のリンクから');open('koma4-x.html','w').write(x)
