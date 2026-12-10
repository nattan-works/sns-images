// Kanjii Ramen ショート v4「クイズ形式＋かんじいの場面イラスト」（2026-12-11〜）
// 流れ: 問題（大きな日本語＋その言葉の場面に入ったかんじい＋3択）→ 3・2・1 → 正解（単語の声2回）→ 例文 → 終わり
// usage: PW=/usr/local/lib/node_modules/playwright node kanjii_quiz_ill.js quiz.json illDir outDir
//   illDir/<NN>_t.png = 背景を抜いた場面イラスト（NN はファイル名の頭2桁）。音声つきの動画は build_quiz_ill.py
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, illDir, outDir] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const RED='#C8452C', CREAM='#FBF2E9', INK='#2B2420', MUTED='#6F655D', YEL='#FFE3A3', GREEN='#2E9E5B';
const FONT=`<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">`;
const hasKanji = s => /[一-鿿]/.test(s);
const L=['A','B','C'];
const choices=(p,rev)=>`<div class="chs">${p.choices.map((c,i)=>{const ok=i===p.answer;const cl=!rev?'':ok?' ok':' no';
  return `<div class="ch${cl}"><span class="lt">${rev&&ok?'✓':L[i]}</span><span>${esc(c)}</span></div>`}).join('')}</div>`;
