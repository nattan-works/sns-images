// たんごろう 自己紹介ショート用フレーム（1080x1920）
// usage: node intro_tangoro.js outdir
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const out = process.argv[2]; fs.mkdirSync(out,{recursive:true});
const CH = path.join(__dirname,'chars');
const img = f => 'data:image/webp;base64,' + fs.readFileSync(path.join(CH,f)).toString('base64');
const FONT = `<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700;900&family=Poppins:wght@700;800&display=block" rel="stylesheet">`;
const base = `*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#1F2A44;color:#FBF6EA;font-family:'Noto Sans JP';display:flex;flex-direction:column;align-items:center;text-align:center;padding:230px 70px 0;position:relative}
.tag{background:#F2B53A;color:#1F2A44;font-weight:900;font-size:46px;padding:14px 44px;border-radius:60px}
.h{font-weight:900;font-size:96px;line-height:1.25;margin-top:50px}.h b{color:#F7D27F}
.s{font-size:50px;font-weight:700;line-height:1.6;margin-top:40px;color:#D9DCE4}
.bub{background:#FBF6EA;color:#1F2A44;border-radius:44px;padding:44px 50px;font-size:58px;font-weight:900;line-height:1.45;margin-top:60px;position:relative}
.bub:after{content:'';position:absolute;bottom:-38px;left:50%;margin-left:-30px;border:30px solid transparent;border-top:40px solid #FBF6EA;border-bottom:0}
.row{position:absolute;bottom:250px;left:0;right:0;display:flex;justify-content:center;align-items:flex-end;gap:30px}
.foot{position:absolute;bottom:120px;left:0;right:0;font-size:40px;color:#9AA3B5;font-weight:700}
.parent{margin-top:50px;background:rgba(251,246,234,.1);border:3px solid rgba(247,210,127,.5);border-radius:30px;padding:30px 40px;font-size:44px;font-weight:700;line-height:1.55}`;
const foot = `<div class="foot">@tangoro_eitango</div>`;
const frames = {
 cover:`<div class="tag">チャンネル開設！</div><div class="h">英語、<br><b>続かない</b>人へ。</div><div class="s">1日1つだけでいい。<br>3秒クイズから始めよう</div>
  <div class="row"><img src="${img('owl-iko.webp')}" style="width:380px"><img src="${img('yururi.webp')}" style="width:460px"></div>${foot}`,
 tan:`<div class="tag">自己紹介 その1</div><div class="h">たんごろう</div><div class="bub">拙者も三日坊主で<br>ござった…<br>でも<span style="color:#D9822B">1日1つ</span>なら続いたでござる</div>
  <div class="row"><img src="${img('yururi.webp')}" style="width:540px"></div>${foot}`,
 owl:`<div class="tag">自己紹介 その2</div><div class="h">ほーちゃん</div><div class="bub">がんばらなくて<br>いいホー！<br>3秒だけ、いっしょにやるホー</div>
  <div class="row"><img src="${img('owl-iko.webp')}" style="width:520px"></div>${foot}`,
 what:`<div class="tag">このチャンネルは</div><div class="h"><b>1日1つ</b>だけ。<br>3秒で答える<br>英単語クイズ</div><div class="s">忘れてもOK。<br>また明日、1つやればいい</div>
  <div class="parent">保護者の方へ：勉強が続かない子の<br>「最初の一歩」に。1本15秒です</div>
  <div class="row" style="bottom:200px"><img src="${img('owl.webp')}" style="width:260px;transform:scaleX(-1)"><img src="${img('wakatta.webp')}" style="width:330px"></div>${foot}`,
 end:`<div class="tag">よろしくね！</div><div class="h">まずは<b>1つ</b>から。<br>チャンネル登録で<br>いっしょに続けよう</div><div class="s">毎週 月・木 お昼12時 公開<br>1回目は 11/30「commute」</div><div class="parent" style="margin-top:36px;font-size:46px;color:#F7D27F">▶ 続きはWebアプリで！<br><span style="color:#FBF6EA">チャンネルのリンクから</span></div>
  <div class="row" style="bottom:200px"><img src="${img('owl-arigato.webp')}" style="width:330px"><img src="${img('excellent.webp')}" style="width:390px"></div>${foot}`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(frames)){await p.setContent(`<html><head>${FONT}<style>${base}</style></head><body>${h}</body></html>`,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(out,k+'.png')});}
await b.close();})();
