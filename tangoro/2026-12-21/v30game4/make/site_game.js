{
const $=id=>document.getElementById(id), box=$("box"), cv=$("cv"), g=cv.getContext("2d");
const calm=matchMedia("(prefers-reduced-motion:reduce)").matches;
const rnd=(a,b)=>a+Math.random()*(b-a), clamp=(v,a,b)=>Math.max(a,Math.min(b,v)), lerp=(a,b,t)=>a+(b-a)*t;
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]];}return a;};
const esc=s=>String(s).replace(/[&<>"']/g,c=>"&#"+c.charCodeAt(0)+";");

// ===== 調整するところ =====
const N=10;            // お試し版（試作）の問題数。アプリでは「今日の単語」ぜんぶ
const BOSS=3;
const HEARTS=3;
const SLOW=10;         // 最初に相手が近づくまでの秒数
const FAST=7;          // いちばん速いとき
const STEP=.97;        // 続けて正解するたびに 3% ずつ短くする（すこーしずつ速く）
const EASE=1.08;       // まちがえたら少しゆっくりに戻す

const slug=w=>w.toLowerCase().replace(/[^a-z0-9]+/g,"_").replace(/^_+|_+$/g,"");
const shorten=l=>String(l||"").replace("レベル（目安）","").replace("（目安）","");
const toItem=x=>({id:x.id,w:x.word,ja:(x.meanings||[]).slice(0,2).map(m=>m.ja).join("、"),ex:x.example_en||"",exja:x.example_ja||"",seq:x.example_seq||1});

// ===== どこから遊ぶか =====
// demo：試作（words.js の20語）／app：ログインした人（今日の単語＋あやしい単語）／guest：登録前のお試し（10語）／sns：インスタなどから（/try の週の7語）
const Q=new URLSearchParams(location.search), get=(k,st)=>{ try{ return st.getItem(k)||""; }catch(e){ return ""; } };
let MODE=typeof DEMO_WORDS!=="undefined"?"demo":Q.get("sns")?"sns":"app", POOL=[], RANGE=null, NEXT="", BADGE=""; // BADGE：遊んでいる単語（学年・級）の札
const SRC=Q.get("from")||get("tango-try-src",sessionStorage)||get("from",sessionStorage);
function count(ev){ if(MODE==="demo"||!ev) return; try{ fetch("/api/count",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({src:SRC,ev}),keepalive:true}).catch(()=>{}); }catch(e){} }
const post=(path,b)=>{ if(MODE==="app") fetch(path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(b),keepalive:true}).catch(()=>{}); };
const json=u=>fetch(u,{cache:"no-store"}).then(r=>{ if(!r.ok) throw new Error(r.status); return r.json(); });
const stop=(msg,href,label)=>Object.assign(new Error(msg),{href,label});
async function loadWords(){
  if(MODE==="demo"){ POOL=DEMO_WORDS.filter(x=>x.word!=="Paris").map(toItem); BADGE="中学1年"; return "10問。音が出ます"; }
  if(MODE==="sns"){
    const d=await json("/try/week.json"), sets=d.sets.slice().sort((a,b)=>Date.parse(a.from)-Date.parse(b.from)), live=sets.filter(x=>Date.parse(x.from)<=Date.now()), pre=Q.get("preview")==="1";
    const set=live[live.length-1]||(pre?sets[0]:null);
    if(!set||(!pre&&weekGame(set)!=="yukigassen")){ location.replace("/try/"+location.search.replace(/[?&]sns=1/,"").replace(/^&/,"?")); return new Promise(()=>{}); }
    const t=new Date(Date.parse(set.from)+7*864e5+9*36e5); NEXT=`${t.getUTCMonth()+1}月${t.getUTCDate()}日（土）12時`;
    POOL=set.words.map(x=>({id:x.id,w:x.word,ja:x.ja,ex:x.ex,exja:x.exja,extra:set.extra||[]})); BADGE=`今週の${POOL.length}問`; return `${set.label}。音が出ます<br><span class=ph>毎週土曜12時に、</span><span class=ph>新しい問題になるでござる</span>`;
  }
  try{
    const t=await json("/api/today"); if(t.needRanges) throw stop("先に、アプリで学年や級を選んでほしいでござる。","/app","アプリへ");
    const today=(t.words||[]).map(toItem), ids=new Set(today.map(x=>x.id)); let shaky=[];
    try{ shaky=((await json("/api/shaky?mine=1")).words||[]).filter(x=>!ids.has(x.id)).slice(0,10).map(toItem); }catch(e){}
    POOL=[...today,...shaky]; if(POOL.length<3) throw stop("今日の単語がまだないでござる。アプリで今日の単語を開いてから来てね。","/app","アプリへ");
    let lab=""; try{ lab=((await json("/api/ranges")).ranges||[]).filter(x=>x.selected).map(x=>shorten(x.label)).join("・"); }catch(e){}
    BADGE=lab; return `今日の単語${today.length}問${shaky.length?`＋あやしい単語${shaky.length}問`:""}。音が出ます<br><span class=ph>1回で正解なら</span><span class=ph>「覚えた」</span>`;
  }catch(e){
    if(e.message!=="401") throw e;
    MODE="guest"; const id=Q.get("range")||get("tango-try-range",localStorage);
    try{ RANGE=((await json("/api/try-ranges")).ranges||[]).find(r=>r.id===id)||null; }catch(_){}
    POOL=((await json("/api/try-words?kind=game"+(RANGE?`&range=${encodeURIComponent(RANGE.id)}`:""))).words||[]).map(toItem);
    if(POOL.length<3) throw stop("単語を読みこめなかったでござる。","/app?try=1","お試しにもどる");
    BADGE=RANGE?shorten(RANGE.label):"ずっと無料の単語"; return `お試し ${POOL.length}問。音が出ます`;
  }
}
// インスタなどからのゲームは選べない。土曜ごとに順番で入れかわる（2026-12-21 本人）。/try/index.html にも同じ計算がある
const ORDER=["yuki-sanpo","yukigassen"], weekGame=s=>s.game||ORDER[((Math.round((Date.parse(s.from)-Date.parse("2026-12-26T12:00:00+09:00"))/6048e5)%ORDER.length)+ORDER.length)%ORDER.length];
const STAMP=MODE==="demo"?"stamp/":"/game/stamp/";
const newWords=()=>POOL.slice();

