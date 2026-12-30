s=open('moji-reel.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
i=s.index('<div id="bg">');j=s.index('<div id="ng">')
s=s[:i]+'''<img class="f" id="a5" src="e/a5.jpg"><div class="f" id="bk"><img class="f" id="a1" src="e/a1.jpg"><img class="f" id="a2" src="e/a2.jpg"><img class="f" id="a3" src="e/a3.jpg"><img class="f" id="a4" src="e/a4.jpg"><div id="wl" class="w"></div><div id="wr" class="w"></div><div id="mo"></div></div><div class="f" id="cut"><img class="f" src="e/a1.jpg"></div><div class="f" id="dim" style="background:#2a1c10"></div>
'''+s[j:]
r('</style>','''.f{position:absolute;left:0;top:0;width:1080px;height:1920px}#bk{left:0!important;top:0!important;width:1080px!important;height:1920px!important;perspective:none!important;transform-origin:50% 56%}.w em{position:absolute;font:400 41px/1 Yomogi;color:#1d3a86;-webkit-text-stroke:1.2px #1d3a86;white-space:nowrap;transform:rotate(-3deg);mix-blend-mode:multiply}#mo{position:absolute;left:118px;top:806px;font-size:92px;font-weight:900;color:#b3352c;transform:rotate(1.2deg);mix-blend-mode:multiply;letter-spacing:-4px;line-height:1}
#cut img{clip-path:polygon(85px 772px,520px 772px,1016px 792px,1002px 1398px,520px 1388px,62px 1376px)}#ph2{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:552px 1077px}#ph2>img{position:absolute;left:0;top:0;width:1080px;height:1920px}
#sc{position:absolute!important;left:341px;top:643px;width:676px!important;height:1400px!important;border-radius:66px!important;transform:scale(.6225);transform-origin:0 0}#nc{position:absolute;left:173px;top:-2px;width:330px;height:58px;background:#050505;border-radius:0 0 34px 34px;z-index:9}</style>''')
r('<div id="ph"><div id="sc">','<div id="ph2"><img src="e/a6.jpg"><div id="sc"><div id="nc"></div>')
for a,b in(('.top{height:124px','.top{height:170px'),('padding:48px 0 0 40px','padding:92px 0 0 40px'),('padding:44px 30px 16px','padding:96px 30px 16px'),('margin-top:90px;font-size:40px','margin-top:170px;font-size:44px'),('top:370px;width:624px','top:480px;width:624px'),('right:30px;top:160px','right:30px;top:220px'),('right:30px;top:620px','right:30px;top:690px'),('left:30px;top:790px','left:30px;top:870px')): r(a,b)
i=s.index("const F=m=>");j=s.index("const ev={8")
s=s[:i]+"""const G=(c,r)=>c<4?[138+c*101-r*1.5,836+r*67+c*1.5]:[572+(c-4)*100-r*.5,842+r*67+(c-4)*1.5];
const wr=(a)=>a.map(([c,r,t])=>{const[x,y]=G(c,r);return`<em style="left:${x}px;top:${y}px">${t}</em>`}).join('');
const J=[[2,0,'初売り'],[3,1,'始業式'],[1,2,'ヨガ'],[0,3,'歯医者'],[2,3,'提出物'],[3,4,'映画'],[1,5,'ヨガ'],[2,6,'美容院'],[0,7,'集金']],K=[[4,0,'新年会'],[6,1,'ランチ'],[5,2,'保護者会'],[4,3,'部活'],[7,3,'ヨガ'],[6,4,'買い物'],[4,5,'実家'],[7,6,'面談'],[5,7,'塾']],E1=[[1,2,'豆まき'],[2,5,'歯']],E2=[[6,2,'チョコ']];
"""+s[j:]
i=s.index("function render(t){");j=s.index(" $('ng').style.display")
s=s[:i]+"""function render(t){const bk=t<2.5,dk=t>=2.5&&t<3.5;$('bk').style.display=bk?'block':'none';$('dim').style.opacity=dk?.62:t>=1.9&&t<2.5?.28*cl((t-1.9)/.3):0;
 /* 1か所めくるごとに、つまむ→立てる→倒す→平ら の4コマ */
 const op=t<.21;const fl=[[.84,.22],[1.12,.2]];for(let q=0;q<9;q++)fl.push([1.72+q*.087,.087]);let mo=1,k=1;fl.forEach(([a,d],q)=>{if(t>=a){const p=(t-a)/d;if(p<1){k=[2,3,4][Math.min(2,Math.floor(p*3))];mo=q+1+(p>.5?1:0)}else mo=q+2}});if(op)k=t<.1?3:4;const jx=mo>2&&mo<12?(mo%2?7:-7):0;
 [1,2,3,4].forEach(x=>$('a'+x).style.visibility=x==1||x==k?'visible':'hidden');$('mo').textContent=Math.min(12,mo)+'月';
 const hw=mo+'-'+k;if(render.h!==hw){render.h=hw;$('wl').innerHTML=mo==1&&(k<4||op)?wr(op&&k==4?J.filter(e=>e[0]<2):J):mo==2&&k!=4?wr(E1):'';$('wr').innerHTML=mo==1&&(k==1||op)?wr(op?K.filter(e=>k==3?e[0]>5&&e[1]<5:e[1]<5):K):mo==2&&k==1?wr(E2):''}
 $('mo').style.opacity=k==4&&!op?0:1;$('bk').style.transform=`translate(${jx}px,${jx*.6}px) rotate(${jx*.05}deg) scale(${1.07+.02*t})`;
 const ct=t>=3.5&&t<4.5;$('cut').style.display=ct?'block':'none';const g=cl((t-3.95)/.42);$('cut').style.transformOrigin='50% 56%';$('cut').style.transform=`translate(${1500*g*g}px,${-420*g}px) rotate(${(t<3.95?3*Math.sin(t*40)*cl(1-(t-3.5)/.3):0)+46*g}deg) scale(${1.02+.12*back((t-3.5)/.2)-.1})`;$('cut').style.filter='drop-shadow(0 24px 30px #0006)';
"""+s[j:]
i=s.index(" const ph=t>=4.5;");j=s.index("const sh=e3")
s=s[:i]+""" const ph=t>=4.5;$('ph2').style.display=ph?'block':'none';[['v1',4.5,5.5],['v2',5.5,6.5],['v3',6.5,99]].forEach(([d,a,b])=>$(d).style.display=t>=a&&t<b?'block':'none');$('v1').style.background='#fdecef';
 $('ph2').style.transform=`translate(${-12+(t>=6.6&&t<7.1?Math.sin(t*70)*8*(1-(t-6.6)/.5):0)}px,${92+(t>=7.5?40*e3((t-7.5)/.2):0)+(t<4.8?90*(1-back((t-4.5)/.25)):0)}px) scale(${1.25+.012*(t-4.5)-(t>=7.5?.13*e3((t-7.5)/.2):0)})`;$('pr').style.opacity=1;
 """+s[j:]
r("提出物のしめきり<i>","提出物を出す<i>");r("font-size:60px\">今は無料","font-size:74px\">今は無料");r("left:2px;right:2px;top:54px;color:#fff;font-size:29px","left:-12px;right:-12px;top:52px;z-index:2;color:#fff;font-size:35px")
r("再現イメージです</span>","映像はAIで作ったイメージです</span>")
open('reel.html','w').write(s);open('reel-x.html','w').write(s.replace('プロフィールから','返信のリンクから'))
