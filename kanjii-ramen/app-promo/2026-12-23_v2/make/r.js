const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const a=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file:///home/claude/promo2/p.html');await p.waitForTimeout(1200);
const L=a?a.split(',').map(s=>Math.round(s*30)):[...Array(420).keys()];fs.mkdirSync('f',{recursive:true});
for(const i of L){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:a?`t_${i}.jpg`:`f/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}await b.close()})()