// ===== 音 =====
let ac=null; const buf={};
const ctx=()=>{ ac=ac||new (window.AudioContext||window.webkitAudioContext)(); if(ac.state==="suspended") ac.resume(); return ac; };
function load(src){ return buf[src]=buf[src]||fetch(src).then(r=>{ if(!r.ok) throw 0; return r.arrayBuffer(); }).then(b=>ctx().decodeAudioData(b)).catch(()=>null); }
let vNow=null;
async function voice(src){ try{ const b=await load(src); if(!b) return; if(vNow) try{vNow.stop();}catch(e){}
  const s=vNow=ctx().createBufferSource(); s.buffer=b; const v=ac.createGain(); v.gain.value=1.3; s.connect(v).connect(ac.destination);
  BGM.duck=.4; s.onended=()=>{ if(vNow===s) BGM.duck=1; }; s.start(); }catch(e){} }
const srcW=w=>MODE==='sns'?`/try/voice/${w.id}_w.mp3`:`${MODE==='demo'?'audio':'/audio/en'}/${slug(w.w)}.mp3`, srcE=w=>MODE==='sns'?`/try/voice/${w.id}_e.mp3`:`${MODE==='demo'?'audio':'/audio/en'}/${slug(w.w)}_e${w.seq}.mp3`;
const vWord=w=>voice(srcW(w)), vEx=w=>voice(srcE(w));
function beep(seq){ try{ ctx(); let t=ac.currentTime; for(const [f,d,type="triangle",v=.12,f2] of seq){ if(f){ const o=ac.createOscillator(),n=ac.createGain(); o.type=type; o.frequency.setValueAtTime(f,t); if(f2) o.frequency.exponentialRampToValueAtTime(f2,t+d); n.gain.setValueAtTime(v,t); n.gain.exponentialRampToValueAtTime(.0001,t+d); o.connect(n).connect(ac.destination); o.start(t); o.stop(t+d);} t+=d*.8; } }catch(e){} }
function puff(v=.3,d=.16,f=900){ try{ ctx(); const n=ac.sampleRate*d|0,b=ac.createBuffer(1,n,ac.sampleRate),a=b.getChannelData(0); for(let i=0;i<n;i++)a[i]=(Math.random()*2-1)*(1-i/n)**2; const s=ac.createBufferSource(),q=ac.createBiquadFilter(),m=ac.createGain(); q.type="lowpass"; q.frequency.value=f; m.gain.value=v; s.buffer=b; s.connect(q).connect(m).connect(ac.destination); s.start(); }catch(e){} }
const SE={ throw:()=>beep([[420,.16,"sine",.12,900]]), hit:()=>{puff(.55,.2,1500);beep([[660,.09],[880,.09],[1175,.2]]);}, ouch:()=>{puff(.6,.3,600);beep([[240,.18,"triangle",.14,150]]);},
  boss:()=>beep([[147,.25,"sawtooth",.06],[139,.25,"sawtooth",.06],[131,.5,"sawtooth",.06]]), win:()=>beep([[523,.12],[659,.12],[784,.12],[1047,.4]]), chest:()=>beep([[440,.08],[554,.08],[659,.08],[880,.4]]), dig:()=>{puff(.3,.12);setTimeout(()=>puff(.3,.12),160);setTimeout(()=>beep([[523,.1],[784,.25]]),340);} };
// 音楽：さんぽと同じオリジナル曲を、少し速くして太鼓を足したもの
const NOTE={C4:261.6,D4:293.7,F4:349.2,G4:392,A4:440,C5:523.3,D5:587.3,F5:698.5,C3:130.8,D3:146.8,F3:174.6,G3:196,A3:220};
const MEL="G4 A4 C5 A4 G4 F4 D4 F4 G4 - A4 C5 D5 - C5 - A4 G4 F4 G4 A4 C5 A4 G4 F4 - D4 - F4 - - 0 C5 D5 F5 D5 C5 A4 G4 A4 C5 - A4 G4 F4 - G4 - A4 C5 A4 G4 F4 D4 F4 G4 C4 - D4 F4 C4 - - 0".split(" ");
const BASS="C3 G3 F3 C3 D3 A3 F3 C3 C3 G3 F3 C3 D3 A3 C3 G3".split(" ");
const LV=[0,.25,.5,.9], LABEL=["♪OFF","♪小","♪中","♪大"], BGM={level:1,timer:null,next:0,step:0,out:null,duck:1};
try{ const v=localStorage.getItem("tango-bgm-level"); if(/^[0-3]$/.test(v||"")) BGM.level=+v; }catch(e){}
function tone(f,t,d,type,v){ const o=ac.createOscillator(),n=ac.createGain(); o.type=type; o.frequency.value=f; n.gain.setValueAtTime(0,t); n.gain.linearRampToValueAtTime(v,t+.01); n.gain.exponentialRampToValueAtTime(.0005,t+d); o.connect(n).connect(BGM.out); o.start(t); o.stop(t+d+.02); }
function tick(){ const e8=60/(S.boss?150:138)/2; if(BGM.next<ac.currentTime) BGM.next=ac.currentTime+.05;
  while(BGM.next<ac.currentTime+.25){ const i=BGM.step%64,n=MEL[i]; if(NOTE[n]){ let l=1; while(MEL[(i+l)%64]==="-")l++; tone(NOTE[n],BGM.next,e8*l*1.5,"triangle",.16*BGM.duck); tone(NOTE[n]*2,BGM.next,e8*l,"sine",.04*BGM.duck); }
    if(i%2===0) tone(NOTE[BASS[i/4|0]]*(i%4?1.5:1),BGM.next,e8*1.6,"triangle",.13*BGM.duck);
    if(i%4===0){ const o=ac.createOscillator(),q=ac.createGain(); o.frequency.setValueAtTime(130,BGM.next); o.frequency.exponentialRampToValueAtTime(48,BGM.next+.12); q.gain.setValueAtTime(.3*BGM.duck,BGM.next); q.gain.exponentialRampToValueAtTime(.001,BGM.next+.16); o.connect(q).connect(BGM.out); o.start(BGM.next); o.stop(BGM.next+.18); }
    BGM.next+=e8; BGM.step++; } }
