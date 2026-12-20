// たんごろう スレッズ・Xの画像（1080x1350）を作る（2026-12-13。12/14週の見た目に合わせて作り直したもの）
//  dayN-1-mondai-th.jpg：朝の問題（答えは出さない）／ dayN-2-reibun.jpg：夕方の答えと例文
// usage: FONT_CSS_DIR=<node_modules/@fontsource> CHARS=<chars> node tangoro_threads_v13.js data.json outDir
// data.json の各語に th_say（問題画面の一言）、th_say2（例文画面の一言）を入れておく
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'), path = require('path');
const [,, dp, out] = process.argv;
const items = JSON.parse(fs.readFileSync(dp, 'utf8'));
const FD = process.env.FONT_CSS_DIR, CH = process.env.CHARS;
const img = f => 'data:image/webp;base64,' + fs.readFileSync(path.join(CH, f)).toString('base64');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const fonts = [`zen-maru-gothic/700.css`,`zen-maru-gothic/900.css`,`poppins/700.css`,`poppins/800.css`].map(f=>`<link rel="stylesheet" href="file://${FD}/${f}">`).join('');
const css = `*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;background:#2B2A55;color:#fff;font-family:'Zen Maru Gothic';position:relative}
.br{position:absolute;top:44px;left:60px;font-weight:900;font-size:34px;display:flex;align-items:center;gap:14px}.br img{width:52px;height:52px;border-radius:50%}
.tg{position:absolute;top:120px;left:60px;border:3px solid rgba(255,255,255,.4);border-radius:40px;padding:8px 26px;font-weight:700;font-size:32px}.tg em{font-style:normal;color:#FF8FB0}
.q{position:absolute;top:240px;left:0;right:0;text-align:center;font-weight:900;color:#FF8FB0;font-size:170px;line-height:1.1;white-space:nowrap}
.q2{position:absolute;top:450px;left:0;right:0;text-align:center;font-weight:900;font-size:76px}
.hint{position:absolute;top:580px;left:50%;transform:translateX(-50%);background:#fff;color:#2B2A55;font-family:Poppins;font-weight:800;font-size:96px;letter-spacing:10px;padding:16px 50px;border-radius:24px;white-space:nowrap}
.hs{position:absolute;top:760px;left:0;right:0;text-align:center;font-size:30px;font-weight:700;opacity:.8}
.w{position:absolute;top:210px;left:60px;font-family:Poppins;font-weight:800;color:#FF8FB0;font-size:130px;line-height:1}
.m{position:absolute;top:350px;left:64px;font-weight:900;font-size:48px}
.card{position:absolute;top:440px;left:60px;right:60px;background:#fff;color:#2B2A55;border-radius:36px;padding:44px 48px}
.en{font-family:Poppins;font-weight:700;font-size:54px;line-height:1.35}.en b{color:#FF5C8A}.ja{font-size:38px;margin-top:18px;font-weight:700;color:#55597A}
.st{position:absolute;left:50px;bottom:170px;width:250px}
.owl{position:absolute;right:80px;top:790px;width:150px;transform:rotate(6deg)}
.bub{position:absolute;left:320px;right:60px;bottom:210px;background:#fff;color:#2B2A55;border-radius:30px;padding:30px 36px;font-weight:900;font-size:44px;line-height:1.4}
.ft{position:absolute;left:0;right:0;bottom:0;height:110px;background:#232249;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:38px;gap:14px}.ft span{background:#FF6F8E;border-radius:40px;padding:6px 26px}
.src{position:absolute;right:60px;bottom:126px;font-size:22px;opacity:.6}`;
const pg1 = p => `<div class="br">たんごろう英単語</div><div class="tg">勉強が<em>続かない</em>人へ　今日のクイズ ${p.n}/7</div>
<div class="q" style="font-size:${p.meaning.length>4?130:170}px">${esc(p.meaning)}</div><div class="q2">って英語で言える？</div>
<div class="hint">${esc(p.hint)}</div><div class="hs">ヒント：最初と最後の文字</div>
<img class="st" src="${img(p.chars.q)}"><img class="owl" src="${img('owl-iko.webp')}">
<div class="bub">${p.th_say}</div><div class="ft">答えは <span>夕方6時半</span> に。コメントで予想してね</div>`;
const hl = (s,w) => esc(s).replace(new RegExp('\\b('+w+'\\w*)','i'),'<b>$1</b>');
const pg2 = p => `<div class="br"><img src="${img('icon.webp')}">たんごろう英単語</div><div class="tg">今日の1語 ${p.n}/7　例文</div>
<div class="w">${esc(p.word)}</div><div class="m">${esc(p.meaning)}</div>
<div class="card"><div class="en">${hl(p.example,p.word)}</div><div class="ja">${esc(p.example_ja)}</div></div>
<img class="st" src="${img(p.chars.end)}"><div class="bub">${p.th_say2}</div>
<div class="src">単語・意味・例文は、アプリ「たんごろう英単語」の単語データから。</div>
<div class="ft">プロフィールのリンクから <span>体験してみる</span></div>`;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const p of items) {
    for (const [k, f] of [['1-mondai-th', pg1], ['2-reibun', pg2]]) {
      const tf = path.join(out, '_t.html'); fs.writeFileSync(tf, `<html><head><meta charset="utf-8">${fonts}<style>${css}</style></head><body>${f(p)}</body></html>`);
      await pg.goto('file://' + path.resolve(tf), { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
      await pg.evaluate(() => { const q = document.querySelector('.q,.w'); let s = parseFloat(getComputedStyle(q).fontSize); while (q.scrollWidth > q.clientWidth && s > 60) { s -= 6; q.style.fontSize = s + 'px'; } });
      await pg.screenshot({ path: path.join(out, `day${p.n}-${k}.jpg`), type: 'jpeg', quality: 90 });
      fs.unlinkSync(tf);
    }
    console.log(p.id);
  }
  await b.close();
})();
