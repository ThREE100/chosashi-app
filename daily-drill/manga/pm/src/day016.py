"""毎日ドリル 第16日（夜）記述式（PM-16：附属建物を有する主である建物が滅失したときの建物表題部変更登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-16.json の form から（shinsei.py が読む）。床面積は登記記録のまま写すので計算はない（本文だけ）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-16')

MANGA = dict(
    day=16, problem='PM-16', catch='附属建物が残れば滅失登記ではない',
    intro='主である建物（居宅）を取り壊し、附属建物の倉庫だけが残ったときの申請書を、欄ごとに「何を・なぜ」書くかで追います。附属建物が残るので建物滅失登記ではなく建物表題部変更登記になること、倉庫を主である建物として書き起こすこと、所在が21番地だけになること、日付は取壊しの日であることが山場です。床面積は登記記録のまま写すので、計算はありません。',
    header=('毎晩ドリル　漫画で解説', '主である建物の取壊しと表題部変更', '附属建物が残れば滅失登記ではない'),
    header_scene='an empty lot where a house was demolished next to a remaining small storehouse, with a land register sheet and an application form on a desk',
    refs=[('facts', 2, 'そのまま21番の土地の上に残っており'), ('notes', 2, '変更した欄の番号は付けない'), ('notes', 3, '答案用紙にない')],
    pages=[
        tobira('主である建物の取壊し', '居宅を取り壊し倉庫が残った申請書は？', '建物滅失登記です！', '……倉庫はどうなった？'),
        SH.genzu_page(P, 'PM-16_genzu', '点線が取り壊した居宅', [(T, '倉庫は21番に残ってるわ'), (S, '20番は更地なんですね')],
                      words=['主である建物：居宅（取壊し）', '符号1：倉庫（残っている）', '取壊し：令和8年10月5日']),
        tsumazuki('建物滅失登記です！', '待ちなさい！', '事実関係の2を読んで。倉庫は？', 'そのまま残っている……',
                  ['附属建物が残っている', '→ 登記記録は滅失しない', '→ 建物表題部変更登記'],
                  'On the card, a crossed-out house and a remaining small storehouse circled in blue.', '滅失か変更か'),
        SH.field_page(P, 'purpose', '登記の目的は？', '登記記録は残るから表題部変更よ'),
        SH.field_page(P, 'attach', '所有権証明情報は？', '床面積が増えないから要らないの'),
        SH.field_page(P, 'applicant', '期限はいつまで？', '取壊しの日から1月以内よ'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけですね', 'そう。写し間違いだけ注意'),
        SH.table_page(P, 'bld', ['旧・主である建物'], '原因の日付は？', '取り壊した10月5日よ', 'PM-16_hyou_kyuu',
                      title='建物の表示：旧・主である建物', narr='注の2の①：「取壊し」'),
        SH.table_page(P, 'bld', ['新・主である建物'], '①②③は付ける？', '全部書き起こすから付けないの', 'PM-16_hyou_shin',
                      title='建物の表示：新・主である建物', narr='注の2の②：全部書き起こす'),
        SH.table_page(P, 'bld', ['符号1の附属建物（変更前）'], '附属建物の行の原因は？', '同じ「主である建物に変更」よ', 'PM-16_hyou_fuzoku',
                      title='建物の表示：附属建物の行', narr='注の2の③：登記記録のとおり'),
        SH.kansei_page(P, 'PM-16_kansei', '全部うまった！', '所在が21番地だけか見て'),
        matome('この問題のポイント', ['附属建物が残れば滅失登記ではない', '倉庫を主である建物として書き起こす', '書き起こす行に①②③は付けない', '所在は21番地だけになる', '日付は取壊しの10月5日'],
               '滅失登記の罠、もう平気！', '残る建物があるかを見るのよ'),
    ],
)
