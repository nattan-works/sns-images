# 13秒の通し：冒頭＝動く絵(m1,m2)に文字、4択は仮、答え・例文・終わりは絵の切りかえ
import os,shutil,subprocess,re
import numpy as np,cv2
import kaku
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.getcwd();S=D+"/../sns-images/scripts/"
src=open("mk4.py").read();ns={"os":os,"np":np,"Image":Image}
CSS=re.search(r'CSS="(.*)"\n',open("mv3.py").read()).group(1)+re.search(r'CSS\+="(.*)"\n',src).group(1)
def tail(p): return f"<svg width=1080 height=1920 style='position:absolute;inset:0'><path d='{p}' fill='#fff' stroke='#14142b' stroke-width=8 stroke-linejoin=round /></svg>"
def say(txt,ss,tl,cx,k=1): return f"<div style='position:absolute;inset:0;transform-origin:50% 32%;transform:scale({k})'><div class=q style='left:70px;top:525px;width:940px;height:165px;font-size:{ss}px'><span class=w>{txt}</span></div>{tail(tl)}<div style='position:absolute;left:{cx}px;top:680px;width:94px;height:14px;background:#fff'></div></div>"
G={"1231":"linear-gradient(#080c2ad0 0,#080c2a90 32%,#0000 42%)","0103":"linear-gradient(#2a1808b8 0,#2a180870 32%,#0000 42%)"}
TL={"1231":("M330 686 L420 686 L445 960 Z",328),"0103":("M480 686 L570 686 L565 900 Z",478)}
C={"1231":dict(badge="中3の英単語",l1="書くときだけ、",s1=116,sy=["ウェド","・ネス","・デイ"],s2=96,en=["Wed","nes","day"],ts=[0,.45,1.0],react=1.62,clip="m1m.mp4",still="c1m.jpg",bg="h1.jpg",a1="夜中の0時は、",ay="ミド・ニグ・ヒト！",as2=96,yo="ミッドナイト！",yb=(640,1190,410),q2="今夜の0時は？",g="street.jpg",gd="linear-gradient(#0a1240cc,#0a124080)",cards=["tonight","midnight","minute","mountain"],a=1,ex=["We","stayed","up","until","midnight."],exja="ぼくたちは真夜中まで起きていた。",e1="ミドニグヒトで、",bgm="bgm_tangoro.wav"),
"0103":dict(badge="中2の英単語",l1="口が勝手に、",s1=122,sy=["フリ","・エンド"],s2=124,en=["fri","end"],ts=[0,.5],react=1.0,clip="m2g.mp4",still="c2.jpg",bg="h2.jpg",a1="約束は、",ay="プロ・ミセ！",as2=124,yo="プロミス！",yb=(40,960,350),q2="今年の約束は？",g="jinja.jpg",gd="linear-gradient(#ffffff20,#ffffff00)",cards=["surprise","practice","promise","present"],a=2,ex=["I","always","keep","my","promises."],exja="ぼくはいつも約束を守ります。",e1="プロミセで、",bgm="bgm_tangoro_02.wav")}
pop=lambda u:0 if u<0 else u/.12*1.12 if u<.12 else 1.12-(u-.12)/.08*.12 if u<.2 else 1
H=2.75;Q1,Q2,AN,EX=H+3.4,H+3.95,H+6.35,H+8.75;T=H+10.75
CUT={'1231':99,'0103':1.58};SRC={'1231':(2.12,.9),'0103':(1.15,1.6)} # 反応カットの始まり、もとの動画の何秒から・何倍
def bd(c): return f"<div class=b>{c['badge']}</div>"
def tx(x,y,s,cl="",k=1): return f"<div class='t {cl}' style='top:{y}px;font-size:{s}px;transform:scale({k})'>{x}</div>"
def bub(x,y,w,h,s,t,k,fs=1): return f"<div class=q style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{s}px;border-radius:48px;text-align:center;line-height:1.3;transform:scale({k})'><span>{t}</span></div>"
def scene(key,c,t):
    if t<H: # 透明（下に動画）
        kt=kaku.T1 if key=="1231" else kaku.T3;cu=CUT[key]
        sp="".join(f"<span style='display:inline-block;{'color:#ffe600' if t>=x[0] else 'color:#fff'};transform:scale({1+.16*max(0,1-abs(t-x[0]-.12)/.12) if t>=x[0] else 1})'>{y}</span>" for y,x in zip(c["sy"],kt))
        if key=="1231": k=max(150,int(kaku.kao(t)));tl=(f"M{k-45} 686 L{k+45} 686 L{k+10} 905 Z",k-47)
        else: tl=("M800 686 L890 686 L1000 800 Z",798)
        h=f"<div class=dk style='background:{G[key]}'></div>"+bd(c)+tx(c["l1"],378,c["s1"])+say(sp,c["s2"],*(tl if t<cu else TL[key]))
        if key=="1231" and t>=kaku.OWL+.1: h+=bub(60,1395,190,110,58,"え？",pop(t-kaku.OWL-.1))
        if t>=cu:
            u=t-cu
            if key=="1231": h+="<img class=bg src=ch3.png>"+(bub(430,1300,180,110,58,"え？",pop(u-.08)) if u>.08 else "")
            else: h+="<div class=e style='left:40px;top:800px;width:400px;transform:rotate(-4deg)'><b style='font-size:92px'>friend</b></div>"+(bub(60,985,230,110,58,"えっ？",pop(u-.12)) if u>.12 else "")
        return h
    if t<Q2:
        u=t-H;n=max(1,min(3,int(np.ceil(3-(u-.4)))));ok=t>=Q1
        h=f"<img class=bg src={c['g']}><div class=dk style='background:{c['gd']}'></div>"+bd(c)+tx("じゃあ、",378,88,"",pop(u))+tx(c["q2"],472,128,"y",pop(u-.08))
        if u>.4 and not ok: h+=tx(n,640,190,"",1.25-.25*min(1,((u-.4)%1)/.2))
        if ok: h+=tx("○",610,260,"r",pop(t-Q1))
        for i,w in enumerate(c["cards"]):
            r=ok and i==c["a"];h+=f"<div class=k style='left:{552 if i%2 else 78}px;top:{895+(i>>1)*175}px;transform:scale({pop(u-.15-i*.05)*(1.08 if r else 1)});{'background:#ffe600;z-index:2' if r else 'opacity:.45' if ok else ''}'>{w}</div>"
        return h
    h=f"<img class=bg src={c['bg']}><div class=dk style='background:{G[key]}'></div>"+bd(c);pr="" if key=="1231" else "<div class=e style='left:30px;top:790px;width:430px;transform:rotate(-4deg)'><b style='font-size:88px'>promise</b></div>"
    if t<AN:
        u=t-Q2;h+=tx(c["a1"],378,c["s1"])+pr+say(c["ay"],c["as2"],*TL[key],pop(u-.15))
        x,y,w=c["yb"]
        if u>1.15: h+=bub(x,y,w,150,44,f"読むときは、<br><b style='font-weight:400;color:#d8382f;font-size:50px'>{c['yo']}</b>",pop(u-1.15))
    elif t<EX:
        u=t-AN;h+=pr+"<div class=e style='top:385px'><b style='font-size:76px;line-height:112px;padding:10px 40px 18px;max-width:930px'>"+" ".join(f"<span style='display:inline-block;margin:0 10px;color:{'#d8382f' if u>=.2+i*.34 else '#2b2b3a'}'>{w}</span>" for i,w in enumerate(c["ex"]))+"</b></div>"+tx(c["exja"],660,54)
    else:
        u=t-EX;h+=pr+tx(c["e1"],380,108,"",pop(u+.1))+tx("覚えられた！",505,128,"y",pop(u))+f"<div class=e style='top:668px;transform:scale({pop(u-.5)})'><b style='font-size:54px'>わからなかったら保存</b></div>"
    return h
