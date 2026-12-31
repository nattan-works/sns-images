from playwright.sync_api import sync_playwright
import os,sys,subprocess
F=30;D=9.0;only=[float(x) for x in sys.argv[1:]];d='/tmp/dt' if only else '/tmp/df';os.makedirs(d,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();P=[]
    for h in('a.html','b.html'):
        g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath(h));g.wait_for_timeout(600);P.append(g)
    for i in ([round(t*F) for t in only] or range(int(D*F))):
        t=i/F+1e-4
        if 2<=t<4:g=P[1];g.evaluate(f'render({(t-2)*1.24})')
        else:g=P[0];g.evaluate(f'render({t})')
        g.screenshot(path=f'{d}/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only:sys.exit()
subprocess.run([sys.executable,'oto.py'],check=True)
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/df/%04d.jpg -i /tmp/oto-dou.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest /tmp/do.mp4 && python3 ../../scripts/modosu.py /tmp/do.mp4 doushiteru-reel.mp4 && python3 ../../scripts/check_loop.py doushiteru-reel.mp4',shell=True,check=True)
