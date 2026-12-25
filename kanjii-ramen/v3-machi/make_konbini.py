# コンビニ（店内）：1秒目の文字を減らす形のためし。声・例文は今の予約と同じ。問題から後ろを 1.3 秒うしろへ
import json,cv2,numpy as np,subprocess
S='../character-v2/scenes/'
def clip(src,dst,g):
    im=cv2.imread(S+src);im=(255*(im/255.)**g).astype(np.uint8);k=1920/im.shape[0]
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p {dst}'.split(),stdin=subprocess.PIPE)
    w=im.shape[1]*k
    for i in range(240):
        z=1.012+.045*min(1,i/240);b=3*np.sin(i/30*2*np.pi*.9)
        p.stdin.write(cv2.warpAffine(im,np.float32([[k*z,0,540-w/2*z],[0,k*z,1350-1350*z+b]]),(1080,1920),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close();p.wait()
clip('1228_konbini_naka.png','scene/naka.mp4',.9);clip('1228_konbini_ochi_machi.png','scene/ochi.mp4',1)
D=1.3
for kind in('ig','yt'):
    s=json.load(open(f'../v2-white/1228_konbini_{kind}.json'))
    s['T']={k:round(v+(D if k!='cd' else D),2) for k,v in s['T'].items()}
    s['voices']=[[v[0],round(v[1]+(0 if i==0 else D),2),*v[2:]] for i,v in enumerate(s['voices'])]
    for k in('karaoke_at','ex_teaser_at'): s[k]=round(s[k]+D,2)
    s.update(scene='scene/naka.mp4',ochi_img='scene/ochi.mp4',intro_simple=True,power="You'll go here EVERY DAY in Japan!")
    json.dump(s,open(f'1228_konbini_{kind}.json','w'),ensure_ascii=False,indent=1)
