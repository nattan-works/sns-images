// たんごろう リール場面画像（たんごろう＋ほーちゃん入り）
// usage: node reel_tangoro.js data.json outdir   -> <id>_q3/_q2/_q1/_ans/_ex/_cover.png (1080x1920)
// data: [{id, word, meaning, example, example_ja, scene:"🚃", scene_label:"電車で通学", hook:"表紙の一言（<br>可・続かない子が自分のことだと思う言葉）"}]
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [,, dataPath, outDir] = process.argv;
const items = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const CH = path.join(__dirname, 'chars');
const img = f => 'data:image/webp;base64,' + fs.readFileSync(path.join(CH, f)).toString('base64');
const FONT = `<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&family=Poppins:wght@600;800&display=block" rel="stylesheet">`;
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
// 表紙（動画の最初）と終わりの画面（動画の最後）
function card(p, kind){
  const cover = kind==='cover';
  return `<html><head>${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${cover?'#1F2A44':'#FBF6EA'};color:${cover?'#FBF6EA':'#1F2A44'};font-family:'Noto Sans JP','Noto Color Emoji';display:flex;flex-direction:column;align-items:center;text-align:center;padding:260px 80px 300px;position:relative}
.tag{background:#F2B53A;color:#1F2A44;font-weight:900;font-size:44px;padding:16px 40px;border-radius:50px}
.big{font-weight:900;font-size:${cover?84:76}px;line-height:1.3;margin-top:50px}
.word{font-family:Poppins;font-weight:800;font-size:${p.word.length>8?150:180}px;line-height:1.05;margin-top:40px;letter-spacing:-2px;${cover?'color:#F7D27F':''}}
.sub{font-weight:900;font-size:${cover?64:84}px;margin-top:30px}
.row{position:absolute;left:0;right:0;bottom:${cover?330:460}px;display:flex;justify-content:center;align-items:flex-end;gap:10px}
.row img{width:${cover?430:400}px}
.cta{position:absolute;left:80px;right:80px;bottom:270px;font-weight:900;font-size:48px;line-height:1.5}
.cta span{color:#C9861A}
.foot{position:absolute;left:0;right:0;bottom:${cover?240:200}px;font-size:36px;font-weight:700;opacity:.7}
</style></head><body>
${cover?`<div class="tag">今日の英単語クイズ</div>
<div class="big">${p.hook?p.hook:'この単語、<br>3秒で答えられる？'}</div>
<div class="word">${esc(p.word)}</div>
<div class="row"><img src="${img('owl.webp')}" style="width:300px;transform:scaleX(-1)"><img src="${img('mumu.webp')}"></div>`
:`<div class="tag">今日の単語</div>
<div class="word">${esc(p.word)}</div>
<div class="sub">＝ ${esc(p.meaning)}</div>
<div class="row"><img src="${img('sugoi.webp')}"><img src="${img('owl.webp')}" style="width:320px"></div>
<div class="cta">続きは<span>アプリで毎日20語</span><br><span style="color:inherit;font-size:40px">${p.cta_sub||'プロフィールのリンクから📱'}</span></div>`}
<div class="foot">@tangoro_eitango</div>
</body></html>`;
}
function page(p, s){
  if (s==='cover'||s==='end') return card(p, s);
  const q = s.startsWith('q'), cover = s==='cover', ans = s==='ans', ex = s==='ex';
  const count = {q3:'3',q2:'2',q1:'1'}[s];
  const hook = (q||cover) ? 'この英単語、<em>意味わかる？</em>' : ans ? '正解は…' : '例文でおぼえよう';
  let mid = '';
  if (q||cover) mid = `<div class="count">${cover?'？？？':count}</div>`;
  if (ans) mid = `<div class="mean">${esc(p.meaning)}</div>
    <div class="scene"><div class="emo">${p.scene}</div><div class="sl">${esc(p.scene_label)}</div></div>`;
  if (ex) mid = `<div class="mean">${esc(p.meaning)}</div>
    <div class="exbox"><div class="en">${esc(p.example)}</div><div class="ja">${esc(p.example_ja)}</div></div>`;
  let chars = '';
  if (q||cover) chars = `<img class="c tan" src="${img('mumu.webp')}"><div class="bub b-tan">おぬし、<br>わかるか？</div>
    ${cover?`<img class="c owl" src="${img('owl.webp')}">`:''}`;
  if (ans) chars = `<img class="c owl2" src="${img('owl.webp')}"><div class="bub b-owl">「${esc(p.meaning)}」<br>だホー！</div>`;
  if (ex) chars = `<img class="c tan" src="${img('oboeta.webp')}"><div class="bub b-tan">保存して<br>復習するでござる</div>`;
  return `<html><head>${FONT}<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#FBF6EA;font-family:'Noto Sans JP','Noto Color Emoji';color:#1F2A44;display:flex;flex-direction:column;padding:250px 90px 300px;position:relative}
.tag{display:inline-block;background:#1F2A44;color:#FBF6EA;font-weight:700;font-size:40px;padding:14px 34px;border-radius:44px;align-self:flex-start}
.hook{font-weight:900;font-size:66px;line-height:1.35;margin-top:44px}
.hook em{font-style:normal;background:linear-gradient(transparent 60%,#F7D27F 60%)}
.word{font-family:Poppins;font-weight:800;font-size:${p.word.length>8?150:170}px;line-height:1.05;margin-top:50px;letter-spacing:-2px}
.bar{width:140px;height:16px;background:#F2B53A;border-radius:8px;margin:40px 0}
.mean{font-weight:900;font-size:92px}
.count{font-family:Poppins;font-weight:800;font-size:150px;color:#F2B53A;line-height:1}
.scene{margin-top:40px;display:flex;align-items:center;gap:30px;background:#fff;border:3px solid #EADFC6;border-radius:32px;padding:26px 44px;align-self:flex-start;white-space:nowrap}
.scene .emo{font-family:'Noto Color Emoji';font-size:120px;line-height:1}
.scene .sl{font-weight:700;font-size:44px}
.exbox{margin-top:44px;background:#fff;border-radius:32px;padding:44px 50px;border:3px solid #EADFC6}
.exbox .en{font-family:Poppins;font-weight:600;font-size:52px;line-height:1.35}
.exbox .ja{font-size:40px;color:#5B6275;margin-top:16px}
.c{position:absolute}
.tan{width:${ex?400:480}px;right:50px;bottom:${ex?290:300}px}
.owl{width:300px;left:70px;bottom:330px;transform:scaleX(-1)}
.owl2{width:400px;right:70px;bottom:310px}
.bub{position:absolute;background:#1F2A44;color:#FBF6EA;font-weight:900;font-size:46px;line-height:1.35;padding:28px 36px;border-radius:36px}
.b-tan{right:${ex?470:540}px;bottom:${ex?440:640}px}
.b-tan:after,.b-owl:after{content:'';position:absolute;right:-26px;top:50%;border:16px solid transparent;border-left:26px solid #1F2A44;transform:translateY(-50%)}
.b-owl{right:490px;bottom:470px}
${cover?'.b-tan{right:60px;bottom:800px}.b-tan:after{display:none}':''}
.foot{position:absolute;left:90px;bottom:240px;font-size:34px;color:#8A8F9C;font-weight:700}
</style></head><body>
<div class="tag">今日の英単語</div>
<div class="hook">${hook}</div>
<div class="word">${esc(p.word)}</div><div class="bar"></div>
${mid}
${chars}
<div class="foot">@tangoro_eitango</div>
</body></html>`;
}
(async()=>{
  fs.mkdirSync(outDir,{recursive:true});
  const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:1080,height:1920}});
  for (const p of items){
    for (const s of ['cover','q3','q2','q1','ans','ex','end']){
      await pg.setContent(page(p,s),{waitUntil:'networkidle'}); await pg.evaluate(()=>document.fonts.ready);
      await pg.screenshot({path:path.join(outDir,`${p.id}_${s}.png`)});
    }
    console.log(p.id);
  }
  await b.close();
})();
