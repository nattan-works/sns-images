"""1/1 えびし「envelope（お年玉袋）」の動画（約10秒）。先に「英語で言える？」と聞き、答えのあとに開ける。英単語カードの裏が、本物のお年玉（2026-12-30 本人の案）。アプリの「えびしの部屋」を1コマずつ録る。新しい絵の生成はなし
使い方: python3 rec.py <tangorou-web/app/public> <fontsourceのnode_modules> <出力フォルダ> [コマ番号,…]（番号を書くと、その静止画だけ）"""
import math,asyncio,threading,functools,sys,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.async_api import async_playwright as P
PUB,FT,OUT=sys.argv[1:4]; YT="yt" in sys.argv; NUM=[a for a in sys.argv[4:] if a!="yt"]; ONLY=[int(x) for x in NUM[0].split(",")] if NUM else None
class H(SimpleHTTPRequestHandler):
  def log_message(self,*a): pass
s=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=PUB)); threading.Thread(target=s.serve_forever,daemon=True).start(); A=f"http://127.0.0.1:{s.server_port}"
F=FT+"/@fontsource/zen-maru-gothic/"; FPS=30; HB=294; N,MD=(342,330) if YT else (354,342)   # 話の中のコマ番号。HB＝ほーちゃんの一言。MD＝最初の画面に戻るコマ。3・2・1 は1つ0.75秒（指示書の決まり）
H1,H2=24,8   # えびしの声の分だけ画面をのばすコマ数（最初の問い／お年玉、あったにゃ！）。全部で インスタ・X・Threads 12.9秒、YouTube 12.5秒
def LF(w): return min(w,45) if w<45+H1 else min(w-H1,245) if w<245+H1+H2 else w-H1-H2
CSS="""
body{background:#fff0d0;overflow:hidden}main{max-width:none;padding:0}.top,.under,.tabs,#have,#shop,#back,.demo{display:none!important}
.stage{position:fixed!important;left:0;top:205px;width:540px;height:660px;aspect-ratio:auto!important;border:0!important;border-radius:0!important;overflow:visible!important}
.stage svg.bg{overflow:visible}#shita{position:fixed;left:0;top:863px;width:540px;height:110px;background:repeating-linear-gradient(#bccb74 0 27px,#a3b45c 27px 30px)}
#ue{position:fixed;left:0;top:0;width:540px;height:207px;background:#fff0d0;z-index:40}#sen{position:fixed;left:227px;top:862px;width:9px;height:110px;background:#5e7a42;transform:skewX(-8.1deg);transform-origin:50% 0}
#say{top:55%!important;left:77%!important;font-size:24px;line-height:1.25;padding:5px 13px!important;z-index:49!important;border-radius:16px!important}#say em{font-size:19px!important}#say::before{content:'';position:absolute;left:-13px;bottom:12px;border:8px solid transparent;border-right:14px solid #3a1a12;border-left:0}#say::after{content:'';position:absolute;left:-7px;bottom:15px;border:5px solid transparent;border-right:9px solid #fff;border-left:0}
#moji u{text-decoration:none}#cd{position:fixed;left:276px;top:352px;width:190px;height:112px;border:5px solid #3a1a12;border-radius:16px;background:#fffdf5;z-index:51;display:grid;place-content:center;text-align:center;font:900 23px/1.25 'Zen Maru Gothic';color:#3a1a12;transform-origin:50% 100%;box-shadow:0 5px 0 #3a1a1233}#cd b{font-size:35px;color:#c93a2c;display:block}#cd:empty{display:none}#cd.u{padding:0;overflow:hidden;display:block;background:#f6e6c3}.kira{position:fixed;z-index:52;font-size:44px;color:#ffd93b;-webkit-text-stroke:3px #3a1a12;paint-order:stroke fill;font-family:'Zen Maru Gothic';font-weight:900}body.hk #ana b.x{display:none}body.hk #cd{left:125px;width:280px;height:148px;top:318px;font-size:32px}body.hk #cd b{font-size:55px}body.hk #kz{left:382px;top:352px;width:66px;height:66px;font-size:42px}#fuda{position:fixed;left:50%;top:136px;transform:translateX(-50%);background:#1d1210;color:#fff;font:900 20px/1 'Zen Maru Gothic';border-radius:20px;padding:5px 17px 7px;z-index:51;white-space:nowrap}#ho{position:fixed;left:62px;top:306px;background:#ffe45c;border:4px solid #3a1a12;border-radius:18px;padding:7px 15px 9px;font:900 24px/1.25 'Zen Maru Gothic';color:#3a1a12;text-align:center;z-index:52;white-space:nowrap}#ho::after{content:'';position:absolute;right:26px;bottom:-15px;border:8px solid transparent;border-top:9px solid #3a1a12}#ho:empty{display:none}#moji{position:fixed;left:0;right:0;top:170px;text-align:center;z-index:50;font:900 47px/1.28 "Zen Maru Gothic";color:#fff;text-shadow:7.5px 0.0px 0 #1d1210,7.4px 1.5px 0 #1d1210,6.9px 2.9px 0 #1d1210,6.2px 4.2px 0 #1d1210,5.3px 5.3px 0 #1d1210,4.2px 6.2px 0 #1d1210,2.9px 6.9px 0 #1d1210,1.5px 7.4px 0 #1d1210,0.0px 7.5px 0 #1d1210,-1.5px 7.4px 0 #1d1210,-2.9px 6.9px 0 #1d1210,-4.2px 6.2px 0 #1d1210,-5.3px 5.3px 0 #1d1210,-6.2px 4.2px 0 #1d1210,-6.9px 2.9px 0 #1d1210,-7.4px 1.5px 0 #1d1210,-7.5px 0.0px 0 #1d1210,-7.4px -1.5px 0 #1d1210,-6.9px -2.9px 0 #1d1210,-6.2px -4.2px 0 #1d1210,-5.3px -5.3px 0 #1d1210,-4.2px -6.2px 0 #1d1210,-2.9px -6.9px 0 #1d1210,-1.5px -7.4px 0 #1d1210,-0.0px -7.5px 0 #1d1210,1.5px -7.4px 0 #1d1210,2.9px -6.9px 0 #1d1210,4.2px -6.2px 0 #1d1210,5.3px -5.3px 0 #1d1210,6.2px -4.2px 0 #1d1210,6.9px -2.9px 0 #1d1210,7.4px -1.5px 0 #1d1210;letter-spacing:.01em}
#moji i{font-style:normal;color:#ffd93b}#moji .en{font-size:92px;line-height:.92;margin-top:-22px;letter-spacing:.03em}#moji .ko{font-size:39px;line-height:1.4}#kz{position:fixed;left:241px;top:449px;width:56px;height:56px;border-radius:50%;border:5px solid #3a1a12;background:#ffcf45;display:grid;place-items:center;font:900 36px/1 'Zen Maru Gothic';color:#c93a2c;z-index:50;padding-bottom:5px}#kz:empty{display:none}
#moji .ms{display:flex;justify-content:center;gap:5px;margin-top:9px;text-shadow:none}#moji .ms b{width:46px;height:54px;border:4px solid #3a1a12;border-radius:12px;background:#fff;color:#3a1a12;display:grid;place-items:center;font-size:37px;line-height:1;padding-bottom:6px}
#ana{position:fixed;left:0;right:0;top:396px;display:flex;justify-content:center;gap:46px;z-index:50}#ana:empty{display:none}
#ana b{width:164px;height:164px;border:5px solid #3a1a12;border-radius:20px;background:#fff6e2;overflow:hidden;position:relative}#ana b.on{background:#ffe27a}#ana b.no{visibility:hidden}
#ana svg{position:absolute;left:7px;top:4px;width:134px}#ana b.x::after{content:'';position:absolute;left:14px;right:14px;top:50px;height:13px;border-radius:9px;background:#d8342c;border:3px solid #fff;transform:rotate(-32deg) scaleX(var(--x,1))}#ana span{position:absolute;left:0;right:0;bottom:0;height:48px;background:#fff;border-top:4px solid #3a1a12;display:grid;place-items:center;font:900 27px/1 "Zen Maru Gothic";color:#c93a2c;padding-bottom:4px}
"""
HTML={"q":"<div style='font-size:50px;line-height:1.22'><i>お年玉袋</i>って、</div><div style='font-size:50px;line-height:1.2'>英語で言える？</div>","h":"<div style='font-size:38px;line-height:1.3'><i>お年玉袋</i>、英語で？</div><div class='ms'><b>e</b><b></b><b></b><b></b><b></b><b></b><b></b><b>e</b></div>","a":"<div class='en' style='margin-top:-8px;font-size:84px'><i>envelope</i></div><div class='ko'>封筒（お年玉袋も）</div>","o":"<div style='font-size:50px;line-height:1.22'>じゃあ、</div><div style='font-size:50px;line-height:1.2'>開けるにゃ！</div>","e":"<div style='font-size:62px;line-height:1.5;margin-top:4px'>あれ？</div>","y":"<div style='font-size:50px;line-height:1.22'><i>お年玉</i>、</div><div style='font-size:50px;line-height:1.2'>あったにゃ！</div>","r":"<div style='font-size:36px;line-height:1.18'><u>There's</u> <u>some</u> <u>money</u></div><div style='font-size:36px;line-height:1.18'><u>in</u> <u>the</u> <u>envelope.</u></div><div style='font-size:25px;line-height:1.3;margin-top:12px;text-shadow:none'><span style='background:#1d1210;border-radius:20px;padding:2px 16px 4px'>封筒に、お金が入ってるにゃ！</span></div>"}
HO='もう1回<br>見てね！' if YT else '保存して、<br>見返すホー！'
WT=[0,.28,.45,.80,.92,1.0]   # 例文の声（env.ogg）の、単語ごとの始まり
K="stroke='#3a1a12' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"
BAG=f"<svg viewBox='0 0 140 116'><g {K}><path d='M52 36Q18 58 22 92q3 18 48 18t48-18q4-34-30-56z' fill='#d9b27a'/><path d='M50 34q-10-16-4-24 12 8 24 0 12 8 24 0 6 8-4 24z' fill='#e8c692'/><path d='M48 36h44' stroke='#a5552b' stroke-width='8'/></g><path d='M56 60l14 18 14-18M70 78v20M57 80h26M57 90h26' fill='none' stroke='#8a5a24' stroke-width='6' stroke-linecap='round'/></svg>"
def fukuro(aki): return f"<svg viewBox='0 0 140 116'><g {K}>"+("<path d='M46 24L52 2h42l-2 22z' fill='#fffdf5'/><path d='M60 12h24' stroke='#c93a2c' stroke-width='4'/>" if aki else "")+"<path d='M36 20h68v92H36z' fill='#fff'/>"+("" if aki else "<path d='M36 20h68l-10 14H46z' fill='#fbe3dc' stroke-width='4'/>")+"</g><g fill='none' stroke='#d8342c' stroke-width='4' stroke-linecap='round'><path d='M38 84h64'/><path d='M70 84q-16-14-19-3t19 3q16-14 19-3t-19 3l-9 14M70 84l9 14'/></g><text x='70' y='58' text-anchor='middle' font-family='Zen Maru Gothic' font-weight='900' font-size='19' fill='#3a1a12'>お年玉</text></svg>"
SATSU="<svg viewBox='0 0 280 148' width='100%' height='100%' style='display:block'><rect width='280' height='148' rx='10' fill='#f6e6c3'/><rect x='11' y='11' width='258' height='126' rx='8' fill='none' stroke='#b07a35' stroke-width='4'/><ellipse cx='140' cy='74' rx='46' ry='50' fill='#fffdf0' stroke='#b07a35' stroke-width='4'/><g fill='#c9772c'><ellipse cx='140' cy='88' rx='20' ry='16'/><ellipse cx='114' cy='66' rx='8' ry='10'/><ellipse cx='131' cy='51' rx='8' ry='11'/><ellipse cx='149' cy='51' rx='8' ry='11'/><ellipse cx='166' cy='66' rx='8' ry='10'/></g><g font-family='Zen Maru Gothic' font-weight='900' fill='#7a4a17' text-anchor='middle'><text x='54' y='91' font-size='50'>¥</text><text x='226' y='91' font-size='50'>¥</text></g></svg>"
PIC={"bag":BAG,"f0":fukuro(0),"f1":fukuro(1),"satsu":SATSU}
async def main():
  async with P() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    c=await b.new_context(viewport={"width":540,"height":960},device_scale_factor=2,timezone_id="Asia/Tokyo"); pg=await c.new_page(); pg.on("pageerror",lambda e:print("ERR",e))
    async def css(r): await r.fulfill(content_type="text/css",body=(open(F+"700.css").read()+open(F+"900.css").read()).replace("./files/",A+"/__f/"))
    async def ff(r): await r.fulfill(path=F+"files/"+r.request.url.split("/")[-1])
    async def api(r): await r.fulfill(json={"points":30,"has":{"nhit":1,"nkado":1},"on":{"nhit":1,"nkado":1},"ev":"newyear"})
    await pg.route("https://cdn.jsdelivr.net/**",css); await pg.route("**/__f/**",ff); await pg.route("**/api/**",api)
    await pg.clock.install(time="2027-01-01T10:00:00+09:00"); await pg.goto(A+"/oheya/"); 
    for _ in range(12): await pg.clock.run_for(100); await pg.wait_for_timeout(120)
    await pg.add_style_tag(content=CSS)
    await pg.evaluate("""async ([H,PIC])=>{ document.body.insertAdjacentHTML('beforeend','<div id="ue"></div><div id="shita"></div><div id="sen"></div><div id="moji"></div><div id="ana"></div><div id="kz"></div><div id="fuda">高校の英単語</div><div id="ho"></div><div id="cd"></div>');
      await Promise.all([700,900].map(w=>document.fonts.load(w+' 40px "Zen Maru Gothic"',Object.values(H).join('')+'今年も英単語あれん？うらに…やったにゃ！¥言える？じゃあ、開けるにゃ！わくわく今年も英単語！から、この来年はいい開けたら…封筒ってお金じゃないカード入高校の英単語保存して見返すホー！もう1回見てね321（も）ちがうにゃ。これだにゃ封筒ふうとう袋入ってるお金お年玉どっちも「」違いわかるか、声を出して笑うのはにゃははっこりまだ笑ってないにゃあけましておめでとにゃ')));
      go++; [brT,nkT,gT,actT,faceT,st.eatT,st.eatE,st.tsT,nzT,sayT].forEach(clearTimeout); document.getElementById('omi')?.remove(); document.querySelector('#cat').classList.remove(...CLS);
      st.sleep=false; st.pz=true; st.busy=true; st.mv=null; st.dist=0; st.step=0; st.x=51; st.y=6; NZ.on=false; nozoYame();
      window.brain=()=>{}; window.__at=performance.now(); window.__an=new WeakMap();
      window.SATSU=PIC.satsu; window.ba=(q,w='？',c='',aki=0,k=0)=>{ document.getElementById('ana').innerHTML=q==null?'':`<b class="x ${k?'no':''}">${PIC.bag}<span style="font-size:23px">money bag</span></b><b class="${c}">${aki?PIC.f1:PIC.f0}<span>${w}</span></b>`; document.getElementById('kz').textContent=q||''; };
      window.jo=k=>{ document.getElementById('moji').innerHTML=H[k]; };
      window.pop=(id,f)=>{ const e=document.getElementById(id), t=Math.min(1,f/6), s=f<0?1:1+(id==='moji'?.1:.22)*Math.sin(Math.PI*t)*(1-t*.4); e.style.transform=`scale(${s})`; }; }""",[HTML,PIC])
    os.makedirs(OUT,exist_ok=True)
    async def step(f,W):
      # 流れ：0 言える？ → 46 3・2・1 → 112 envelope → 144 開けるにゃ！ → 168 英単語カード → 200 ゆっくり裏返る → 216 お年玉、あったにゃ！ → 246 例文とみんな → MD 最初へ
      if f in (0,MD): await pg.evaluate("()=>{ document.body.classList.add('hk'); st.face='tsun'; pose('s'); $('say').innerHTML='言えたら<br>開けるにゃ'; $('say').style.fontSize='';$('say').style.lineHeight='';$('say').style.removeProperty('left'); $('say').hidden=false; jo('q'); ba('','？','',0); document.getElementById('cd').className=''; document.getElementById('cd').innerHTML=''; document.getElementById('ho').innerHTML=''; }")
      if f==46: await pg.evaluate("()=>{ jo('h'); $('say').innerHTML='見たこと<br>あるにゃ？'; }")
      for a,n in ((46,"3"),(68,"2"),(90,"1")):
        if f==a: await pg.evaluate("([n,w])=>{ document.getElementById('kz').textContent=n; document.querySelectorAll('#moji .ms b').forEach((b,i)=>{ if(b.textContent!==w[i].trim()){ b.textContent=w[i].trim(); b.style.color='#c93a2c'; } }); }",[n,{"3":"e      e","2":"en     e","1":"env   pe"}[n]])
      if f==112: await pg.evaluate("()=>{ jo('a'); ba('','envelope','on',0); st.face='ureshii'; pose('s'); $('say').innerHTML='これだにゃ'; }")
      if f==144: await pg.evaluate("()=>{ jo('o'); ba('','envelope','on',1); st.face='ureshii'; pose('s'); $('say').innerHTML='お年玉にゃ！'; }")
      if f==168: await pg.evaluate("()=>{ jo('e'); st.face='tsun'; pose('s'); $('say').innerHTML='お金じゃ<br>ないにゃ…'; const c=document.getElementById('cd'); c.className=''; c.innerHTML='今年も<b>英単語！</b>'; }")
      if 168<=f<200:   # 英単語カードが飛び出して、はずむ
        g=f-168; k=min(1,g/7); e=1+2.7*(k-1)**3+1.7*(k-1)**2
        await pg.evaluate("([y,d,z])=>{document.getElementById('cd').style.transform=`translateY(${y}px) rotate(${d}deg) scale(${z})`}",[110*(1-e),-5+9*math.sin(g*.4)*math.exp(-g/14),.25+.75*e])
      if f==196: await pg.evaluate("()=>{ $('say').innerHTML='ん？<br>うらに…'; }")
      if 200<=f<222:   # ゆっくり、くるっと裏返る（まん中の 211 で、裏のお年玉に変わる）
        q=(f-200)/22; q=q*q*(3-2*q); x=abs(math.cos(math.pi*q)); await pg.evaluate("([x,z,y])=>{const c=document.getElementById('cd'); c.style.transformOrigin='50% 50%'; c.style.transform=`translateY(${y}px) rotate(${-5*x}deg) scale(${z}) scaleX(${x})`}",[max(.03,x),1+.18*math.sin(math.pi*q/2),-10*math.sin(math.pi*q)])
      if f==211: await pg.evaluate("()=>{ const c=document.getElementById('cd'); c.className='u'; c.innerHTML=SATSU; }")
      if f==216: await pg.evaluate("()=>{ jo('y'); st.face='ureshii'; pose('n'); $('say').innerHTML='やったにゃ！'; document.body.insertAdjacentHTML('beforeend',[[66,300],[440,304],[430,470],[66,465]].map(p=>`<div class=kira style='left:${p[0]}px;top:${p[1]}px'>✦</div>`).join('')); }")
      if 222<=f<246: await pg.evaluate("([y,d])=>{document.getElementById('cd').style.transform=`translateY(${y}px) rotate(${d}deg) scale(1.18)`}",[-16*abs(math.sin((f-222)*.36))*math.exp(-(f-222)/16),-5+3*math.sin((f-222)*.5)])
      if 216<=f<MD: await pg.evaluate("t=>document.querySelectorAll('.kira').forEach((e,i)=>e.style.transform=`scale(${.75+.35*Math.sin(t*.4+i*1.7)})`)",W)
      if f==246: await pg.evaluate("()=>{ jo('r'); $('say').hidden=true; document.body.classList.remove('hk'); ba('','envelope','on',1,1); document.getElementById('cd').style.transform='rotate(-5deg)'; document.querySelectorAll('.kira').forEach((e,i)=>{ const p=[[254,322],[462,330],[470,430],[252,440]][i]; e.style.left=p[0]+'px'; e.style.top=p[1]+'px'; e.style.fontSize='34px'; }); nozoku(); }")
      if 246<=f<MD: await pg.evaluate("n=>document.querySelectorAll('#moji u').forEach((u,i)=>u.style.color=i<n?'#ffd93b':'#fff')",sum(f>=247+w*30 for w in WT))
      if f==MD: await pg.evaluate("()=>{document.querySelectorAll('.kira').forEach(e=>e.remove()); document.getElementById('cd').style.transformOrigin='';}")
      # 袋の動き：聞くとき＝左右にゆれる、開ける前＝だんだん強くふるえる
      if f<112 or f>=MD: r,z=5*math.sin(W*.33),1.2
      elif f<144: r,z=0,1.2
      elif f<168: r,z=(2+(f-144)*.35)*math.sin(f*1.5),1.2+.004*(f-144)
      else: r,z=0,1.2
      if f<246 or f>=MD: await pg.evaluate("([d,z])=>{const b=document.querySelectorAll('#ana b')[1]; b.style.transformOrigin='50% 100%'; b.style.transform=`rotate(${d}deg) scale(${z})`}",[r,z])
      if f==HB: await pg.evaluate("h=>document.getElementById('ho').innerHTML=h",HO)
      await pg.evaluate("s=>document.getElementById('ho').style.transform=`scale(${s})`",1 if f>=HB+6 else .4+.6*max(0,f-HB)/6)
      base=max([b for b in (0,46,68,90,112,144,168,216,246) if b<=f])
      await pg.evaluate("([m,a])=>{pop('moji',m);pop('kz',a)}",[W-38 if 38<=W<46+H1 else f-base if base in (112,144,168,216,246) and f<MD else -1,f-base if 46<=f<112 else -1])
    await step(0,0)
    for _ in range(12): await pg.clock.run_for(33)
    for f in range(N+H1+H2):
      g=LF(f); await step(g,f); await pg.clock.run_for(33 if f%3 else 34)
      if g<246 or g>=MD: await pg.evaluate('nozoYame()')  # アプリは、ときどき勝手に窓からのぞくので止める
      await pg.evaluate("t=>document.getAnimations().forEach(a=>{ if(!__an.has(a)){__an.set(a,t); a.pause();} a.currentTime=(t-__an.get(a))*1000/30; })",f)
      if ONLY is None or f in ONLY: await pg.screenshot(path=f"{OUT}/f{f:04d}.jpg",type="jpeg",quality=93)
    await b.close()
asyncio.run(main())
