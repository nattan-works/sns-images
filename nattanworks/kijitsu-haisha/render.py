# python3 render.py → haisha-reel.mp4（16.2秒）と hyoshi.jpg
import pathlib,subprocess,sys,shutil
from playwright.sync_api import sync_playwright
d=pathlib.Path(__file__).parent.resolve();F=pathlib.Path('/tmp/hs');shutil.rmtree(F,ignore_errors=True);F.mkdir()
with sync_playwright() as p:
    g=p.chromium.launch(executable_path=shutil.which('google-chrome')).new_page(viewport={'width':1080,'height':1920});g.goto((d/'reel.html').as_uri());g.wait_for_timeout(600)
    for i in range(486):g.evaluate(f'render({i/30})');g.screenshot(path=str(F/f'{i:04d}.jpg'),type='jpeg',quality=93)
subprocess.run([sys.executable,'oto.py'],check=True,cwd=d)
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/hs/%04d.jpg -i /tmp/oto-haisha.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart haisha-reel.mp4',shell=True,check=True,cwd=d);shutil.copy(F/'0000.jpg',d/'hyoshi.jpg')
