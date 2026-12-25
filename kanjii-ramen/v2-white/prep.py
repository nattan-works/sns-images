# 新しいかんじい（白い背景）の絵を、3択の下に入る大きさに置き直し、ゆっくり寄る動画にする（2026-12-26）
import cv2,numpy as np,subprocess,json,os,sys
S='../character-v2/scenes/'
ALL={'1228_konbini':.375,'1228_konbini_ochi':None,'1229_yabai':None,'1229_yabai_ochi':None,'1231_omisoka':None,'1231_omisoka_ochi':None,'0101_oshogatsu':None,'0101_oshogatsu_ochi':None,'0104_kohai':None,'0104_kohai_ochi':None}
for n,topf in ALL.items():
    im=cv2.imread(S+n+'.png');im=cv2.resize(im,(1080,1910),interpolation=cv2.INTER_AREA)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h,s,v=cv2.split(hsv)
    red=((h<8)|(h>172))&(s>170);dark=v<90;m=(red|dark)
    m[:int(.30*1910)]=False
    rows=np.where(m.sum(1)>14)[0];top=rows[0] if topf is None else int(topf*1910);bot=np.where(((s>90)|dark).sum(1)>40)[0][-1]
    t0=1020 if not n.endswith('_ochi') else 800; b0=1690
    z=min(.92 if n.endswith('_ochi') else 1.0,(b0-t0)/(bot-top)); ty=b0-z*bot if z<1 else max(t0-top,(t0+b0)/2-(top+bot)/2)
    print(n,top,bot,round(z,3),round(ty))
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p scene/{n}.mp4'.split(),stdin=subprocess.PIPE)
    N=240;cy=z*(top+bot)/2+ty
    big=cv2.imread(S+n+'.png');bg=np.median(big[:300].reshape(-1,3),0)
    hh=big.shape[0];y=np.arange(hh)/hh;a=np.clip((y-.04)/.10,0,1)*np.clip((.97-y)/.08,0,1)  # 上下のふちを一色になじませる
    big=(big*a[:,None,None]+bg*(1-a[:,None,None])).astype(np.uint8);k=1080/big.shape[1]
    for i in range(N):
        g=1+.045*min(1,i/240);b=4*np.sin(i/30*2*np.pi*.9)
        q=z*g*k;M=np.float32([[q,0,540-540*z*g],[0,q,cy+(ty-cy)*g+b]])
        p.stdin.write(cv2.warpAffine(big,M,(1080,1920),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=[float(x) for x in bg]).tobytes())
    p.stdin.close();p.wait()
