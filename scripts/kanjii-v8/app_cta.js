// かんじい：オチの画面に「アプリ無料」の案内を重ねる札（2026-12-13 本人「より良い方に変えていきたい」→ たんごろうと同じくアプリ案内を入れる）
// usage: FONT_DIR=... node app_cta.js outDir  → cta_bio.png / cta_desc.png（1080x1920 透明）
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const out = process.argv[2]; fs.mkdirSync(out, {recursive:true});
const FD = process.env.FONT_DIR || '';
const FONT = [700,900].map(w => `<link rel="stylesheet" href="file://${FD}/noto-sans-jp/${w}.css">`).join('');
const page = where => `<html><head><meta charset="utf-8">${FONT}<style>*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:transparent;position:relative;font-family:'Noto Sans JP','Noto Color Emoji',sans-serif}
.p{position:absolute;left:160px;width:760px;top:1040px;white-space:nowrap;background:#C8452C;color:#fff;border:6px solid #fff;border-radius:34px;box-shadow:0 8px 22px rgba(0,0,0,.3);text-align:center;padding:8px 16px}
.a{font-weight:900;font-size:40px;line-height:1.15}.b{font-weight:700;font-size:30px;color:#FFE3A3;margin-top:2px}</style></head>
<body><div class="p"><div class="a">📱 Try the Kanjii Ramen app free</div><div class="b">1 Japanese word a day · ${where}</div></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const [n, w] of [['bio','link in bio 👆'], ['desc','link in description 👇']]){
    const tf = path.join(out, '_t.html'); fs.writeFileSync(tf, page(w));
    await pg.goto('file://'+path.resolve(tf), {waitUntil:'networkidle'}); fs.unlinkSync(tf);
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(100);
    await pg.screenshot({path: path.join(out, `cta_${n}.png`), omitBackground: true});
  }
  await b.close();
})();
