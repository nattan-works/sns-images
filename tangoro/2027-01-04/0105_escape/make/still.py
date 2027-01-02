import json,sys,threading,http.server,glob
from playwright.sync_api import sync_playwright
CH=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
w=lambda i,e,j,x="It.",y="。":dict(id=i,word=e,ja=j,ex=x,exja=y)
json.dump({"sets":[{"from":"2020-01-01T00:00:00+09:00","game":"yukigassen","label":"a","words":[w("p","expect","期待する"),w("q","shine","かがやく"),w("a","essay","作文"),w("b","explore","探検する"),w("c","adult","大人")],"extra":[]}]},open("site/try/week.json","w"))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='site',**k)
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=["--mute-audio"]);pg=b.new_context(viewport={"width":360,"height":640},device_scale_factor=3).new_page()
    pg.on("pageerror",lambda e:print("ERR",e)); pg.on("response",lambda r:r.status>=400 and print(r.status,r.url))
    pg.goto(f"http://127.0.0.1:{s.server_port}/yukigassen/?sns=1&preview=1&sd=7");pg.wait_for_timeout(1500)
    pg.click("#startBtn");pg.wait_for_timeout(5200)
    pg.screenshot(path="g_panel.png")
    pg.add_style_tag(content="#ask{visibility:hidden!important}#prize{visibility:hidden!important}")
    pg.screenshot(path="g_foes.png")
    b.close()
