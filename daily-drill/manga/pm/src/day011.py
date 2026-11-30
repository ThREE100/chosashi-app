"""毎日ドリル 第11日（夜）記述式（PM-11：建物合併〈附属合併〉の登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-11.json の form から（shinsei.py が読む）。床面積は登記記録のまま写すので計算はない（本文だけ）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-11')

MANGA = dict(
    day=11, problem='PM-11', catch='同じ抵当権なら合併できる',
    intro='車庫（甲建物）を居宅（乙建物）の附属建物にする建物合併登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。抵当権があっても共同担保の同じ抵当権なら合併できること、登記識別情報は1個で足りること、登録免許税は合併後の個数で数えること、原因の「に合併」「を合併」の書き分けが山場です。床面積は登記記録のまま写すので、計算はありません。',
    header=('毎晩ドリル　漫画で解説', '建物合併（附属合併）の申請書', '同じ抵当権なら合併できる'),
    header_scene='a Japanese house and a small separate garage next to it, with two land register sheets and an application form on a desk',
    refs=[('facts', 4, '共同担保'), ('notes', 2, '「何番に合併」の形'), ('notes', 3, '必要な最小限の数だけ書く')],
    pages=[
        tobira('建物合併の申請書', '車庫を居宅の附属建物にする申請書は？', '抵当権があるから無理！', '……どんな抵当権？'),
        SH.genzu_page(P, 'PM-11_genzu', '7番に居宅、6番に車庫', [(T, '車庫は家族の駐車場よ'), (S, '通路でつながってない')],
                      words=['乙建物：居宅（7番）', '甲建物：車庫（6番）', '合併後は居宅が主である建物']),
        tsumazuki('抵当権があるから合併不可！', '待ちなさい！', '事実関係の4を読んで。どんな抵当権？', '同じ抵当権の共同担保……',
                  ['原則：抵当権があると合併できない', '例外：受付・原因が同じ担保権', '→ 合併できる'],
                  'On the card, two small house icons tied together by one blue ribbon labeled with the same receipt number.', '合併の制限'),
        SH.field_page(P, 'purpose', '附属建物にするのは合併？', '附属合併も建物合併登記よ'),
        SH.field_page(P, 'attach', '登記識別情報は2つ？', '注の3。いずれか1個で足りるの'),
        SH.field_page(P, 'applicant', '花子さんも申請人？', '土地を貸してるだけ。太郎さんだけよ'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけですね', 'そう。写し間違いだけ注意'),
        SH.field_page(P, 'tax', '2個だから2,000円？', '合併「後」の1個で1,000円よ'),
        SH.table_page(P, 'bld', ['甲建物', '乙建物'], '甲建物の原因は？', '注の2の①。「7番に合併」と書くの', 'PM-11_hyou_mae',
                      title='建物の表示：合併前の行', narr='注の2の①②：登記記録のとおり'),
        SH.table_page(P, 'bld', ['合併後の主である建物'], '所在は2つ書く？', '主である建物の7番地が先よ', 'PM-11_hyou_shu',
                      title='建物の表示：合併後の主である建物', narr='注の2の③：所在は主である建物から'),
        SH.table_page(P, 'bld', ['附属建物 符号1'], '原因に日付は？', '合併には日付を書かないの', 'PM-11_hyou_fuzoku',
                      title='建物の表示：附属建物の行', narr='注の2の④：「6番を合併」'),
        SH.kansei_page(P, 'PM-11_kansei', '全部うまった！', '「に」と「を」を見直して'),
        matome('この問題のポイント', ['同じ抵当権（共同担保）なら合併できる', '登記識別情報は1個で足りる', '登録免許税は合併後の1個で1,000円', '甲建物は「7番に合併」、附属は「6番を合併」', '所在は主である建物の地番から'],
               '抵当権の罠、もう平気！', '受付番号まで見比べるのよ'),
    ],
)
