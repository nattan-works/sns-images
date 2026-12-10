// Kanjii Ramen ショート v3「クイズ形式」（2026-12-11〜）：たんごろうと同じ流れ（問題 → 3・2・1 → 正解）。
// 日本語を大きく出して、意味を3択（A/B/C）で当てる。最初の画面は日本語＋かんじいだけ（答えのヒントになる絵は出さない）。
// usage: node kanjii_quiz.js quiz.json outdir mascotDir
//   -> outdir/<file>/{q,q3,q2,q1,ans,example,end}.png (1080x1920)
// quiz.json: words_v2.json の項目 ＋ choices:[A,B,C], answer:(0-2)
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir, mascotDir = __dirname] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const png = f => 'data:image/png;base64,' + fs.readFileSync(path.join(mascotDir, f)).toString('base64');
const K3 = png('kanjii-3_cut.png'), K4 = png('kanjii-4_cut.png');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const RED = '#C8452C', CREAM = '#FBF2E9', INK = '#2B2420', MUTED = '#6F655D', YEL = '#FFE3A3', GREEN = '#2E9E5B';
const hasKanji = s => /[一-鿿]/.test(s);
const L = ['A', 'B', 'C'];

function choices(p, reveal) {
  return `<div class="chs">${p.choices.map((c, i) => {
    const ok = i === p.answer;
    const cls = !reveal ? '' : ok ? ' ok' : ' no';
    return `<div class="ch${cls}"><span class="lt">${reveal && ok ? '✓' : L[i]}</span><span class="tx">${esc(c)}</span></div>`;
  }).join('')}</div>`;
}
function ill(p, d, main, side) {
  const [a, b, c] = p.ill;
  return `<div class="ill" style="width:${d}px;height:${d}px">
    <span class="e" style="font-size:${main}px">${a}</span>
    ${b ? `<span class="e s1" style="font-size:${side}px">${b}</span>` : ''}
    ${c ? `<span class="e s2" style="font-size:${side}px">${c}</span>` : ''}</div>`;
}
const kanjii = (src, size, text, y) => `<img class="k" src="${src}" style="height:${size}px;top:${y}px">
  ${text ? `<div class="bub" style="top:${y + 30}px">${text}</div>` : ''}`;

