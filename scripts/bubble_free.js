// 「2週間無料」吹き出しPNG（透過）を作る。 usage: node bubble_free.js out.png [tail=left|right]
const { chromium } = require('playwright');
const [,, out, tail='left'] = process.argv;
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700;900&display=block" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}html,body{background:transparent}
.wrap{padding:20px 30px 60px;display:inline-block}
.b{position:relative;background:#F2B53A;color:#1F2A44;font-family:'Noto Sans JP';border:8px solid #1F2A44;border-radius:60px;padding:26px 56px 30px;text-align:center;box-shadow:0 12px 0 rgba(31,42,68,.25)}
.s{font-weight:900;font-size:44px;line-height:1.2}
.big{font-weight:900;font-size:104px;line-height:1.05;letter-spacing:2px}
.big em{font-style:normal;color:#C2410C}
.b:after{content:'';position:absolute;bottom:-52px;${tail==='left'?'left:90px':'right:90px'};border:26px solid transparent;border-top:46px solid #1F2A44}
.b:before{content:'';position:absolute;bottom:-34px;${tail==='left'?'left:98px':'right:98px'};border:18px solid transparent;border-top:32px solid #F2B53A;z-index:2}
.star{position:absolute;top:-34px;${tail==='left'?'right:-20px':'left:-20px'};font-size:70px;font-family:'Noto Color Emoji'}
</style></head><body><div class="wrap" id="w"><div class="b"><div class="s">アプリは</div><div class="big">2週間<em>無料</em></div><div class="s">で試せるでござる！</div><div class="star">✨</div></div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:800}});
await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await (await p.$('#w')).screenshot({path:out,omitBackground:true});await b.close();})();