def doc(h,clear): return f"<!doctype html><meta charset=utf-8><style>{CSS}{'html,body{background:transparent!important}' if clear else ''}</style>{h}"
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    k=1080/768;q=[(x*k,y*k+165) for x,y in [(768-682,588),(768-386,612),(768-374,721),(768-668,708)]];A=[];B=[]
    for (x,y),(u,v) in zip(q,[(0,0),(900,0),(900,300),(0,300)]): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    co=np.linalg.solve(np.array(A,float),np.array(B,float))
    def shot(h,p,clear=False,first=[0]):
        open("x.html","w").write(doc(h,clear));g.goto(f"file://{D}/x.html");g.evaluate("Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())])");g.wait_for_timeout(350 if first[0]<8 else 0);first[0]+=1;g.screenshot(path=p,omit_background=clear)
    for n in (1,2,3):
        w="".join(f"<span style='opacity:{1 if j<n else 0}'>{x}</span>" for j,x in enumerate(C["1231"]["en"]))
        shot(f"<div style='width:900px;height:300px;color:#f4f4ea;font-size:132px;line-height:300px;text-align:center'>{w}</div>","bd.png",True)
        Image.open("bd.png").crop((0,0,900,300)).transform((1080,1920),Image.PERSPECTIVE,co,Image.BICUBIC).save(f"ch{n}.png")
    for key,c in C.items():
        O=f"r{key}";shutil.rmtree(O,ignore_errors=True);os.makedirs(O);shutil.rmtree("vf",ignore_errors=True);os.makedirs("vf")
        subprocess.run(["ffmpeg","-v","error","-i",c["clip"],"-vf",f"trim=start={SRC[key][0]},setpts=(PTS-STARTPTS)/{SRC[key][1]},fps=30,scale=1080:-2","vf/%04d.png"],check=True);vf=sorted(os.listdir("vf"))
        still=Image.open(c["still"]).convert("RGB");cache={}
        for i in range(round(T*30)):
            t=i/30;h=scene(key,c,t)
            if h not in cache: shot(h,"s.png",t<H);cache.clear();cache[h]=Image.open("s.png").convert("RGBA").copy()
            if t<H:
                if t<CUT[key]: im=Image.fromarray(cv2.cvtColor((kaku.koku if key=="1231" else kaku.kami)(t),cv2.COLOR_BGR2RGB))
                else: im=still.copy();im.paste(Image.open("vf/"+vf[min(int(round((t-CUT[key])*30)),len(vf)-1)]).convert("RGB"),(0,165))
                im=im.convert("RGBA");im.alpha_composite(cache[h])
            else: im=cache[h]
            im.convert("RGB").save(f"{O}/{i:04d}.jpg",quality=93)
        N=round(T*30)
        for i in range(9): Image.blend(Image.open(f"{O}/{N-9+i:04d}.jpg"),Image.open(f"{O}/0000.jpg"),(i+1)/9).save(f"{O}/{N-9+i:04d}.jpg",quality=93)
        tk=[int((H+.4+j)*1000) for j in range(3)]
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{O}/%04d.jpg","-stream_loop","-1","-i",S+"bgm/"+c["bgm"],"-i",S+"sfx/tick.wav","-i","ping.wav","-filter_complex",f"[1]volume=0.45,atrim=0:{T},afade=t=out:st={T-.4}:d=0.4[b];[2]asplit=3[x][y][z];[x]adelay={tk[0]}:all=1[p];[y]adelay={tk[1]}:all=1[q];[z]adelay={tk[2]}:all=1[r];[3]adelay={int(Q1*1000)}:all=1[g];[b][p][q][r][g]amix=inputs=5:duration=first:normalize=0[a]","-map","0:v","-map","[a]","-t",str(T),"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac",f"toshi_{key}.mp4"],check=True)
    b.close()
W=Image.new("RGB",(8*250,890),"white")
for r,key in enumerate(C):
    for i,t in enumerate((0,.4,.9,1.5,1.9,2.6,7.8,13.3)): W.paste(Image.open(f"r{key}/{int(t*30):04d}.jpg").resize((248,441)),(i*250,r*445))
W.save("mv.png")
