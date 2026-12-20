# たんごろう YouTubeショートをBufferで予約（月・木 12:00 JST）
# usage: python3 buffer_schedule_youtube_tangoro.py [--go]   （--goなしは確認だけ）
import json, urllib.request, sys, datetime as dt
ORG="6b0ad6196febba5a75b3304e"
BASE="https://raw.githubusercontent.com/nattan-works/sns-images/main/tangoro/2026-11-30/"
TAGS="#英単語 #英語 #中学英語 #高校英語 #英検 #shorts"
shorts=[
 ("1130","commute","1130_tangoro_reel_v3.mp4","毎日の通学も、英語でいえばこの単語！","保護者の方へ：登校前の1分クイズにどうぞ。","#定期テスト"),
 ("1203","decide","1203_tangoro_reel_v3.mp4","志望校や部活のこと、もう決めた？","保護者の方へ：進路の話のきっかけにもなる単語です。","#高校受験"),
]
def gql(query, variables=None):
    r=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":query,"variables":variables or {}}).encode(),headers={"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r).read())
def utc(md,hh):
    t=dt.datetime(2026,int(md[:2]),int(md[2:]),hh,0)-dt.timedelta(hours=9)
    return t.strftime("%Y-%m-%dT%H:%M:%S.000Z")
chs=gql('query($o:OrganizationId!){channels(input:{organizationId:$o}){id service name}}',{"o":ORG})
yt=[c for c in chs["data"]["channels"] if c["service"]=="youtube"]
if not yt: sys.exit("YouTubeチャンネルがBufferにまだ接続されていません: %s"%chs)
CH=yt[0]["id"]; print("YouTube channel:",yt[0])
Q="""mutation($input: CreatePostInput!){ createPost(input:$input){ __typename ... on PostActionSuccess { post { id dueAt } } ... on InvalidInputError { message } ... on LimitReachedError { message } ... on UnexpectedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }"""
for md,w,f,line,parent,tag in shorts:
    text=f"今日の英単語は「{w}」。\n{line}\n答えがわかったらコメントで教えてね✍️\n\n{parent}\n▶ 続きはアプリ「たんごろう」で\n\n{TAGS} {tag}"
    inp=dict(channelId=CH,schedulingType="automatic",mode="customScheduled",dueAt=utc(md,12),text=text,
             assets=[{"video":{"url":BASE+f}}],
             metadata={"youtube":{"title":f"{w} の意味、3秒で答えられる？ #英単語 #shorts","type":"short","privacy":"public",
                                  "madeForKids":False,"categoryId":"27","notifySubscribers":True,"license":"youtube","embeddable":True}})
    if "--go" not in sys.argv: print(json.dumps(inp,ensure_ascii=False)[:400]); continue
    print(md, json.dumps(gql(Q,{"input":inp}),ensure_ascii=False)[:300])
