// Kanjii Ramen ショート v8（2026-12-13）: v7 の配置のまま、0秒目から大きな問題文、最後に「友だちに出してみて」。全体約12秒
// フォントはネットに頼らず FONT_DIR（@fontsource の noto-sans-jp を入れた node_modules/@fontsource）から読む
// 安全範囲（1080x1920）: 上 y<250・下 y>1480・右 x>920（y>700）は大事なものを置かない。左右端60pxも避ける
// usage: PW=$(npm root -g)/playwright node quiz_safe.js quiz.json - outDir [file1,file2]
// quiz.json: [{file:"03_oshi", word, reading, romaji, short, hook, qhook, choices:[A,B,C], answer:0|1|2, example_ja, example_en, culture, meaning_en}]
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, _ill, outDir, only] = process.argv;
let items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
if(only) items=items.filter(x=>only.split(',').includes(x.file));
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const RED='#C8452C', CREAM='#FBF2E9', INK='#2B2420', MUTED='#6F655D', YEL='#FFE3A3', GREEN='#2E9E5B';
const FD=process.env.FONT_DIR||'';
const FONT=FD?[500,700,900].map(w=>`<link rel="stylesheet" href="file://${FD}/noto-sans-jp/${w}.css">`).join(''):`<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">`;
const BIG=!!process.env.BIG;
// SQ（2026-12-13 本人「キャラクターが消えてるから、全部出すように」「文字はキャラクターに被せない」）：絵は y 270〜1170 の正方形。上の文字は y 460 までに収め、問いかけの文は下の帯に入れる
const SQ=!!process.env.SQ;
const hasKanji = s => /[一-鿿]/.test(s);
const L=['A','B','C'];
// 枠（動くイラストが入る場所）。build_safe.py と同じ値
// アプリ案内はオチの下の帯の中に書く（2026-12-13 本人「文字はキャラクターに被せない。そういう時は下の部分に書く」）。CTA=bio|desc
const APP=process.env.CTA?`<div class="bapp"><span>📱 Try the Kanjii Ramen app free</span><small>1 Japanese word a day · link in ${process.env.CTA==='desc'?'description 👇':'bio'}</small></div>`:'';
const G={main:[250,690,580,474], ex:[280,262,520,425], end:[215,900,650,531]};
const box=k=>{const [x,y,w,h]=G[k];return `<div class="box" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`};
const choices=(p,rev)=>`<div class="chs">${p.choices.map((c,i)=>{const ok=i===p.answer;const cl=!rev?'':ok?' ok':' no';
  return `<div class="ch${cl}"><span class="lt">${rev&&ok?'✓':L[i]}</span><span class="ct">${esc(c)}</span></div>`}).join('')}</div>`;
// 例文のふりがな（2026-12-13 本人「漢字にはフリガナ」）：example_ruby は「冬[ふゆ]は、…」の形。1文字（または漢字＋読み）ごとに <span class="u"> で包む
// k 個目までの単位に .on を付けると色が変わる（カラオケ風、読み上げに合わせて build 側で切りかえ）
const units = r => { const out=[]; const re=/([^\[\]])\[([^\]]+)\]|([^\[\]])/g; let m; let buf='';
  // 漢字のかたまり（例：仲間[なかま]）は、[ の直前の漢字が続く分をまとめる
  const toks=[]; while((m=re.exec(r))){ if(m[3]!==undefined) toks.push({t:m[3]}); else toks.push({t:m[1],rt:m[2]}); }
  // 「仲間[なかま]」は 仲 が単独の文字、間 が rt 付きに分かれるので、漢字の連続をまとめ直す
  const isK=c=>/[一-鿿々]/.test(c); const res=[];
  for(let i=0;i<toks.length;i++){ const t=toks[i];
    if(isK(t.t) && !t.rt){ let j=i, base=''; while(j<toks.length && isK(toks[j].t) && !toks[j].rt){ base+=toks[j].t; j++; }
      if(j<toks.length && toks[j].rt && isK(toks[j].t)){ res.push({t:base+toks[j].t, rt:toks[j].rt}); i=j; continue; } }
    res.push(t); }
  return res; };
// 長い文（16文字以上）は、最初の「、」のあと（なければ「 の前）で改行して、1文字だけ次の行に残らないようにする
const rubyHtml = (r,k) => { const us=units(r); const L=us.reduce((n,u)=>n+u.t.length,0);
  let br=-1; if(L>=16){ br=us.findIndex(u=>u.t==='、'); if(br<0){ const q=us.findIndex(u=>u.t==='「'); if(q>0) br=q-1; } }
  return us.map((u,i)=>`<span class="u${i<k?' on':''}">${u.rt?`<ruby>${esc(u.t)}<rt>${esc(u.rt)}</rt></ruby>`:esc(u.t)}</span>`+(i===br?'<br>':'')).join(''); };