function page(p, s) {
  const rd = hasKanji(p.word) ? `<div class="rd">${esc(p.reading)}</div>` : '';
  const max = p.word.length <= 1 ? 380 : p.word.length <= 2 ? 330 : 300;
  let bg = CREAM, body = '';
  if (['q', 'q3', 'q2', 'q1'].includes(s)) {
    const n = { q3: '3', q2: '2', q1: '1' }[s];
    body = `<div class="tag">🍜 QUIZ · What does it mean?</div>
      <div class="hook">${esc(p.qhook || p.hook)}</div>
      <div class="wbox" style="top:440px"><div class="word fit" style="--max:${max}px">${esc(p.word)}</div>${rd}</div>
      <div style="position:absolute;top:960px;left:70px;right:70px">${choices(p, false)}</div>
      ${n ? `<div class="count">${n}</div>` : ''}
      ${kanjii(K4, 320, n ? 'A, B or C?' : 'Can you guess?<br>3 seconds!', 1490)}`;
  } else if (s === 'ans') {
    body = `<div class="tag">✅ ANSWER</div>
      <div style="position:absolute;top:290px;left:90px">${ill(p, 300, 170, 70)}</div>
      <div class="word fit" style="top:310px;left:430px;right:60px;--max:${Math.min(max, 260)}px;text-align:left">${esc(p.word)}</div>
      <div class="sub" style="top:600px;left:440px;right:60px;text-align:left;align-items:flex-start">${rd}<div class="ro">${esc(p.romaji)}</div></div>
      <div style="position:absolute;top:960px;left:70px;right:70px">${choices(p, true)}</div>
      ${kanjii(K3, 320, "Did you get it?", 1490)}`;
  } else if (s === 'example') {
    body = `<div class="tag">EXAMPLE</div>
      <div class="wbox" style="top:300px"><div class="word fit" style="--max:${Math.min(max, 260)}px">${esc(p.word)}</div>
      <div class="ro" style="margin-top:10px">${esc(p.romaji)} = ${esc(p.short)}</div></div>
      <div class="card"><div class="ja">${esc(p.example_ja)}</div><div class="en">${esc(p.example_en)}</div>
      ${p.culture ? `<div class="cu">💡 ${esc(p.culture)}</div>` : ''}</div>
      ${kanjii(K4, 330, 'Listen again!', 1460)}`;
  } else if (s === 'end') {
    bg = RED;
    body = `<div class="wbox" style="top:250px"><div class="word fit" style="color:#fff;--max:${max}px">${esc(p.word)}</div>
      <div class="ro" style="color:${YEL};margin-top:10px">Answer: ${L[p.answer]}</div>
      <div class="cta">Did you get it right?<br>Comment A, B or C 👇</div>
      <div class="cta2">Follow for a Japanese quiz every day</div></div>
      ${kanjii(K4, 360, esc(p.kanjii_says), 1360)}`;
  }
  return `<html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${bg};color:${INK};font-family:'Noto Sans CJK JP','Noto Color Emoji';position:relative}
.tag{position:absolute;top:140px;left:0;right:0;margin:0 auto;width:max-content;background:${RED};color:#fff;font-weight:900;font-size:46px;padding:16px 44px;border-radius:60px;letter-spacing:1px}
.hook{position:absolute;top:255px;left:70px;right:70px;text-align:center;font-weight:700;font-size:44px;color:${MUTED};line-height:1.3}
.wbox{position:absolute;left:50px;right:50px;display:flex;flex-direction:column;align-items:center}
.wbox .word{position:static;width:100%}
.word{position:absolute;left:50px;right:50px;text-align:center;font-weight:900;line-height:1.1;white-space:nowrap;letter-spacing:4px}
.sub{position:absolute;display:flex;flex-direction:column}
.rd{font-weight:900;font-size:66px;color:${RED};line-height:1.25}
.ro{font-weight:700;font-size:56px;color:${MUTED};line-height:1.3}
.chs{display:flex;flex-direction:column;gap:26px}
.ch{display:flex;align-items:center;background:#fff;border:5px solid #E8DFD4;border-radius:30px;padding:22px 30px;font-weight:900;font-size:50px;line-height:1.2}
.lt{flex:none;width:84px;height:84px;border-radius:50%;background:${INK};color:#fff;display:flex;align-items:center;justify-content:center;font-size:48px;margin-right:28px}
.ch.ok{background:${GREEN};border-color:${GREEN};color:#fff;transform:scale(1.03)}
.ch.ok .lt{background:#fff;color:${GREEN}}
.ch.no{opacity:.35}
.count{position:absolute;top:1500px;right:90px;width:220px;height:220px;border-radius:50%;background:${RED};color:#fff;font-weight:900;font-size:150px;display:flex;align-items:center;justify-content:center}
.ill{position:relative;border-radius:50%;background:#fff;box-shadow:0 14px 0 rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center}
.e{font-family:'Noto Color Emoji';line-height:1}
.s1{position:absolute;right:-4%;top:-2%}.s2{position:absolute;left:-4%;bottom:-2%}
.card{position:absolute;top:780px;left:70px;right:70px;background:#fff;border-radius:36px;padding:44px 50px}
.ja{font-weight:900;font-size:54px;line-height:1.45}
.en{font-weight:500;font-size:40px;color:${MUTED};margin-top:16px;line-height:1.35}
.cu{font-weight:700;font-size:38px;color:${RED};margin-top:26px;line-height:1.35}
.cta{margin-top:70px;text-align:center;color:#fff;font-weight:900;font-size:66px;line-height:1.35}
.cta2{margin-top:36px;text-align:center;color:${YEL};font-weight:700;font-size:46px}
.k{position:absolute;left:60px}
.bub{position:absolute;left:430px;right:330px;background:#fff;color:${INK};border:4px solid #E8DFD4;border-radius:36px;padding:26px 32px;font-weight:900;font-size:46px;line-height:1.3}
.bub:before{content:'';position:absolute;left:-34px;top:50px;border:18px solid transparent;border-right:34px solid #E8DFD4}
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
    for (const s of ['q', 'q3', 'q2', 'q1', 'ans', 'example', 'end']) {
      await pg.setContent(page(p, s), { waitUntil: 'load' });
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(200);
      await pg.screenshot({ path: path.join(d, s + '.png') });
    }
    console.log('frames', p.file);
  }
  await b.close();
})();