function bgmOn(){ if(!BGM.level||BGM.timer) return; try{ ctx(); if(!BGM.out){ BGM.out=ac.createGain(); BGM.out.connect(ac.destination); } BGM.out.gain.value=LV[BGM.level]; BGM.next=ac.currentTime+.05; BGM.timer=setInterval(tick,60); }catch(e){} }
function bgmOff(){ clearInterval(BGM.timer); BGM.timer=null; }
function bgmLabel(){ $("bgmBtn").textContent=LABEL[BGM.level]; $("bgmBtn").setAttribute("aria-label","音楽の大きさ："+LABEL[BGM.level].slice(1)); }
$("bgmBtn").onclick=()=>{ BGM.level=(BGM.level+1)%4; try{localStorage.setItem("tango-bgm-level",BGM.level);}catch(e){} bgmLabel(); if(BGM.out) BGM.out.gain.value=LV[BGM.level]; BGM.level?bgmOn():bgmOff(); };
bgmLabel();

// ===== 絵の用意（白いふちを付けてシール風にする）=====
const IMG={};
const loadImg=src=>new Promise(r=>{ const i=new Image(); i.onload=()=>r(i); i.onerror=()=>r(null); i.src=src; });
const svgUrl=s=>"data:image/svg+xml;charset=utf-8,"+encodeURIComponent(s);
function sticker(im,scale){ const p=8,w=im.width*scale|0,h=im.height*scale|0,c=document.createElement("canvas"),m=document.createElement("canvas"); c.width=m.width=w+p*2; c.height=m.height=h+p*2;
  const a=m.getContext("2d"); a.drawImage(im,p,p,w,h); a.globalCompositeOperation="source-in"; a.fillStyle="#fff"; a.fillRect(0,0,c.width,c.height);
  const x=c.getContext("2d"); for(let i=0;i<16;i++) x.drawImage(m,Math.cos(i*Math.PI/8)*6,Math.sin(i*Math.PI/8)*6); x.drawImage(im,p,p,w,h); return c; }
async function prepare(){
  await Promise.all([...Object.keys(ART).map(async k=>{ const i=await loadImg(svgUrl(ART[k])); if(k==="town"||k==="far"){ const c=document.createElement("canvas"),q=k==="town"?.75:1; c.width=i.width*q; c.height=i.height*q; c.getContext("2d").drawImage(i,0,0,c.width,c.height); IMG[k]=c; } else IMG[k]=sticker(i,1); }),
    loadImg("img/tangoro.webp").then(i=>IMG.tangoro=i),loadImg("img/hochan.webp").then(i=>IMG.hochan=i)]);
}

// ===== 画面の大きさ（幅を390として計算する）=====
let U=1,H=700; const VW=390;
function fit(){ const r=box.getBoundingClientRect(),d=Math.min(2.5,devicePixelRatio||1); U=r.width/VW; H=r.height/U; cv.width=r.width*d; cv.height=r.height*d; g.setTransform(U*d,0,0,U*d,0,0); box.style.setProperty("--u",U+"px"); }
new ResizeObserver(fit).observe(box); fit();
const laneY=i=>H*(.545+.135*i), groundY=()=>H*.435, HERO={x:72,y:()=>H*.745};

// ===== 進みぐあい =====
const S={mode:"title",t:0,scroll:0,speed:0,foes:[],balls:[],bits:[],props:[],hearts:HEARTS,T:SLOW,combo:0,queue:[],miss:new Set(),seen:[],done:0,boss:null,hero:{throwT:9,hurtT:9,buried:0,cat:0},run:0,answer:null,day:0};
let timers=[]; const wait=s=>{ const run=S.run; return new Promise(r=>timers.push({at:S.t+s,f:()=>{ if(run===S.run) r(); }})); };
let hush=null;

function hearts(){ $("hearts").innerHTML=[...Array(HEARTS)].map((_,i)=>`<svg viewBox="0 0 24 24" class="${i<S.hearts?"":"off"}"><path d="M12 21C3 14 2 10 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 10 21 14 12 21z" fill="#e8453c" stroke="#1d1a2c" stroke-width="2.500"/></svg>`).join(""); $("hearts").setAttribute("aria-label","ハート"+S.hearts); }
function road(){ $("road").firstElementChild.style.width=100*S.done/S.total+"%"; $("cnt").textContent=`${S.done}/${S.total}問`; }
function ask(lead,q,cls=""){ $("ex").hidden=true; $("lead").textContent=lead; const e=$("q"); e.innerHTML=q; e.className="pop"+(e.textContent.length>13?" long":""); $("ask").className=cls; const h=$("ask").querySelector("img"); h.classList.remove("hop"); void h.offsetWidth; h.classList.add("hop"); }
function combo(s){ const c=$("combo"); c.textContent=s; c.classList.remove("on"); void c.offsetWidth; c.classList.add("on"); }

const KINDS=["boy","girl","tanuki","koma","daruma"];
function spawn(item){
  const others=POOL.filter(x=>x.id!==item.id&&x.w!==item.w&&x.ja!==item.ja), ex=(item.extra||[]).map(w=>({w})), wrong=shuffle([...shuffle(ex).slice(0,1),...shuffle(others).slice(0,ex.length?1:2)]), kinds=S.boss?["mini","mini","mini"]:shuffle(KINDS);
  $("foes").innerHTML=""; const off=shuffle([0,16,30]);
  S.foes=shuffle([item,...wrong]).map((o,i)=>{ const b=document.createElement("button"); b.innerHTML=`<span lang="en">${esc(o.w)}</span>`; if(o.w.length>12) b.className="w2"; else if(o.w.length>9) b.className="w1";
    const f={o,kind:kinds[i],lane:i,off:off[i]*.6,x:VW+110,born:S.t+i*.09,state:"come",st:0,b,ph:rnd(0,6)}; b.onclick=()=>pick(f); $("foes").append(b); return f; });
}
function pick(f){ if(S.answer&&S.mode==="play"&&f.state==="come"&&f.x<VW-30){ const a=S.answer; S.answer=null; a(f); } }
addEventListener("keydown",e=>{ if(S.mode==="play"&&/^[123]$/.test(e.key)&&S.foes[e.key-1]) pick(S.foes[e.key-1]); if(e.key==="Escape"&&S.mode==="play") pause(); });

