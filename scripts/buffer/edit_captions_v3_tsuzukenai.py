# 2026-11-29 方針「続けるのが苦手な子のとっかかり」でIG・Threadsの予約キャプションを書き直し
import json, urllib.request
TAGS="#英単語 #英語学習 #中学生 #高校生 #勉強苦手 #たんごろう"
IG={
# feed 19:00
"6b0aec23b8ec87c6ced338b4":"今日の英単語：commute（通う・通学する）\n例文：I commute by train.\n（電車で通っています。）\n\n単語帳を開くのがしんどい日は、この1語だけでOK。\n通学中にながめるだけでも、ちゃんと1歩でござる。\n\n「1日20語」も、休んだら「おかえり」と迎えるアプリ。プロフィールのリンクから📱\n\n"+TAGS,
"6b0aec30b793a21e71f0f877":"今日の英単語：deadline（締め切り）\n例文：The deadline is Friday.\n（締め切りは金曜日です。）\n\n提出物ためがちでも大丈夫。今日はこの1語だけ覚えて帰ろう。\n\n保護者の方へ：「勉強しなさい」より「この単語知ってる？」のほうが、案外とっかかりになります。\n続かなくても責めないアプリは、プロフィールのリンクから📱\n\n"+TAGS,
"6b0aec30b793a21e71f0f8a7":"今日の英単語：improve（上達させる）\n例文：I want to improve my English.\n（英語を上達させたいです。）\n\n「英語できるようになりたい」って思えたら、もうスタートしてるでござる。\nいきなり頑張らなくていい。1日1語から。\n\n休んでも戻ってこられる英単語アプリ、プロフィールのリンクから📱\n\n"+TAGS,
"6b0aec31be536564e43b2432":"今日の英単語：decide（決める）\n例文：I decided to study every day.\n（毎日勉強すると決めました。）\n\n「毎日やる」と決めて、3日で止まったことある？それ、ふつうでござる。\n止まったら、また今日から。それで十分。\n\n休んだ日を責めないアプリ、プロフィールのリンクから📱\n\n"+TAGS,
"6b0aec31b8ec87c6ced3445b":"今日の英単語：weekend（週末）\n例文：What are you doing this weekend?\n（今週末は何をしますか？）\n\n週末は勉強ゼロでもいい。この1語だけ見ておけば、月曜がちょっとラク。\n\n保護者の方へ：週末の食卓で「weekendって英語で言える？」くらいの軽さがちょうどいいです。\nアプリはプロフィールのリンクから📱\n\n"+TAGS,
"6b0aec310f9559e0ce1f32ef":"今日の英単語：habit（習慣）\n例文：Reading is a good habit.\n（読書はよい習慣です。）\n\n習慣にできないのは、気合いが足りないからじゃないでござる。\n1日1語、3秒から。小さすぎるくらいがちょうどいい。\n\n続けるのが苦手な人のための英単語アプリ、プロフィールのリンクから📱\n\n"+TAGS,
"6b0aec32b8ec87c6ced344ac":"今日の英単語：review（復習する）\n例文：Let's review this week's words.\n（今週の単語を復習しよう。）\n\n今週の単語、ひとつでも覚えてたら合格でござる。\ncommute / deadline / improve / decide / weekend / habit\n\n忘れても大丈夫。アプリの「覚えた」記録で何度でも。プロフィールのリンクから📱\n\n"+TAGS,
# reels 12:00
"6b0aed05b8ec87c6ced41e57":"この英単語、意味わかる？3秒で答えてね⏱\ncommute ＝ 通う・通学する\nI commute by train.（電車で通っています。）\n\nわからなくても大丈夫。今ここで覚えたら勝ちでござる。\n保存してあとで見返そう📌\n続けるのが苦手でも使える英単語アプリ、プロフィールのリンクから📱\n\n"+TAGS,
"6b0aed05be536564e43c03f9":"この英単語、意味わかる？3秒で答えてね⏱\ndecide ＝ 決める\nI decided to study every day.（毎日勉強すると決めました。）\n\n「毎日」は決めなくていい。「今日だけ1語」でいいでござる。\n保存してあとで見返そう📌\n休んでも「おかえり」のアプリ、プロフィールのリンクから📱\n\n"+TAGS,
}
TH={
"6b0b73445e276ead9fe7b397":"単語帳、開くだけでしんどい日ってない？\n\n今日の1語は commute（通う・通学する）\nI commute by train.（電車で通っています。）\n\n今日はこれだけでOK。通学中に1回ながめたら勝ち🚃\n保護者の方へ：続かない子ほど「1語だけ」から。休んでも責めないアプリはプロフィールから📱",
"6b0b734a5d4376bde3eeafea":"提出物、ギリギリになりがちな人いる？🙋\n\n今日の1語は deadline（締め切り）\nThe deadline is Friday.（締め切りは金曜日です。）\n\nためこむタイプでも、1語なら3秒で終わる。\n保護者の方へ：「勉強しなさい」の代わりに「deadlineって知ってる？」くらいの軽さで。アプリはプロフィールから📱",
"6b0b734b5e276ead9fe7b4c1":"英語ニガテ、でもちょっとはできるようになりたい。そんな人へ。\n\n今日の1語は improve（上達させる）\nI want to improve my English.（英語を上達させたいです。）\n\nそう思えた時点でスタートしてる。いきなり頑張らなくていい✍️\n保護者の方へ：続かない子のための、1日1語からのアプリです。プロフィールから📱",
"6b0b734b5d4376bde3eeb029":"「毎日やる」って決めて、3日で止まったことある？\n\n今日の1語は decide（決める）\nI decided to study every day.（毎日勉強すると決めました。）\n\nそれ、ふつう。止まったらまた今日から💪\n保護者の方へ：休んだ日を責めず「おかえり」と迎えるアプリです。プロフィールから📱",
"6b0b734c64285fb3374ca61b":"週末は勉強ゼロ派？正直に🙌\n\n今日の1語は weekend（週末）\nWhat are you doing this weekend?（今週末は何をしますか？）\n\nゼロでもいい。この1語だけ見ておけば月曜がちょっとラク。\n保護者の方へ：週末の食卓で「weekendって言える？」くらいがちょうどいいです。アプリはプロフィールから📱",
"6b0b734c5d4376bde3eeb069":"何をやっても三日坊主…って人、いる？\n\n今日の1語は habit（習慣）\nReading is a good habit.（読書はよい習慣です。）\n\n続かないのは気合いのせいじゃない。1日1語、3秒からでいい📖\n保護者の方へ：続けるのが苦手な子のとっかかりになるアプリです。プロフィールから📱",
"6b0b734c6deb644351f0411e":"今週の単語、ひとつでも覚えてる？\ncommute / deadline / improve / decide / weekend / habit\n\n今日の1語は review（復習する）\nLet's review this week's words.（今週の単語を復習しよう。）\n\n1個でも覚えてたら合格🔁 忘れてても、また見ればOK。\n保護者の方へ：できた数より「1個覚えてたね」を。アプリはプロフィールから📱",
}
Q="""mutation($input: EditPostInput!){ editPost(input:$input){ __typename ... on PostActionSuccess { post { id } } ... on MutationError { message } } }"""
for pid,text in list(IG.items())+list(TH.items()):
    r=urllib.request.Request("https://api.buffer.com",data=json.dumps({"query":Q,"variables":{"input":{"id":pid,"text":text}}}).encode(),headers={"Content-Type":"application/json"})
    try: print(pid,len(text),urllib.request.urlopen(r).read().decode()[:120])
    except urllib.error.HTTPError as e: print(pid,e.code,e.read().decode()[:300])
json.dump({"IG":IG,"TH":TH},open("/tmp/claude-0/v3.json","w"),ensure_ascii=False)
