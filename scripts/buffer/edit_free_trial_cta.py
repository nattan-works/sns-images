# 2026-11-29 「2週間無料」を前面に：予約済みたんごろう投稿のCTAを差し替え＋動画をv4（吹き出し入り）に
import json, urllib.request, re, sys
API="https://api.buffer.com"
def call(q,v=None):
    r=urllib.request.Request(API,data=json.dumps({"query":q,"variables":v or {}}).encode(),headers={"Content-Type":"application/json"})
    try: return json.loads(urllib.request.urlopen(r).read())
    except urllib.error.HTTPError as e: return {"err":e.code,"body":e.read().decode()[:400]}
TANGORO={"6b0ad89d8541f09ecbd33a37","6b0b72f88541f09ecbdc9b65","6b0b7c9a8541f09ecbdcf83c"}
d=call('{ posts(input:{organizationId:"6b0ad6196febba5a75b3304e", filter:{status:[scheduled]}}, first:50){ edges{ node{ id channelId channelService dueAt text assets{ ... on VideoAsset { source } ... on ImageAsset { source } } } } } }')
IG_LINE="👉 アプリは2週間無料で試せるでござる。プロフィールのリンクから📱"
TH_LINE="👉 アプリは今なら2週間無料。プロフィールのリンクから📱"
YT_LINE="▶ Webアプリ「たんごろう」は2週間無料で試せます（チャンネルページのリンクから）"
out=[]
for e in d["data"]["posts"]["edges"]:
    n=e["node"]
    if n["channelId"] not in TANGORO: continue
    t=n["text"]; svc=n["channelService"]
    if "2週間無料" in t: continue
    if svc=="youtube":
        t=re.sub(r"▶ 続きはWebアプリ「たんごろう」で（チャンネルページのリンクから）",YT_LINE,t)
    elif svc=="instagram":
        body,tags=t.rsplit("\n\n",1)
        lines=body.split("\n")
        # 最後のアプリ案内行を差し替え
        i=max(k for k,l in enumerate(lines) if "プロフィール" in l)
        lines[i]=IG_LINE
        t="\n".join(lines)+"\n\n"+tags
    elif svc=="threads":
        lines=t.split("\n"); l=lines[-1]
        l=re.sub(r"(休んでも責めない)?アプリはプロフィールから📱$","",l)
        l=re.sub(r"(。)?プロフィールから📱$","。",l).rstrip()
        l=re.sub(r"毎日20語の$","",l).rstrip()
        lines[-1]=l; lines.append(TH_LINE); t="\n".join(lines)
    out.append((n["id"],svc,n["dueAt"],t,n["assets"]))
for o in out: print(o[0],o[1],o[2],"\n"+o[3]+"\n----")
json.dump(out,open("/tmp/claude-0/work/cta.json","w"),ensure_ascii=False)
if "--go" in sys.argv:
    V={"1130_tangoro_reel_v3.mp4":"tangoro/2026-11-30/1130_tangoro_reel_v4.mp4","1203_tangoro_reel_v3.mp4":"tangoro/2026-11-30/1203_tangoro_reel_v4.mp4","1129_tangoro_intro_v3.mp4":"tangoro/2026-11-29/1129_tangoro_intro_v4.mp4"}
    Q='mutation($input: EditPostInput!){ editPost(input:$input){ __typename ... on PostActionSuccess { post { id } } ... on MutationError { message } } }'
    for pid,svc,due,t,assets in out:
        inp={"id":pid,"text":t}
        src=assets[0]["source"] if assets else ""
        for k,v in V.items():
            if src.endswith(k): inp["assets"]=[{"video":{"url":"https://raw.githubusercontent.com/nattan-works/sns-images/main/"+v,"metadata":{"thumbnailOffset":300}}}]
        print(pid,svc,("video" if "assets" in inp else ""),json.dumps(call(Q,{"input":inp}),ensure_ascii=False)[:200])
