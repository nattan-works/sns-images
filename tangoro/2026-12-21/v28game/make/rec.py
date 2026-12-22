import asyncio,sys,os,shutil,json
from playwright.async_api import async_playwright
ONLY=[float(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else None
OUT="frames"; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
INIT="""(()=>{let sd=+(new URLSearchParams(location.search).get('sd')||7);Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
let cb=null;window.requestAnimationFrame=f=>{cb=f;return 1};window.__now=1000;window.__step=()=>{const f=cb;cb=null;window.__now+=1000/30;f&&f(window.__now);
 for(const a of document.getAnimations()){a.pause();a.currentTime=(a.currentTime||0)+1000/30}}})();"""
T=dict(q=1.0,hit=4.0,rec=6.55,ans=8.0,end=9.1,dur=12.1)
OV="""(t,T)=>{const o=document.getElementById('ov');let h='';const pop=u=>u<.16?.6+.5*u/.16:u<.28?1.1-.1*(u-.16)/.12:1;
 if(t<T.rec){const s=1+.045*Math.max(0,1-Math.abs(t-.38)/.16);h+=`<div id=hook style="transform:scale(${s})"><div class=a>ゲームしてたら</div><div class=b>いつのまにか覚えてた！</div></div>`}
 if(t>=T.q+.05&&t<T.hit){const u=t-T.q,n=3-Math.floor(u),f=u%1;h+=`<div id=cd style="--p:${(1-f)*360}deg"><i>${n}</i></div>`}
 if(t>=T.rec&&t<T.end){const a=t>=T.ans,c=a?'plan':'p   ',s=pop(a?t-T.ans:t-T.rec);
  h+=`<div class=card style="top:92px;transform:scale(${s});${a?'background:#fff1b0':''}"><div style="font-size:${a?33:25}px;color:#d8382f">${a?'ほら、覚えてた！':'今の、もう言えるホー？'}</div><div style="font-size:36px;margin-top:4px">${a?'計画 ＝ plan':'「計画」は？'}</div><div class=cells>${[...c].map((x,i)=>`<i class="${a&&i?'f':''}">${x.trim()}</i>`).join('')}</div></div>`}
 if(t>=T.end){const s=pop(t-T.end);h+=`<div class=card style="top:84px;transform:scale(${s})"><div style="font-size:21px;color:#d8382f">続かない人は、ゲームで。</div><div style="font-size:27px;line-height:1.3;margin-top:5px">登録なしで<br>今すぐ遊べる 🎮</div><div style="font-size:18px;margin:8px auto 0;background:#ffd24a;border:3px solid #1d1a2c;border-radius:99px;padding:5px 0;width:270px">プロフィールのリンクから</div><div style="font:800 16.5px 'M PLUS Rounded 1c','Noto Color Emoji';margin-top:9px;color:#26346b">わからなかったら保存 📌 見返すホー</div></div>`}
 o.innerHTML=h;document.getElementById('ask').style.visibility=t>=T.rec?'hidden':'visible';}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
    pg=await (await b.new_context(viewport={'width':360,'height':640},device_scale_factor=3)).new_page()
    pg.on('pageerror',lambda e:print('ERR',e)); await pg.add_init_script(INIT)
    await pg.goto('http://localhost:8899/yukigassen/?sns=1&preview=1&ebi=99&sd='+os.environ.get('SD','7'))
    await pg.wait_for_function("!document.getElementById('startBtn').disabled"); await pg.evaluate("document.fonts.load('20px \\'Mochiy Pop One\\'','あ計A')"); await pg.wait_for_timeout(500)
    await pg.click('#startBtn'); await pg.wait_for_timeout(300)
    step=lambda:pg.evaluate("async()=>{__step();await new Promise(r=>setTimeout(r,4))}")
    click=lambda w:pg.evaluate("w=>{const b=[...document.querySelectorAll('#foes button')].find(b=>b.textContent.trim()===w);if(b)b.click();return !!b}",w)
    for i in range(140): # 1語目の子が近づくまで進める
      await step()
    print('1',await click('quickly'))
    for i in range(3): await step()
    N=int(T['dur']*30); fired=set(); ev={}
    for i in range(N):
      t=i/30
      if t>=T['q']-.10 and 'a' not in fired: fired.add('a'); await pg.evaluate("document.getElementById('skip').onclick()")
      if t>=T['hit'] and 'b' not in fired: fired.add('b'); print('2',await click('plan'))
      if t>=T['rec'] and 'c' not in fired: fired.add('c'); await pg.evaluate("document.getElementById('skip').onclick()"); 
      if t>=T['ans']+.1 and 'd' not in fired: fired.add('d')
      await step()
      await pg.evaluate("t=>{const a=document.getElementById('ask'),q=document.getElementById('q');if(t>.8&&!a.className&&q.textContent==='計画'){document.getElementById('lead').textContent='中1英単語｜3秒クイズ';q.innerHTML='「計画」<u>は英語で？</u>'}}",t)
      await pg.evaluate(f"([t,T])=>({OV})(t,T)",[t,T])
      st=await pg.evaluate("[document.getElementById('ask').className,document.getElementById('q').textContent,document.querySelectorAll('#ex b.on').length]")
      k=json.dumps(st,ensure_ascii=False)
      if ev.get('l')!=k: ev['l']=k; print(round(t,2),k)
      if ONLY is None or any(abs(t-x)<.017 for x in ONLY): await pg.screenshot(path=f"{OUT}/{i:04d}.jpg",type='jpeg',quality=93)
    await b.close()
asyncio.run(main())
