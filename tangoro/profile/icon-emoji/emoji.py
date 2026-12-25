import cairosvg,io
from PIL import Image,ImageDraw,ImageFont
O='#4a2a1c'
def st(d,col,w,extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def noodle(d,w=26): return st(d,O,w+12)+st(d,'#ffd873',w)
face=f'''
<g stroke="{O}" stroke-width="11" stroke-linejoin="round">
<path d="M330 165 L352 30 L470 52 L452 175 Z" fill="#2f4a2c"/>
<ellipse cx="185" cy="128" rx="88" ry="74" fill="#fffaf0"/><circle cx="185" cy="128" r="38" fill="#ff9a1f" stroke="none"/>
</g>
{noodle("M95 175 Q150 120 215 172")}{noodle("M205 172 Q262 105 330 172")}{noodle("M300 175 Q370 125 425 178")}
<g stroke="{O}" stroke-width="11" stroke-linejoin="round">
<path d="M175 505 L325 505 L338 552 Q250 572 162 552 Z" fill="#fffaf0"/>
<path d="M36 200 C30 370 80 480 168 514 Q250 530 332 514 C420 480 470 370 464 200 Z" fill="#d23a26"/>
<rect x="26" y="162" width="448" height="62" rx="28" fill="#fffaf0"/></g>
{''.join(f'<path d="M{x} 206 V181 H{x+27} V200 H{x+12} V192" fill="none" stroke="#d23a26" stroke-width="6"/>' for x in range(56,430,45))}
<ellipse cx="108" cy="352" rx="33" ry="24" fill="#ff8d78"/><ellipse cx="392" cy="352" rx="33" ry="24" fill="#ff8d78"/>
{st("M108 268 Q150 236 194 262",O,24)}{st("M306 262 Q350 236 392 268",O,24)}
{st("M118 325 Q155 280 192 325",'#2a1510',17)}{st("M308 325 Q345 280 382 325",'#2a1510',17)}
<path d="M192 428 Q250 452 308 428 Q312 470 284 484 Q276 508 250 512 Q224 508 216 484 Q188 470 192 428 Z" fill="#ffd873" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>
{st("M228 450 V480",O,6)}{st("M272 450 V480",O,6)}{st("M250 456 V492",O,6)}
<path d="M204 404 Q250 446 296 404 Z" fill="#ff9c84" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>
{noodle("M244 380 Q190 372 158 408 Q132 432 98 420",30)}{noodle("M256 380 Q310 372 342 408 Q368 432 402 420",30)}
<ellipse cx="250" cy="356" rx="33" ry="26" fill="#ff9c84" stroke="{O}" stroke-width="9"/>'''
def kan(w):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 15 480 560">{face}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(svg.encode(),output_width=w*2,output_height=int(w*2*560/480)))).convert('RGBA').resize((w,int(w*560/480)),Image.LANCZOS)
import glob
P=[p for p in glob.glob('/usr/share/fonts/truetype/google-fonts/Poppins-*.ttf') if p.endswith(('Poppins-ExtraBold.ttf','Poppins-Black.ttf','Poppins-Bold.ttf'))]
P=sorted(P,key=lambda p:('ExtraBold' not in p,'Black' not in p))[0]
f=lambda s:ImageFont.truetype(P,s)
def icon(bg,col):
    o=Image.new('RGB',(1000,1000),bg);d=ImageDraw.Draw(o)
    d.text((500,175),'LEARN',font=f(135),fill=col,anchor='mm');d.text((500,308),'JAPANESE',font=f(148),fill=col,anchor='mm')
    k=kan(500);o.paste(k,(500-k.width//2,392),k);return o
Y=icon((255,214,60),(38,38,46));B=icon((255,255,255),(34,58,110));N=icon((34,58,110),(255,255,255))
L=[('A 黄色',Y),('B 白',B),('C 紺',N)]
J=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',52)
out=Image.new('RGB',(1760,930),'white');d=ImageDraw.Draw(out)
def put(i,n,x,y):
    q=i.resize((n,n),Image.LANCZOS);m=Image.new('L',(n*4,n*4),0);ImageDraw.Draw(m).ellipse((0,0,n*4-1,n*4-1),fill=255);out.paste(q,(x,y),m.resize((n,n),Image.LANCZOS));d.ellipse((x,y,x+n,y+n),outline=(205,205,205),width=2)
for j,(t,i) in enumerate(L):
    x=40+j*575;d.text((x+265,45),t,font=J,fill=(38,38,46),anchor='mm');put(i,530,x,95);put(i,150,x+110,700);put(i,80,x+330,735);i.save(f'icon_LJ_{"ABC"[j]}.png')
out.save('kanjii_icon_learn_japanese.png');kan(1000).save('kanjii_emoji.png')
