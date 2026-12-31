from playwright.sync_api import sync_playwright
import os,sys,subprocess
D=9.0;F=30;only=[float(x) for x in sys.argv[1:]]
def shots(h,d,fs):
    os.makedirs(d,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath(h));g.wait_for_timeout(600)
        for i in fs:g.evaluate(f'render({i/F+1e-4})');g.screenshot(path=f'{d}/{i:04d}.jpg',type='jpeg',quality=93)
        b.close()
if only:shots('koma4.html','/tmp/k4t',[round(t*F) for t in only]);sys.exit()
subprocess.run([sys.executable,'oto-4koma.py'],check=True)
for h,o in(('koma4.html','techo-4koma'),('koma4-x.html','techo-4koma-x')):
    d='/tmp/k4-'+o;shots(h,d,range(int(D*F)))
    subprocess.run(f'ffmpeg -y -loglevel error -framerate 30 -i {d}/%04d.jpg -i /tmp/oto-4koma.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest /tmp/{o}.mp4 && python3 ../../scripts/modosu.py /tmp/{o}.mp4 {o}.mp4 && python3 ../../scripts/check_loop.py {o}.mp4',shell=True,check=True)
