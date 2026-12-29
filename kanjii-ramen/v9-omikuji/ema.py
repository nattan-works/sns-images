# 絵馬の絵：かんじいのは2027年（ひつじ年）、後ろはひつじと通年の図柄をまぜる（12/29 本人）。元の絵に1回だけ
import math,subprocess,cv2,numpy as np
from PIL import Image,ImageFilter
OL='#4a2a1c'
def ume(x,y,r,c='#d9344a'):
    p=''.join(f'<circle cx="{x+r*.62*math.cos(a):.1f}" cy="{y+r*.62*math.sin(a):.1f}" r="{r*.46:.1f}"/>' for a in [math.radians(-90+72*i) for i in range(5)])
    s=''.join(f'<line x1="{x}" y1="{y}" x2="{x+r*.5*math.cos(a):.1f}" y2="{y+r*.5*math.sin(a):.1f}"/>' for a in [math.radians(-54+72*i) for i in range(5)])
    return f'<g fill="{c}">{p}<circle cx="{x}" cy="{y}" r="{r*.5}"/></g><g stroke="#ffe9a8" stroke-width="{r*.09:.1f}">{s}</g><circle cx="{x}" cy="{y}" r="{r*.17:.1f}" fill="#ffd84d"/>'
def sheep(o=5):        # 200x190
    n=11;P=[(108+62*math.cos(t),112+42*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]]
    wool=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21"/>' for x,y in P)
    top=''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in((42,56,13),(56,47,14),(71,53,13)))
    curl=''.join(f'<path d="M{x-9} {y}a9 9 0 1 1 9 9a5 5 0 1 1 -3 -8"/>' for x,y in((104,96),(136,88),(150,118),(118,130),(88,124)))
    return f'''<g stroke="{OL}" stroke-width="{o}" stroke-linejoin="round" stroke-linecap="round">
<g fill="#5a3a2a"><rect x="70" y="142" width="14" height="36" rx="5"/><rect x="92" y="146" width="14" height="36" rx="5"/><rect x="124" y="146" width="14" height="36" rx="5"/><rect x="146" y="142" width="14" height="36" rx="5"/></g>
<g fill="#fffaf0" stroke-width="{o*2}">{wool}</g></g><g fill="#fffaf0">{wool}<ellipse cx="108" cy="112" rx="62" ry="42"/></g><g fill="none" stroke="#c9ad8c" stroke-width="{o*.7}" stroke-linecap="round">{curl}</g>
<g stroke="{OL}" stroke-width="{o}" stroke-linejoin="round" stroke-linecap="round"><path d="M34 74Q36 46 58 48Q80 50 80 76Q80 104 58 108Q36 106 34 74Z" fill="#f6d9b8"/>
<g fill="#fffaf0">{top}</g><path d="M80 66c20-14 34 4 26 18c-7 12-24 8-22-4c1-7 10-8 12-2" fill="none" stroke="#c8871e" stroke-width="{o*2.1}"/><path d="M34 66c-16-9-26 5-20 16c5 9 17 6 16-3" fill="none" stroke="#c8871e" stroke-width="{o*2.1}"/>
<path d="M43 78q5-6 10 0M62 78q5-6 10 0" fill="none"/><path d="M52 92q5 5 10 0" fill="none"/></g><circle cx="42" cy="89" r="5" fill="#f29a8a"/><circle cx="74" cy="89" r="5" fill="#f29a8a"/>
<path d="M40 104Q60 122 82 100" fill="none" stroke="#d2202e" stroke-width="{o*1.9}" stroke-linecap="round"/><circle cx="60" cy="118" r="9" fill="#ffcf3a" stroke="{OL}" stroke-width="{o*.7}"/>'''
def png(body,w,h,s=1):
    open('/tmp/a.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*s}" height="{h*s}">{body}</svg>');subprocess.run(['rsvg-convert','/tmp/a.svg','-o','/tmp/a.png'],check=True);return Image.open('/tmp/a.png').convert('RGBA')
