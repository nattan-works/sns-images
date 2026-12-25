import cv2,json,numpy as np
R=[]
for n in('1228_konbini','1229_yabai','1231_omisoka','0101_oshogatsu','0104_kohai'):
    T=json.load(open(n+'_ig.json'))['T'];c=cv2.VideoCapture(n+'_ig.mp4');o=[]
    for t in(1.2,T['ans']+1.6,T['ex']+1.5,T['ochi']+2):
        c.set(cv2.CAP_PROP_POS_MSEC,t*1000);f=c.read()[1]
        if t==1.2: cv2.imwrite(n+'_cover.jpg',f,[1,93])
        o.append(cv2.resize(f,(378,672),interpolation=cv2.INTER_AREA))
    R.append(np.hstack(o))
cv2.imwrite('/tmp/w1.png',np.vstack(R[:2]));cv2.imwrite('/tmp/w2.png',np.vstack(R[2:4]));cv2.imwrite('/tmp/w3.png',R[4])
