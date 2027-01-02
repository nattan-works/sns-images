# 1/9 冒頭（ゲームの絵を主役にした版）。python3 hook_e.py kotatsu.jpg node_modulesのある場所
# 絵は tangorou-web の app/public/mojisagashi/img/kotatsu.webp（文字さがしの場面）をそのまま使う。0クレジット
import sys,os,http.server,threading,functools
from playwright.sync_api import sync_playwright
W=os.path.abspath(sys.argv[2]);H=os.path.dirname(os.path.abspath(__file__))
html="""<meta charset=utf8><link rel=stylesheet href="/node_modules/@fontsource/mochiy-pop-one/index.css"><link rel=stylesheet href="/node_modules/@fontsource/m-plus-rounded-1c/900.css">
<style>body{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:"Mochiy Pop One"}
img{position:absolute;width:1350px;left:-270px;top:-345px}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:30px #14142b;paint-order:stroke fill;white-space:nowrap;line-height:1.1}
.b{position:absolute;left:90px;top:586px;width:900px;box-sizing:border-box;padding:12px 0 18px;background:#fffdf4;border:8px solid #14142b;border-radius:48px;text-align:center;color:#14142b}
.b:after{content:"";position:absolute;left:345px;bottom:-36px;border:24px solid transparent;border-top:28px solid #14142b;border-bottom:0}
.b:before{content:"";position:absolute;left:353px;bottom:-19px;border:16px solid transparent;border-top:20px solid #fffdf4;border-bottom:0;z-index:2}
.e{white-space:nowrap;font:900 84px/1.15 "M PLUS Rounded 1c"}.q{font-size:46px;margin-top:6px}u{text-decoration:none;color:#d8342c}</style>
<img src="/kotatsu.jpg"><div class=t style="top:272px;font-size:92px">デザートのつもりが、</div><div class=t style="top:392px;font-size:150px;color:#ffe600">砂漠。</div>
<div class=b><div class=e>dessert？ desert？</div><div class=q>どっちでござる…？</div></div>"""
open(W+'/h.html','w').write(html)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=W));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'http://127.0.0.1:{s.server_port}/h.html');g.evaluate("document.fonts.ready");g.wait_for_timeout(800);g.screenshot(path=H+'/0109_e_kotatsu.jpg',type='jpeg',quality=92);b.close()
