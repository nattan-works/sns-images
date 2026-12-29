# 4ページ目とおちに、首から下げたカメラを戻す（12/29 本人「カメラがなくなってる」）。元の絵に1回だけ
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
K3=4
src=Image.open('e/0102_metoo.png').convert('RGB').crop((600,2200,920,2520)).resize((960,960),Image.LANCZOS).convert('RGBA')
d=ImageDraw.Draw(src);d.polygon([(886,600),(893,600),(890,772),(866,776)],fill=(34,30,29,255));d.polygon([(866,752),(891,746),(890,790),(866,796)],fill=(112,99,94,255));d.line([(893,600),(891,792),(860,802)],fill=(30,22,20,255),width=4)
m=Image.new('L',(960,960),0);ImageDraw.Draw(m).polygon([(118,372),(140,350),(186,342),(184,286),(300,276),(312,330),(340,310),(378,226),(410,206),(545,190),(630,212),(692,282),(692,240),(790,236),(796,280),(866,284),(876,300),(894,400),(894,640),(892,792),(860,804),(240,890),(200,888),(138,862),(130,820),(116,545),(98,530),(98,440),(126,430)],fill=255)
src.putalpha(m.filter(ImageFilter.GaussianBlur(1.2)))
def ireru(f,ox,sc,x0,y0,w,charms,obiL,obiR):
    # 座標は拡大図（640か540, 2140 から1.92倍）
    im=Image.open(f).convert('RGB');box=(ox,2140,ox+400,2640);S=1.92*2
    A=im.crop(box);b=A.resize((1536,1920),Image.LANCZOS).convert('RGBA');o=b.copy();q=lambda P:[(x*2,y*2) for x,y in P]
    c=src.resize((round(w*2*960/796),)*2,Image.LANCZOS);k=w/796;px,py=round((x0-98*k)*2),round((y0-190*k)*2)
    L=Image.new('RGBA',b.size,(0,0,0,0));L.paste((70,36,16,150),(px+14,py+20),c.split()[3]);o.alpha_composite(L.filter(ImageFilter.GaussianBlur(14)))
    e=Image.new('RGBA',b.size,(0,0,0,0));d=ImageDraw.Draw(e)
    lugL=((x0+22*k)*2,(y0+270*k)*2);lugR=((x0+790*k)*2,(y0+230*k)*2)
    for (ax,ay),(bx,by),g in((obiL,(0,0),lugL),(obiR,(0,0),lugR)):
        ax,ay=ax*2,ay*2;gx,gy=g;tx,ty=gx-(gx-ax)*.16,gy-(gy-ay)*.24-14
        n=np.array([-(ty-ay),tx-ax],float);n/=np.hypot(*n);n*=30
        P=[(ax+n[0],ay+n[1]),(tx+n[0]*.86,ty+n[1]*.86),(tx-n[0]*.86,ty-n[1]*.86),(ax-n[0],ay-n[1])]
        d.polygon(P,fill=(92,55,37,255));d.line(P+[P[0]],fill=(44,24,18,255),width=6,joint='curve')
        i=[(ax+n[0]*.68,ay+n[1]*.68),(tx+n[0]*.6,ty+n[1]*.6)];j=[(ax-n[0]*.68,ay-n[1]*.68),(tx-n[0]*.6,ty-n[1]*.6)];d.line(i,fill=(124,80,56,255),width=3);d.line(j,fill=(124,80,56,255),width=3)
        for r,col in((15,(44,34,32,255)),(8,(134,124,120,255))):d.line([(tx,ty),(gx,gy)],fill=col,width=r)
        d.ellipse((tx-24,ty-14,tx+24,ty+26),outline=(44,34,32,255),width=11);d.ellipse((tx-20,ty-10,tx+20,ty+22),outline=(150,140,136,255),width=5)
    o.alpha_composite(e);o.alpha_composite(c,(px,py))
    M=Image.new('L',b.size,0)
    for P in charms:ImageDraw.Draw(M).polygon(q(P),fill=255)
    M=M.filter(ImageFilter.GaussianBlur(1.6))
    s=Image.new('RGBA',b.size,(0,0,0,0));s.paste((40,20,14,120),(8,12),M);o.alpha_composite(s.filter(ImageFilter.GaussianBlur(8)));o.paste(b,(0,0),M)
    # お守りのひもなど、上のほうは元のまま
    n=o.convert('RGB').resize((400,500),Image.LANCZOS);im.paste(n,box[:2]);im.save(f)
ireru('e/0102_omamori_ema.png',640,1,122,462,430,
 [[(68,250),(112,196),(150,190),(236,196),(276,262),(302,488),(292,496),(92,512),(82,502)],[(436,190),(470,124),(580,124),(636,196),(652,418),(642,436),(620,446),(446,440),(434,424)]],(112,300),(668,338))
ireru('e/0102_ochi.png',540,1,172,498,392,
 [[(70,300),(110,240),(150,232),(222,236),(262,282),(290,496),(280,504),(100,524),(88,514)],[(456,240),(490,182),(590,180),(632,244),(648,466),(638,480),(466,472),(452,456)]],(122,340),(664,376))
