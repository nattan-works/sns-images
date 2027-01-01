# python3 render.py → pack-reel.mp4（16.8秒）と hyoshi.jpg
import pathlib,subprocess,sys,shutil
from playwright.sync_api import sync_playwright
d=pathlib.Path(__file__).parent.resolve();F=pathlib.Path('/tmp/pk');shutil.rmtree(F,ignore_errors=True);F.mkdir()
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});g.goto((d/'reel.html').as_uri());g.wait_for_timeout(600)
    for i in range(504):g.evaluate(f'render({i/30})');g.screenshot(path=str(F/f'{i:04d}.jpg'),type='jpeg',quality=93)
subprocess.run([sys.executable,'oto.py'],check=True)
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/pk/%04d.jpg -i /tmp/oto-pack.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart pack-reel.mp4',shell=True,check=True);shutil.copy(F/'0040.jpg',d/'hyoshi.jpg')
