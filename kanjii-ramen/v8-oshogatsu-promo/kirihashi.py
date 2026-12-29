# おちの2枚：腕の横に残った切れはしを、後ろの人の服の色で消す＋「あっ」の絵の後ろの列を前の絵とそろえる
import cv2,numpy as np
A=[(440,1950,[(110,112),(150,122),(166,250),(178,420),(192,685),(170,692),(158,545),(142,400),(122,250),(108,170)]),(440,1950,[(156,40),(178,95),(200,200),(196,275),(178,255),(158,140)]),(930,1900,[(208,255),(178,300),(138,425),(130,815),(146,815),(150,660),(166,540),(178,430),(200,320),(208,285)])]
def fix(im):
    for x0,y0,p in A:
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(x0+x/2.5,y0+y/2.5) for x,y in p])],255);m=cv2.GaussianBlur(m,(3,3),0).astype(float)[...,None]/255
        im=(im*(1-m)+np.array([44,38,36])*m).astype(np.uint8)
    return im
h=fix(cv2.imread('e/0101_hitori.png'));cv2.imwrite('e/0101_hitori.png',h);cv2.imwrite('e/0101_kizuku.png',fix(cv2.imread('e/0101_kizuku_moto.png')))

m=cv2.imread('e/0101_minna_moto.png');cv2.imwrite('e/0101_minna.png',fix(m))
