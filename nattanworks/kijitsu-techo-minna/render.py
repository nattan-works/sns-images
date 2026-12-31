from playwright.sync_api import sync_playwright
import os,sys,subprocess
W=lambda t:t*.859 if t<.65 else .558+(t-.65)*.458 if t<1.2 else .81+(t-1.2)*1.136   # 2月を長めに見せる
F=30;D=10.5;only=[float(x) for x in sys.argv[1:]];d='/tmp/mt' if only else '/tmp/mf';os.makedirs(d,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();P=[]
    for h in('a.html','b.html','c.html'):
        g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath(h));g.wait_for_timeout(600);P.append(g)
    for i in ([round(t*F) for t in only] or range(int(D*F))):
        t=i/F+1e-4;t=t if t<2 else 2+(t-2)*4/3 if t<3.5 else t+.5;g=P[0 if t>=6.5 else 2 if t>=4 else 1];g.evaluate(f'render({t-.5 if t>=6.5 else t-4 if t>=4 else W(t) if t<2 else 1.721+(t-2)*.385})');g.screenshot(path=f'{d}/{i:04d}.jpg',type='jpeg',quality=93)
    b.close()
if only:sys.exit()
subprocess.run([sys.executable,'oto.py'],check=True)
subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/mf/%04d.jpg -i /tmp/oto-minna.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest /tmp/mb.mp4 && python3 ../../scripts/modosu.py /tmp/mb.mp4 minna-reel.mp4 && python3 ../../scripts/check_loop.py minna-reel.mp4',shell=True,check=True)
