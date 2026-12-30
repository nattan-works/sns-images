"""1/1 えびし「smile」の動画（約7秒）。アプリの「えびしの部屋」を1コマずつ録る。新しい絵の生成はなし
使い方: python3 rec.py <tangorou-web/app/public> <fontsourceのnode_modules> <出力フォルダ> [コマ番号,…]（番号を書くと、その静止画だけ）"""
import asyncio,threading,functools,sys,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.async_api import async_playwright as P
PUB,FT,OUT=sys.argv[1:4]; ONLY=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
class H(SimpleHTTPRequestHandler):
  def log_message(self,*a): pass
s=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=PUB)); threading.Thread(target=s.serve_forever,daemon=True).start(); A=f"http://127.0.0.1:{s.server_port}"
F=FT+"/@fontsource/zen-maru-gothic/"; FPS=30; N=270   # C案 9.0秒。3・2・1 は1つ0.75秒（指示書の決まり）
CSS="""
body{background:#fff0d0;overflow:hidden}main{max-width:none;padding:0}.top,.under,.tabs,#have,#shop,#back,.demo{display:none!important}
.stage{position:fixed!important;left:0;top:205px;width:540px;height:660px;aspect-ratio:auto!important;border:0!important;border-radius:0!important;overflow:visible!important}
.stage svg.bg{overflow:visible}#shita{position:fixed;left:0;top:863px;width:540px;height:110px;background:repeating-linear-gradient(#bccb74 0 27px,#a3b45c 27px 30px)}
#ue{position:fixed;left:0;top:0;width:540px;height:207px;background:#fff0d0;z-index:40}#sen{position:fixed;left:227px;top:862px;width:9px;height:110px;background:#5e7a42;transform:skewX(-8.1deg);transform-origin:50% 0}
#say{top:60.5%!important;left:79.5%!important;font-size:18px;padding:5px 12px!important;border-radius:16px!important}#say em{font-size:19px!important}#say::before{content:'';position:absolute;left:-13px;bottom:12px;border:8px solid transparent;border-right:14px solid #3a1a12;border-left:0}#say::after{content:'';position:absolute;left:-7px;bottom:15px;border:5px solid transparent;border-right:9px solid #fff;border-left:0}
#moji{position:fixed;left:0;right:0;top:138px;text-align:center;z-index:50;font:900 47px/1.28 "Zen Maru Gothic";color:#fff;text-shadow:7.5px 0.0px 0 #1d1210,7.4px 1.5px 0 #1d1210,6.9px 2.9px 0 #1d1210,6.2px 4.2px 0 #1d1210,5.3px 5.3px 0 #1d1210,4.2px 6.2px 0 #1d1210,2.9px 6.9px 0 #1d1210,1.5px 7.4px 0 #1d1210,0.0px 7.5px 0 #1d1210,-1.5px 7.4px 0 #1d1210,-2.9px 6.9px 0 #1d1210,-4.2px 6.2px 0 #1d1210,-5.3px 5.3px 0 #1d1210,-6.2px 4.2px 0 #1d1210,-6.9px 2.9px 0 #1d1210,-7.4px 1.5px 0 #1d1210,-7.5px 0.0px 0 #1d1210,-7.4px -1.5px 0 #1d1210,-6.9px -2.9px 0 #1d1210,-6.2px -4.2px 0 #1d1210,-5.3px -5.3px 0 #1d1210,-4.2px -6.2px 0 #1d1210,-2.9px -6.9px 0 #1d1210,-1.5px -7.4px 0 #1d1210,-0.0px -7.5px 0 #1d1210,1.5px -7.4px 0 #1d1210,2.9px -6.9px 0 #1d1210,4.2px -6.2px 0 #1d1210,5.3px -5.3px 0 #1d1210,6.2px -4.2px 0 #1d1210,6.9px -2.9px 0 #1d1210,7.4px -1.5px 0 #1d1210;letter-spacing:.01em}
#moji i{font-style:normal;color:#ffd93b}#moji .en{font-size:92px;line-height:.92;margin-top:-22px;letter-spacing:.03em}#moji .ko{font-size:39px;line-height:1.4}#kz{position:fixed;left:242px;top:449px;width:56px;height:56px;border-radius:50%;border:5px solid #3a1a12;background:#ffcf45;display:grid;place-items:center;font:900 36px/1 'Zen Maru Gothic';color:#c93a2c;z-index:50;padding-bottom:5px}#kz:empty{display:none}
#ana{position:fixed;left:0;right:0;top:396px;display:flex;justify-content:center;gap:52px;z-index:50}#ana:empty{display:none}
#ana b{width:158px;height:164px;border:5px solid #3a1a12;border-radius:20px;background:#fff6e2;overflow:hidden;position:relative}#ana b.on{background:#ffe27a}#ana b.no{opacity:.45}
#ana img{position:absolute;left:7px;top:4px;width:134px}#ana span{position:absolute;left:0;right:0;bottom:0;height:48px;background:#fff;border-top:4px solid #3a1a12;display:grid;place-items:center;font:900 30px/1 "Zen Maru Gothic";color:#c93a2c;padding-bottom:4px}
"""
HTML={"q":"<div><i>smile</i> と <i>laugh</i>、</div><div>違い わかるかにゃ？</div>","a":"<div style='font-size:41px;margin-top:-6px'>にっこり 笑顔は</div><div><i>smile</i> にゃ！</div>","l":"<div style='font-size:41px;margin-top:-6px'>声を出して 笑うのは</div><div><i>laugh</i> にゃ！</div>","y":"<div>今年の1語は <i>smile</i></div><div class='ko'>にっこりから 始めるにゃ</div>"}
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
    await pg.evaluate("""async H=>{ document.body.insertAdjacentHTML('beforeend','<div id="ue"></div><div id="shita"></div><div id="sen"></div><div id="moji"></div><div id="ana"></div><div id="kz"></div>');
      await Promise.all([700,900].map(w=>document.fonts.load(w+' 40px "Zen Maru Gothic"',Object.values(H).join('')+'321どっちも「」違いわかるか、声を出して笑うのはにゃははっこりまだ笑ってないにゃあけましておめでとにゃ')));
      go++; [brT,nkT,gT,actT,faceT,st.eatT,st.eatE,st.tsT,nzT,sayT].forEach(clearTimeout); document.getElementById('omi')?.remove(); document.querySelector('#cat').classList.remove(...CLS);
      st.sleep=false; st.pz=true; st.busy=true; st.mv=null; st.dist=0; st.step=0; st.x=51; st.y=6; NZ.on=false; nozoYame();
      window.brain=()=>{}; window.__at=performance.now(); window.__an=new WeakMap();
      window.ba=(q,k=0)=>{ document.getElementById('ana').innerHTML=q==null?'':[['s-ureshii','smile'],['n-ureshii','laugh']].map(([p,w],i)=>`<b class="${k===i+1?'on':k?'no':''}"><img src="${p}.webp"><span>${k>i?w:'？'}</span></b>`).join(''); document.getElementById('kz').textContent=q||''; };
      window.jo=k=>{ document.getElementById('moji').innerHTML=H[k]; };
      window.pop=(id,f)=>{ const e=document.getElementById(id), t=Math.min(1,f/6), s=f<0?1:1+(id==='moji'?.1:.22)*Math.sin(Math.PI*t)*(1-t*.4); e.style.transform=`scale(${s})`; }; }""",HTML)
    os.makedirs(OUT,exist_ok=True)
    async def step(f):
      if f==0: await pg.evaluate("()=>{ st.face='tsun'; pose('s'); $('say').innerHTML='どっちも<br>「笑う」にゃ'; $('say').hidden=false; jo('q'); ba(''); }")
      if f==103: await pg.evaluate("()=>{ jo('a'); ba('',1); st.face='ureshii'; pose('s'); $('say').innerHTML='にっこり'; }")
      if f==152: await pg.evaluate("()=>{ jo('l'); ba('',2); st.face='ureshii'; pose('n'); $('say').innerHTML='にゃははは！'; }")
      if f==208: await pg.evaluate("()=>{ jo('y'); ba(null); st.face='ureshii'; pose('s'); nozoku(); $('say').innerHTML='<em lang=en>Happy New Year!</em>おめでとにゃ！'; }")
      if f==258: await pg.evaluate("()=>{ st.face='tsun'; pose('s'); $('say').innerHTML='どっちも<br>「笑う」にゃ'; nozoYame(); jo('q'); ba(''); }")
      for a,n in ((36,"3"),(58,"2"),(81,"1")):
        if f==a: await pg.evaluate(f"ba('{n}')")
      base=max([b for b in (0,36,58,81,103,152,208) if b<=f])
      await pg.evaluate("([m,a])=>{pop('moji',m);pop('kz',a)}",[f-base if 103<=f<258 else -1,f-base if 36<=f<103 else -1])
    await step(0)
    for _ in range(12): await pg.clock.run_for(33)
    for f in range(N):
      await step(f); await pg.clock.run_for(33 if f%3 else 34)
      if f<208 or f>=258: await pg.evaluate('nozoYame()')  # アプリは、ときどき勝手に窓からのぞくので止める
      await pg.evaluate("t=>document.getAnimations().forEach(a=>{ if(!__an.has(a)){__an.set(a,t); a.pause();} a.currentTime=(t-__an.get(a))*1000/30; })",f)
      if ONLY is None or f in ONLY: await pg.screenshot(path=f"{OUT}/f{f:04d}.jpg",type="jpeg",quality=93)
    await b.close()
asyncio.run(main())