function toss(x0,y0,x1,y1,r,arc,dur,hit){ S.balls.push({x0,y0,x1,y1,r,arc,dur,t:0,hit}); }
function burst(x,y,n,pw=1){ for(let i=0;i<n;i++) S.bits.push({x,y,vx:rnd(-150,150)*pw,vy:rnd(-230,40)*pw,r:rnd(3,9)*Math.sqrt(pw),t:0,life:rnd(.4,.8)}); }

// 例文：単語の声 → 例文の声。声が終わるか、タップしたら次へ
function exHtml(w){ return `<span lang="en">${w.ex.split(/\s+/).map(x=>`<b>${esc(x)}</b>`).join(" ")}</span><i>${esc(w.exja)}</i>`; }
async function example(w,min){
  $("ex").innerHTML=exHtml(w); $("ex").hidden=false; const run=S.run; let over=false; vWord(w);
  const src=srcE(w), b=await Promise.race([load(src),new Promise(r=>setTimeout(r,900))]); if(run!==S.run) return;
  const dur=b?b.duration:2.4; S.sing=null;
  wait(.75).then(()=>{ if(!over){ vEx(w); S.sing={t0:S.t,dur}; } });
  await new Promise(r=>{ wait(.5).then(()=>{ if(!over) $("skip").hidden=false; }); $("skip").onclick=()=>{ if(S.mode==="play") r(); }; /* リール用：合図があるまで例文を出しておく */ });
  over=true; S.sing=null; $("skip").hidden=true; try{vNow&&vNow.stop();}catch(e){}
}
// 歌った所まで色を変える。声より少し先に（雪の町さんぽと同じ計算。2026-12-21 本人「カラオケが遅い」）
function sing(){ if(!S.sing) return; const r=Math.min(1,(S.t-S.sing.t0+.28)/(S.sing.dur*.9)), bs=[...$("ex").querySelectorAll("b")], all=bs.reduce((n,x)=>n+x.textContent.length,0); let n=0; for(const x of bs){ x.classList.toggle("on",r>0&&n/all<r); n+=x.textContent.length; } }
async function round(item){
  spawn(item); ask(S.boss?"ボスの手下がかこんだ！どれだホー？":["だれに投げるホー？","どの子が持ってるホー？","ねらうのはだれホー？"][Math.random()*3|0],esc(item.ja));
  load(srcW(item)); load(srcE(item));
  S.start=S.t; const f=await new Promise(r=>S.answer=r); // f が null なら時間ぎれ
  const good=S.foes.find(x=>x.o===item), ok=f===good;
  // 記録：1回目で正解＝覚えた、まちがえた＝あやしい（雪の町さんぽと同じ）
  if(!S.logged.has(item.id)){ S.logged.add(item.id); post(ok?"/api/learned":"/api/shaky",{wordId:item.id}); }
  if(ok){
    S.combo++; S.hero.throwT=0; SE.throw(); await wait(.12);
    const big=clamp(10+S.combo*1.6,11,24), bx=S.boss?S.boss.x:good.x, by=S.boss?laneY(0)-90:laneY(good.lane)-52;
    await new Promise(r=>toss(HERO.x+44,HERO.y()-92,bx,by,big,46,.3,r));
    SE.hit(); good.b.className+=" gone"; burst(bx,by,S.boss?26:18,S.boss?1.5:1);
    if(S.boss){ S.boss.hp--; S.boss.hit=0; burst(good.x,laneY(good.lane)-40,10); }
    good.state=S.boss?"flee":"man"; good.st=S.t; S.foes.forEach(x=>{ if(x!==good){ x.state="flee"; x.st=S.t; x.b.className+=" gone"; } });
    ask(S.boss?"ボスに命中だホー！":"命中だホー！",`<span class="en" lang="en">${esc(item.w)}</span> ${esc(item.ja)}`,"ok");
    if(S.combo>1) combo(S.combo+"れんぞく！");
    S.T=Math.max(FAST,S.T*STEP); S.done++; road(); await example(item,2.8);
  } else {
    S.combo=0; S.miss.add(item.id); S.T=Math.min(SLOW,S.T*EASE);
    const by=f||good; S.foes.forEach(x=>{ x.state="stop"; x.b.className+=x===good?" good":" bad"; }); by.st=S.t; by.state="throw"; await wait(.22);
    await new Promise(r=>toss(by.x-34,laneY(by.lane)-70,HERO.x+4,HERO.y()-100,14,40,.32,r));
    SE.ouch(); S.hero.hurtT=0; burst(HERO.x+4,HERO.y()-100,20); S.hearts--; hearts();
    ask(f?"おしいホー！こたえは…":"時間ぎれホー！こたえは…",`<span class="en" lang="en">${esc(item.w)}</span> ${esc(item.ja)}`,"ng");
    await example(item,3.4); S.foes.forEach(x=>{ x.state="flee"; x.st=S.t; x.b.className+=" gone"; }); await wait(.45);
    if(S.hearts<=0) await dig();
  }
  S.foes=S.foes.filter(x=>x.state==="man"); $("foes").innerHTML=""; return ok;
}
async function dig(){ // ハートが0でも終わりにしない。えびし（三毛猫）がほり出してくれる
  S.hero.buried=.01; ask("たいへんだホー！","雪にうまった…","ng"); S.speed=0; await wait(1.1);
  S.hero.cat=.01; ask("えびしが来てくれた！","ほるニャ！ほるニャ！"); SE.dig(); await wait(.7); SE.dig(); burst(HERO.x,HERO.y()-40,14); await wait(.6); SE.dig(); burst(HERO.x,HERO.y()-60,22,1.3);
  S.hero.buried=0; S.hearts=HEARTS; hearts(); ask("ハートがもどったホー！","もう一回、行くでござる！","ok"); S.T=SLOW; await wait(1.3); S.hero.cat=0;
}
// えびしの応援：3回に1回くらい、まんなかあたりで来る（2026-12-22 本人「ゲームにもたまに出演」）。確かめるときは ?ebi=1
const CHEER=[["Good job!","よくやったニャ！"],["Nice throw!","いい球ニャ！"],["Keep going!","その調子ニャ！"]];
async function cheer(){ const [en,ja]=CHEER[Math.random()*CHEER.length|0]; S.hero.cat=.01; ask("えびしが応援に来た！",`<span class="en" lang="en">${en}</span> ${ja}`,"ok"); SE.dig(); await wait(2.4); S.hero.cat=0; }
async function play(words){
  if(MODE==="guest"){ count("guestgame"); if(RANGE&&!RANGE.free) count("guestpick"); }
  S.run++; timers=[]; $("skip").hidden=true; Object.assign(S,{mode:"play",foes:[],balls:[],bits:[],props:[],hearts:HEARTS,T:SLOW,combo:0,miss:new Set(),logged:new Set(),seen:words,done:0,boss:null,chest:null,stamp:null,answer:null,day:0,total:words.length}); Object.assign(S.hero,{buried:0,cat:0,hurtT:9,throwT:9,walk:0});
  $("title").hidden=$("result").hidden=$("pause").hidden=true; $("hud").hidden=false; $("foes").innerHTML=""; hearts(); road(); bgmOn();
  words.slice(0,4).forEach(w=>load(srcW(w)));
  ask("雪合戦だホー！","よーい…"); await wait(1.3);
  const nb=Math.min(BOSS,words.length), main=words.slice(0,-nb), last=words.slice(-nb);
  let again=[]; const ebi=-1; let k=0; for(const w of main){ if(k++===ebi) await cheer(); if(!await round(w)) again.push(w); }
  if(again.length){ ask("にがした単語がもどってきたホー！","リベンジでござる！"); await wait(1.0); while(again.length){ const w=again.shift(); if(!await round(w)) again.push(w); } }
  SE.boss(); S.boss={hp:nb,max:nb,x:VW+170,hit:9,dead:0}; ask("でっかいのが来たホー！！","大雪だるま登場！","ng"); await wait(2);
  const q=last.slice(); while(q.length){ const w=q.shift(); if(!await round(w)) q.push(w); }
  S.boss.dead=.01; bgmOff(); puff(.9,.6,700); for(let i=0;i<4;i++) burst(S.boss.x+rnd(-50,50),laneY(0)-rnd(30,150),20,1.8); SE.win(); ask("やったホー！！","大雪だるまをたおした！","ok"); await wait(1.5);
  S.boss=null; S.chest={x:VW+80,open:0}; ask("あれは…","宝箱でござる！","ok"); await wait(1.5); S.chest.open=1; SE.chest(); burst(S.chest.x,laneY(1)-60,16); 
  // 宝箱のスタンプ：たんごろう か ほーちゃん（毎回ランダム）。雪の町さんぽと同じ決め方
  const m=S.miss.size, tier=m===0?0:m<=Math.ceil(words.length/4)?1:2;
  S.stamp=[[["s-excellent","たんごろうの エクセレント"],["h-kyou","ほーちゃんの きょうも20ご"]],[["s-sugoi","たんごろうの すごい"],["h-arigato","ほーちゃんの ありがとホー"]],[["s-wakatta","たんごろうの わかったでござる"],["h-iko","ほーちゃんの ホー！いこう"]]][tier][Math.random()*2|0];
  post("/api/game-play",{game:"yukigassen",total:words.length,correct:words.length-m,stamp:S.stamp[0]}); count(MODE==="sns"?"gamedone":MODE==="guest"?"guestdone":"");
  await wait(.5); $("prize").innerHTML=`<img src="${STAMP}${S.stamp[0]}.webp" alt="${S.stamp[1]}のスタンプ">`; $("prize").hidden=false; ask("宝箱をあけた！",S.stamp[1]+"を手に入れた！","ok"); await wait(2.4); $("prize").hidden=true; S.chest=null; result();
}
function pause(){ if(S.mode!=="play") return; S.mode="pause"; $("pause").hidden=false; bgmOff(); $("goBtn").focus({preventScroll:true}); }
$("quitBtn").onclick=pause; $("goBtn").onclick=()=>{ $("pause").hidden=true; S.mode="play"; bgmOn(); };
// やめる：さんぽと同じで、ここまでの記録を出す。宝箱をもう開けたあとなら、ふつうの終わりの画面
$("endBtn").onclick=()=>{ const won=!!S.stamp; $("skip").hidden=$("prize").hidden=true; S.run++; timers=[]; S.sing=null; try{vNow&&vNow.stop();}catch(e){} Object.assign(S,{foes:[],balls:[],boss:null,chest:null,answer:null,day:0}); $("foes").innerHTML=""; $("pause").hidden=true;
  if(!won&&S.logged.size) post("/api/game-play",{game:"yukigassen",total:S.logged.size,correct:S.logged.size-S.miss.size}); result(!won); };
