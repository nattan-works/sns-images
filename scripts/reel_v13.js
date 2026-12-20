// たんごろう リール v13（12/21週〜、2026-12-13）：0秒目から大きな問題文（動くイラストは問題画面の枠の中）、3,2,1 も同じ画面で、全体約11.5秒。最後は「友だちに出してみて」
// 画面: open（問題・3秒で答えてね）/ open3・open2・open1（カウント）/ ans / ex / end。枠（x240,y870,600角）は build_reel_v13.sh で動くイラストを入れる
// もとは v6：：v5を短く（約10秒）。最初の画面に「あるある」の一言（hook）、ひとこと画面なし、終わりに保存の呼びかけ
// 12/12：隠れる範囲（右 x>920, y700〜1480）に入らないよう、例文カード幅760・ヒント最大760・右キャラ right:170 に修正
// usage: node reel_v6.js data.json outdir [ig|yt]  -> <id>_cover/_q3/_q2/_q1/_ans/_ex/_msg/_end.png (1080x1920)
// data: [{id,n,word,meaning,q(問いかけ・<br>可),hint,example,example_ja,msg,chars:{q,ans,ex,msg,end}}]
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir, kind='ig'] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const CH = process.env.CHARS || path.join(__dirname, 'chars');
const img = f => 'data:image/webp;base64,' + fs.readFileSync(path.join(CH, f)).toString('base64');
const FONT_WEB = `<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&family=Poppins:wght@600;800&display=block" rel="stylesheet">`;
// FONT_DIR（@fontsource の files フォルダを置いた場所）があれば、ネットなしでも同じフォントを使う
const FD = process.env.FONT_DIR;
const ff = (fam,file,w) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(FD,file)).toString('base64')}) format('woff2')}`;
const FONT = FD ? `<style>${[500,700,900].map(w=>ff('Noto Sans JP',`noto-sans-jp-japanese-${w}-normal.woff2`,w)+ff('Noto Sans JP',`noto-sans-jp-latin-${w}-normal.woff2`,w)).join('')}${[600,800].map(w=>ff('Poppins',`poppins-latin-${w}-normal.woff2`,w)).join('')}</style>` : FONT_WEB;
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const NAVY='#2B2A55', PINK='#FF7F8A', YEL='#F7D27F', CREAM='#FBF6EA';
const hl = (s,w) => esc(s).replace(new RegExp('\\b('+w+')\\b','i'), `<b style="color:${PINK}">$1</b>`);
function openPage(p, s){
  const count = {open3:'3',open2:'2',open1:'1'}[s];
  return `<html><head>${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${NAVY};color:#fff;font-family:'Noto Sans JP','Noto Color Emoji';position:relative}
.lv{position:absolute;top:258px;left:0;right:0;margin:auto;width:max-content;background:${YEL};color:${NAVY};font-weight:900;font-size:34px;padding:6px 26px;border-radius:30px}
.hk{position:absolute;top:318px;left:0;right:0;margin:auto;width:max-content;max-width:900px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.35);font-weight:900;font-size:42px;padding:10px 36px;border-radius:50px;white-space:nowrap}
.hk em{font-style:normal;color:${PINK}}
.qw{position:absolute;top:400px;left:70px;right:70px;text-align:center;font-weight:900;font-size:130px;line-height:1.15;color:${PINK};white-space:nowrap}
.qs{position:absolute;top:560px;left:70px;right:70px;text-align:center;font-weight:900;font-size:76px;color:#fff}
.qs em{font-style:normal;color:${YEL}}
.hb{position:absolute;left:160px;top:705px;width:760px;height:136px;background:#fff;border-radius:24px;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:800;color:${NAVY};font-size:${p.hint.length>12?72:92}px;letter-spacing:${p.hint.length>12?6:14}px;white-space:nowrap}
.box{position:absolute;left:240px;top:870px;width:600px;height:600px;border-radius:40px;background:rgba(0,0,0,.18)}
.cnt{position:absolute;left:66px;top:880px;width:160px;height:160px;border-radius:50%;background:${PINK};border:7px solid #fff;color:#fff;font-family:Poppins;font-weight:800;font-size:110px;display:flex;align-items:center;justify-content:center;line-height:1}
.sec{position:absolute;left:66px;top:900px;width:160px;color:${YEL};font-weight:900;font-size:40px;line-height:1.3;text-align:center}
</style></head><body>
<div class="lv">${esc(p.lv)}</div><div class="hk">${p.hook}</div>
<div class="qw">「${esc(p.meaning)}」</div><div class="qs">って英語で<em>言える？</em></div>
<div class="hb">${esc(p.hint)}</div><div class="box"></div>
${count?`<div class="cnt">${count}</div>`:`<div class="sec">3秒で<br>答えて<br>ね！</div>`}
</body></html>`;
}
function page(p, s){
  if (s.startsWith('open')) return openPage(p, s);
  const q = ['cover','q3','q2','q1'].includes(s);
  const count = {q3:'3',q2:'2',q1:'1'}[s];
  let body='', ch='', bub='';
  if (q){
    body = `<div class="qt">${p.q}</div>
      <div class="hint">${esc(p.hint)}</div>
      ${count?`<div class="count">${count}</div>`:`<div class="sec">3秒で答えてね</div>`}`;
    ch = `<img class="c cl" src="${img(p.chars.q)}"><img class="c cr" src="${img('owl.webp')}" style="width:300px">`;
  } else if (s==='ans'){
    body = `<div class="small">正解は…</div><div class="word">${esc(p.word)}</div><div class="mean">${esc(p.meaning)}</div>`;
    ch = `<img class="c cr" src="${img(p.chars.ans)}">`;
    bub = `<div class="bub" style="left:90px;bottom:640px">${esc(p.word)}！<br>${p.ansline||(p.chars.ans.startsWith('owl')?'言えたかホー？':'言えたでござるか？')}</div>`;
  } else if (s==='ex'){
    body = `<div class="wsm">${esc(p.word)}<span>${esc(p.meaning)}</span></div>
      <div class="card"><div class="en">${hl(p.example,p.word)}</div><div class="ja">${esc(p.example_ja)}</div></div>`;
    ch = `<img class="c cr" src="${img(p.chars.ex)}">`;
    bub = `<div class="bub" style="left:90px;bottom:520px">声に出して<br>${p.chars.ex.startsWith('owl')?'言ってみるホー':'言ってみるでござる'}</div>`;
  } else if (s==='msg'){
    body = `<div class="small">勉強が続かない人へ</div><div class="msg">${p.msg}</div>`;
    ch = `<img class="c cc" src="${img(p.chars.msg)}">`;
  } else if (s==='end'){
    body = `<div class="cm">友だちにも<br>出してみて👀</div>
      <div class="cm2">「${esc(p.meaning)}」って英語で言える？</div>
      <div class="cm2" style="color:#fff">コメントに <b style="color:${PINK};font-family:Poppins">${esc(p.word)}</b> と書いて練習✍️</div>
      <div class="fol">毎日1単語 → ${kind==='yt'?'チャンネル登録':'フォロー'}してね</div>`;
    ch = `<img class="c cr" src="${img(p.chars.end)}" style="width:360px;bottom:440px">`;
  }
  return `<html><head>${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${NAVY};color:#fff;font-family:'Noto Sans JP','Noto Color Emoji';display:flex;flex-direction:column;align-items:center;text-align:center;padding:258px 70px 0;position:relative}
.tag{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.35);font-weight:700;font-size:40px;padding:14px 38px;border-radius:50px}
.tag em{font-style:normal;color:${PINK}}
.tag{font-size:48px;font-weight:900;padding:14px 40px;white-space:nowrap;max-width:940px}
.no{font-weight:700;font-size:34px;opacity:.7;margin-top:18px}
.qt{font-weight:900;font-size:104px;line-height:1.3;margin-top:70px}
.qt small{display:block;font-size:60px;color:#F7D27F;margin-top:20px}
.qt em{font-style:normal;color:${YEL}}
.hint{max-width:760px;font-family:Poppins;font-weight:800;font-size:${p.hint.length>12?84:110}px;letter-spacing:${p.hint.length>12?8:18}px;white-space:nowrap;margin-top:50px;color:${PINK}}
.count{font-family:Poppins;font-weight:800;font-size:170px;color:${YEL};line-height:1;margin-top:20px}
.sec{font-weight:900;font-size:56px;color:${YEL};margin-top:50px}
.small{font-weight:700;font-size:56px;margin-top:110px;opacity:.85}
.word{font-family:Poppins;font-weight:800;font-size:${p.word.length>7?190:230}px;color:${PINK};line-height:1.05;margin-top:30px;letter-spacing:-3px}
.mean{font-weight:900;font-size:96px;margin-top:20px}
.wsm{font-family:Poppins;font-weight:800;font-size:130px;color:${PINK};margin-top:90px;line-height:1}
.wsm span{display:block;font-family:'Noto Sans JP';font-size:60px;color:#fff;margin-top:20px}
.card{background:#fff;color:${NAVY};border-radius:40px;padding:44px 44px;margin-top:60px;text-align:left;width:760px}
.en{font-family:Poppins;font-weight:600;font-size:${p.example.length>40?48:p.example.length>30?54:66}px;line-height:1.35}
.ja{font-size:44px;color:#5B5F7A;margin-top:20px;font-weight:500}
.msg{font-weight:900;font-size:110px;line-height:1.35;margin-top:70px}
.msg em{font-style:normal;color:${PINK}}
.cm{font-weight:900;font-size:84px;line-height:1.4;margin-top:80px}
.cm2{font-weight:700;font-size:50px;margin-top:40px;color:${YEL}}
.fol{font-weight:900;font-size:50px;margin-top:50px;background:${PINK};color:#fff;padding:18px 44px;border-radius:50px}
.c{position:absolute}
.cl{width:440px;left:90px;bottom:440px}
.cr{width:400px;right:170px;bottom:440px}
.cc{width:560px;left:260px;bottom:340px}
.bub{position:absolute;background:${CREAM};color:${NAVY};font-weight:900;font-size:52px;line-height:1.35;padding:30px 40px;border-radius:40px;text-align:left}
.bub:after{content:'';position:absolute;right:-28px;top:50%;border:18px solid transparent;border-left:28px solid ${CREAM};transform:translateY(-50%)}
.foot{position:absolute;left:0;right:0;bottom:250px;font-size:36px;font-weight:700;opacity:.6}
</style></head><body>
<div class="tag">${p.hook}</div><div class="no">続かない人の今日の1語 ${p.n}/7</div>
${body}${ch}${bub}
<div class="foot">@tangoro_eitango</div>
</body></html>`;
}
(async()=>{
  fs.mkdirSync(outDir,{recursive:true});
  const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const p of items){
    for (const s of ['open','open3','open2','open1','ans','ex','end']){
      await pg.setContent(page(p,s),{waitUntil:'networkidle'}); await pg.evaluate(()=>document.fonts.ready);
      await pg.evaluate(()=>{ // 右のボタンの範囲（x>920, y700〜1480）にかかる文字は小さくする
        for (const el of document.querySelectorAll('.hint,.word,.wsm,.mean,.qt,.msg,.cm,.cm2,.fol,.qw,.hk,.tag')){
          let fs=parseFloat(getComputedStyle(el).fontSize);
          const over=()=>{const r=el.getBoundingClientRect(); return (r.right>920||el.scrollWidth>el.clientWidth+1) && r.bottom>700 && r.top<1480;};
          while(over() && fs>36){ fs-=4; el.style.fontSize=fs+'px'; if(el.classList.contains('hint')) el.style.letterSpacing=Math.round(fs*0.12)+'px'; }
        }});
      await pg.screenshot({path:path.join(outDir,`${p.id}_${s}.png`)});
    }
    console.log(p.id);
  }
  await b.close();
})();
