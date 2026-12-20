// かんじい インスタ用カルーセル（1080x1350）。usage: node carousel.js quiz.json illDir outDir
// pick の語と、illDir/s0N.jpg（場面の絵）を週ごとに合わせる
const { chromium } = require(process.env.PW || '/usr/local/lib/node_modules/playwright');
const fs=require('fs');const [,,dp,ill,out]=process.argv;
const all=JSON.parse(fs.readFileSync(dp,'utf8'));
const pick=['03_oshi','04_senpai','05_onsen','06_mochi','07_jinja'];
const items=pick.map(f=>all.find(x=>x.file===f));
const img=f=>'data:image/jpeg;base64,'+fs.readFileSync(`${ill}/${f}.jpg`).toString('base64');
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const RED='#C8452C',CREAM='#FBF2E9',INK='#2B2420',MUTED='#6F655D',YEL='#FFE3A3';
const css=`<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:${CREAM};font-family:'Noto Sans JP';color:${INK};position:relative;overflow:hidden}
.n{position:absolute;top:56px;left:64px;background:${RED};color:#fff;font-weight:900;font-size:34px;padding:10px 26px;border-radius:40px}
.pg{position:absolute;top:66px;right:64px;color:${MUTED};font-weight:700;font-size:30px}
.img{position:absolute;left:64px;top:150px;width:440px;height:790px;border-radius:36px;background-size:cover;background-position:center 35%;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.r{position:absolute;left:550px;right:56px;top:190px}
.w{font-weight:900;font-size:170px;line-height:1.05}.rd{color:${RED};font-weight:700;font-size:46px;margin-top:10px}.ro{color:${MUTED};font-size:34px;font-weight:500}
.m{margin-top:34px;background:${YEL};border-radius:24px;padding:22px 26px;font-weight:900;font-size:40px;line-height:1.25}
.ex{position:absolute;left:64px;right:64px;top:975px;background:#fff;border-radius:28px;padding:30px 36px}
.ja{font-weight:700;font-size:36px;line-height:1.45}.en{color:${MUTED};font-size:29px;margin-top:8px;line-height:1.35}
.cu{position:absolute;left:64px;right:64px;bottom:44px;font-size:27px;color:${MUTED};line-height:1.4}
.cv{position:absolute;inset:0;background:${RED};color:#fff}
</style>`;
const cover=`<div class="cv"><div style="position:absolute;top:110px;left:80px;right:80px">
<div style="font-weight:700;font-size:44px;opacity:.9">🍜 Kanjii Ramen</div>
<div style="font-weight:900;font-size:96px;line-height:1.12;margin-top:30px">5 Japanese words<br>you'll actually use</div>
<div style="font-weight:700;font-size:44px;margin-top:30px;background:#fff;color:${RED};display:inline-block;padding:12px 30px;border-radius:50px">Swipe → and save 📌</div></div>
<div style="position:absolute;left:80px;right:80px;bottom:110px;display:flex;justify-content:space-between">
${items.map(p=>`<div style="text-align:center"><div style="width:168px;height:168px;border-radius:50%;background:url(${img('s0'+p.file[1])}) center 30%/cover;border:6px solid #fff"></div><div style="font-weight:900;font-size:48px;margin-top:14px">${esc(p.word)}</div></div>`).join('')}</div></div>`;
const word=(p,i)=>`<div class="n">${i+1} / 5</div><div class="pg">kanjiiramen.com</div>
<div class="img" style="background-image:url(${img('s0'+p.file[1])})"></div>
<div class="r"><div class="w" style="font-size:${p.word.length>2?130:170}px">${esc(p.word)}</div><div class="rd">${esc(p.reading)} <span class="ro">${esc(p.romaji)}</span></div>
<div class="m">${esc(p.meaning_en)}</div></div>
<div class="ex"><div class="ja">${esc(p.example_ja)}</div><div class="en">${esc(p.example_en)}</div></div>
<div class="cu">💡 ${esc(p.culture)}</div>`;
const end=`<div class="cv"><div style="position:absolute;top:200px;left:80px;right:80px;text-align:center">
<div style="font-weight:900;font-size:84px;line-height:1.2">Which one was new to you?</div>
<div style="font-weight:700;font-size:46px;margin-top:40px;line-height:1.5">Comment the word 👇<br>Save 📌 to review later</div>
<div style="margin-top:70px;background:#fff;color:${RED};border-radius:30px;padding:34px;font-weight:900;font-size:46px;line-height:1.4">Learn 1 Japanese word a day<br><span style="font-size:36px;font-weight:700">Try the Kanjii Ramen app free — link in bio</span></div></div></div>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350}});
const pages=[cover,...items.map(word),end];
for(let i=0;i<pages.length;i++){await pg.setContent(`<html><head>${css}</head><body>${pages[i]}</body></html>`,{waitUntil:'networkidle'});await pg.evaluate(()=>document.fonts.ready);
await pg.screenshot({path:`${out}/car_${i+1}.jpg`,type:'jpeg',quality:90});}
await b.close();})();