document.addEventListener("visibilitychange",()=>{ if(document.hidden) pause(); });

// 終わりの画面のいちばん上のボタン（雪の町さんぽ・/try と同じ案内）
const LEAD={
  app:()=>`<p><span class=ph>スタンプは、</span><span class=ph>今日のカレンダーに</span><span class=ph>押したでござる。</span></p><a class="big pop" id="lead1" href="/app">カレンダーを見る ▶</a>`,
  guest:()=>`<a class="big pop" id="lead1" href="/api/auth/line/start"><span class=ph>LINE登録して、</span><span class=ph>続きを遊ぶ ▶</span><small>毎日ちがう20語・${RANGE&&!RANGE.free?"2週間無料":"ずっと無料"}</small></a><p class="noline">おうちの人のLINEでもOK<br>LINEがない人は<br><a href="mailto:info@tangoro-eitango.com">info@tangoro-eitango.com</a> へ</p>`,
  sns:()=>`<a class="big pop" id="lead1" href="/app?try=1"><span class=ph>自分の学年の</span><span class=ph>単語でも遊ぶ ▶</span><small>アプリなら、ゲームも選べる</small></a><p>また来週！次は ${NEXT}、<br>ちがうゲームで待ってるでござる。</p>`,
};
function result(part=false){
  S.mode="result"; $("hud").hidden=true; const m=S.miss.size, st=part?"":S.stamp[0], rec=MODE==="app"||MODE==="demo"; // 登録前は記録が残らないので、言い方を変える
  const spk=`<svg class="spk" viewBox="0 0 24 24" fill="none" stroke="#26346b" stroke-width="2.500" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="#26346b"/><path d="M16.500 9q2.500 3 0 6M19 6.500q5 5.500 0 11"/></svg>`;
  const row=w=>`<button data-id="${w.id}">${spk}<b lang="en">${esc(w.w)}</b>${esc(w.ja)}<i lang="en">${esc(w.ex)}</i></button>`, bad=S.seen.filter(w=>S.miss.has(w.id)), good=S.seen.filter(w=>S.logged.has(w.id)&&!S.miss.has(w.id)), none=!bad.length&&!good.length;
  const lead=LEAD[MODE]&&!(part&&MODE==="app")?LEAD[MODE]():"";
  $("result").innerHTML=`<h2 class="pop">${part?"ここまでの記録":"雪合戦、大勝利！"}</h2>${part?"":`<img src="${STAMP}${st}.webp" alt="${S.stamp[1]}のスタンプ">`}<p>${none?"まだ1問も答えていないでござる。<br>また遊びに来てね。":`${rec?"覚えた":"1回で正解"} <b>${good.length}</b>語 ／ ${rec?"あやしい":"もう一度"} <b>${m}</b>語${m?rec?"<br><span class=ph>あやしい単語は、</span><span class=ph>また出てくるでござる。</span>":"":"<br><span class=ph>まちがいゼロ！</span><span class=ph>すばらしいでござる！</span>"}`}</p>
  ${lead}<div id="btns"><button class="${lead?"sub":"big pop"}" id="again">${part?"はじめから":"もう一回"}</button>${m&&MODE!=="sns"?`<button class="sub" id="revenge">${rec?"あやしい":"まちがえた"}${m}語だけ</button>`:""}${MODE==="app"||MODE==="guest"?`<a class="sub" href="/app?try=1">えらぶ画面へ</a>`:""}</div>
  <div id="list">${bad.length?`<h3>${rec?"あやしい単語":"もう一度見ておきたい単語"}</h3>${bad.map(row).join("")}`:""}${good.length?`<h3 class="ok">${rec?"覚えた単語":"1回で正解した単語"}</h3>${good.map(row).join("")}`:""}</div>`;
  $("result").hidden=false; $("result").scrollTop=0;
  $("again").onclick=()=>play(newWords()); if($("revenge")) $("revenge").onclick=()=>play(shuffle(bad));
  if($("lead1")) $("lead1").onclick=()=>{ if(MODE==="app"){ try{sessionStorage.setItem("tango-from","me");}catch(e){} } else count(MODE==="sns"?"gameapp":"guestline"); };
  $("list").onclick=e=>{ const b=e.target.closest("button"); if(!b) return; const w=S.seen.find(x=>x.id==b.dataset.id); vWord(w); clearTimeout(hush); hush=setTimeout(()=>vEx(w),1300); };
}

