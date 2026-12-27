import re
from playwright.sync_api import sync_playwright
R='/home/claude/sns-images/kanjii-ramen/tokyo-walk/'
src=open(R+'02-hachiko/scripts/h7.py').read().split('ov={k:cv2')[0].replace("open('b.py')","open('%s01-shibuya/scripts/b.py')"%R).replace("p.chromium.launch()","p.chromium.launch(executable_path='/usr/bin/google-chrome')").replace("path=f'ov","path=f'ov/")
src='\n'.join(l for l in src.split('\n') if not l.startswith(('import cv2','from PIL')));exec(src)
