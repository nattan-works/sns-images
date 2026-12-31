"""python3 render.py [秒 …]（秒を付けると、そのコマだけ /tmp/tt に出す）"""
from playwright.sync_api import sync_playwright
import os,sys,subprocess
F=30;D=9.0;only=[float(x) for x in sys.argv[1:]];d='/tmp/tt' if only else '/tmp/tf';os.makedirs(d,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath('reel.html'));g.wait_for_timeout(500)
    for i in ([round(t*F) for t in only] or range(int(D*F))):g.evaluate(f'render({i/F+1e-4})');g.screenshot(path=f'{d}/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only:sys.exit()
subprocess.run([sys.executable,'oto.py'],check=True)
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/tf/%04d.jpg -i /tmp/oto-teuchi.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest /tmp/te.mp4 && python3 ../../scripts/modosu.py /tmp/te.mp4 teuchi-reel.mp4 && python3 ../../scripts/check_loop.py teuchi-reel.mp4',shell=True,check=True)
