// たんごろう ショート v14（2026-12-13）：かんじい v8 と同じ「大きい絵」の形
// 上 0〜1170 は動くたんごろう（透明にして、build_v14.py が下に動画を敷く）。下の帯 1170〜1480 に、その場面で読ませたい文字だけ
// 流れ: q（問題・3秒）→ q3/q2/q1 → ans（正解）→ ex（例文）→ end（オチ＋友だちに出してみて）→ 0.5秒だけ q に戻る（ループ）
// 12/27 のような「5問チャレンジ」は kind:'challenge'（c0 タイトル → 5問それぞれ cq/ca → end）
// 安全範囲（1080x1920）: 上 y<250・下 y>1480・右 x>920（y700〜1480）・左右端60px に大事なものを置かない
// usage: FONT_DIR=.../@fontsource CHARS=.../chars PW=... node frames_v14.js v14.json outDir [id1,id2]
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir, only] = process.argv;
let items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
if (only) items = items.filter(x => only.split(',').includes(x.id));
const FD = process.env.FONT_DIR || '';
const FONT = [500,700,900].map(w => `<link rel="stylesheet" href="file://${FD}/noto-sans-jp/${w}.css">`).join('') + [600,800].map(w => `<link rel="stylesheet" href="file://${FD}/poppins/${w}.css">`).join('');
// CARD=1（v15・2026-12-13）：絵を画面いっぱいにして、文字は下の安全範囲（y1290〜1470・x60〜920）に浮かぶカードで出す
const CARD = !!process.env.CARD;
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const NAVY='#2B2A55', PINK='#FF7F8A', YEL='#F7D27F', CREAM='#FBF6EA', MUTED='#5B5F7A', GREEN='#2E9E5B';
const hl = (s,w) => esc(s).replace(new RegExp('\\b('+w+'\\w*)\\b','i'), `<b style="color:${PINK}">$1</b>`);
const P = c => `<div class="panel"></div><div class="pin">${c}</div>`;
function page(p, s){
  const n = {q3:'3',q2:'2',q1:'1'}[s];
  const cd = p.cd || {x:90, y:600};
  let body = '';
  if (['q','q3','q2','q1'].includes(s)){
    body = `<div class="tag big">${esc(p.lv)}・3秒で言える？</div>
      <div class="hook"><span class="tz">${esc(p.hook)}</span></div>
      <div class="wbox" style="top:410px"><div class="qm fit out" style="--max:130px">「${esc(p.meaning)}」</div><div class="qs out">って英語で<em>言える？</em></div></div>
      <div class="cdat" style="left:${cd.x}px;top:${cd.y}px">⏱ ${n ? n : '3秒！'}</div>`
      + P(`<div class="hint fit" style="--max:${p.hint.length>12?96:120}px">${esc(p.hint)}</div><div class="sub">わかったら声に出してね🗣</div>`);
  } else if (s === 'ans'){
    body = `<div class="tag ok">✅ 正解は…</div>
      <div class="wbox" style="top:360px"><div class="word fit out" style="--max:200px">${esc(p.word)}</div></div>`
      + P(`<div class="bw"><span class="en">${esc(p.word)}</span> ＝ ${esc(p.meaning)}</div><div class="sub">言えたら、きみの勝ち🎉</div>`);
  } else if (s === 'ex'){
    body = `<div class="tag">例文</div>
      <div class="wbox" style="top:360px"><div class="word fit out" style="--max:150px">${esc(p.word)}</div><div class="qs out" style="font-size:56px">＝ ${esc(p.meaning)}</div></div>`
      + P(`<div class="ben">${hl(p.example, p.word)}</div><div class="bja">${esc(p.example_ja)}</div>`);
  } else if (s === 'end'){
    body = `<div class="tag ok">✅ ${esc(p.word)} ＝ ${esc(p.meaning)}</div>`
      + P(`<div class="bochi">${p.ochi}</div><div class="bcta">友だちにも出してみて👀</div>`);
  } else if (s === 'c0'){
    body = `<div class="tag big">今週の5問チャレンジ</div>
      <div class="wbox" style="top:380px"><div class="qm out" style="font-size:110px">3問言えたら</div><div class="qm out" style="font-size:150px;color:${YEL}">合格！</div></div>`
      + P(`<div class="bw" style="font-size:60px">「〜」って英語で言える？</div><div class="sub">テンポよくいくでござる⏱</div>`);
  } else if (s.startsWith('cq') || s.startsWith('ca')){
    const i = +s.slice(2), q = p.qs[i], a = s.startsWith('ca');
    body = `<div class="tag${a?' ok':' big'}">第${i+1}問 / 5</div>
      <div class="wbox" style="top:380px"><div class="qm fit out" style="--max:130px">「${esc(q.meaning)}」</div>
      ${a ? `<div class="word fit out" style="--max:150px;margin-top:10px">${esc(q.word)}</div>` : `<div class="qs out">って英語で？</div>`}</div>`
      + P(a ? `<div class="bw"><span class="en">${esc(q.word)}</span> ＝ ${esc(q.meaning)}</div><div class="sub">言えたら指を1本🖐</div>`
            : `<div class="hint fit" style="--max:${q.hint.length>12?96:120}px">${esc(q.hint)}</div><div class="dots">${[0,1,2,3,4].map(k=>`<i class="${k<i?'d':k===i?'c':''}"></i>`).join('')}</div>`);
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:transparent;color:${NAVY};font-family:'Noto Sans JP','Noto Color Emoji',sans-serif;position:relative}
.tag{position:absolute;top:258px;left:0;right:0;margin:0 auto;width:max-content;max-width:940px;background:${PINK};color:#fff;font-weight:900;font-size:42px;padding:10px 38px;border-radius:60px;white-space:nowrap;border:5px solid #fff}
.tag.big{font-size:48px}.tag.ok{background:${GREEN}}
.hook{position:absolute;top:346px;left:60px;right:60px;text-align:center}
.tz{display:inline-block;background:${YEL};color:${NAVY};font-weight:900;font-size:36px;padding:6px 24px;border-radius:30px}
.wbox{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center}
.out{paint-order:stroke fill;-webkit-text-stroke:16px ${NAVY};text-shadow:0 8px 20px rgba(0,0,0,.25)}
.qm{width:100%;text-align:center;font-weight:900;color:#fff;line-height:1.15;white-space:nowrap}
.qs{font-weight:900;font-size:68px;color:#fff;line-height:1.2}.qs em{font-style:normal;color:${YEL}}
.word{width:100%;text-align:center;font-family:Poppins;font-weight:800;color:${PINK};line-height:1.05;white-space:nowrap;letter-spacing:-2px}
.cdat{position:absolute;background:${PINK};color:#fff;font-weight:900;font-size:50px;padding:8px 28px;border-radius:44px;border:6px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.25);white-space:nowrap}
${CARD?`.panel{position:absolute;left:60px;width:860px;top:${p.card_y||1290}px;height:180px;background:rgba(251,246,234,.95);border-radius:36px;box-shadow:0 10px 28px rgba(0,0,0,.35)}
.pin{position:absolute;top:${(p.card_y||1290)+6}px;left:80px;width:820px;height:168px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}`
:`.panel{position:absolute;left:0;right:0;top:1170px;bottom:0;background:${CREAM};border-radius:40px 40px 0 0}
.pin{position:absolute;top:1186px;left:70px;width:830px;height:290px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}`}
.hint{width:100%;font-family:Poppins;font-weight:800;letter-spacing:14px;white-space:nowrap;line-height:1.1}
.sub{font-weight:900;font-size:40px;color:${PINK};margin-top:14px}
.bw{font-weight:900;font-size:66px;line-height:1.2}.bw .en{font-family:Poppins;font-weight:800;color:${PINK}}
.ben{font-family:Poppins;font-weight:600;font-size:${p.example && p.example.length>36?46:56}px;line-height:1.3}
.bja{font-weight:700;font-size:40px;color:${MUTED};margin-top:12px;line-height:1.3}
.bochi{font-weight:900;font-size:50px;line-height:1.35}
.bochi em{font-style:normal;font-family:Poppins;color:${PINK}}
.bcta{font-weight:900;font-size:44px;color:${PINK};margin-top:16px}
.dots{display:flex;gap:18px;margin-top:20px}.dots i{width:34px;height:34px;border-radius:50%;background:#E4DDEB}.dots i.d{background:${GREEN}}.dots i.c{background:${PINK}}
</style></head><body>${body}</body></html>`;
}
const fitAll = (CARDH) => {
  document.querySelectorAll('.fit').forEach(el => { let s = parseInt(getComputedStyle(el).getPropertyValue('--max')); el.style.fontSize = s+'px'; while (el.scrollWidth > el.clientWidth && s > 50){ s -= 4; el.style.fontSize = s+'px'; } });
  // zoom だと top の位置まで縮むので、transform で中央を基準に縮める
  document.querySelectorAll('.pin').forEach(el => { const H = CARDH||292; el.style.height = 'auto'; const sh = el.scrollHeight; const box = CARDH ? 168 : 290; el.style.height = box+'px'; if (sh > H){ const k = Math.max(0.5, H/sh); el.style.transform = `scale(${k})`; el.style.transformOrigin = 'center center'; el.style.height = (box/k)+'px'; el.style.top = (parseFloat(getComputedStyle(el).top) - (box/k - box)/2)+'px'; } });
};
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const p of items){
    const d = path.join(outDir, p.id); fs.mkdirSync(d, {recursive:true});
    const scenes = p.kind === 'challenge' ? ['c0', ...[0,1,2,3,4].flatMap(i => ['cq'+i,'ca'+i]), 'end'] : ['q','q3','q2','q1','ans','ex','end'];
    for (const s of scenes){
      const tf = path.join(d, '_'+s+'.html'); fs.writeFileSync(tf, page(p, s));
      await pg.goto('file://'+path.resolve(tf), {waitUntil:'networkidle'}); fs.unlinkSync(tf);
      await pg.evaluate(() => document.fonts.ready); await pg.evaluate(fitAll, CARD ? 170 : 0); await pg.waitForTimeout(120);
      await pg.screenshot({path: path.join(d, s+'.png'), omitBackground: true});
    }
    console.log('frames', p.id);
  }
  await b.close();
})();
