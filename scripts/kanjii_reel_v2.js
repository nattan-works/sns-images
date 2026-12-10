// Kanjii Ramen ショート v2（2026-12-10〜）：日本語を画面いっぱいに大きく＋単語のイラスト＋かんじい。例文は後半に小さく。
// usage: node kanjii_reel_v2.js words_v2.json outdir [mascotDir]
//   -> outdir/<file>/{hook,word,meaning,example,end}.png (1080x1920)
// words_v2.json: [{file, hook, hook_sub, word, reading, romaji, meaning_en, short, example_ja, example_en, kanjii_says, ill:[main, side1, side2]}]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir, mascotDir = __dirname] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const png = f => 'data:image/png;base64,' + fs.readFileSync(path.join(mascotDir, f)).toString('base64');
const K3 = png('kanjii-3_cut.png'), K4 = png('kanjii-4_cut.png');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const RED = '#C8452C', CREAM = '#FBF2E9', INK = '#2B2420', MUTED = '#6F655D', YEL = '#FFE3A3';
const FONT = `<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">`;
const hasKanji = s => /[一-鿿]/.test(s);

function ill(p, d, main, side) {
  // クリーム色の丸にイラスト（絵文字）を大きく、まわりに小さく2つ
  const [a, b, c] = p.ill;
  return `<div class="ill" style="width:${d}px;height:${d}px">
    <span class="e" style="font-size:${main}px">${a}</span>
    ${b ? `<span class="e s1" style="font-size:${side}px">${b}</span>` : ''}
    ${c ? `<span class="e s2" style="font-size:${side}px">${c}</span>` : ''}
  </div>`;
}
function kanjii(src, size, text, y) {
  return `<img class="k" src="${src}" style="height:${size}px;top:${y}px">
    ${text ? `<div class="bub" style="top:${y + 40}px">${esc(text)}</div>` : ''}`;
}