SUN='<circle cx="{}" cy="{}" r="{}" fill="#d8262f"/>'
Zu={'hitsuji':SUN.format(150,44,28)+f'<g transform="translate(18,6) scale(.72)">{sheep(6)}</g>'+ume(176,112,17),
 'torii':'<g fill="#d8262f"><path d="M30 26Q100 40 170 26L176 42Q100 54 24 42Z"/><rect x="42" y="60" width="116" height="12"/><rect x="56" y="44" width="14" height="84"/><rect x="130" y="44" width="14" height="84"/></g>',
 'fuji':SUN.format(152,38,22)+'<path d="M14 124L76 34Q88 24 100 34L170 124Z" fill="#2f5f9e"/><path d="M58 60L76 34Q88 24 100 34L120 60L108 56L100 68L88 56L78 68L70 56Z" fill="#fffaf0"/>',
 'daruma':'<path d="M100 14C150 14 158 60 150 92C144 122 56 122 50 92C42 60 50 14 100 14Z" fill="#d8262f"/><ellipse cx="100" cy="58" rx="36" ry="27" fill="#f9dfbf"/><circle cx="86" cy="58" r="8" fill="#fff" stroke="#2a1a14" stroke-width="3"/><circle cx="114" cy="58" r="8" fill="#fff" stroke="#2a1a14" stroke-width="3"/><path d="M70 40Q84 32 94 44M130 40Q116 32 106 44M86 76Q100 82 114 76" stroke="#2a1a14" stroke-width="6" fill="none"/><path d="M78 100H122M100 92V112" stroke="#ffcf3a" stroke-width="6"/>',
 'ya':'<path d="M34 112L160 26" stroke="#8a5a2c" stroke-width="7"/><path d="M160 26L140 28L154 46Z" fill="#c8871e"/><path d="M24 108L52 88L66 104L38 126Z" fill="#d8262f"/><path d="M40 98L56 116" stroke="#fff" stroke-width="6"/><circle cx="100" cy="68" r="11" fill="#ffcf3a"/><path d="M100 78q-4 20 6 32" stroke="#d8262f" stroke-width="5" fill="none"/>',
 'ume':ume(66,62,32)+ume(128,44,24,'#f07f95')+ume(134,98,27,'#d9344a')+'<path d="M20 124Q90 110 180 128" stroke="#6b4226" stroke-width="7" fill="none"/>'}
if __name__=='__main__':
    f='e/0102_omamori_ema.png';a=np.array(Image.open(f).convert('RGB')).astype(float)
    # かんじいの絵馬（拡大図：910,1360 から2.5倍）
    art=png(SUN.format(905,430,78)+f'<g transform="translate(612,372) scale(2.05)">{sheep(4.2)}</g>'+ume(660,352,40)+ume(738,312,28,'#f07f95')+ume(975,745,36),1100,925).resize((440,370),Image.LANCZOS)
    A=np.array(art).astype(float);r=a[1360:1730,910:1350];gr=r/(cv2.GaussianBlur(r,(0,0),6)+1);w=A[...,3:]/255*.95;r[:]=r*(1-w)+(A[...,:3]*[.99,.94,.86]*gr)*w
    # 後ろの絵馬（拡大図：1290,1360 から3倍、x は1105引く）
    q={'hitsuji':[((1240,255),(1385,250),(1360,400),(1218,405)),((1590,640),(1775,635),(1752,818),(1565,812)),((1400,1060),(1515,1060),(1510,1205),(1388,1198))],
       'fuji':[((1580,205),(1770,200),(1745,365),(1565,375))],'torii':[((1395,225),(1550,230),(1535,395),(1368,395)),((1570,1480),(1760,1495),(1740,1670),(1552,1635))],
       'daruma':[((1238,660),(1380,655),(1358,800),(1220,795))],'ume':[((1385,655),(1490,650),(1485,815),(1358,812)),((1240,1035),(1388,1045),(1372,1185),(1215,1165))],'ya':[((1580,1065),(1760,1080),(1745,1245),(1558,1220))]}
    for k,L in q.items():
        im=np.array(png(Zu[k],200,136,2)).astype(np.float32);im[...,:3]*=im[...,3:]/255
        for z in L:
            d=np.float32([((x-1105)/3+1290,y/3+1360) for x,y in z]);c=d.mean(0);d=c+(d-c)*.88
            M=cv2.getPerspectiveTransform(np.float32([(0,0),(400,0),(400,272),(0,272)]),d);W=cv2.warpPerspective(im,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA);W=cv2.GaussianBlur(W,(0,0),1.7)
            t=W[...,3:]/255*.82;tone=(cv2.GaussianBlur(a,(0,0),8)/215).clip(.55,1.05);a=a*(1-t)+W[...,:3]*tone*.82
    Image.fromarray(a.clip(0,255).astype('uint8')).save(f)
