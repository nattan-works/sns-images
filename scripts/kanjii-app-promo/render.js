const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file:///home/claude/promo/promo.html'); await p.waitForTimeout(800);
  fs.mkdirSync('frames',{recursive:true});
  const FPS=30, N=Math.round(12.8*FPS);
  const list=only?only.map(s=>Math.round(s*FPS)):[...Array(N).keys()];
  for(const i of list){ await p.evaluate(t=>render(t),i/FPS);
    await p.screenshot({path:only?`still_${(i/FPS).toFixed(1)}.jpg`:`frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92}); }
  await b.close();
})();
