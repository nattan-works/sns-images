import cv2,numpy as np
# 3枚目：リュックを消す・れんげのブローチを付ける・まゆげをこげ茶に
O=cv2.imread('q1.png').astype(np.float32);h,w=O.shape[:2]
def M(P,b=1.):
    m=np.zeros((h,w),np.float32);cv2.fillPoly(m,[np.round(np.array(P,float)*16).astype(np.int32)],1,cv2.LINE_AA,4);return cv2.GaussianBlur(m,(0,0),b)[...,None]
rg=np.random.default_rng(5);nz=(cv2.GaussianBlur(rg.normal(0,1,(h,w)).astype(np.float32),(0,0),1.6)*7)[...,None]
def fillrow(P,cr=None,cl=None):
    global O;l=9
    m=M(P,1.2);b=(m[...,0]>.02);F=O.copy()
    for y in np.where(b.any(1))[0]:
        x=np.where(b[y])[0];a,c=x[0],x[-1];L=np.median(O[y,max(0,a-l):a-1],0) if a>2 else None;Rr=np.median(O[y,c+2:c+l+1],0);t=np.linspace(0,1,c-a+1)[:,None]
        if cr and y<cr[0]:Rr=np.median(O[cr[2]-6:cr[2]+6,cr[1]-6:cr[1]+6].reshape(-1,3),0)
        if cl and y<cl[0]:L=np.median(O[cl[2]-6:cl[2]+6,cl[1]-6:cl[1]+6].reshape(-1,3),0)
        F[y,a:c+1]=L*(1-t)+Rr*t
    G=cv2.GaussianBlur(F,(0,0),5);F=np.where(b[...,None],G*0+cv2.blur(F,(3,25)),F)+nz*b[...,None];O=O*(1-m)+F*m
Rst=[(566,2026),(545,2068),(527,2150),(524,2240),(531,2300),(546,2345),(568,2400),(594,2436),(603,2428),(594,2380),(582,2332),(578,2290),(577,2200),(586,2120),(612,2064),(634,2078),(622,2046),(590,2030)]
Lst=[(306,1992),(262,2008),(222,2056),(196,2106),(181,2168),(169,2205),(167,2264),(174,2262),(186,2230),(204,2190),(219,2140),(249,2086),(284,2040),(313,2002)]
fillrow(Rst,(2092,618,2100),(2034,556,2050));fillrow(Lst,(2145,229,2165),(2060,205,2050))
def lin(P,t,c):
    global O
    q=np.clip(O,0,255).astype(np.uint8).copy();P=np.array(P,float);k=np.linspace(0,1,len(P));u=np.linspace(0,1,60);S=np.c_[np.interp(u,k,P[:,0]),np.interp(u,k,P[:,1])];S=np.c_[cv2.GaussianBlur(S[:,:1],(1,9),2,borderType=cv2.BORDER_REPLICATE),cv2.GaussianBlur(S[:,1:],(1,9),2,borderType=cv2.BORDER_REPLICATE)]
    cv2.polylines(q,[np.round(S*16).astype(np.int32)],False,c,t,cv2.LINE_AA,4);O=q.astype(np.float32)
dk=(34,48,92)
lin([(548,2010),(566,2022),(596,2040),(622,2064),(640,2084),(660,2106)],4,dk)          # 右の肩の線
lin([(302,1994),(286,1994),(262,2004)],3,(90,115,150));lin([(174,2212),(168,2240),(166,2266)],4,dk) # 左
lin([(176,2206),(190,2150),(214,2098),(238,2062)],3,(105,130,165))                              # わきのしわ
# まゆげ
for P in ([(376,1806),(420,1810),(458,1826),(456,1842),(420,1836),(378,1846),(374,1830)],[(303,1816),(356,1830),(354,1844),(304,1836)]):
    m=M(P,1);v=O.max(2,keepdims=True);s=1-np.clip((v-118)/50,0,1);O=O*(1-m*s)+(O*np.array([.95,.62,.52]))*m*s
# ブローチ
V=cv2.imread('/home/claude/sns-images/kanjii-ramen/ningenkai/ningenkai_v5_densha.png').astype(np.float32);bm=np.zeros(V.shape[:2],np.float32)
B=[(1200,1885),(1203,1870),(1215,1856),(1235,1850),(1250,1836),(1262,1816),(1275,1804),(1290,1803),(1299,1812),(1297,1822),(1285,1830),(1277,1845),(1273,1859),(1280,1858),(1284,1866),(1285,1880),(1278,1887),(1270,1884),(1265,1898),(1252,1912),(1235,1917),(1215,1912),(1203,1900)]
cv2.fillPoly(bm,[np.array(B)],1,cv2.LINE_AA);R=cv2.getRotationMatrix2D((1248,1860),8,.66);R[0,2]+=1168-1248;R[1,2]+=2428-1860
C=cv2.warpAffine(cv2.GaussianBlur(V,(0,0),.6),R,(w,h),flags=cv2.INTER_AREA);m=cv2.warpAffine(bm,R,(w,h))[...,None]
sh=cv2.GaussianBlur(np.roll(m[...,0],(5,3),(0,1)),(0,0),3)[...,None]*.4;O=O*(1-sh);O=O*(1-m)+C*.94*m
cv2.imwrite('q2.png',np.clip(O,0,255).astype(np.uint8))
