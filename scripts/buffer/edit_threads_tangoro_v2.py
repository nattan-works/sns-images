# 2026-11-29 中高生向け＋保護者向け一言に書き直し
import json, urllib.request
T={
"6b0b736e1a50ad40507d971e":"朝練の日、目覚ましは1回で起きられる？スヌーズ派？\n\n今日の1語は wake up（目を覚ます）\nI wake up at seven.（7時に目を覚まします。）\n\n何時に起きたか返信してね☀️\n保護者の方へ：朝ごはんの間に「今日の1語」を一緒に。毎日20語のアプリはプロフィールから📱",
"6b0b73445e276ead9fe7b397":"電車通学？自転車？歩き？\n\n今日の1語は commute（通う・通学する）\nI commute by train.（電車で通っています。）\n\n通学時間、何してる？返信で教えてね🚃\n保護者の方へ：通学中のスマホ時間が、1日1語の時間に。アプリはプロフィールから📱",
"6b0b734a5d4376bde3eeafea":"提出物の締め切り前、なぜか部屋を片づけたくならない？\n\n今日の1語は deadline（締め切り）\nThe deadline is Friday.（締め切りは金曜日です。）\n\n今週の締め切り、なにがある？📚\n保護者の方へ：「宿題やったの？」の代わりに「deadlineいつ？」と英語で聞いてみるのも◎ アプリはプロフィールから📱",
"6b0b734b5e276ead9fe7b4c1":"英語、いちばん伸ばしたいのはどれ？話す・聞く・読む・書く\n\n今日の1語は improve（上達させる）\nI want to improve my English.（英語を上達させたいです。）\n\nひとつ選んで返信してね✍️\n保護者の方へ：お子さんにも聞いてみてください。毎日20語のアプリはプロフィールから📱",
"6b0b734b5d4376bde3eeb029":"テストまでに「これだけはやる」って決めたこと、ある？\n\n今日の1語は decide（決める）\nI decided to study every day.（毎日勉強すると決めました。）\n\nここで宣言していこう💪\n保護者の方へ：決めたことを続けられた日数は、アプリで見える化できます。プロフィールから📱",
"6b0b734c64285fb3374ca61b":"今週末は部活？遊び？テスト勉強？\n\n今日の1語は weekend（週末）\nWhat are you doing this weekend?（今週末は何をしますか？）\n\n予定を返信で教えてね🙌\n保護者の方へ：週末の食卓で「What are you doing this weekend?」と聞いてみては。アプリはプロフィールから📱",
"6b0b734c5d4376bde3eeb069":"毎日つづいてる小さな習慣、ある？\n\n今日の1語は habit（習慣）\nReading is a good habit.（読書はよい習慣です。）\n\n寝る前の1語、習慣にしてみない？📖\n保護者の方へ：1日5分の英単語は、続けやすい家庭学習のひとつ。アプリはプロフィールから📱",
"6b0b734c6deb644351f0411e":"今週の単語、いくつ覚えてる？\ncommute / deadline / improve / decide / weekend / habit\n\n今日の1語は review（復習する）\nLet's review this week's words.（今週の単語を復習しよう。）\n\n覚えてた数を返信してね🔁\n保護者の方へ：日曜の夜に親子でクイズを出し合うのもおすすめ。アプリはプロフィールから📱",
}
Q="""mutation($input: EditPostInput!){ editPost(input:$input){ __typename ... on PostActionSuccess { post { id dueAt text } } ... on MutationError { message } } }"""
for pid,text in T.items():
    r=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":Q,"variables":{"input":{"id":pid,"text":text}}}).encode(),headers={"Content-Type":"application/json"})
    try: print(pid, len(text), urllib.request.urlopen(r).read().decode()[:160])
    except urllib.error.HTTPError as e: print(pid,e.code,e.read().decode()[:400])
