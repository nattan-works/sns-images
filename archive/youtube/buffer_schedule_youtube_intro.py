import json, urllib.request, sys
CH="6b0b7c9a8541f09ecbdcf83c"
text="""英語、続かない人へ。
たんごろう英単語は、1日1つだけの英単語クイズです。
侍の「たんごろう」とフクロウの「ほーちゃん」が、3秒で答えられるクイズを届けます。

✅ 1日1つだけ。がんばらなくてOK
✅ 忘れてもOK。また明日、1つやればいい
📅 毎週 月・木 お昼12時にショート公開

👪 保護者の方へ：勉強が続かないお子さんの「最初の一歩」に。1本15秒です。

1回目は 11/30（月）12時「commute」。チャンネル登録して待っててね！
▶ 続きはWebアプリ「たんごろう」で（チャンネルページのリンクから）

#英単語 #英語 #中学英語 #高校英語 #三日坊主 #shorts"""
inp=dict(channelId=CH,schedulingType="automatic",mode="customScheduled",dueAt="2026-11-29T03:00:00.000Z",text=text,
  assets=[{"video":{"url":"https://raw.githubusercontent.com/nattan-works/sns-images/main/tangoro/2026-11-29/1129_tangoro_intro_v3.mp4"}}],
  metadata={"youtube":{"title":"英語、続かない人へ。1日1つだけの英単語 #shorts","type":"short","privacy":"public","madeForKids":False,"categoryId":"27","notifySubscribers":True,"license":"youtube","embeddable":True}})
Q="""mutation($input: CreatePostInput!){ createPost(input:$input){ __typename ... on PostActionSuccess { post { id dueAt } } ... on InvalidInputError { message } ... on LimitReachedError { message } ... on UnexpectedError { message } } }"""
r=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":Q,"variables":{"input":inp}}).encode(),headers={"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
