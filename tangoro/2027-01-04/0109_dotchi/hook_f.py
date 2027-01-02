# 1/9 冒頭（砂漠のお皿の絵）。python3 hook_f.py 絵のある場所（sabaku2.png と node_modules）
# 絵は tangorou-web の app/public/mojisagashi/img/kotatsu.webp（文字さがしの場面）をそのまま使う。0クレジット
import sys,os,http.server,threading,functools
from playwright.sync_api import sync_playwright
W=os.path.abspath(sys.argv[1]);H=os.path.dirname(os.path.abspath(__file__))
html="""<meta charset=utf8><link rel=stylesheet href="/node_modules/@fontsource/mochiy-pop-one/index.css"><link rel=stylesheet href="/node_modules/@fontsource/m-plus-rounded-1c/900.css">
<style>body{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:"Mochiy Pop One"}
img{position:absolute;width:1530px;left:-331px;top:-687px}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:30px #14142b;paint-order:stroke fill;white-space:nowrap;line-height:1.1}
.b{position:absolute;left:385px;top:560px;width:635px;box-sizing:border-box;padding:12px 0 18px;background:#fffdf4;border:8px solid #14142b;border-radius:48px;text-align:center;color:#14142b}
.b:after{content:"";position:absolute;left:95px;bottom:-36px;border:24px solid transparent;border-top:28px solid #14142b;border-bottom:0}
.b:before{content:"";position:absolute;left:103px;bottom:-19px;border:16px solid transparent;border-top:20px solid #fffdf4;border-bottom:0;z-index:2}
.e{white-space:nowrap;font:900 60px/1.2 "M PLUS Rounded 1c"}.q{font-size:44px;margin-top:2px}u{text-decoration:none;font-size:1.18em;color:#d8342c}</style>
<img src="/sabaku2.png"><div class=t style="top:270px;font-size:92px">デザートのつもりが、</div><div class=t style="top:378px;font-size:150px;color:#ffe600">砂漠。</div>
<div class=b><div class=e>de<u>ss</u>ert？ de<u>s</u>ert？</div><div class=q>どっちでござる…？</div></div>"""
open(W+'/h.html','w').write(html)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=W));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'http://127.0.0.1:{s.server_port}/h.html');g.evaluate("document.fonts.ready");g.wait_for_timeout(800);g.screenshot(path=H+'/0109_f_sabaku.jpg',type='jpeg',quality=92);b.close()
