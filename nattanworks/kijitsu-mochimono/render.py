# 使い方: python3 render.py hyoshi  →  hyoshi.png（1080×1350）
import sys,pathlib
from playwright.sync_api import sync_playwright
d=pathlib.Path(__file__).parent.resolve()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for n in sys.argv[1:]:
        g.goto((d/f'{n}.html').as_uri());g.wait_for_timeout(400);g.screenshot(path=str(d/f'{n}.png'))
