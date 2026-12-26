# 流れのイメージ（5場面＋一覧）を作る。Chrome で HTML を画像にする
import subprocess,os
H=os.path.dirname(os.path.abspath(__file__));S=f'file://{H}/scenes/'
CSS='''*{margin:0;box-sizing:border-box}body{background:#fff}
@font-face{font-family:Anton;src:local("Anton"),local("Anton-Regular")}
.f{position:relative;width:1080px;height:1920px;overflow:hidden;background-size:cover;background-position:center;font-family:"Noto Sans CJK JP";font-weight:900;text-align:center}
.f>div{position:absolute;left:65px;right:65px}
.p{font-family:Anton;font-weight:400;line-height:1.08;paint-order:stroke fill;-webkit-text-stroke:28px #d8141c;color:#fff}
.k{paint-order:stroke fill;-webkit-text-stroke:22px #14101c;color:#fff;line-height:1.15}
.c{background:#fff;border:7px solid #14101c;border-radius:34px;font-size:58px;padding:20px 40px;text-align:left;margin:0 60px 22px;color:#14101c;display:flex;gap:30px}
.c b{color:#d8141c}.n{width:170px;height:170px;border-radius:50%;background:#ffd614;border:9px solid #14101c;font:400 116px/146px Anton;margin:auto;color:#14101c}
.box{background:#fff;border:8px solid #14101c;border-radius:44px;padding:34px 24px;color:#14101c}
rt{font-size:.42em}.on{color:#e01820}'''
def f(img,body,st=''):return f'<div class="f" style="background-image:url({S}{img});{st}">{body}</div>'
P=[
f('1_komatta.jpg','<div class="p" style="top:285px;font-size:120px">YOUR STOP.</div><div class="p" style="top:425px;font-size:172px;letter-spacing:-1px;white-space:nowrap;color:#ffdc1e">CAN\'T GET OUT!</div>'),
f('1_komatta.jpg','<div class="k" style="top:275px;font-size:76px">What do you do?</div><div style="top:390px"><div class="c"><b>A</b>Push through</div><div class="c"><b>B</b>Stay silent</div><div class="c"><b>C</b>Say one word</div></div><div style="top:850px"><div class="n">3</div></div>'),
f('2_oriru.jpg','<div class="k" style="top:275px;font-size:172px;white-space:nowrap;margin-right:-60px;color:#ffdc1e">おります！</div><div class="k" style="top:515px;font-size:84px">orimasu!</div><div class="k" style="top:640px;font-size:70px">= I\'m getting off!</div>'),
f('2_oriru.jpg','<div class="box" style="top:300px"><div style="font-size:84px;line-height:1.7"><span class="on">すみません、</span><br><span class="on"><ruby>降<rt>お</rt></ruby>り</span>ます！</div><div style="font-size:46px;margin-top:10px">Excuse me, I\'m getting off!</div></div>'),
f('3_machigai.jpg','<div class="k" style="top:280px;font-size:112px;color:#ffdc1e">Wrong station!</div><div class="k" style="top:440px;font-size:62px">It\'s a loop line.<br>One more lap!</div><div style="top:1000px"><span class="box" style="font-size:44px;padding:16px 34px;border-width:6px;display:inline-block">Didn\'t get it? Watch it again!</span></div>')]
def shot(html,out,w,h):
    t='/tmp/f/_p.html';open(t,'w').write(f'<meta charset=utf-8><style>{CSS}</style>'+html)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars',f'--window-size={w},{h}',f'--screenshot={out}','file://'+t],check=True,capture_output=True)
for i,p in enumerate(P,1): shot(p,f'{H}/{i}.png',1080,1920)
L=[('① 出だし','降りる駅なのに、出られない'),('② 3択クイズ','3・2・1 で考えてもらう'),('③ 答え','「おります！」で道があく'),('④ 例文','声に合わせて文字に色がつく'),('⑤ オチ','あわてて、ちがう駅で降りた')]
cell=''.join(f'<div><img src="file://{H}/{i}.png"><h2>{a}</h2><p>{b}</p></div>' for i,(a,b) in enumerate(L,1))
cell+='<div class="lp"><div><i>↻</i><h2>① に戻る</h2><p>山手線は、ぐるっと一周。<br>動画も最初の画面へ</p></div></div>'
shot('''<style>body{background:#f6f3ea;font-family:"Noto Sans CJK JP";color:#1c1a22}h1{font-size:58px;padding:54px 60px 6px}h1+p{font-size:34px;padding:0 60px 34px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:44px 36px;padding:0 60px}.g img{width:100%;border-radius:26px;display:block}h2{font-size:42px;margin-top:16px}.g p{font-size:30px;line-height:1.45}
.lp{display:flex;align-items:center;justify-content:center;text-align:center;border:6px dashed #8fc31f;border-radius:26px;height:884px}.lp i{font-style:normal;font-size:200px;line-height:1;color:#7fb31a}</style>
<h1>満員の山手線で、降りられない！</h1><p>かんじい × リアルな写真／流れのイメージ</p><div class="g">'''+cell+'</div>',f'{H}/nagare.png',1680,2330)
