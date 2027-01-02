src=open('mock.py').read()
i=src.index("M={"); j=src.index("css=re")
K=lambda x,y,w,t,hot=0:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:92px;border-radius:16px;background:{"#c9302a" if hot else "#2b2b3a"};border:4px solid #14121f;box-sizing:border-box;box-shadow:0 7px 0 #14121f"><div style="position:absolute;inset:4px 5px 10px;border-radius:11px;background:{"#ff5a4a" if hot else "linear-gradient(#5b5c72,#45465a)"};color:#fff;font:800 {38 if hot else 30}px/1 \'M PLUS Rounded 1c\';padding:12px 10px">{t}</div></div>'
new='''KB=%r
M={'e':('g_clean.png',H([('なぜ、ここに',52),('*「逃げる」*？',58)]).replace('中3の英単語','今日の英単語')+KB)}
'''%('<div style="position:absolute;left:120px;top:272px;width:300px;height:330px;background:#8f93a8;border:5px solid #14121f;border-radius:24px 0 0 24px"></div>'+K(134,288,112,'Esc',1)+K(254,288,92,'F1')+K(134,392,80,'1')+K(222,392,80,'2')+K(310,392,80,'3')+K(134,496,104,'Tab')+K(246,496,80,'Q')+K(334,496,80,'W'))
s=src[:i]+new+src[j:]
s=s[:s.index("m=Image.new")]
exec(s)
