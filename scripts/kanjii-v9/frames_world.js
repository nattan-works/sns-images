// かんじい ショート（世界の版・2026-12-17 試作）の画面。透明で書き出し、build_world.py が下に場面の動画を敷く
// 絵は画面いっぱい（その単語の場面）。文字は上（y260〜760）に問題、下（y1440〜1720）に3択。たんごろう v15 と同じ考え方
// usage: FONT_DIR=.../@fontsource PW=.../playwright node frames_world.js data.json outDir
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const FD = process.env.FONT_DIR || '';
const FONT = [500,700,900].map(w => `<link rel="stylesheet" href="file://${FD}/noto-sans-jp/${w}.css">`).join('') + [600,800].map(w => `<link rel="stylesheet" href="file://${FD}/poppins/${w}.css">`).join('');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const RED='#C8312B', NAVY='#2B2A55', CREAM='#FBF6EA', GREEN='#2E9E5B', YEL='#F7D27F';
// 例文のカラオケ用：example_ruby「二[ふた]つ」を単位 {t, rt} に分ける
function units(p){
  const src = p.example_ruby || p.example_ja; const U = [];
  let m;
  // 漢字のかたまり＋[よみ] は1単位、ほかは1文字1単位
  const rx = /(\p{Script=Han}+)\[([^\]]+)\]|([^\[])/gu;
  while ((m = rx.exec(src))) U.push(m[1] ? {t:m[1], rt:m[2]} : {t:m[3]});
  return U;
}
function ejHtml(p, k){
  return units(p).map((u,i)=>{
    const c = i < k ? ' class="kd"' : '';
    return u.rt ? `<ruby${c}>${esc(u.t)}<rt>${esc(u.rt)}</rt></ruby>` : `<span${c}>${esc(u.t)}</span>`;
  }).join('');
}
function page(p, s, k){
  const n = {q3:'3',q2:'2',q1:'1'}[s]; const L='ABC';
  let top = '', bottom = '';
  const hook = p.hook1 ? `<div class="hk"><div class="h1">${esc(p.hook1)}</div><div class="h2">${esc(p.hook2||'')}</div></div>` : '';
  if (['q','q3','q2','q1'].includes(s)){
    top = hook + `<div class="top" style="top:${p.hook1?420:270}px"><div class="pill">What does it mean? 🤔</div>
      <div class="jp out">${esc(p.word)}</div><div class="ro out">${esc(p.romaji)}</div></div>`;
    bottom = `<div class="ch">${p.choices.map((c,i)=>`<div class="c"><b>${L[i]}</b>${esc(c)}</div>`).join('')}
      <div class="cd">${n?`<span class="num">${n}</span>`:'⏱ 3'}</div></div>`;
  } else if (s === 'ans'){
    top = `<div class="top" style="top:300px"><div class="pill ok">✅ Correct answer…</div>
      <div class="jp out">${esc(p.word)}</div><div class="ro out">${esc(p.romaji)}</div></div>`;
    bottom = `<div class="ch">${p.choices.map((c,i)=>`<div class="c ${i===p.answer?'ok':'ng'}"><b>${L[i]}</b>${esc(c)}</div>`).join('')}</div>`;
  } else if (s === 'ex'){
    if (k === undefined) k = 0;
    top = `<div class="top" style="top:300px"><div class="jp out" style="font-size:110px">${esc(p.word)} <span class="eq">= ${esc(p.short)}</span></div>
      <div class="card"><div class="ej">${ejHtml(p, k)}</div><div class="ee">${esc(p.example_en)}</div></div></div>`;
  } else if (s === 'end'){
    top = `<div class="top" style="top:300px"><div class="pill ok">✅ ${esc(p.word)} = ${esc(p.short)}</div>
      <div class="card"><div class="ochi">${p.ochi}</div><div class="cta">Send this to a friend learning Japanese 👀</div></div>
      <div class="app">📱 Learn 1 word a day with Kanjii — <b>2 weeks free</b><br>Link in bio 👉</div></div>`;
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:transparent;color:${NAVY};font-family:'Noto Sans JP','Noto Color Emoji',sans-serif;position:relative}
.top{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center;text-align:center}
.out{paint-order:stroke fill;-webkit-text-stroke:16px ${NAVY};text-shadow:0 8px 20px rgba(0,0,0,.3)}
.hk{position:absolute;left:70px;right:70px;top:258px;height:150px;background:#3A1512;border:5px solid #FF8A7A;border-radius:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.hk .h1{font-family:Poppins;font-weight:800;font-size:60px;color:#FF8A7A;line-height:1.1}.hk .h2{font-family:Poppins;font-weight:600;font-size:44px;color:#fff;line-height:1.2;margin-top:4px}
.pill{display:inline-block;background:${RED};color:#fff;font-family:Poppins;font-weight:800;font-size:44px;padding:8px 36px;border-radius:60px;border:5px solid #fff;margin-bottom:6px;white-space:nowrap}.pill.ok{background:${GREEN}}
.jp{font-weight:900;font-size:150px;color:#fff;line-height:1.15;white-space:nowrap}
.ro{font-family:Poppins;font-weight:800;font-size:64px;color:${YEL};line-height:1.1}
.eq{font-family:Poppins;font-size:60px;color:${YEL}}
.ch{position:absolute;left:120px;right:120px;top:1440px;display:flex;flex-direction:column;gap:14px;align-items:center}
.c{width:100%;background:rgba(251,246,234,.97);border-radius:28px;padding:10px 30px;font-family:Poppins;font-weight:600;font-size:44px;box-shadow:0 8px 20px rgba(0,0,0,.3);display:flex;align-items:center;gap:22px}
.c b{display:inline-flex;width:62px;height:62px;border-radius:50%;background:${NAVY};color:#fff;align-items:center;justify-content:center;font-size:38px}
.c.ok{background:${GREEN};color:#fff}.c.ok b{background:#fff;color:${GREEN}}.c.ng{opacity:.45}
.cd{position:absolute;right:-40px;top:-110px;background:${RED};color:#fff;font-weight:900;font-size:48px;padding:6px 30px;border-radius:60px;border:6px solid #fff}
.cd .num{font-family:Poppins;font-weight:800;font-size:54px}
.card{margin-top:18px;width:900px;background:rgba(251,246,234,.97);border-radius:32px;padding:22px 30px;box-shadow:0 8px 22px rgba(0,0,0,.3)}
.ej{font-weight:900;font-size:44px;line-height:1.6}.ej rt{font-size:22px;font-weight:700;color:#5B5F7A}.ej .kd{color:${RED}}.ej ruby.kd rt{color:${RED}}.ee{font-family:Poppins;font-weight:600;font-size:38px;color:#5B5F7A;margin-top:10px;line-height:1.3}
.ochi{font-family:Poppins;font-weight:800;font-size:44px;line-height:1.3}.cta{font-family:Poppins;font-weight:800;font-size:36px;color:${RED};margin-top:10px}
.app{margin-top:16px;width:900px;background:${NAVY};color:#fff;font-family:Poppins;font-weight:800;font-size:34px;line-height:1.4;padding:14px 24px;border-radius:30px;border:4px solid #fff}.app b{color:${YEL}}
</style></head><body>${top}${bottom}</body></html>`;
}
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome'});
  const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const p of items){
    const d = path.join(outDir, p.id); fs.mkdirSync(d, {recursive:true});
    for (const s of ['q','q3','q2','q1','ans','ex','end']){
      const tf = path.join(d, '_'+s+'.html'); fs.writeFileSync(tf, page(p, s));
      await pg.goto('file://'+path.resolve(tf), {waitUntil:'networkidle'}); fs.unlinkSync(tf);
      await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(120);
      await pg.screenshot({path: path.join(d, s+'.png'), omitBackground: true});
    }
    // 例文のカラオケ：k 個目まで赤（ex_k01.png …）と、単位の一覧 karaoke.json（必須・2026-12-17 本人の決定）
    const U = units(p); fs.writeFileSync(path.join(d,'karaoke.json'), JSON.stringify(U));
    for (let k = 1; k <= U.length; k++){
      const tf = path.join(d, '_k.html'); fs.writeFileSync(tf, page(p, 'ex', k));
      await pg.goto('file://'+path.resolve(tf), {waitUntil:'networkidle'}); fs.unlinkSync(tf);
      await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(60);
      await pg.screenshot({path: path.join(d, `ex_k${String(k).padStart(2,'0')}.png`), omitBackground: true});
    }
    console.log('frames', p.id);
  }
  await b.close();
})();
