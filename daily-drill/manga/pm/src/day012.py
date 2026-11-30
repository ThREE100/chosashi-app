"""毎日ドリル 第12日（夜）記述式（PM-12：建物分割登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-12.json の form から（shinsei.py が読む）。床面積は登記記録のまま写すので計算はない（本文だけ）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-12')

MANGA = dict(
    day=12, problem='PM-12', catch='附属建物を切り離すのは分割',
    intro='附属建物の倉庫を、登記記録上別の一個の建物にする建物分割登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。区分と取り違えないこと、買主は申請人にならないこと、登録免許税は分割後の個数で数えること、分割後の家屋番号と「に分割」「から分割」の書き分けが山場です。床面積は登記記録のまま写すので、計算はありません。',
    header=('毎晩ドリル　漫画で解説', '建物分割登記の申請書', '附属建物を切り離すのは分割'),
    header_scene='a Japanese house and a small storehouse on the next lot, with a land register sheet and an application form on a desk',
    refs=[('facts', 2, '本件の申請には関与しない'), ('notes', 2, '準則第79条'), ('notes', 3, '「何番から分割」の形')],
    pages=[
        tobira('建物分割登記の申請書', '附属建物の倉庫を売るための申請書は？', '倉庫を区分します！', '……区分と分割の違いは？'),
        SH.genzu_page(P, 'PM-12_genzu', '8番に居宅、9番に倉庫', [(T, '倉庫は符号1の附属建物よ'), (S, '倉庫だけ売りたいんですね')],
                      words=['甲建物：居宅（家屋番号8番）', '符号1：倉庫（9番の上）', '倉庫を田中次郎に売る']),
        tsumazuki('倉庫を区分します！', '待ちなさい！', '附属建物を別の1個にするのは？', '分割……でした',
                  ['分割：附属建物を別の1個に', '区分：1棟の一部を区分建物に', '本件は附属建物 → 分割'],
                  'On the card, a house and a small separate storehouse joined by a dotted line, with scissors cutting the dotted line in blue.', '分割と区分'),
        SH.field_page(P, 'purpose', '登記の目的は？', '附属建物を切り離すから建物分割登記'),
        SH.field_page(P, 'attach', '抵当権者の承諾は？', '両方に残すから要らないの'),
        SH.field_page(P, 'applicant', '田中次郎さんも申請人？', 'まだ登記名義人じゃないの'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけですね', 'そう。写し間違いだけ注意'),
        SH.field_page(P, 'tax', '1件だから1,000円？', '分割「後」の2個で2,000円よ'),
        SH.table_page(P, 'bld', ['分割前の主である建物', '分割前の附属建物 符号1'], '附属建物の原因は？', '注の3の②。「9番に分割」よ', 'PM-12_hyou_mae',
                      title='建物の表示：分割前の行', narr='注の3の①②：登記記録のとおり'),
        SH.table_page(P, 'bld', ['分割後の甲建物'], '所在は8番地だけ？', '倉庫が抜けたから8番地だけよ', 'PM-12_hyou_kou',
                      title='建物の表示：分割後の甲建物', narr='注の3の③：所在が変わる'),
        SH.table_page(P, 'bld', ['分割後の乙建物'], '家屋番号は9番？', '9番の上に1個だけだから9番よ', 'PM-12_hyou_otsu',
                      title='建物の表示：分割後の乙建物', narr='注の3の④：「8番から分割」'),
        SH.kansei_page(P, 'PM-12_kansei', '全部うまった！', '「に」と「から」を見直して'),
        matome('この問題のポイント', ['附属建物を切り離すのは分割', '申請人は登記名義人だけ', '登録免許税は分割後の2個で2,000円', '分割後の倉庫の家屋番号は9番', '「9番に分割」「8番から分割」'],
               '区分の罠、もう平気！', 'まず附属建物かどうかを見るの'),
    ],
)
