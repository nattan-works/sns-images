import http.server,threading,sys
from playwright.sync_api import sync_playwright
s=open('/home/claude/tangorou-web/app/public/bakeru/index.html').read()
i=s.rindex('}</script>')
s=s[:i]+"window.Z={set:x=>{c=x},town,shrine,daidoko,tan,ho,OBJ,HAT,at,box,txt,ln,el,sh,kyara,kemuri,mono,hidden,put,S3,fune,boom,speed,BAKE,lay,legs,geta,kasa,I};\n"+s[i:]
s=s.replace('requestAnimationFrame(loop)}requestAnimationFrame(loop)','}0')
import re
s=re.sub(r'<link[^>]*fonts.g[^>]*>','',s).replace('<script src="/oheya/mini.js"></script><script src="/game/nokori.js"></script>','<script>window.MINI={};window.Nokori={};</script>')
fonts="".join(f'<link rel=stylesheet href="/node_modules/@fontsource/{x}.css">' for x in("mochiy-pop-one/index","dela-gothic-one/index","m-plus-rounded-1c/700","m-plus-rounded-1c/900","m-plus-rounded-1c/japanese-900"))
css="""<style>body{margin:0;overflow:hidden}body>main{display:none!important}#F{position:fixed;inset:0;width:1080px;height:1920px;z-index:99;overflow:hidden;font-family:"Mochiy Pop One";color:#1d1a33;background:#a9d8f0}
#K{position:absolute;inset:0;width:1080px;height:1920px;aspect-ratio:auto;max-width:none}
.t{position:absolute;left:0;right:0;text-align:center;color:#fff;-webkit-text-stroke:32px #14142b;paint-order:stroke fill;line-height:1.15;white-space:nowrap}.y{color:#ffe600}
.bd{position:absolute;left:50%;translate:-50% 0;top:278px;background:#14142b;color:#fff;font-size:42px;border-radius:40px;padding:8px 38px;white-space:nowrap}
.en{position:absolute;left:50%;translate:-50% 0;background:#fffaf0;border:7px solid #1d1a33;border-radius:26px;padding:10px 40px;white-space:nowrap;font:900 74px/1.2 "M PLUS Rounded 1c"}.fk{position:absolute;left:600px;top:872px;background:#fff;border:6px solid #1d1a33;border-radius:40px;padding:10px 26px;font-size:48px;white-space:nowrap}.fk::after{content:"";position:absolute;left:210px;bottom:-36px;border:18px solid transparent;border-top:20px solid #1d1a33}.en b{color:#d8342c}
</style><div id=F><canvas id=K width=1080 height=1920></canvas><div id=O></div></div>"""
open('h.html','w').write(s.replace('</head>',fonts+'</head>',1).replace('</body>',css+'</body>',1) if '</body>' in s else s.replace('</head>',fonts+'</head>',1)+css)
JS="""({id,t})=>{const x=document.getElementById('K').getContext('2d');Z.set(x);const P={
1:['部屋を、','<span class=y>本した</span><span style="font-size:.5em;-webkit-text-stroke-width:16px">。</span>','I <b>booked</b> a room.','book'],
2:['本した…？','まあ、<span class=y>いっか</span>。','I <b>booked</b> a room.','book'],
3:['父は、','<span class=y>店を走る</span>。','My father <b>runs</b> a shop.','run'],
4:['そのぼうし、','<span class=y>あなたスーツ</span>。','That hat <b>s□□ts</b> you.','suit']}[id];
x.setTransform(1,0,0,1,0,0);x.fillStyle='#a9d8f0';x.fillRect(0,0,1080,1920);x.fillStyle='#4f93c4';x.fillRect(0,1700,1080,300);
x.setTransform(3,0,0,3,0,420);x.lineJoin='round';Z.town(t);
if(P[3]=='book'){x.fillStyle='#a9d8f0';x.fillRect(0,-140,360,266);/*雲を消し、家の屋根を描き直す*/x.save();x.beginPath();x.rect(0,121,360,300);x.clip();Z.town(t);x.restore();
Z.at(116,284,1.1,()=>{Z.OBJ.book[1](t);Z.HAT.book(t)});Z.box(4,186,46,60,'#fffaf0',3.4);Z.txt('宿',27,217,36);Z.tan(282,372,1.06,'shock',t)}
if(P[3]=='run'){Z.speed(t,250,400);Z.tan(150,372,1.15,'shock',t,{wk:22});Z.ho(292,372,.9,'shock',t)}
if(P[3]=='suit'){Z.tan(120,390,1.15,'ok',t);Z.kasa(120,255,1.2);Z.ho(284,392,1,'happy',t)}
document.getElementById('O').innerHTML=`<div class=bd>高校の英単語</div><div class=t style="top:352px;font-size:132px">${P[0]}</div><div class=t style="top:500px;font-size:${id==2?136:id==3?158:id==4?140:190}px">${P[1]}</div><div class=en style="top:716px">${P[2]}</div>`}"""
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
            g.screenshot(path=f'h{k}.jpg',type='jpeg',quality=88)
