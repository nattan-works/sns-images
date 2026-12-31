"""12/31 本人「CMっぽくならないように、カレンダーに入れてる場面？それを簡単にできますくらいな感じ？」→ 結をカレンダーの場面に。koma4.html から作る"""
s=open('koma4.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("'お知らせを撮って、<br><b>送るだけ。</b>',114","'お知らせを撮って送ると、<br><b>カレンダーに入る。</b>',88")
r(" $('gd').style.display='none';",""" const cal=R>=7;if(R>=5.75){$('v1').style.display=cal?'none':'block';$('v2').style.display=cal?'block':'none'}$('ok').style.display='none';
 [8,15,20].forEach((d,i)=>{const a=7.2+i*.28;$('e'+d).style.opacity=cl((R-a)/.05);$('e'+d).style.transform=`scale(${.3+.7*back((R-a)/.22)})`});
 $('gd').style.display='none';""")
r("(R-7.2)","(R-8.0)",2)
r("<small>今は無料・プロフィールから</small>","")
r("#nm{position:absolute;left:0;width:1080px;top:1272px","#nm{position:absolute;left:0;width:1080px;top:600px")
r("#nm span{display:inline-block;background:#fff;border-radius:34px;padding:20px 48px 24px;box-shadow:0 14px 34px #0005;font-weight:900;font-size:76px;line-height:1.2;color:#c93a5e}","#nm span{display:inline-block;background:#fffc;border-radius:30px;padding:6px 32px 9px;font-weight:700;font-size:42px;line-height:1.25;color:#6b2436}")
r('${330*(1-sh)}px) rotate','${330*(1-sh)+110*sh}px) rotate');r('scale(${1.3-.3*sh})','scale(1.3)')
open('koma4-cal.html','w').write(s)