function page(p,s,img){
  const rd = hasKanji(p.word)?`<div class="rd">${esc(p.reading)}</div>`:'';
  const big = p.word.length<=1?340:p.word.length<=2?300:230;
  let bg=CREAM, body='';
  if(['q','q3','q2','q1'].includes(s)){
    const n={q3:'3',q2:'2',q1:'1'}[s];
    body=`<div class="tag">🍜 QUIZ · What does it mean?</div><div class="hook">${esc(p.qhook||p.hook)}</div>
     <div class="wbox" style="top:300px"><div class="word fit" style="--max:${big}px">${esc(p.word)}</div>${rd}</div>
     <img class="il" src="${img}" style="top:${rd?700:660}px;height:${rd?520:560}px">
     <div style="position:absolute;top:1270px;left:70px;right:70px">${choices(p,false)}</div>
     ${n?`<div class="count">${n}</div>`:`<div class="sec">3 seconds!</div>`}`;
  } else if(s==='ans'){
    body=`<div class="tag">✅ ANSWER</div>
     <div class="wbox" style="top:250px"><div class="word fit" style="--max:${Math.min(big,280)}px">${esc(p.word)}</div>
     <div class="rr">${rd?`<span class="rd2">${esc(p.reading)}</span>`:''}<span class="ro">${esc(p.romaji)}</span></div></div>
     <img class="il" src="${img}" style="top:690px;height:540px">
     <div style="position:absolute;top:1270px;left:70px;right:70px">${choices(p,true)}</div>
     <div class="say">🔊 Say it: ${esc(p.romaji)}!</div>`;
  } else if(s==='example'){
    body=`<div class="tag">EXAMPLE</div>
     <img class="il" src="${img}" style="top:250px;height:520px">
     <div class="wbox" style="top:800px"><div class="word fit" style="--max:200px">${esc(p.word)}</div>
     <div class="ro">${esc(p.romaji)} = ${esc(p.short)}</div></div>
     <div class="card"><div class="ja">${esc(p.example_ja)}</div><div class="en">${esc(p.example_en)}</div>
     ${p.culture?`<div class="cu">💡 ${esc(p.culture)}</div>`:''}</div>`;
  } else {
    bg=RED;
    body=`<div class="wbox" style="top:200px"><div class="word fit" style="color:#fff;--max:${big}px">${esc(p.word)}</div>
     <div class="ro" style="color:${YEL}">Answer: ${L[p.answer]} · ${esc(p.short)}</div>
     <div class="cta">Did you get it right?<br>Comment A, B or C 👇</div>
     <div class="cta2">Follow for a Japanese quiz every day</div></div>
     <img class="il" src="${img}" style="top:1080px;height:640px">`;
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${bg};color:${INK};font-family:'Noto Sans JP','Noto Color Emoji',sans-serif;position:relative}
.tag{position:absolute;top:120px;left:0;right:0;margin:0 auto;width:max-content;background:${RED};color:#fff;font-weight:900;font-size:46px;padding:14px 44px;border-radius:60px}
.hook{position:absolute;top:225px;left:60px;right:60px;text-align:center;font-weight:700;font-size:42px;color:${MUTED}}
.wbox{position:absolute;left:50px;right:50px;display:flex;flex-direction:column;align-items:center}
.word{width:100%;text-align:center;font-weight:900;line-height:1.1;white-space:nowrap;letter-spacing:4px}
.rd{font-weight:900;font-size:62px;color:${RED};line-height:1.2}
.rr{display:flex;gap:30px;align-items:baseline;margin-top:6px}
.rd2{font-weight:900;font-size:62px;color:${RED}}
.ro{font-weight:700;font-size:54px;color:${MUTED};line-height:1.3}
.il{position:absolute;left:50%;transform:translateX(-50%);filter:drop-shadow(0 10px 0 rgba(0,0,0,.06))}
.chs{display:flex;flex-direction:column;gap:22px}
.ch{display:flex;align-items:center;background:#fff;border:5px solid #E8DFD4;border-radius:30px;padding:18px 28px;font-weight:900;font-size:48px;line-height:1.2}
.lt{flex:none;width:80px;height:80px;border-radius:50%;background:${INK};color:#fff;display:flex;align-items:center;justify-content:center;font-size:46px;margin-right:26px}
.ch.ok{background:${GREEN};border-color:${GREEN};color:#fff}.ch.ok .lt{background:#fff;color:${GREEN}}
.ch.no{opacity:.35}
.count{position:absolute;top:720px;right:50px;width:200px;height:200px;border-radius:50%;background:${RED};color:#fff;font-weight:900;font-size:140px;display:flex;align-items:center;justify-content:center;border:8px solid #fff}
.sec{position:absolute;top:760px;right:40px;background:${RED};color:#fff;font-weight:900;font-size:44px;padding:14px 30px;border-radius:40px;transform:rotate(6deg)}
.say{position:absolute;top:1700px;left:0;right:0;text-align:center;font-weight:900;font-size:50px;color:${RED}}
.card{position:absolute;top:1130px;left:70px;right:70px;background:#fff;border-radius:36px;padding:40px 50px}
.ja{font-weight:900;font-size:52px;line-height:1.45}.en{font-weight:500;font-size:40px;color:${MUTED};margin-top:14px;line-height:1.35}
.cu{font-weight:700;font-size:38px;color:${RED};margin-top:22px;line-height:1.35}
.cta{margin-top:60px;text-align:center;color:#fff;font-weight:900;font-size:64px;line-height:1.35}
.cta2{margin-top:30px;text-align:center;color:${YEL};font-weight:700;font-size:44px}
</style></head><body>${body}
<script>document.querySelectorAll('.fit').forEach(el=>{let s=parseInt(getComputedStyle(el).getPropertyValue('--max'));el.style.fontSize=s+'px';while(el.scrollWidth>el.clientWidth&&s>60){s-=4;el.style.fontSize=s+'px';}});</script>
</body></html>`;
}
(async()=>{
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  for(const p of items){
    const img='data:image/png;base64,'+fs.readFileSync(path.join(illDir,p.file.slice(0,2)+'_t.png')).toString('base64');
    const d=path.join(outDir,p.file); fs.mkdirSync(d,{recursive:true});
    for(const s of ['q','q3','q2','q1','ans','example','end']){
      await pg.setContent(page(p,s,img),{waitUntil:'networkidle'}); await pg.evaluate(()=>document.fonts.ready); await pg.waitForTimeout(150);
      await pg.screenshot({path:path.join(d,s+'.png')});
    }
    console.log('frames',p.file);
  }
  await b.close();
})();
