# 使い方: python3 rec.py 出力.mp4 / 確認用: python3 rec.py stills 0.1,1.0
import sys,base64,subprocess,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),Q);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.on("pageerror",lambda e:print("ERR",e));pg.goto(f"http://127.0.0.1:{s.server_port}/scene.html");D=pg.evaluate("ready")
    shot=lambda t:base64.b64decode(pg.evaluate("t=>shot(t)",t))
    if sys.argv[1]=="stills":
        for i,t in enumerate(sys.argv[2].split(",")): open(f"still{i:02d}.jpg","wb").write(shot(float(t)))
    else:
        f=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(round(D*30)): f.stdin.write(shot(i/30))
        f.stdin.close();print(f.wait())
    b.close()