function page(p, s) {
  const reading = hasKanji(p.word) ? `<div class="rd">${esc(p.reading)}</div>` : '';
  let bg = CREAM, body = '';
  if (s === 'hook') {
    bg = RED;
    body = `<div class="hook">${esc(p.hook)}</div>
      <div style="position:absolute;top:340px;left:0;right:0;display:flex;justify-content:center">${ill(p, 480, 280, 116)}</div>
      <div class="wbox" style="top:900px"><div class="word fit" style="color:#fff;--max:${p.word.length<=1?410:360}px">${esc(p.word)}</div></div>
      ${kanjii(K4, 380, 'Can you read it?', 1390)}`;
  } else if (s === 'word') {
    body = `<div class="brand"><b>KANJII RAMEN</b> · 1 Japanese word a day</div>
      <div style="position:absolute;top:280px;left:0;right:0;display:flex;justify-content:center">${ill(p, 430, 245, 104)}</div>
      <div class="wbox" style="top:770px"><div class="word fit" style="--max:${p.word.length<=1?410:360}px">${esc(p.word)}</div>
      <div class="sub">${reading}<div class="ro">${esc(p.romaji)}</div></div></div>
      ${kanjii(K3, 360, 'Say it with me!', 1420)}`;
  } else if (s === 'meaning') {
    body = `<div class="brand"><b>KANJII RAMEN</b> · 1 Japanese word a day</div>
      <div style="position:absolute;top:290px;left:0;right:0;display:flex;justify-content:center">${ill(p, 400, 230, 96)}</div>
      <div class="wbox" style="top:740px"><div class="word fit" style="--max:${p.word.length<=1?380:330}px">${esc(p.word)}</div>
      <div class="mean">= ${esc(p.short)}</div>
      ${p.meaning_en.toLowerCase().startsWith(p.short.toLowerCase())?'':`<div class="mean2">${esc(p.meaning_en)}</div>`}</div>
      ${kanjii(K4, 340, 'Now you know it!', 1450)}`;
  } else if (s === 'example') {
    body = `<div class="brand"><b>KANJII RAMEN</b> · 1 Japanese word a day</div>
      <div style="position:absolute;top:290px;left:90px">${ill(p, 300, 170, 70)}</div>
      <div class="word fit" style="top:330px;left:420px;right:60px;--max:280px;text-align:left">${esc(p.word)}</div>
      <div class="sub" style="top:640px;left:430px;right:60px;text-align:left;align-items:flex-start">${reading}<div class="ro">${esc(p.romaji)}</div></div>
      <div class="card"><div class="lab">EXAMPLE</div><div class="ja">${esc(p.example_ja)}</div><div class="en">${esc(p.example_en)}</div></div>
      ${kanjii(K3, 330, 'Listen again!', 1440)}`;
  } else if (s === 'end') {
    bg = RED;
    body = `<div class="wbox" style="top:280px"><div class="word fit" style="color:#fff;--max:${p.word.length<=1?410:360}px">${esc(p.word)}</div>
      <div class="sub">${reading.replace('class="rd"', 'class="rd" style="color:#FFE3A3"')}<div class="ro" style="color:#FFE3A3">${esc(p.romaji)} = ${esc(p.short)}</div></div>
      <div class="cta">Did you get it?<br>Comment it in Japanese! 👇</div>
      <div class="cta2">Follow for 1 Japanese word a day</div></div>
      ${kanjii(K4, 380, p.kanjii_says, 1330)}`;
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${bg};color:${INK};font-family:'Noto Sans JP','Noto Color Emoji';position:relative}
.brand{position:absolute;top:150px;left:80px;font-size:34px;color:${MUTED};font-weight:500}
.brand b{color:${RED};font-weight:900;letter-spacing:2px}
.hook{position:absolute;top:150px;left:70px;right:70px;text-align:center;color:#fff;font-weight:900;font-size:68px;line-height:1.25}
.ill{position:relative;border-radius:50%;background:#fff;box-shadow:0 14px 0 rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center}
.e{font-family:'Noto Color Emoji';line-height:1}
.s1{position:absolute;right:-4%;top:-2%}
.s2{position:absolute;left:-4%;bottom:-2%}
.wbox{position:absolute;left:50px;right:50px;display:flex;flex-direction:column;align-items:center}
.wbox .word{position:static;width:100%}
.wbox .sub,.wbox .mean,.wbox .mean2,.wbox .cta,.wbox .cta2{position:static;margin-top:14px}
.wbox .mean{margin-top:30px}.wbox .cta{margin-top:60px}.wbox .cta2{margin-top:30px}
.word{position:absolute;left:50px;right:50px;text-align:center;font-weight:900;line-height:1.05;white-space:nowrap;letter-spacing:4px}
.sub{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center;text-align:center}
.rd{font-weight:900;font-size:78px;color:${RED};line-height:1.2}
.ro{font-weight:700;font-size:62px;color:${MUTED};line-height:1.3}
.mean{position:absolute;left:60px;right:60px;text-align:center;font-weight:900;font-size:100px;color:${RED}}
.mean2{position:absolute;left:90px;right:90px;text-align:center;font-weight:500;font-size:44px;color:${MUTED};line-height:1.35}
.card{position:absolute;top:900px;left:70px;right:70px;background:#fff;border-radius:36px;padding:40px 50px}
.lab{font-weight:900;font-size:32px;color:${MUTED};letter-spacing:3px}
.ja{font-weight:900;font-size:54px;line-height:1.45;margin-top:12px}
.en{font-weight:500;font-size:38px;color:${MUTED};margin-top:16px;line-height:1.35}
.cta{position:absolute;left:60px;right:60px;text-align:center;color:#fff;font-weight:900;font-size:62px;line-height:1.35}
.cta2{position:absolute;left:60px;right:60px;text-align:center;color:${YEL};font-weight:700;font-size:48px}
.k{position:absolute;left:60px}
.bub{position:absolute;left:470px;right:110px;background:#fff;color:${INK};border:4px solid #E8DFD4;border-radius:36px;padding:28px 36px;font-weight:900;font-size:50px;line-height:1.3}
.bub:before{content:'';position:absolute;left:-34px;top:60px;border:18px solid transparent;border-right:34px solid #E8DFD4}
</style></head><body>${body}
<script>
document.querySelectorAll('.fit').forEach(el=>{
  let s=parseInt(getComputedStyle(el).getPropertyValue('--max'));
  el.style.fontSize=s+'px';
  while(el.scrollWidth>el.clientWidth && s>60){s-=4;el.style.fontSize=s+'px';}
});
</script></body></html>`;
}

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const p of items) {
    const d = path.join(outDir, p.file); fs.mkdirSync(d, { recursive: true });
    for (const s of ['hook', 'word', 'meaning', 'example', 'end']) {
      await pg.setContent(page(p, s), { waitUntil: 'networkidle' });
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(300);
      await pg.screenshot({ path: path.join(d, s + '.png') });
    }
    console.log('frames', p.file);
  }
  await b.close();
})();
