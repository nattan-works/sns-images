import cairosvg,io
from PIL import Image,ImageDraw,ImageFont
O='#2b1a12';Y='#ffcf33';HR='#f7a81b';HL='#ffd95e'
def P(d,f,w=11): return f'<path d="{d}" fill="{f}" stroke="{O}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 540">
{P("M150 118 C70 70 6 130 14 240 C18 330 4 380 26 452 C44 500 100 496 112 452 C78 440 96 380 104 330 C112 270 130 200 176 160 Z",HR)}
<path d="M52 200 C40 290 52 360 48 430" fill="none" stroke="{HL}" stroke-width="16" stroke-linecap="round"/>
{P("M120 540 C120 462 180 432 280 432 C382 432 440 462 442 540 Z","#26345f")}
{P("M222 430 L282 520 L344 430 Z","#ffffff",9)}{P("M212 432 L300 540 L262 540 L196 440 Z","#26345f",9)}{P("M352 432 L262 540 L304 540 L368 440 Z","#26345f",9)}
{P("M282 96 C400 96 470 170 470 284 C470 394 392 452 282 452 C172 452 96 394 96 284 C96 170 166 96 282 96 Z",Y)}
{P("M92 300 C78 160 160 84 282 84 C406 84 486 164 472 300 C452 268 440 240 432 206 C400 222 366 214 340 184 C330 214 300 232 262 236 C276 220 282 204 282 188 C240 226 180 232 146 224 C128 246 112 270 92 300 Z",HR)}
<path d="M168 150 C200 120 240 108 288 108" fill="none" stroke="{HL}" stroke-width="18" stroke-linecap="round"/>
{P("M262 92 L262 56 L222 56 C206 56 206 22 222 22 L346 22 C362 22 362 56 346 56 L306 56 L306 92 Z",Y)}
<path d="M154 256 L230 276" stroke="{O}" stroke-width="17" stroke-linecap="round"/><path d="M410 256 L334 276" stroke="{O}" stroke-width="17" stroke-linecap="round"/>
<ellipse cx="200" cy="318" rx="31" ry="37" fill="#a82410" stroke="{O}" stroke-width="10"/><ellipse cx="364" cy="318" rx="31" ry="37" fill="#a82410" stroke="{O}" stroke-width="10"/>
<circle cx="190" cy="304" r="12" fill="#fff"/><circle cx="354" cy="304" r="12" fill="#fff"/>
<ellipse cx="144" cy="364" rx="26" ry="17" fill="#ff9a6b"/><ellipse cx="420" cy="364" rx="26" ry="17" fill="#ff9a6b"/>
{P("M226 366 Q282 384 338 366 Q334 422 282 424 Q230 422 226 366 Z","#ffffff",10)}
</svg>'''
def tan(w):
    h=int(w*540/520);return Image.open(io.BytesIO(cairosvg.svg2png(svg.encode(),output_width=w*2,output_height=h*2))).convert('RGBA').resize((w,h),Image.LANCZOS)
J=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s)
def icon(bg,c1,c2):
    o=Image.new('RGB',(1000,1000),bg);d=ImageDraw.Draw(o)
    d.text((500,150),'ゲームで',font=J(128),fill=c1,anchor='mm');d.text((500,312),'英単語',font=J(200),fill=c2,anchor='mm')
    k=tan(545);o.paste(k,(480-k.width//2,1000-k.height+10),k);return o
if __name__=='__main__':
    L=[('A 水色',icon((205,235,250),(38,52,95),(38,52,95))),('B 紺',icon((38,52,95),(255,255,255),(255,214,60))),('C 赤',icon((224,64,40),(255,255,255),(255,255,255)))]
    src=open('emoji.py').read();s=src[src.index("J=ImageFont"):].replace("J=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',52)","J=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',52)").replace('icon_LJ_{"ABC"[j]}','tango_icon_{"ABC"[j]}').replace('kanjii_icon_learn_japanese.png','tangoro_icon_mihon.png').replace(";kan(1000).save('kanjii_emoji.png')",";tan(1000).save('tangoro_emoji.png')")
    exec(s)
