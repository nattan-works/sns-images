# 2〜9枚目を作る：python3 naka.py → 2.png〜9.png（表紙は render.py hyoshi → 1.png にも写す）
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
    return f'<div class="ph"><img src="{img}" style="width:{w}px;left:{x}px;top:{y}px"></div><div class="tag"><span>{tag}</span></div><div class="h">{h}</div><div class="p">{p}</div><div class="no">{n}/9</div>'
P={}
P[2]='''<style>.w{position:absolute;left:60px;right:60px}.c{display:grid;grid-template-columns:repeat(7,1fr);gap:10px;top:520px}.c div{background:#fff;border:3px solid #d9dce6;border-radius:16px;height:210px;text-align:center;padding-top:22px;font-size:34px;color:#8a90a5}.c b{display:block;font-size:60px;line-height:1.25;color:#1b2340}.c i{font-style:normal;font-size:26px;display:block;color:#1b2340}.c .n{background:#fff3c4;border-color:#ffd23f}.c .g{background:#e0457b;border-color:#e0457b;color:#fff}.c .g b,.c .g i{color:#fff}</style>
<div class="tag" style="top:110px"><span>始業式が 1/7・1/8 の学校なら</span></div>
<div class="w" style="top:222px;text-align:center;font-size:78px;line-height:1.38;white-space:nowrap">土日に買うなら<br><em style="font-style:normal;color:#d81f5f">明日、3日の日曜。</em></div>
<div class="w c"><div class="n">土<b>2</b><i>家で見る</i></div><div class="g">日<b>3</b><i>買う日</i></div><div>月<b>4</b></div><div>火<b>5</b></div><div>水<b>6</b></div><div>木<b>7</b><i>始業式</i></div><div>金<b>8</b><i>始業式</i></div></div>
<div class="w" style="top:800px;font-size:56px;line-height:1.5;text-align:center">だから、見るのは今夜。<br>家の中を、ひとまわり。</div>
<div class="w" style="top:1040px;background:#fff;border:4px solid #1b2340;border-radius:24px;padding:26px 36px;font-size:38px;line-height:1.5;text-align:center">お正月は休みのお店もあります。<br>開いているか見てから出かけてね。</div><div class="no">2/9</div>'''
P[3]=photo(3,'e/5-hakifurushi.png',2000,-94,-600,'1 玄関｜上ばき','はかせて<em>みる</em>','<u>つま先が当たる。かかとを踏んでいる。</u><small>どちらかなら、サイズを見直すころかも。<br>はかせてみれば、すぐ分かります。</small>')
P[4]=photo(4,'e/note-yori.png',1080,0,0,'2 机｜ノート','残り、<em>何ページ？</em>','<u>少なければ、表紙とマス目を撮っておく。</u><small>お店で「何マスだっけ？」と迷わない。<br>国語と算数、どちらも見てね。</small>')
P[5]=photo(5,'e/fudebako-aka.png',1080,0,-235,'3 筆箱','まだ<em>使える？</em>','<u>赤えんぴつ・えんぴつ・消しゴム・名前ペン</u><small>短い、小さい、かすれている。<br>いちど全部出して、ならべてみる。</small>')
P[6]=photo(6,'e/taisofuku.png',1080,0,-200,'4 たんす｜体操服','着せて<em>みる</em>','<u>おなかが出ない？ 半ズボンはきつくない？</u><small>学校指定の物は、買えるお店と休みの日も見ておく。<br>給食のナフキンも、一緒に。</small>')
P[7]=photo(7,'e/oshirase-yori.png',1080,0,0,'5 ランドセルの中｜お知らせ','ぞうきん、<em>何枚？</em>','<u>「1枚」か「2枚」か、数まで読む。</u><small>持ち物は、学校や学年でちがいます。<br>PDFで届いたお知らせも、もう一度開いてね。</small>')
rows=[('上ばき','はかせてみる。つま先とかかと'),('ノート','残りを見る。少なければ、表紙とマス目を撮る'),('筆箱','赤えんぴつ・えんぴつ・消しゴム・名前ペン'),('体操服','着せてみる。給食のナフキンも'),('お知らせ','「何枚」「何本」まで読む')]
P[8]='''<style>.r{position:absolute;left:60px;right:60px;height:142px;background:#fff;border:3px solid #d9dce6;border-radius:18px}.r i{position:absolute;left:30px;top:36px;width:66px;height:66px;border:6px solid #e0457b;border-radius:12px}.r b{position:absolute;left:128px;top:14px;font-size:50px;line-height:1.3}.r span{position:absolute;left:128px;top:82px;font-size:33px;font-weight:500;color:#3b435f;white-space:nowrap}</style>
<div class="tag" style="top:60px"><span>スクショして、書きこんで使ってね</span></div><div style="position:absolute;top:150px;left:0;right:0;text-align:center;font-size:70px">始業式の前に見る<em style="font-style:normal;color:#d81f5f">5つ</em></div>'''+''.join(f'<div class="r" style="top:{270+i*156}px"><i></i><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(rows))+'''<div style="position:absolute;left:60px;right:60px;top:1062px;height:214px;background:#fff3c4;border:4px solid #ffd23f;border-radius:18px;padding:18px 30px;font-size:38px">買う物<div style="border-bottom:3px dotted #b9a55a;height:56px"></div><div style="border-bottom:3px dotted #b9a55a;height:56px"></div></div><div class="no">8/9</div>'''
P[9]='''<style>.s{position:absolute;left:60px;right:60px;height:142px;background:#fff;border:3px solid #d9dce6;border-radius:22px;padding:16px 30px 0 128px;font-size:44px;line-height:1.35}.s i{position:absolute;left:32px;top:34px;width:68px;height:68px;border-radius:50%;background:#e0457b;color:#fff;font-style:normal;text-align:center;line-height:66px;font-size:40px}.s small{display:block;font-size:33px;font-weight:500;color:#3b435f;line-height:1.5}</style>
<div style="position:absolute;top:56px;left:0;right:0;text-align:center;font-size:44px;color:#3b435f">毎回、これを自分で覚えておくの、大変。</div>
<div style="position:absolute;top:122px;left:0;right:0;text-align:center;font-size:84px;line-height:1.3;white-space:nowrap">次からは、<em style="font-style:normal;color:#d81f5f">LINEに送る。</em></div>
<div class="s" style="top:270px"><i>1</i>お知らせを、LINEで送る<small>紙は撮って、PDFはそのまま</small></div>
<div class="s" style="top:430px"><i>2</i>「家にありますか？」と聞きます<small>ない物と、買いに行きやすい日をボタンで選ぶ</small></div>
<div class="s" style="top:590px"><i>3</i>その日の朝に、LINEでお知らせ<small>「今日は、買う日」と分かります</small></div>
<img src="icon.png" style="position:absolute;left:84px;top:768px;width:160px;height:160px;border-radius:36px">
<div style="position:absolute;left:276px;top:766px;font-size:66px;line-height:1.25">先におしえるね<div style="font-size:34px;font-weight:500;color:#3b435f;margin-top:8px">LINE公式アカウント・個人で作っています</div></div>
<div style="position:absolute;left:60px;right:60px;top:962px;background:#1b2340;color:#fff;border-radius:24px;text-align:center;padding:20px 20px 24px;font-size:46px;line-height:1.4">プロフィールのリンクから<div style="font-size:33px;font-weight:500;line-height:1.5">今は無料で、月10回まで送れます。<br>申しこみが多い月は、順番にご案内します。</div></div>
<div style="position:absolute;left:60px;right:60px;top:1172px;font-size:29px;font-weight:500;color:#565d75;line-height:1.55;text-align:center">写真やPDFの扱いは、下の文と申しこみページをご覧ください。<br>AIが読み取るので、元のお知らせでも確かめてください。<br>この投稿の写真はAIで制作。LINEヤフー社のサービスではありません。</div><div class="no" style="bottom:8px">9/9</div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});t=d/'_t.html'
    for n,h in P.items():
        t.write_text(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}');g.goto(t.as_uri());g.wait_for_timeout(300);g.screenshot(path=str(d/f'{n}.png'))
    t.unlink()
shutil.copy(d/'hyoshi.png',d/'1.png')