// ===== 動かす =====
function update(dt){
  S.t+=dt; const due=timers.filter(x=>x.at<=S.t); timers=timers.filter(x=>x.at>S.t); due.forEach(x=>x.f());
  const want=S.hero.buried||S.chest?.open?0:S.answer||!S.foes.some(f=>f.state==="stop"||f.state==="throw")?64+(SLOW-S.T)*8:0; S.speed+=(want-S.speed)*Math.min(1,dt*5); const mv=S.speed*dt; S.scroll+=mv; S.hero.walk+=mv;
  S.hero.throwT+=dt; S.hero.hurtT+=dt; if(S.hero.buried) S.hero.buried=Math.min(1,S.hero.buried+dt*3); if(S.hero.cat) S.hero.cat=Math.min(1,S.hero.cat+dt*3);
  S.day+=((0)-S.day)*Math.min(1,dt*.8);
  for(const f of S.foes){ const a=S.t-f.born;
    if(f.state==="come"){ const e=1-(1-clamp(a/.65,0,1))**3, p=clamp((a-.65)/S.T,0,1); f.x=lerp(VW+110,lerp(272,205,p)+f.off,e); }
    else if(f.state==="flee") f.x+=dt*(200+(S.t-f.st)*500); else if(f.state==="man") f.x-=mv; }
  if(S.answer&&S.t-S.start>S.T+.8){ const a=S.answer; S.answer=null; a(null); }
  if(S.boss){ S.boss.x+=(292-S.boss.x)*Math.min(1,dt*2.2); S.boss.hit+=dt; if(S.boss.dead) S.boss.dead+=dt; }
  if(S.chest) S.chest.x+=(236-S.chest.x)*Math.min(1,dt*2.5);
  for(const b of S.balls){ b.t+=dt/b.dur; if(b.t>=1&&!b.end){ b.end=1; b.hit(); } } S.balls=S.balls.filter(b=>!b.end);
  for(const p of S.bits){ p.t+=dt; p.x+=p.vx*dt; p.y+=p.vy*dt; p.vy+=620*dt; } S.bits=S.bits.filter(p=>p.t<p.life);
}
const FLAKES=[...Array(46)].map(()=>({x:rnd(0,390),y:rnd(0,1),r:rnd(1.4,4),v:rnd(26,62),p:rnd(0,6)}));
const DRIFT=[...Array(16)].map((_,i)=>({x:i*62+rnd(0,40),y:rnd(.06,.98),w:rnd(26,64)})), STONE=[...Array(22)].map((_,i)=>({x:i*46+rnd(-5,5),y:i%2?.3:.42,w:rnd(34,42)}));
const mix=(a,b,t)=>`rgb(${a.map((v,i)=>Math.round(lerp(v,b[i],t)))})`;
function strip(im,w,h,y,s){ let x=-(s%w); while(x<VW){ g.drawImage(im,x,y,w,h); x+=w; } }
function shadow(x,y,w){ g.fillStyle="rgba(60,90,140,.22)"; g.beginPath(); g.ellipse(x,y,w,w*.2,0,0,7); g.fill(); }
function sprite(im,x,y,h,rot=0,sx=1,sy=1){ const w=h*im.width/im.height; g.save(); g.translate(x,y); g.rotate(rot); g.scale(sx,sy); g.drawImage(im,-w/2,-h,w,h); g.restore(); }
function snowball(x,y,r){ g.fillStyle="#fff"; g.strokeStyle="#1d1a2c"; g.lineWidth=3; g.beginPath(); g.arc(x,y,r,0,7); g.fill(); g.stroke(); g.strokeStyle="#b9d3ea"; g.beginPath(); g.arc(x,y,r*.62,.4,1.7); g.stroke(); }
function hero(){ const h=S.hero,y=HERO.y(),ph=h.walk/11,going=S.speed>8, hop=going?Math.abs(Math.sin(ph))*7:0, sq=going?1-.035*Math.cos(ph*2):1+.012*Math.sin(S.t*3);
  const hurt=h.hurtT<.6, sh=hurt?Math.sin(h.hurtT*50)*5*(1-h.hurtT/.6):0, th=h.throwT<.4?Math.sin(h.throwT/.4*Math.PI):0, sink=h.buried*70;
  shadow(HERO.x,y,46); g.save(); if(h.buried){ g.beginPath(); g.rect(0,0,VW,y+4); g.clip(); }
  const rot=(going?Math.sin(ph)*.05:0)+th*.13-(hurt?.12:0);
  sprite(IMG.tangoro,HERO.x+sh+th*8,y-hop+sink+2,164,rot,1/sq,sq);
  if(h.throwT<.4){ const a=lerp(-2.3,.35,clamp(h.throwT/.2,0,1)); g.save(); g.translate(HERO.x+26+th*10,y-hop-62); g.rotate(a); g.lineWidth=3; g.strokeStyle="#1d1a2c"; g.fillStyle="#26346b"; g.beginPath(); g.moveTo(-5,-9); g.quadraticCurveTo(20,-17,34,-15); g.lineTo(36,13); g.quadraticCurveTo(16,14,-5,9); g.closePath(); g.fill(); g.stroke(); g.fillStyle="#f6c93a"; g.beginPath(); g.arc(40,-1,10,0,7); g.fill(); g.stroke(); if(h.throwT<.12) snowball(48,-10,11); g.restore(); }
  if(h.hurtT<2.4&&!h.buried){ g.globalAlpha=clamp(2.4-h.hurtT,0,1); g.fillStyle="#fff"; g.strokeStyle="#1d1a2c"; g.lineWidth=3; g.beginPath(); g.moveTo(HERO.x-30,y-137); g.bezierCurveTo(HERO.x-34,y-165,HERO.x+34,y-169,HERO.x+34,y-137); g.quadraticCurveTo(HERO.x+24,y-123,HERO.x+14,y-135); g.quadraticCurveTo(HERO.x+2,y-117,HERO.x-9,y-135); g.quadraticCurveTo(HERO.x-20,y-121,HERO.x-30,y-137); g.fill(); g.stroke(); g.globalAlpha=1; }
  g.restore();
  if(h.buried){ const k=h.buried; g.fillStyle="#fff"; g.strokeStyle="#1d1a2c"; g.lineWidth=3.5; g.beginPath(); g.moveTo(HERO.x-72,y+8); g.bezierCurveTo(HERO.x-70,y-60*k,HERO.x-30,y-66*k,HERO.x-14,y-60*k); g.bezierCurveTo(HERO.x+20,y-84*k,HERO.x+70,y-50*k,HERO.x+76,y+8); g.closePath(); g.fill(); g.stroke(); }
  if(h.cat) sprite(IMG.cat,HERO.x+lerp(190,92,h.cat),y+10-(h.buried?Math.abs(Math.sin(S.t*14))*8:0),92,h.buried?Math.sin(S.t*14)*.1:0);
}
function draw(){
  const gy=groundY(),n=S.day, e=clamp(n/.6,0,1), nt=clamp((n-.6)/.4,0,1);
  const sky=g.createLinearGradient(0,0,0,gy); const c=(a,b,d)=>{ const m=a.map((v,i)=>lerp(v,b[i],e)); return mix(m,d,nt); };
  sky.addColorStop(0,c([168,210,238],[126,150,214],[36,44,96])); sky.addColorStop(1,c([240,246,246],[255,206,160],[120,116,176])); g.fillStyle=sky; g.fillRect(0,0,VW,gy+4);
  if(nt>.02){ g.globalAlpha=nt; g.fillStyle="#fff3c4"; g.beginPath(); g.arc(330,gy-230,20,0,7); g.fill(); g.globalAlpha=1; }
  strip(IMG.far,700,119,gy-150,S.scroll*.25); strip(IMG.town,1100,227,gy-219,S.scroll*.75);
  const gr=g.createLinearGradient(0,gy,0,H); gr.addColorStop(0,"#e3eef8"); gr.addColorStop(.25,"#fff"); gr.addColorStop(1,"#e6f0fa"); g.fillStyle=gr; g.fillRect(0,gy,VW,H-gy);
  const gh=H-gy; for(const s of STONE){ const x=((s.x-S.scroll)%1012+1012)%1012-60; if(x>VW) continue; g.fillStyle="#c9c5bf"; g.strokeStyle="#9a958f"; g.lineWidth=2; g.beginPath(); g.ellipse(x,gy+gh*s.y,s.w*.5,9,0,0,7); g.fill(); g.stroke(); g.fillStyle="#fff"; g.beginPath(); g.ellipse(x-4,gy+gh*s.y-5,s.w*.32,4,0,0,7); g.fill(); }
  g.fillStyle="#cfe0f0"; for(const s of DRIFT){ const x=((s.x-S.scroll)%1000+1000)%1000-70; if(x<VW+60){ g.beginPath(); g.ellipse(x,gy+gh*s.y,s.w*.5,3.5+s.y*2,0,0,7); g.fill(); } }
  if(e>0){ g.globalCompositeOperation="multiply"; g.fillStyle=mix([255,Math.round(lerp(255,226,e)),Math.round(lerp(255,206,e))],[128,136,200],nt); g.fillRect(0,gy-235,VW,H); g.globalCompositeOperation="source-over"; }
  if(nt>0){ g.globalCompositeOperation="lighter"; for(const lx of [137,460,1068,1418]){ const x=((lx*1100/1500-S.scroll*.75)%1100+1100)%1100, y=gy-60; if(x>VW+60&&x<1040) continue; const X=x>1000?x-1100:x, q=g.createRadialGradient(X,y,2,X,y,52); q.addColorStop(0,`rgba(255,200,110,${.85*nt})`); q.addColorStop(1,"rgba(255,170,80,0)"); g.fillStyle=q; g.fillRect(X-52,y-52,104,104); } g.globalCompositeOperation="source-over"; }
  if(S.boss){ const b=S.boss,y=laneY(0)+6; if(b.dead<.12){ const j=b.hit<.5?Math.sin(b.hit*46)*8*(1-b.hit*2):0, k=.82+.18*b.hp/b.max; shadow(b.x,y,84); sprite(IMG.boss,b.x+j,y,206*k,Math.sin(S.t*1.8)*.025,1,1+Math.sin(S.t*3.6)*.012); } }
  if(S.chest){ const y=laneY(1); shadow(S.chest.x,y,56); sprite(S.chest.open?IMG.chestOpen:IMG.chest,S.chest.x,y,96,S.chest.open?0:Math.sin(S.t*18)*.03); }
  let drawn=false; for(const f of S.foes){ const y=laneY(f.lane); if(!drawn&&y>HERO.y()){ hero(); drawn=true; }
    const a=S.t*(f.state==="flee"?20:8)+f.ph, move=f.state==="come"||f.state==="flee"; if(f.state!=="man"||f.x>HERO.x+45) shadow(f.x,y,34);
    if(f.state==="man"){ const k=clamp((f.x-HERO.x-34)/36,0,1); if(k) sprite(IMG.man,f.x,y,96*k*Math.min(1,.6+(S.t-f.st)*3)); } else sprite(IMG[f.kind],f.x+(f.state==="throw"?-10*Math.sin(clamp((S.t-f.st)/.3,0,1)*Math.PI):0),y-(move?Math.abs(Math.sin(a))*5:0),98,(move?Math.sin(a)*.05:0)-(f.state==="throw"?.14:0),f.state==="flee"?-1:1);
    f.b.style.transform=`translate(${(f.x-68)*U}px,${(y-90)*U}px)`; }
  if(!drawn) hero();
  for(const b of S.balls){ const x=lerp(b.x0,b.x1,b.t),y=lerp(b.y0,b.y1,b.t)-Math.sin(b.t*Math.PI)*b.arc; snowball(x,y,b.r); }
  for(const p of S.bits){ g.globalAlpha=1-p.t/p.life; g.fillStyle="#fff"; g.strokeStyle="#8fb2d3"; g.lineWidth=1.500; g.beginPath(); g.arc(p.x,p.y,p.r,0,7); g.fill(); g.stroke(); } g.globalAlpha=1;
  if(!calm){ g.fillStyle="rgba(255,255,255,.92)"; for(const f of FLAKES){ const y=(f.y*H+S.t*f.v)%(H+10)-5, x=((f.x+Math.sin(S.t+f.p)*12-S.scroll*.4)%400+400)%400-5; g.beginPath(); g.arc(x,y,f.r,0,7); g.fill(); } }
}
let last=0; function loop(now){ const dt=Math.min(.05,(now-last)/1000||0); last=now; if(S.mode==="play"){ update(dt); draw(); sing(); } requestAnimationFrame(loop); }
Promise.all([prepare(),loadWords()]).then(([,what])=>{ $("what").innerHTML=what; labels();
  if(MODE==="app"||MODE==="guest"){ $("back").innerHTML=`<a href="/app?try=1">えらぶ画面にもどる</a>`; $("back").hidden=false; } if(MODE==="sns"){ $("back").innerHTML=`<a href="/app?try=1">自分の学年の単語で遊ぶ ▶</a>`; $("back").hidden=false; $("back").firstElementChild.onclick=()=>count("gameapp"); } const c=new Image(); c.src=svgUrl(ART.chest); c.alt=""; c.style.cssText="width:100%;display:block"; $("road").lastElementChild.append(c); draw(); $("startBtn").disabled=false; $("startBtn").textContent="はじめる"; requestAnimationFrame(loop); })
.catch(e=>{ $("startBtn").hidden=true; $("what").textContent=e.href?e.message:"読みこめなかったでござる。少し待って、開き直してほしいでござる。"; $("back").innerHTML=`<a href="${e.href||"/app"}">${e.label||"アプリにもどる"}</a>`; $("back").hidden=false; });
// 遊んでいる間もいつでも行ける案内（さんぽと同じ。登録前＝LINE登録、インスタから＝自分の学年の単語）
const GO={guest:["LINE登録 ▶","/api/auth/line/start","guestline"],sns:["自分の学年の単語で遊ぶ ▶","/app?try=1","gameapp"]};
function labels(){ $("rg").textContent=$("badge").textContent=BADGE; $("badge").hidden=!BADGE; $("rg").hidden=!BADGE||MODE==="sns"; // インスタからは「○/7問」だけで足りる
  const v=GO[MODE]; $("go").hidden=!v; if(v){ $("go").textContent=v[0]; $("go").href=v[1]; $("go").onclick=()=>count(v[2]); } }
$("startBtn").onclick=()=>{ ctx(); play(newWords()); };
window.GAME={S,pick,update,draw}; // 動作確認用
}
