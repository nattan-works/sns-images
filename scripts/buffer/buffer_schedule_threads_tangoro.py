import json, urllib.request, sys, datetime as dt
BASE="https://raw.githubusercontent.com/nattan-works/sns-images/main/tangoro/2026-11-30/"
CH="6b0b72f88541f09ecbdc9b65"  # Threads tangoro_eitango
posts=[
("1130","通勤中に英単語、やってる派？\n\n今日の1語は commute（通勤する）\nI commute by train.（電車で通勤しています。）\n\nみんなの通勤手段も教えてね🚃\n毎日20語のアプリはプロフィールから📱"),
("1201","締め切り前って、なぜか部屋の掃除したくならない？\n\n今日の1語は deadline（締め切り）\nThe deadline is Friday.（締め切りは金曜日です。）\n\nあなたの今週の締め切りは？\n毎日20語のアプリはプロフィールから📱"),
("1202","英語、何を上達させたい？話す・聞く・読む・書く\n\n今日の1語は improve（上達させる）\nI want to improve my English.（英語を上達させたいです。）\n\nひとつ選んで返信してね✍️\nアプリで毎日20語、プロフィールから📱"),
("1203","最近「よし、これやる」って決めたことある？\n\n今日の1語は decide（決める）\nI decided to study every day.（毎日勉強すると決めました。）\n\n決めたこと、ここで宣言していこう💪\n続けた日数はアプリで記録、プロフィールから📱"),
("1204","今週末の予定、英語で言える？\n\n今日の1語は weekend（週末）\nWhat are you doing this weekend?（今週末は何をしますか？）\n\n英語でも日本語でも、返信で教えてね🙌\n週末のすきま時間にアプリで20語、プロフィールから📱"),
("1205","毎日つづいてる小さな習慣、ある？\n\n今日の1語は habit（習慣）\nReading is a good habit.（読書はよい習慣です。）\n\nわたしは英単語1日1語です。あなたは？\n習慣づくりのアプリはプロフィールから📱"),
("1206","今週の単語、いくつ覚えてる？\ncommute / deadline / improve / decide / weekend / habit\n\n今日の1語は review（復習する）\nLet's review this week's words.（今週の単語を復習しよう。）\n\n覚えてた数を返信してね🔁\n復習はアプリの「覚えた」記録で、プロフィールから📱"),
]
def utc(md):
    t=dt.datetime(2026,int(md[:2]),int(md[2:]),7,30)-dt.timedelta(hours=9)
    return t.strftime("%Y-%m-%dT%H:%M:%S.000Z")
Q="""mutation($input: CreatePostInput!){ createPost(input:$input){ __typename ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }"""
go="--go" in sys.argv; sel=[int(a) for a in sys.argv if a.isdigit()]
for i,(md,text) in enumerate(posts):
    if sel and i not in sel: continue
    inp=dict(channelId=CH,schedulingType="automatic",mode="customScheduled",dueAt=utc(md),text=text,
             assets=[{"image":{"url":BASE+f"{md}_tangoro_v2.jpg"}}])
    if not go: print(inp["dueAt"],len(text),inp["assets"][0]["image"]["url"]); continue
    req=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":Q,"variables":{"input":inp}}).encode(),headers={"Content-Type":"application/json"})
    try: print(md, urllib.request.urlopen(req).read().decode()[:300])
    except urllib.error.HTTPError as e: print(md, e.code, e.read().decode()[:500])