function page(p,s){
  const rd = hasKanji(p.word)?`<div class="rd">${esc(p.reading)}</div>`:'';
  let bg=CREAM, body='';
  const CH=`<div style="position:absolute;top:1182px;left:70px;width:830px">`;
  if(!BIG && p.kind==='say' && s==='q'){
    // 「In Japan, we say…」の形（2026-12-13）：最初は答えを出さず、問いかけだけ
    body=`<div class="tag big">In Japan 🇯🇵</div><div class="hook">${p.tease?`<span class="tz">${esc(p.tease)}</span>`:''}</div>
     <div class="say1">${esc(p.hook1)}</div><div class="say2">${esc(p.hook2)}</div>
     ${box('main')}<div class="sayq">We say… ❓</div>`;
  } else if(!BIG && p.kind==='say' && s==='ans'){
    body=`<div class="tag">✅ WE SAY</div><div class="hook" style="color:${RED};font-weight:900">🔊 Say it: ${esc(p.romaji)}!</div>
     <div class="wbox" style="top:405px"><div class="word fit" style="--max:180px">${esc(p.word)}</div>
     <div class="rr">${hasKanji(p.word)?`<span class="rd2">${esc(p.reading)}</span>`:''}<span class="ro">${esc(p.romaji)}</span></div></div>
     ${box('main')}<div class="sayq" style="background:${GREEN};color:#fff">= ${esc(p.short)}</div>`;
  } else if(BIG && p.kind==='say' && (s==='q'||s==='ans')){
    // 大きい絵の版の「In Japan, we say…」
    bg='transparent';
    const P=c=>`<div class="panel"></div><div class="pin">${c}</div>`;
    if(s==='q'){
      body=SQ?`<div class="tag big">In Japan 🇯🇵</div>`+P(`<div class="bochi" style="font-size:44px">${esc(p.hook1)}</div><div class="bochi" style="font-size:42px;color:#C8452C;margin-top:4px">${esc(p.hook2)}</div><div class="bochi" style="font-size:60px;margin-top:14px">We say… ❓</div>`)
       :`<div class="tag big">In Japan 🇯🇵</div><div class="hook">${p.tease?`<span class="tz">${esc(p.tease)}</span>`:''}</div>
       <div class="wbox" style="top:405px"><div class="out" style="font-weight:900;font-size:62px;line-height:1.2;text-align:center">${esc(p.hook1)}</div><div class="out" style="font-weight:900;font-size:58px;line-height:1.2;text-align:center;color:#C8452C;margin-top:8px">${esc(p.hook2)}</div></div>`+P(`<div class="bochi" style="font-size:64px">We say… ❓</div>`);
    } else {
      body=`<div class="tag">✅ WE SAY</div><div class="hook"><span class="tz">🔊 Say it: ${esc(p.romaji)}!</span></div>
       <div class="wbox" style="top:395px"><div class="word fit out" style="--max:170px">${esc(p.word)}</div><div class="rr out"><span class="rd2">${hasKanji(p.word)?esc(p.reading):''}</span><span class="ro">${esc(p.romaji)}</span></div></div>`+P(`<div class="bochi" style="font-size:58px;color:#2E9E5B">= ${esc(p.short)}</div>`);
    }
  } else if(BIG && (p.kind!=='say' || s==='example' || s==='end')){
    // 大きい絵の版（2026-12-13 本人「シンプルに、見せたいものを見せる」）：
    // 上 0〜1170 は動く絵が透けて見える（最後はオチの絵）。上に単語、下の帯（1170〜1480）に、その場面で読ませたい文字だけ
    const n={q3:'3',q2:'2',q1:'1'}[s]; bg='transparent';
    const top=(tag,sub,extra)=>`<div class="tag${s==='q'||n?' big':''}">${tag}</div><div class="hook">${sub?`<span class="tz">${sub}</span>`:''}</div>
     <div class="wbox" style="top:395px"><div class="word fit out" style="--max:170px">${esc(p.word)}</div>${extra||''}</div>`;
    const RD=hasKanji(p.word)?`<div class="rd out">${esc(p.reading)}</div>`:'';
    const RR=`<div class="rr out"><span class="rd2">${hasKanji(p.word)?esc(p.reading):''}</span><span class="ro">${esc(p.romaji)}</span></div>`;
    const P=c=>`<div class="panel"></div><div class="pin">${c}</div>`;
    if(['q','q3','q2','q1'].includes(s)){
      // 3秒の表示はキャラにかからないよう、上の文字の行に（2026-12-13 本人指摘）
      const cd=`<span class="cd">⏱ ${n?n:'3 seconds!'}</span>`;
      // p.cd={x,y} があれば、キャラの上（その動画ごとに決めた場所）に大きめに出す（2026-12-13 本人：左右のキャラの上に）
      const cdAt=p.cd?`<div class="cdat" style="left:${p.cd.x}px;top:${p.cd.y}px">⏱ ${n?n:'3 seconds!'}</div>`:'';
      body=SQ?top(`What does it mean? 🤔 <span class="cdt">⏱ ${n?n:'3'}</span>`,'',RD)+P(choices(p,false)):top('What does it mean? 🤔','',RD).replace('<div class="hook"></div>',`<div class="hook">${p.cd?'':cd}${p.tease?` <span class="tz">${esc(p.tease)}</span>`:''}</div>`)+P(choices(p,false))+cdAt;
    } else if(s==='ans'){
      body=top('✅ ANSWER',`🔊 Say it: ${esc(p.romaji)}!`,RR)+P(choices(p,true));
    } else if(s==='example'){
      body=top('EXAMPLE',`${esc(p.romaji)} = ${esc(p.short)}`,RD)+P(`<div class="bja">${p.example_ruby?rubyHtml(p.example_ruby, p._k||0):esc(p.example_ja)}</div><div class="ben">${esc(p.example_en)}</div>`);
    } else {
      body=`<div class="tag">✅ ${esc(p.word)} = ${esc(p.short)}</div>`+P(`<div class="bochi"${APP?' style="font-size:44px"':''}>${esc(p.ochi||'')}</div><div class="bcta"${APP?' style="margin-top:8px;font-size:36px"':''}>Send this to a friend 👀</div>${APP}`);
    }
  } else if(['q','q3','q2','q1'].includes(s)){
    const n={q3:'3',q2:'2',q1:'1'}[s];
    body=`<div class="tag big">What does it mean? 🤔</div><div class="hook">${p.tease?`<span class="tz">${esc(p.tease)}</span>`:esc(p.qhook||p.hook)}</div>
     <div class="wbox" style="top:405px"><div class="word fit" style="--max:180px">${esc(p.word)}</div>${rd}</div>
     ${box('main')}${CH}${choices(p,false)}</div>
     ${n?`<div class="count">${n}</div>`:`<div class="sec">3 seconds!</div>`}`;
  } else if(s==='ans'){
    body=`<div class="tag">✅ ANSWER</div><div class="hook" style="color:${RED};font-weight:900">🔊 Say it: ${esc(p.romaji)}!</div>
     <div class="wbox" style="top:405px"><div class="word fit" style="--max:180px">${esc(p.word)}</div>
     <div class="rr">${rd?`<span class="rd2">${esc(p.reading)}</span>`:''}<span class="ro">${esc(p.romaji)}</span></div></div>
     ${box('main')}${CH}${choices(p,true)}</div>`;
  } else if(s==='example'){
    body=`<div class="tag">EXAMPLE</div>${box('ex')}
     <div class="wbox" style="top:700px"><div class="word fit" style="--max:140px">${esc(p.word)}</div>
     <div class="ro">${esc(p.romaji)} = ${esc(p.short)}</div></div>
     <div class="card"><div class="ja">${esc(p.example_ja)}</div><div class="en">${esc(p.example_en)}</div>
     ${p.culture?`<div class="cu">💡 ${esc(p.culture)}</div>`:''}</div>`;
  } else {
    bg=RED;
    body=`<div class="wbox" style="top:270px"><div class="word fit" style="color:#fff;--max:200px">${esc(p.word)}</div>
     <div class="ro" style="color:${YEL}">${p.kind==='say'?esc(p.romaji)+' = '+esc(p.short):'Answer: '+L[p.answer]+' · '+esc(p.short)}</div>
     ${p.ochi?`<div class="ochi">${esc(p.ochi)}</div>`:''}
     <div class="cta"${p.ochi?' style="font-size:46px;margin-top:22px"':''}>Send this to a friend 👀${p.ochi?'':'<br>Can they get it?'}</div>
     <div class="cta2">${p.kind==='say'?'Did you know it? Comment 👇':'Comment A, B or C 👇'}</div></div>${box('end')}`;
  }
  return `<html><head><meta charset="utf-8">${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${bg};color:${INK};font-family:'Noto Sans JP','Noto Color Emoji',sans-serif;position:relative}
.tag{position:absolute;top:258px;left:0;right:0;margin:0 auto;width:max-content;background:${RED};color:#fff;font-weight:900;font-size:40px;padding:10px 38px;border-radius:60px}
.tag.big{font-size:50px;padding:12px 44px;top:254px}
.hook{position:absolute;top:342px;left:60px;right:60px;text-align:center;font-weight:700;font-size:38px;color:${MUTED}}
.wbox{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;align-items:center}
.word{width:100%;text-align:center;font-weight:900;line-height:1.1;white-space:nowrap;letter-spacing:4px}
.rd{font-weight:900;font-size:50px;color:${RED};line-height:1.2}
.rr{display:flex;gap:30px;align-items:baseline}
.rd2{font-weight:900;font-size:52px;color:${RED}}
.ro{font-weight:700;font-size:48px;color:${MUTED};line-height:1.3}
.chs{display:flex;flex-direction:column;gap:14px}
.ch{display:flex;align-items:center;background:#fff;border:4px solid #E8DFD4;border-radius:26px;padding:8px 22px;font-weight:900;font-size:42px;line-height:1.15;height:88px}
.ct{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lt{flex:none;width:64px;height:64px;border-radius:50%;background:${INK};color:#fff;display:flex;align-items:center;justify-content:center;font-size:38px;margin-right:22px}
.ch.ok{background:${GREEN};border-color:${GREEN};color:#fff}.ch.ok .lt{background:#fff;color:${GREEN}}
.ch.no{opacity:.35}
.count{position:absolute;top:700px;left:66px;width:170px;height:170px;border-radius:50%;background:${RED};color:#fff;font-weight:900;font-size:120px;display:flex;align-items:center;justify-content:center;border:8px solid #fff}
.sec{position:absolute;top:636px;left:74px;background:${RED};color:#fff;font-weight:900;font-size:34px;padding:10px 22px;border-radius:40px;transform:rotate(-6deg)}
.box{position:absolute;border-radius:36px;box-shadow:0 10px 0 rgba(0,0,0,.08)}
.card{position:absolute;top:955px;left:70px;width:830px;background:#fff;border-radius:32px;padding:32px 40px}
.ja{font-weight:900;font-size:44px;line-height:1.42}.en{font-weight:500;font-size:35px;color:${MUTED};margin-top:12px;line-height:1.35}
.cu{font-weight:700;font-size:33px;color:${RED};margin-top:18px;line-height:1.35}
.say1{position:absolute;top:410px;left:70px;right:70px;text-align:center;font-weight:900;font-size:62px;line-height:1.2}
.say2{position:absolute;top:500px;left:70px;right:70px;text-align:center;font-weight:900;font-size:58px;line-height:1.2;color:#C8452C}
.sayq{position:absolute;top:1230px;left:70px;width:830px;text-align:center;background:#fff;border:4px solid #E8DFD4;border-radius:30px;padding:30px 20px;font-weight:900;font-size:60px}
${process.env.FULL?'.panel{position:absolute;left:0;right:0;top:1170px;height:310px;background:rgba(251,242,233,.97);border-radius:40px;box-shadow:0 10px 30px rgba(0,0,0,.25)}':'.panel{position:absolute;left:0;right:0;top:1170px;bottom:0;background:#FBF2E9;border-radius:40px 40px 0 0}'}
.out{paint-order:stroke fill;-webkit-text-stroke:14px #fff;text-shadow:0 6px 18px rgba(0,0,0,.18)}
.rr.out span,.rd.out{paint-order:stroke fill;-webkit-text-stroke:10px #fff}
.pin{position:absolute;top:1186px;left:70px;width:830px;height:290px;display:flex;flex-direction:column;justify-content:center}
.bja{font-weight:900;font-size:46px;line-height:1.55;text-align:center}
.bja rt{font-size:22px;font-weight:700;color:#8A7F76;letter-spacing:0}
.bja .u{color:#2B2420}.bja .u.on,.bja .u.on rt{color:#C8452C}
.ben{font-weight:500;font-size:34px;line-height:1.3;color:#6F655D;text-align:center;margin-top:12px}
.bochi{font-weight:900;font-size:50px;line-height:1.3;text-align:center}
.bcta{font-weight:900;font-size:40px;color:#C8452C;text-align:center;margin-top:18px}
.bapp{align-self:center;margin-top:12px;background:#C8452C;color:#fff;border-radius:26px;padding:8px 30px 10px;text-align:center;display:flex;flex-direction:column}
.bapp span{font-weight:900;font-size:34px;line-height:1.2}.bapp small{font-weight:700;font-size:24px;opacity:.92}
.cdat{position:absolute;background:#C8452C;color:#fff;font-weight:900;font-size:44px;padding:8px 26px;border-radius:40px;border:5px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.2);white-space:nowrap}
.cd{display:inline-block;background:#C8452C;color:#fff;font-weight:900;font-size:34px;padding:6px 22px;border-radius:30px;margin-right:10px;min-width:110px;text-align:center}
.tz{display:inline-block;background:#FFE3A3;color:#2B2420;font-weight:900;font-size:34px;padding:6px 22px;border-radius:30px}
.ochi{position:relative;margin-top:26px;background:#fff;color:#2B2420;font-weight:900;font-size:44px;line-height:1.3;padding:18px 30px;border-radius:28px;max-width:800px;text-align:center}
.ochi:after{content:'';position:absolute;left:50%;bottom:-22px;margin-left:-16px;border:16px solid transparent;border-top:22px solid #fff;border-bottom:0}
.cta{margin-top:34px;text-align:center;color:#fff;font-weight:900;font-size:56px;line-height:1.3}
.cta2{margin-top:20px;text-align:center;color:${YEL};font-weight:700;font-size:40px}
${SQ?`.hook{display:none}.cdat{display:none}
.wbox{top:342px!important;flex-direction:row!important;justify-content:center;align-items:baseline;gap:22px}
.word{width:auto!important;font-size:108px!important}
.rd,.rd2{font-size:44px!important}.ro{font-size:38px!important}.rr{gap:18px!important}
.tag.big{font-size:46px}.cdt{display:inline-block;background:#fff;color:#C8452C;border-radius:30px;padding:0 18px;margin-left:10px}`:''}
</style></head><body>${body}

</body></html>`;
}
// 文字の大きさを枠に合わせる（setContent のあとに page.evaluate で動かす。インラインの script は2回目以降の setContent で動かないことがあった）
const fitAll=()=>{document.querySelectorAll('.fit').forEach(el=>{let s=parseInt(getComputedStyle(el).getPropertyValue('--max'));el.style.fontSize=s+'px';while(el.scrollWidth>el.clientWidth&&s>60){s-=4;el.style.fontSize=s+'px';}});
document.querySelectorAll('.ct').forEach(el=>{let s=42;while(el.scrollWidth>el.clientWidth&&s>28){s-=2;el.style.fontSize=s+'px';}});
document.querySelectorAll('.pin').forEach(el=>{let k=1;while(el.scrollHeight*k>292&&k>0.6){k-=0.04;}if(k<1){el.style.transformOrigin='50% 50%';el.style.transform=`scale(${k})`;}});
const c=document.querySelector('.card');if(c){let k=1;while(c.getBoundingClientRect().bottom>1470&&k>0.7){k-=0.03;c.style.zoom=k;}}};
(async()=>{
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  for(const p of items){
    const d=path.join(outDir,p.file); fs.mkdirSync(d,{recursive:true});
    for(const s of (p.kind==='say'?['q','ans','example','end']:['q','q3','q2','q1','ans','example','end'])){
      const tf=path.join(d,'_'+s+'.html');fs.writeFileSync(tf,page(p,s));await pg.goto('file://'+path.resolve(tf),{waitUntil:'networkidle'});fs.unlinkSync(tf); await pg.evaluate(()=>document.fonts.ready); await pg.evaluate(fitAll); await pg.waitForTimeout(150);
      await pg.screenshot({path:path.join(d,s+'.png'),omitBackground:BIG});
      if(s==='example' && p.example_ruby){ const N=units(p.example_ruby).length; fs.writeFileSync(path.join(d,'karaoke.json'),JSON.stringify(units(p.example_ruby)));
        for(let k=1;k<=N;k++){ const q2={...p,_k:k}; const tf2=path.join(d,'_k.html');fs.writeFileSync(tf2,page(q2,s));await pg.goto('file://'+path.resolve(tf2),{waitUntil:'networkidle'});fs.unlinkSync(tf2);await pg.evaluate(()=>document.fonts.ready);await pg.evaluate(fitAll);await pg.waitForTimeout(60);
          await pg.screenshot({path:path.join(d,`example_k${String(k).padStart(2,'0')}.png`),omitBackground:BIG}); } }
    }
    console.log('frames',p.file);
  }
  await b.close();
})();
