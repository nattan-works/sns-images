# 2〜5枚目を作る：python3 naka.py → 2.png〜5.png（表紙は render.py hyoshi → 1.png にも写す）
import pathlib,shutil
from playwright.sync_api import sync_playwright
d=pathlib.Path(__file__).parent.resolve()
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fffdf6;font-family:'Noto Sans CJK JP';font-weight:900;color:#1b2340}
.ph{position:absolute;left:0;top:0;width:1080px;height:1060px;overflow:hidden}.ph img{position:absolute}
.tag{position:absolute;top:62px;left:0;right:0;text-align:center}.tag span{display:inline-block;background:#e0457b;color:#fff;font-size:46px;padding:10px 36px 12px;border-radius:14px}
.h{position:absolute;top:158px;left:0;right:0;text-align:center;white-space:nowrap;font-size:112px;line-height:1.2;-webkit-text-stroke:22px #fff;paint-order:stroke fill;stroke-linejoin:round}.h em{font-style:normal;color:#d81f5f}
.p{position:absolute;left:0;right:0;bottom:0;height:290px;background:#fffdf6;border-top:8px solid #ffd23f;padding:34px 64px 0;font-size:46px;line-height:1.42}.p small{display:block;font-size:36px;font-weight:500;line-height:1.5;margin-top:8px;color:#3b435f}.p u{text-decoration:none;background:linear-gradient(transparent 60%,#ffe27a 60%)}
.no{position:absolute;right:40px;bottom:26px;font-size:30px;color:#8a90a5;font-weight:700}'''
def photo(n,img,w,x,y,tag,h,p):
    return f'<div class="ph"><img src="{img}" style="width:{w}px;left:{x}px;top:{y}px"></div><div class="tag"><span>{tag}</span></div><div class="h">{h}</div><div class="p">{p}</div><div class="no">{n}/5</div>'
P={}
items=[('空き箱','もう、つぶして捨てた'),('ラップの芯','まだ、ラップが残っている'),('トイレットペーパーの芯','うちのは、芯なし'),('マヨネーズの容器','まだ、半分もある'),('ペットボトル','昨日、全部出した')]
P[2]='''<style>.k{position:absolute;left:60px;right:60px;height:126px;background:#fff;border:3px solid #d9dce6;border-radius:18px}.k b{position:absolute;left:32px;top:0;line-height:120px;font-size:48px;white-space:nowrap}.k span{position:absolute;right:30px;top:0;line-height:120px;font-size:35px;font-weight:700;color:#d81f5f;white-space:nowrap}</style>
<div class="tag" style="top:64px"><span>牛乳パックだけじゃない</span></div>
<div style="position:absolute;left:0;right:0;top:166px;text-align:center;font-size:92px;line-height:1.3;white-space:nowrap">これも、<em style="font-style:normal;color:#d81f5f">今夜は困る。</em></div>'''+''.join(f'<div class="k" style="top:{326+k*142}px"><b>{x}</b><span>{y}</span></div>' for k,(x,y) in enumerate(items))+'''
<div style="position:absolute;left:0;right:0;top:1050px;font-size:52px;line-height:1.45;text-align:center">でも、捨てる前に<br><u style="text-decoration:none;background:linear-gradient(transparent 60%,#ffe27a 60%)">取っておけば、あわてにくい。</u><div style="font-size:36px;font-weight:700;color:#3b435f;margin-top:16px">お正月は、空き箱がよく出るとき →</div></div><div class="no">2/5</div>'''
P[3]='''<style>.d{position:absolute;left:60px;right:60px;background:#fff;border:3px solid #d9dce6;border-radius:22px;padding:20px 34px}.d b{display:inline-block;background:#1b2340;color:#fff;font-size:32px;padding:4px 20px 6px;border-radius:10px}.d p{font-size:48px;line-height:1.35;margin-top:10px;white-space:nowrap}.ar{position:absolute;left:0;right:0;text-align:center;font-size:34px;color:#e0457b;line-height:1}</style>
<div class="tag" style="top:54px"><span>もし、もらった日に送っていたら</span></div>
<div class="d" style="top:168px;height:168px"><b>お知らせをもらった日</b><p>撮って、LINEで送る。</p></div><div class="ar" style="top:344px">▼</div>
<div class="d" style="top:386px;height:266px;border:6px solid #e0457b"><b style="background:#e0457b">すぐに届くお返事</b><p style="font-size:54px;line-height:1.4">「牛乳パック」は、いまから<br><u style="text-decoration:none;background:linear-gradient(transparent 60%,#ffe27a 60%)">取っておくと安心です。</u></p></div><div class="ar" style="top:660px">▼</div>
<div class="d" style="top:702px;height:168px"><b>飲み終わった日</b><p>洗って乾かして、よけておく。</p></div><div class="ar" style="top:878px">▼</div>
<div class="d" style="top:920px;height:270px;background:#1b2340;border-color:#1b2340;color:#fff;text-align:center"><b style="background:#ffd23f;color:#1b2340">夜9時</b><p style="font-size:88px;line-height:1.5">もう、<em style="font-style:normal;color:#ffd23f">用意できてる。</em></p></div>
<div style="position:absolute;left:60px;right:60px;top:1208px;text-align:center;font-size:36px;font-weight:700;color:#3b435f">お知らせに書いてある物を、AIが読み取ります<div style="font-size:30px;font-weight:500;margin-top:4px">LINEで使う「先におしえるね」</div></div><div class="no">3/5</div>'''
ten=[('空き箱','つぶさずに'),('牛乳パック','洗って乾かす'),('ラップの芯','折らずに'),('トイレットペーパーの芯','つぶさずに'),('ペットボトル','洗って乾かす'),('ペットボトルのふた','洗って袋に'),('マヨネーズの容器','よく洗って'),('プリンのカップ','洗って重ねる'),('食品トレー','洗って乾かす'),('新聞紙','少しだけ')]
P[4]='''<style>.q{position:absolute;width:472px;height:154px;background:#fff;border:3px solid #d9dce6;border-radius:18px}.q i{position:absolute;left:22px;top:48px;width:52px;height:52px;border:5px solid #e0457b;border-radius:11px}.q b{position:absolute;left:94px;top:22px;font-size:42px;line-height:1.3;white-space:nowrap}.q span{position:absolute;left:94px;top:86px;font-size:32px;font-weight:500;color:#3b435f}</style>
<div class="tag" style="top:58px"><span>保存して、台所で見てね</span></div><div style="position:absolute;top:150px;left:0;right:0;text-align:center;font-size:80px">取っておく物<em style="font-style:normal;color:#d81f5f">10</em></div>'''+''.join(f'<div class="q" style="left:{60+(k%2)*488}px;top:{288+(k//2)*168}px"><i></i><b style="{"font-size:33px;top:28px;letter-spacing:-1px" if len(a)>9 else "font-size:37px;top:25px" if len(a)>7 else ""}">{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate(ten))+'''<div style="position:absolute;left:60px;right:60px;top:1138px;background:#fff3c4;border:4px solid #ffd23f;border-radius:18px;padding:16px 20px;font-size:36px;line-height:1.5;text-align:center">ごみに出す前に、紙袋1つへ。入る分だけ。<div style="font-size:29px;font-weight:500">必要な数や、使えない物は、学校でちがいます。</div></div><div class="no" style="bottom:14px">4/5</div>'''
P[5]='''<div style="position:absolute;left:0;top:0;width:1080px;height:500px;overflow:hidden"><img src="e/akibako.png" style="position:absolute;width:1080px;left:0;top:-640px"></div>
<div style="position:absolute;left:0;right:0;top:526px;text-align:center;font-size:92px;line-height:1.25;white-space:nowrap">覚えておくの、<br><em style="font-style:normal;color:#d81f5f">手伝います。</em></div>
<div style="position:absolute;left:0;right:0;top:778px;text-align:center;font-size:42px;font-weight:700;line-height:1.55;color:#3b435f">送った日に、取っておく物や買う物が分かる。<br>前の日の夜8時に、念押しのLINEも届きます。</div>
<img src="icon.png" style="position:absolute;left:170px;top:938px;width:150px;height:150px;border-radius:34px">
<div style="position:absolute;left:352px;top:938px;font-size:72px;line-height:1.2;white-space:nowrap">先におしえるね<div style="font-size:34px;font-weight:500;color:#3b435f;margin-top:8px">わたしが個人で作っています</div></div>
<div style="position:absolute;left:60px;right:60px;top:1118px;background:#1b2340;color:#fff;border-radius:24px;text-align:center;padding:14px 20px 18px;font-size:44px;line-height:1.3">プロフィールのリンクから<div style="font-size:34px;font-weight:500">今は無料・月10回まで送れます<br>毎月先着10人はすぐ、そのあとは順番にご案内</div></div>
<div style="position:absolute;left:60px;top:1304px;font-size:25px;font-weight:500;color:#565d75">写真はAIで制作</div><div class="no" style="bottom:12px">5/5</div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});t=d/'_t.html'
    for n,h in P.items():
        t.write_text(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}');g.goto(t.as_uri());g.wait_for_timeout(300);g.screenshot(path=str(d/f'{n}.png'))
    t.unlink()
shutil.copy(d/'hyoshi.png',d/'1.png')
