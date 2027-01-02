import sys
from playwright.sync_api import sync_playwright
import pathlib,cv2,numpy as np
T=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1920});g.goto(pathlib.Path('reel.html').resolve().as_uri());g.wait_for_timeout(600)
    L=[]
    for t in T:g.evaluate(f'render({t})');L.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),1),(540,960)))
cv2.imwrite('/tmp/koma.jpg',np.vstack([np.hstack(L[i:i+3]) for i in range(0,len(L),3)]))
