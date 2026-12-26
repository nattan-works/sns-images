# 投稿以外の「やること」（2026-12-26 に足した最初の分）。今の予定はカレンダーのほうが正しい
C='https://claude.ai/chat/'
S='https://claude.ai/artifact/XHKrUKMXVMZjL6Swv88MVS'
def d(i,acc,date,title,memo,link='',where='',time=''):
    return i,dict(kind='do',acc=acc,title=title,date=date,start=date,due=date,time=time,status='todo',memo=memo,link=link,where=where)
L='LINE認証アカウント審査'; Q='昭和の懐かしいクイズ動画'; T='たんごろうのSNS引き継ぎ'
SEI=C+'e95ce9df-e5ca-3ab5-925e-7ae79c25ff7f'; KIJ=C+'c902e1a4-4d17-3a82-b21e-32cd9dfc809c'; TAN=C+'fb2402c1-5ad8-3a47-bc16-0e24c0ebe7b8'; KEN='https://claude.ai/artifact/T4PTDeEJkVbYCqUi1PEJn1'
ITEMS=[
 d('do-kijitsu-1226','kijitsu','2026-12-26','夫に予定を1つ送ってもらう','「明日10時 散髪」のような文でOK。今夜8時と、予定の1時間前にお知らせが届くか見る',KIJ,f'チャット「{L}」','20:00'),
 d('do-kijitsu-1227','kijitsu','2026-12-27','新しい機能を本番に出すか答える','よければチャットに「OK」。来た人を順番に案内するしくみなど',KIJ,f'チャット「{L}」'),
 d('do-tanapp-1227','tanapp','2026-12-27','質問6つに答える','おすすめどおりなら「全部OK」。ゲームの直しを本番に出すか、など',C+'0e3901f5-ed99-3a93-81ff-d023f37d7901','チャット「たんごろう vacation動画の修正」'),
 d('do-seishun-1227','seishun','2026-12-27','2本目に固定コメントを付ける','10時をすぎたら、チャットに「公開された」と送る。パソコンのClaudeアプリを開いておく',SEI,f'チャット「{Q}」'),
 d('do-kensetsu-1228','kensetsu','2026-12-28','テスト書類7・8を試す','アラートが5件出れば正解。書類はデスクトップの「試作用」',KEN,'裏付けボード'),
 d('do-kensetsu-1228b','kensetsu','2026-12-28','GitHubに保存場所を作る','名前は uragaki-board、「Private」を選んで作る。できたらClaudeに「やった」','https://github.com/new','GitHubの新規作成'),
 d('do-kijitsu-1228','kijitsu','2026-12-28','noteの下書きを見る','Claudeが下書きを作って見せる',KIJ,f'チャット「{L}」'),
 d('do-tangoro-1228','tangoro','2026-12-28','telescopeに固定コメントを付ける','夜8時すぎに、チャットに「固定コメントを付けて」と送る',TAN,f'チャット「{T}」'),
 d('do-seishun-1229','seishun','2026-12-29','1本目の数字とコメントを見る','伸びた理由を1行残す。コメントの返事は自分で書く',SEI,f'チャット「{Q}」'),
 d('do-kijitsu-1230','kijitsu','2026-12-30','noteを出すか決める','お知らせが届いて、新しい機能も出せていたら、19:30に出す案。まだなら1/8',KIJ,f'チャット「{L}」'),
 d('do-tanapp-1230','tanapp','2026-12-30','お正月のえびしを見る','朝10時ごろ、Claudeが見本を見せる。よければ「OK」',C+'a5ed76bb-cdbf-3a5b-bb05-cbe788e529b0','チャット「合体かるたのミニアイテム」'),
 d('do-tangoro-1230','tangoro','2026-12-30','transportに固定コメントを付ける','夜8時すぎに、チャットに「固定コメントを付けて」と送る',TAN,f'チャット「{T}」'),
 d('do-tangoro-0101','tangoro','2027-01-01','incredibleに固定コメントを付ける','夜8時すぎに、チャットに「固定コメントを付けて」と送る',TAN,f'チャット「{T}」'),
 d('do-amikake-0102','amikake','2027-01-02','事前登録ページをスマホで見る','直すところか「OK」をClaudeに伝える。日にちはClaudeの案','https://amikake.nattanworks.com','事前登録ページ'),
 d('do-kensetsu-0104','kensetsu','2027-01-04','見せるための1枚を作る','Claudeに「裏付けボードの説明の1枚と、書類の扱いの案を作って」と送る。日にちはClaudeの案',S,'タスク表'),
 d('do-tanapp-0106','tanapp','2027-01-06','ミステリーアイテムを見る','朝10時ごろ、Claudeが見本を作り始める。1/7までに見てOKする',C+'42d0a839-9fdb-3a82-8969-08e041cce6d5','チャット「えびしの部屋」'),
 d('do-kondate-0107','kondate','2027-01-07','注文が送信できているか確かめる','確認メールがなければ、カゴからもう一度送信する',C+'fb146105-af4b-3ac0-b85f-883eec617bc6','チャット「LINEプリント読み取りの続き」','13:00'),
 d('do-kensetsu-0108','kensetsu','2027-01-08','見せる事務所を3か所決める','1/31までに「使いたいか」を聞く。日にちはClaudeの案',S,'タスク表'),
]
if __name__=='__main__':
    import json; print(json.dumps([dict(op='set',path='posts/'+i,data=x) for i,x in ITEMS],ensure_ascii=False))
