// たんごろう YouTubeチャンネルバナー 2560x1440（安全エリア中央1546x423）
// usage: node render_banner.js out.png [--guide]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const out = process.argv[2]; const guide = process.argv.includes('--guide');
const CH = path.join(__dirname, '..', '..', 'sns-reels', 'chars');
const img = f => 'data:image/webp;base64,' + fs.readFileSync(path.join(CH, f)).toString('base64');
const words = ['decide','commute','remember','practice','improve','explain','borrow','choose','arrive','prepare','believe','protect','support','imagine','discover','compare','enjoy','return'];
const deco = words.map((w,i)=>{const x=(i*347)%2560, y=60+((i*211)%1320);return `<span style="left:${x}px;top:${y}px;transform:rotate(${(i%5-2)*4}deg)">${w}</span>`}).join('');
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700;900&family=Poppins:wght@700;800&display=block" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}body{width:2560px;height:1440px;overflow:hidden;position:relative;background:#1F2A44;font-family:'Noto Sans JP';color:#FBF6EA}
.deco span{position:absolute;font-family:Poppins;font-weight:800;font-size:64px;color:rgba(247,210,127,.10);white-space:nowrap}
.band{position:absolute;left:0;right:0;top:470px;height:500px;background:linear-gradient(90deg,rgba(31,42,68,0),#1F2A44 18%,#1F2A44 82%,rgba(31,42,68,0))}
.safe{position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center}
.chars{display:flex;align-items:flex-end;width:470px;height:423px;position:relative}
.owl{width:200px;transform:scaleX(-1);margin-right:-20px;margin-bottom:10px}
.tan{width:290px}
.txt{flex:1;padding-left:40px}
.tag{display:inline-block;background:#F2B53A;color:#1F2A44;font-weight:900;font-size:40px;padding:8px 30px;border-radius:40px}
.main{font-weight:900;font-size:104px;line-height:1.15;margin-top:12px;letter-spacing:1px}
.main b{color:#F7D27F}
.sub{font-size:42px;font-weight:700;margin-top:16px;color:#D9DCE4}
${guide?'.safe{outline:4px dashed #f55}':''}
</style></head><body><div class="deco">${deco}</div><div class="band"></div>
<div class="safe"><div class="chars"><img class="owl" src="${img('owl.webp')}"><img class="tan" src="${img('yururi.webp')}"></div>
<div class="txt"><div class="tag">英単語クイズ「たんごろう」</div><div class="main">英語、続かない人の<br><b>1日1つ</b>だけ英単語</div>
<div class="sub">忘れてもOK｜3秒クイズ・毎週 月・木 12時</div></div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});
await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:out,type:out.endsWith('.jpg')?'jpeg':'png',...(out.endsWith('.jpg')?{quality:92}:{})});await b.close();})();
