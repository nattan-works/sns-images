# お母さんの絵をそろえる（余計な線としずくを消し、170px下げ、上を字のために落ち着かせる）。もとの絵は Higgsfield の job
import cv2,numpy as np,sys
def go(src,out,ls,ps=()):
    im=cv2.imread(src);m=np.zeros(im.shape[:2],np.uint8)
    for a,b,w in ls:cv2.line(m,a,b,255,w)
    for p in ps:cv2.fillPoly(m,[np.array(p)],255)
    im=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA);im=cv2.resize(im,(1080,1922),interpolation=cv2.INTER_AREA);sh=170
    o=np.vstack([cv2.GaussianBlur(cv2.flip(im[:sh],0),(0,0),18),im])[:1920].astype(np.float32)
    g=np.clip(1-np.arange(1920)/560,0,1)[:,None,None];o=o*(1-g)+cv2.GaussianBlur(o,(0,0),22)*g
    cv2.imwrite(out,np.clip(o*np.array([1.0,1.05,1.09]),0,255).astype(np.uint8))
N=((920,1818),(972,1684),20);D=[(1023,1252),(1033,1252),(1036,1275),(1032,1302),(1014,1304),(1014,1275)]
if __name__=='__main__':
    go('/tmp/v/kb.png','haha35-tame.png',[N],[D]);go('/tmp/v/k5.png','haha35-komaru.png',[((670,1266),(710,1221),12)]);go('/tmp/v/k5b.png','haha35-komaru-toji.png',[((670,1266),(710,1221),12)])
