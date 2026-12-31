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
