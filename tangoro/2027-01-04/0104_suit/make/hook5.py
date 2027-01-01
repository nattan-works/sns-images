import http.server,threading,sys
from playwright.sync_api import sync_playwright
s=open('/home/claude/tangorou-web/app/public/bakeru/index.html').read()
i=s.rindex('}</script>')
s=s[:i]+"window.Z={set:x=>{c=x},town,shrine,daidoko,tan,ho,OBJ,HAT,at,box,txt,ln,el,sh,kyara,kemuri,mono,hidden,put,S3,fune,boom,speed,BAKE,lay,legs,geta,kasa,I};\n"+s[i:]
s=s.replace('requestAnimationFrame(loop)}requestAnimationFrame(loop)','}0')
import re
s=s.replace("'#59607c','#4d5470'","'#5fa88f','#47866f'")
s=re.sub(r'<link[^>]*fonts.g[^>]*>','',s).replace('<script src="/oheya/mini.js"></script><script src="/game/nokori.js"></script>','<script>window.MINI={};window.Nokori={};</script>')
fonts="".join(f'<link rel=stylesheet href="/node_modules/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","dela-gothic-one/index","m-plus-rounded-1c/700","m-plus-rounded-1c/900","m-plus-rounded-1c/japanese-900"))
css="""<style>body{margin:0;overflow:hidden}body>main{display:none!important}#F{position:fixed;inset:0;width:1080px;height:1920px;z-index:99;overflow:hidden;font-family:"Mochiy Pop One";color:#1d1a33;background:#a9d8f0}
#K{position:absolute;inset:0;width:1080px;height:1920px;aspect-ratio:auto;max-width:none}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:32px #14142b;paint-order:stroke fill;line-height:1.15;white-space:nowrap}.y{color:#ffe600}
.bd{position:absolute;left:50%;translate:-50% 0;top:278px;background:#14142b;color:#fff;font-size:42px;border-radius:40px;padding:8px 38px;white-space:nowrap}
.en{position:absolute;left:50%;translate:-50% 0;background:#fffaf0;border:7px solid #1d1a33;border-radius:26px;padding:10px 32px;white-space:nowrap;font:900 60px/1.3 "M PLUS Rounded 1c"}.fk{position:absolute;left:600px;top:872px;background:#fff;border:6px solid #1d1a33;border-radius:40px;padding:10px 26px;font-size:48px;white-space:nowrap}.fk::after{content:"";position:absolute;left:210px;bottom:-36px;border:18px solid transparent;border-top:20px solid #1d1a33}.en b{color:#d8342c}
</style><div id=F><canvas id=K width=1080 height=1920></canvas><div id=O></div></div>"""
open('h.html','w').write(s.replace('</head>',fonts+'</head>',1).replace('</body>',css+'</body>',1) if '</body>' in s else s.replace('</head>',fonts+'</head>',1)+css)
JS="""({id,t})=>{const x=document.getElementById('K').getContext('2d');Z.set(x);const P={
1:['あなたを、','<span class=y>スーツする</span>','That color really <b>suits</b> you.','suit2',150],
2:['その色、','<span class=y>あなたをスーツ</span>。','That color <b>suits</b> you.','suit2',118],
3:['suit は、','<span class=y>スーツ。以上！</span>','That color <b>suits</b> you.','suit2',124]}[id];
x.setTransform(1,0,0,1,0,0);x.fillStyle='#a9d8f0';x.fillRect(0,0,1080,1920);x.fillStyle='#4f93c4';x.fillRect(0,1700,1080,300);
x.setTransform(3,0,0,3,0,420);x.lineJoin='round';Z.town(t);
if(P[3]=='suit2'){x.fillStyle='#a9d8f0';x.fillRect(0,-140,360,266);x.save();x.beginPath();x.rect(0,121,360,300);x.clip();Z.town(t);x.restore();
Z.box(4,186,46,60,'#fffaf0',3.4);Z.txt('服',27,217,36);
// スーツのおばけ（本のおばけと同じ作り：足・げた・目）
Z.at(124,268,1.1,()=>{const N='#3c4257',q=Math.sin(t*5)*5;Z.legs(0,50,40,36,t,8);
 Z.sh([[-46,-58],[46,-58],[54,54],[-54,54]],N);
 Z.sh([[-46,-58],[-66,-44],[-88,2+q],[-66,14+q],[-48,-14]],N);Z.sh([[46,-58],[66,-44],[88,2-q],[66,14-q],[48,-14]],N);
 Z.sh([[-20,-60],[20,-60],[0,10]],'#fff');Z.sh([[-6,-54],[6,-54],[9,-10],[0,4],[-9,-10]],'#d8342c',3);
 Z.sh([[-20,-62],[-38,-52],[-26,-30],[-32,-24],[0,12]],'#525a75',3);Z.sh([[20,-62],[38,-52],[26,-30],[32,-24],[0,12]],'#525a75',3);
 Z.ln([[0,12],[0,54]],3);for(const y of[24,40])Z.el(8,y,3.4,3.4,'#f8d13a',2);
 for(const d of[-1,1]){Z.el(d*17,-78,13,15,'#fff',3);Z.el(d*17+3,-77,5,6,Z.I,0)}Z.kasa(0,-98,.8)});
Z.tan(282,362,1.06,'shock',t)}
if(P[3]=='run'){Z.speed(t,250,400);Z.tan(150,372,1.15,'shock',t,{wk:22});Z.ho(292,372,.9,'shock',t)}
if(P[3]=='suit'){Z.tan(120,390,1.15,'ok',t);Z.kasa(120,255,1.2);Z.ho(284,392,1,'happy',t)}
document.getElementById('O').innerHTML=`<div class=bd style="font-size:54px;top:262px;padding:8px 36px">英単語、やりたくない。</div><div class=t style="top:352px;font-size:132px">${P[0]}</div><div class=t style="top:506px;font-size:${P[4]}px">${P[1]}</div><div class=en style="top:726px">${P[2]}</div>`}"""
if __name__=='__main__':
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',e))
        g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url or r.request.url.startswith('data:') else r.abort())
        g.goto(f'http://127.0.0.1:{sv.server_port}/h.html')
        for k in (1,):
            for _ in range(2): g.evaluate(JS,dict(id=k,t=1.1));g.wait_for_timeout(500)
            g.screenshot(path='fin.jpg',type='jpeg',quality=88)
