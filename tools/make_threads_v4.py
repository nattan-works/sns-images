# Threadsのカバー v4（2026-12-26 本人のiPhoneのスクショに合わせた）
# 見える範囲は 1500x1000 のうち x243〜1251 / y175〜602。右上のボタンが x812〜1211 / y296〜410 に重なる
import sys
src=open("make_covers_v3.py").read().split("def tango(")[0];exec(src)
def base(top,bot):
    o=Image.new('RGB',(1500*S,1000*S),top);d=ImageDraw.Draw(o);d.rectangle((0,(592 if bot=='white' else 600)*S,1500*S,1000*S),fill=bot);return o,d
def T(d,x,y,t,f,c): d.text((x*S,y*S),t,font=f,fill=c,anchor='lm');return x+d.textlength(t,font=f)/S
o,d=base(SKY,'white')
a=cv2.imread(D+'/tangoro_ex.png');b=cv2.imread(D+'/hochan_ex.png')
print(put(o,cut(a,0,4,262,243,2048/1054),300,268,592))
print(T(d,584,340,'ゲームで',J(54*S),NAVY),T(d,580,484,'英単語',J(152*S),NAVY));print(put(o,cut(b,14,10,230,224,2048/950),155,1068,580))
o.resize((1500,1000),L).save(OUT+'/tangoro_threads_cover.png')
o,d=base(CREAM,YEL)
A=np.asarray(Image.open(D+'/kv2.png').convert('RGB')).astype(np.float32);bg=np.median(A[:80,:80].reshape(-1,3),0)
A=np.clip(A/bg*np.array(CREAM),0,255)[40:1890,150:1740];h,w=A.shape[:2];m=np.zeros((h,w),np.uint8);m[45:-25,45:-45]=255;m=cv2.GaussianBlur(m,(0,0),14)[...,None]/255.
print(put(o,Image.fromarray((A*m+np.array(CREAM)*(1-m)).astype(np.uint8)).convert('RGBA'),310,275,597))
print(T(d,560,352,'LEARN',P(72*S),INK),T(d,558,467,'JAPANESE',P(126*S),INK),T(d,560,560,'1 word a day',P(50*S),(34,58,110)))
o.resize((1500,1000),L).save(OUT+'/kanjii_threads_cover.png')
