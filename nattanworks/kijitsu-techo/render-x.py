from playwright.sync_api import sync_playwright
import os,sys,subprocess,re,numpy as np
from scipy.io import wavfile
D=9.0;F=30;R=48000
os.makedirs('/tmp/tk',exist_ok=True)
only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto('file://'+os.path.abspath('reel-x.html'));g.wait_for_timeout(600)
    for i in ([int(round(t*F)) for t in only] or range(int(D*F))):
        g.evaluate(f'render({i/F+1e-4})');g.screenshot(path=f'/tmp/tk/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only: sys.exit()
subprocess.run([sys.executable,'oto.py'],check=True)   # 曲と効果音は oto.py。a＝和の楽器、b＝やわらかいハウス
OTO='a'
subprocess.run(f'ffmpeg -y -loglevel error -framerate 30 -i /tmp/tk/%04d.jpg -i /tmp/oto-{OTO}.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart techo-reel-x.mp4',shell=True,check=True)
