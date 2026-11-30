"""毎日ドリル 第15日（夜）記述式（PM-15：土地合筆登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-15.json の form から（shinsei.py が読む）。合筆後の地積は登記記録の地積を足すだけで、座標で測り直さない（本文だけ）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-15')

MANGA = dict(
    day=15, problem='PM-15', catch='合筆後の地積は登記記録の合計',
    intro='隣り合う5番と6番の土地を1筆にする土地合筆登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。共同担保の同じ抵当権なら合筆できること、合筆後の地積は登記記録の地積を足すこと（座標で測り直さない）、地積測量図は要らないこと、登録免許税は合筆後の1個で数えることが山場です。',
    header=('毎晩ドリル　漫画で解説', '土地合筆登記の申請書', '合筆後の地積は登記記録の合計'),
    header_scene='two neighboring plots of land merged into one, with a land register sheet and an application form on a desk',
    calc=[('165 + 132', '297.00')],
    refs=[('facts', 3, '共同担保'), ('facts', 4, '新たな測量は行わない'), ('notes', 2, '「何番に合筆」の形')],
    pages=[
        tobira('土地合筆登記の申請書', '5番と6番を1筆にする申請書は？', '地積は座標で測り直す！', '……測量はした？'),
        SH.genzu_page(P, 'PM-15_genzu', '北が5番、南が6番', [(T, '抵当権は2筆とも同じ共同担保よ'), (S, 'それなら合筆できるんですね')],
                      words=['5番：宅地 165.00㎡', '6番：宅地 132.00㎡', '同じ抵当権（共同担保）']),
        tsumazuki('地積は座標で測り直す！', '待ちなさい！', '事実関係の4を読んで。測量は？', '新たな測量は行わない……',
                  ['合筆は登記記録の地積を足す', '165.00 ＋ 132.00 ＝ 297.00', '地積測量図も要らない'],
                  'On the card, two land register sheets with their areas added in blue; a surveying instrument is crossed out in red.', '合筆後の地積'),
        SH.field_page(P, 'purpose', '登記の目的は？', '1筆にまとめるから土地合筆登記'),
        SH.field_page(P, 'attach', '地積測量図は要る？', '合筆では要らないの'),
        SH.field_page(P, 'applicant', '申請人は太郎さん？', 'そう。所有権の登記名義人よ'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけですね', 'そう。写し間違いだけ注意'),
        SH.field_page(P, 'tax', '2筆で2,000円？', '合筆「後」の1個で1,000円よ'),
        SH.table_page(P, 'land', ['合筆前（合筆先）', '合筆前（6番）'], '6番の原因は？', '注の2の①。「5番に合筆」よ', 'PM-15_hyou_mae',
                      title='土地の表示：合筆前の行', narr='注の2の①②：登記記録のとおり'),
        SH.table_page(P, 'land', ['合筆後'], '地番は5番のまま？', '首位の地番を使うの', 'PM-15_hyou_ato',
                      title='土地の表示：合筆後の行', narr='注の2の③：「③6番を合筆」'),
        SH.kansei_page(P, 'PM-15_kansei', '全部うまった！', '③の冠記を見直して'),
        matome('この問題のポイント', ['同じ抵当権（共同担保）なら合筆できる', '地積は登記記録の合計 297.00', '地積測量図は要らない', '登録免許税は合筆後の1個で1,000円', '「5番に合筆」「③6番を合筆」'],
               '測り直す罠、もう平気！', '合筆は足し算と覚えるのよ'),
    ],
)
