# 絵に冒頭の字を重ねる  使い方: python3 kumu.py 元の絵 出力
import cv2,sys,pathlib
from playwright.sync_api import sync_playwright
src,out=sys.argv[1:3]
import numpy as np
i=cv2.resize(cv2.imread(src),(1080,1920),interpolation=cv2.INTER_AREA);s=130  # 頭に字の箱がかからないよう下げる
t=cv2.GaussianBlur(cv2.flip(i[:s],0),(0,0),6)
o=np.vstack([t,i])[:1920].astype(np.float32)
a=np.clip((235-np.arange(1920))/70,0,1)[:,None,None]  # つなぎ目は暗い夜の色でかくす
cv2.imwrite('e/1-haha.png',(o*(1-a)+np.array([44,28,20])*a).astype(np.uint8))
h=pathlib.Path('bouto.html').read_text().replace('e/1-kaisha.png','e/1-haha.png')
pathlib.Path('bouto-haha.html').write_text(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(pathlib.Path('bouto-haha.html').resolve().as_uri());g.wait_for_timeout(500);g.screenshot(path=out);b.close()
