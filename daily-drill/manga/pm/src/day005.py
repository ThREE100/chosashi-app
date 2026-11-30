"""毎日ドリル 第5日（夜）記述式（PM-05：土地地目変更登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-05.json の form から（shinsei.py が読む）。座標の計算はない回なので本文だけ。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-05')

MANGA = dict(
    day=5, problem='PM-05', catch='地目変更の日は利用が始まった日',
    intro='土地地目変更登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。地目が変わった日を造成工事の完了日と取り違えないこと、畑が宅地になると地積の表し方も変わるので②③を冠記すること、建築費用を出した長男が申請人にならないことが山場です。',
    header=('毎晩ドリル　漫画で解説', '土地地目変更登記の申請書', '地目変更の日は利用が始まった日'),
    header_scene='a former vegetable field turned into a house lot with a new house, a parking space, and an application form on a desk',
    refs=[('facts', 2, '同年6月25日に盛土・整地の工事が完了した'), ('facts', 3, '令和8年10月5日に完成し'), ('notes', 2, '地積の欄の記録が変わる場合は、その欄の番号も冠記する'),
          ('notes', 3, '登記識別情報及び印鑑証明書は、本件の申請では提供しない')],
    pages=[
        tobira('土地地目変更登記の申請書', '畑が宅地になった土地の申請書は？', '整地が終わった日に宅地！', '……何に使ってた？'),
        SH.genzu_page(P, 'PM-05_genzu', '5番の土地と、居宅の外形', [(T, '土地全体が居宅の敷地になったの'), (S, '庭と駐車場も同じ敷地ですね')]),
        tsumazuki('地目変更は6月25日です！', '待ちなさい！', '6月25日は何をしていた？', '建物はなく、使い道も……',
                  ['6月25日 整地の完了（使い道はまだ）', '10月5日 居宅が完成、敷地として利用', '→ 宅地になったのは10月5日'],
                  'On the card, a timeline: an empty leveled lot on the left, a finished house with a family on the right; the right date is circled in blue.', '地目変更の日'),
        SH.field_page(P, 'purpose', '登記の目的は？', '地目が変わったから土地地目変更登記'),
        SH.field_page(P, 'attach', '抵当権者の承諾書は？', '要らないの。代理権限証明情報だけ',
                      extra=['農地転用の許可書も要らない']),
        SH.field_page(P, 'applicant', '家を建てた健太さんは？', '土地の登記名義人じゃないの'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけ？', 'そう。日付と事務所を写すのよ'),
        SH.table_page(P, 'land', ['変更前'], '変更前は登記記録どおり？', 'そう。地積も畑のときの283よ', 'PM-05_hyou_mae',
                      title='土地の表示：変更前の行', narr='注の2の①：登記記録のとおり'),
        SH.table_page(P, 'land', ['変更後'], '283が283.00になるの？', '宅地は小数第2位まで表すからよ', 'PM-05_hyou_ato',
                      title='土地の表示：変更後の行', narr='注の2の②：地積も変わるので③も',
                      note_words=['地目の② ＋ 地積の③ を冠記']),
        SH.kansei_page(P, 'PM-05_kansei', '②③の冠記、分かった！', '地積の表し方が変わるのがコツよ'),
        matome('この問題のポイント', ['地目変更の日は利用が始まった日', '整地の完了日ではない', '畑→宅地で地積が283.00に', '原因は②③を冠記', '申請人は登記名義人の山川花子'],
               '日付と冠記、もう迷わない！', '現況と使い道の両方を見るのよ'),
    ],
)
