// たんごろう ショート v15 の画面（2026-12-13）
// 本人の指摘「表示するところのバランスが悪い」「lazy が曲がってる（カードとずれて見える）」「画像が見えない」を受けて作り直し：
//  - 文字は全部、画面のまん中（x=540）を軸にそろえる。カードは x160〜920（幅760）＝右の隠れる範囲（x>920）にかからず、左右対称
//  - 上の文字は問いだけ（レベル・あるあるの札はやめて、絵を見せる）。下はカード1枚だけ
//  - 絵は画面いっぱい。絵は「上35%は無地の壁、まん中にキャラ、下25%は床」で作る（文字がキャラにかからない）
// 流れ: q（問い）→ q3/q2/q1 → ans（正解）→ ex（例文）→ end（オチ）。透明で書き出し、build_v15.py が下に動画を敷く
// usage: FONT_DIR=.../@fontsource PW=... node frames_v15.js v14.json outDir [id1,id2]
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir, only] = process.argv;
let items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
if (only) items = items.filter(x => only.split(',').includes(x.id));
const FD = process.env.FONT_DIR || '';
const FONT = [500,700,900].map(w => `<link rel="stylesheet" href="file://${FD}/noto-sans-jp/${w}.css">`).join('') + [600,800].map(w => `<link rel="stylesheet" href="file://${FD}/poppins/${w}.css">`).join('');
// KIND=yt のときは、アプリへの案内を「チャンネルページのリンクから」にする（ほかは「プロフィールのリンクから」）
const KIND = process.env.KIND || 'ig';
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const NAVY='#2B2A55', PINK='#FF7F8A', YEL='#F7D27F', CREAM='#FBF6EA', MUTED='#5B5F7A', GREEN='#2E9E5B';
const hl = (s,w) => esc(s).replace(new RegExp('\\b('+w+'\\w*)\\b','i'), `<b style="color:${PINK}">$1</b>`);
const CARD = c => `<div class="card"><div class="pin">${c}</div></div>`;
function page(p, s){
  // 文字は全部上（y260〜700）にまとめ、下（y700〜）は絵だけ見せる（2026-12-13 本人「画像が見えない」）
  const n = {q3:'3',q2:'2',q1:'1'}[s];
  let body = '';
  if (['q','q3','q2','q1'].includes(s)){
    body = (p.hook1 ? `<div class="hk"><div class="h1">${esc(p.hook1)}</div><div class="h2">${esc(p.hook2||'')}</div></div>` : '') + `<div class="top" style="top:${p.hook1?420:270}px"><div class="big fit out" style="--max:128px">「${esc(p.meaning)}」</div>
      <div class="mid out">って英語で<em>言える？</em></div>
      <div class="row"><div class="hintc"><div class="hint fit" style="--max:${p.hint.length>12?72:88}px">${esc(p.hint)}</div></div>
      <div class="cd">${n ? `<span class="num">${n}</span>` : '⏱ 3秒'}</div></div></div>`;
  } else if (s === 'ans'){
    body = `<div class="top" style="top:270px"><div class="pill ok">✅ 正解は…</div>
      <div class="word fit out" style="--max:200px">${esc(p.word)}</div><div class="mid out">＝ ${esc(p.meaning)}</div></div>`;
  } else if (s === 'ex'){
    body = `<div class="top" style="top:270px"><div class="word fit out" style="--max:120px">${esc(p.word)} <span class="mid" style="font-family:'Noto Sans JP'">＝ ${esc(p.meaning)}</span></div>
      <div class="cardt"><div class="ben">${hl(p.example, p.word)}</div><div class="bja">${esc(p.example_ja)}</div></div></div>`;
  } else if (s === 'end'){
    body = `<div class="top" style="top:270px"><div class="pill ok">✅ ${esc(p.word)} ＝ ${esc(p.meaning)}</div>
      <div class="cardt"><div class="bochi">${p.ochi}</div><div class="bcta">友だちにも出してみて👀</div></div>
      <div class="app">📱 Webアプリ「たんごろう」は<b>2週間無料</b><br>${KIND==='yt'?'チャンネルページ':'プロフィール'}のリンクから見てね👉</div></div>`;
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:transparent;color:${NAVY};font-family:'Noto Sans JP','Noto Color Emoji',sans-serif;position:relative}
.top{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center;text-align:center}
.out{paint-order:stroke fill;-webkit-text-stroke:16px ${NAVY};text-shadow:0 8px 20px rgba(0,0,0,.3)}
.big{width:100%;font-weight:900;color:#fff;line-height:1.15;white-space:nowrap}
.mid{font-weight:900;font-size:72px;color:#fff;line-height:1.25}.mid em{font-style:normal;color:${YEL}}
.word{width:100%;font-family:Poppins;font-weight:800;color:${PINK};line-height:1.05;white-space:nowrap}
.pill{display:inline-block;background:${PINK};color:#fff;font-weight:900;font-size:44px;padding:8px 36px;border-radius:60px;border:5px solid #fff;margin-bottom:14px;white-space:nowrap}
.pill.ok{background:${GREEN}}
.cd{background:${PINK};color:#fff;font-weight:900;font-size:50px;padding:8px 34px;border-radius:60px;border:6px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.25);white-space:nowrap;min-width:150px}
.cd .num{font-family:Poppins;font-weight:800;font-size:56px;line-height:1}
.row{display:flex;align-items:center;gap:24px;margin-top:18px}
.hintc{background:rgba(251,246,234,.96);border-radius:30px;padding:6px 34px;box-shadow:0 8px 20px rgba(0,0,0,.3);width:560px}
.cardt{margin-top:16px;width:820px;background:rgba(251,246,234,.96);border-radius:32px;padding:20px 30px;box-shadow:0 8px 22px rgba(0,0,0,.3)}
.app{margin-top:14px;width:820px;background:#2B2A55;color:#fff;font-weight:900;font-size:36px;line-height:1.35;padding:12px 24px;border-radius:30px;border:4px solid #fff;text-align:center}.app b{color:#F7D27F}
.hk{position:absolute;left:70px;right:70px;top:258px;height:150px;background:#1E1D3F;border:5px solid #FC8394;border-radius:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.3)}.hk .h1{font-weight:900;font-size:64px;color:#FC8394;line-height:1.1}.hk .h2{font-weight:700;font-size:44px;color:#fff;line-height:1.2;margin-top:4px}
.card{position:absolute;left:160px;width:760px;top:1290px;height:180px;background:rgba(251,246,234,.96);border-radius:36px;box-shadow:0 10px 28px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;overflow:hidden}
.pin{width:700px;display:flex;flex-direction:column;align-items:center;text-align:center}
.hint{width:100%;font-family:Poppins;font-weight:800;letter-spacing:12px;white-space:nowrap;line-height:1.1}
.sub{font-weight:900;font-size:36px;color:${PINK};margin-top:8px}
.bw{font-weight:900;font-size:48px;line-height:1.25}.bw .en{font-family:Poppins;font-weight:800;color:${PINK};margin-right:8px}
.ben{font-family:Poppins;font-weight:600;font-size:${p.example && p.example.length>32?40:48}px;line-height:1.25}
.bja{font-weight:700;font-size:34px;color:${MUTED};margin-top:8px;line-height:1.3}
.bochi{font-weight:900;font-size:42px;line-height:1.3}.bochi em{font-style:normal;font-family:Poppins;color:${PINK}}
.bcta{font-weight:900;font-size:38px;color:${PINK};margin-top:8px}
</style></head><body>${body}</body></html>`;
}
const fitAll = () => {
  document.querySelectorAll('.fit').forEach(el => { let s = parseInt(getComputedStyle(el).getPropertyValue('--max')); el.style.fontSize = s+'px'; while (el.scrollWidth > el.clientWidth && s > 40){ s -= 4; el.style.fontSize = s+'px'; } });
  document.querySelectorAll('.top').forEach(el => { const r = el.getBoundingClientRect(); const lim = document.querySelector('.hk') ? 800 : 690; if (r.bottom > lim){ const k = (lim-r.top)/r.height; el.style.transformOrigin='top center'; el.style.transform = `scale(${k})`; } });
};
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const p of items){
    const d = path.join(outDir, p.id); fs.mkdirSync(d, {recursive:true});
    for (const s of ['q','q3','q2','q1','ans','ex','end']){
      const tf = path.join(d, '_'+s+'.html'); fs.writeFileSync(tf, page(p, s));
      await pg.goto('file://'+path.resolve(tf), {waitUntil:'networkidle'}); fs.unlinkSync(tf);
      await pg.evaluate(() => document.fonts.ready); await pg.evaluate(fitAll); await pg.waitForTimeout(120);
      await pg.screenshot({path: path.join(d, s+'.png'), omitBackground: true});
    }
    console.log('frames', p.id);
  }
  await b.close();
})();
