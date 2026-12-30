# 2〜7枚目を作る：python3 naka.py → 2.png〜7.png（表紙は render.py hyoshi → 1.png にも写す）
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
    return f'<div class="ph"><img src="{img}" style="width:{w}px;left:{x}px;top:{y}px"></div><div class="tag"><span>{tag}</span></div><div class="h">{h}</div><div class="p">{p}</div><div class="no">{n}/7</div>'
P={}
items=[('空き箱','もう、つぶして捨てた'),('ラップの芯','まだ、ラップが残っている'),('牛乳パック','中に、牛乳がたっぷり'),('トイレットペーパーの芯','うちのは、芯なし'),('ペットボトル','まだ、半分も飲んでいない')]
P[2]='''<style>.k{position:absolute;left:60px;right:60px;height:126px;background:#fff;border:3px solid #d9dce6;border-radius:18px}.k b{position:absolute;left:32px;top:0;line-height:120px;font-size:48px;white-space:nowrap}.k span{position:absolute;right:30px;top:0;line-height:120px;font-size:35px;font-weight:700;color:#d81f5f;white-space:nowrap}</style>
<div class="tag" style="top:64px"><span>夜に「明日いる」と言われて、困る物</span></div>
<div style="position:absolute;left:0;right:0;top:166px;text-align:center;font-size:92px;line-height:1.3;white-space:nowrap">今夜は、<em style="font-style:normal;color:#d81f5f">出てこない。</em></div>'''+''.join(f'<div class="k" style="top:{326+k*142}px"><b>{x}</b><span>{y}</span></div>' for k,(x,y) in enumerate(items))+'''
<div style="position:absolute;left:0;right:0;top:1050px;font-size:52px;line-height:1.45;text-align:center">先に分かっていれば、<br><u style="text-decoration:none;background:linear-gradient(transparent 60%,#ffe27a 60%)">捨てずに、取っておくだけ。</u><div style="font-size:36px;font-weight:700;color:#3b435f;margin-top:16px">今のうちに見ておく所は、次のページから →</div></div><div class="no">2/7</div>'''
P[3]=photo(3,'e/6-aomo.png',2000,-94,-600,'1 玄関｜上ばき','はかせて<em>みる</em>','<u>つま先が当たる。かかとを踏んでいる。</u><small>きつそうなら、3日（日）に買いに行ける。<br>お正月は休みのお店も。開いているか見てから。</small>')
P[4]=photo(4,'e/akibako.png',1080,0,-240,'2 台所｜紙ごみの袋','<span style="font-size:92px">捨てる前に、<em>1つずつ。</em></span>','<u>空き箱、ラップの芯、牛乳パック。</u><small>図工で、急に「明日いる」となりやすい物。<br>お正月の空き箱は今のうち。牛乳パックは洗って乾かす。</small>')
P[5]=photo(5,'e/oshirase-yori.png',1080,0,0,'3 ランドセルの中｜お知らせ','<span style="font-size:92px">もう、<em>書いてあるかも。</em></span>','<u>図工の材料、習字の半紙、絵の具……</u><small>「持ち物」の所を、もう一度。数も、一緒に見る。<br>学校や学年でちがいます。PDFも、もう一度開いてね。</small>')
rows=[('上ばき','はかせてみる。つま先とかかと'),('取っておく物','空き箱・ラップの芯・牛乳パックを、1つずつ'),('お知らせ','図工の材料・半紙・絵の具など。数まで読む')]
P[6]='''<style>.r{position:absolute;left:60px;right:60px;height:166px;background:#fff;border:3px solid #d9dce6;border-radius:18px}.r i{position:absolute;left:32px;top:44px;width:72px;height:72px;border:6px solid #e0457b;border-radius:14px}.r b{position:absolute;left:138px;top:20px;font-size:56px;line-height:1.3}.r span{position:absolute;left:138px;top:98px;font-size:35px;font-weight:500;color:#3b435f;white-space:nowrap}</style>
<div class="tag" style="top:64px"><span>スクショして、書きこんで使ってね</span></div><div style="position:absolute;top:160px;left:0;right:0;text-align:center;font-size:72px">始業式の前に見る<em style="font-style:normal;color:#d81f5f">3つ</em></div>'''+''.join(f'<div class="r" style="top:{292+k*184}px"><i></i><b>{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate(rows))+'''<div style="position:absolute;left:60px;right:60px;top:856px;height:416px;background:#fff3c4;border:4px solid #ffd23f;border-radius:18px;padding:22px 34px;font-size:42px">買う物・取っておく物'''+'<div style="border-bottom:3px dotted #b9a55a;height:98px"></div>'*3+'''</div><div class="no">6/7</div>'''
P[7]='''<style>.s{position:absolute;left:60px;right:60px;height:142px;background:#fff;border:3px solid #d9dce6;border-radius:22px;padding:16px 30px 0 128px;font-size:44px;line-height:1.35}.s i{position:absolute;left:32px;top:34px;width:68px;height:68px;border-radius:50%;background:#e0457b;color:#fff;font-style:normal;text-align:center;line-height:66px;font-size:40px}.s small{display:block;font-size:33px;font-weight:500;color:#3b435f;line-height:1.5}</style>
<div style="position:absolute;top:56px;left:0;right:0;text-align:center;font-size:44px;color:#3b435f">お知らせに書いてある物なら、忘れる前に</div>
<div style="position:absolute;top:122px;left:0;right:0;text-align:center;font-size:84px;line-height:1.3;white-space:nowrap"><em style="font-style:normal;color:#d81f5f">先に、おしえるね。</em></div>
<div class="s" style="top:270px"><i>1</i>お知らせを、LINEで送る<small>紙は撮って、PDFはそのまま</small></div>
<div class="s" style="top:430px"><i>2</i>取っておく物は、すぐお返事<small>「空き箱」は、いまから取っておくと安心です。</small></div>
<div class="s" style="top:590px"><i>3</i>買う物は、買う日の朝にお知らせ<small>「家にありますか？」と先に聞いて、ない物だけ</small></div>
<img src="icon.png" style="position:absolute;left:84px;top:768px;width:160px;height:160px;border-radius:36px">
<div style="position:absolute;left:276px;top:766px;font-size:66px;line-height:1.25">先におしえるね<div style="font-size:34px;font-weight:500;color:#3b435f;margin-top:8px">LINE公式アカウント・個人で作っています</div></div>
<div style="position:absolute;left:60px;right:60px;top:962px;background:#1b2340;color:#fff;border-radius:24px;text-align:center;padding:20px 20px 24px;font-size:46px;line-height:1.4">プロフィールのリンクから<div style="font-size:33px;font-weight:500;line-height:1.5">今は無料で、月10回まで送れます。<br>毎月先着10人はすぐ、そのあとは順番にご案内。</div></div>
<div style="position:absolute;left:60px;right:60px;top:1172px;font-size:29px;font-weight:500;color:#565d75;line-height:1.55;text-align:center">AIが読み取ります。元のお知らせでも確かめてください。<br>写真やPDFはサービスに残しません（AIの会社に30日ほど残ることも）。<br>この投稿の写真はAIで制作。LINEヤフー社のサービスではありません。</div><div class="no" style="bottom:8px">7/7</div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});t=d/'_t.html'
    for n,h in P.items():
        t.write_text(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}');g.goto(t.as_uri());g.wait_for_timeout(300);g.screenshot(path=str(d/f'{n}.png'))
    t.unlink()
shutil.copy(d/'hyoshi.png',d/'1.png')
