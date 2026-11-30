"""毎日ドリル 第2日（夜）記述式（PM-02：土地分筆登記の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-02.json の form から（shinsei.py が読む）。地積は座標法（本文）・対角線（別解）・電卓版で出す。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-02')
AREAS = [('（イ）', ['A', 'B', 'E', 'F']), ('（ロ）', ['F', 'E', 'C', 'D'])]
DK_PAGES, DK_STEPS, DK_CHECKS, DK_CALC = SH.dk_area_pages(
    P, 'PM-02', AREAS, [(S, '点の名前と記憶の文字は同じ？'), (T, '今日は同じ。違う日は表で確かめて')],
    ('対角線を選べば1回で出る！', 'ABEFなら対角線はAEとBFね'))
DK_PAGES.insert(0, tobira('電卓で地積を出す', '（イ）と（ロ）の地積を電卓で', '座標法の表、全部打つの？', '対角線なら1回よ'))

MANGA = dict(
    day=2, problem='PM-02', catch='申請人は売主、地積は切り捨て',
    intro='土地分筆登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。買主は申請人にならないこと、分筆前の行の地積は登記記録のまま書くこと、（イ）（ロ）の地積は座標法で出して小数第2位未満を切り捨てることが山場です。最後に、地積を対角線のたすき掛けで出す別解と、電卓（F-789SG）の版も載せました。',
    header=('毎晩ドリル　漫画で解説', '土地分筆登記の申請書', '申請人は売主　地積は切り捨て'),
    header_scene='a plot of land divided by a red dashed line, boundary stakes, and an application form on a desk',
    wrong_values=['169.91'],
    refs=[('facts', 8, '本件の申請には関与しない'), ('notes', 2, '登記記録のとおりに書く'), ('notes', 3, '登記識別情報及び印鑑証明書は、本件の申請では提供しない')],
    calc=SH.area_calc(P, AREAS[0][1]) + SH.area_calc(P, AREAS[1][1]) + SH.diag_calc(P, AREAS[0][1]) + SH.diag_calc(P, AREAS[1][1]) + DK_CALC,
    betsukai=dict(title='別解：地積を対角線のたすき掛けで出す', total=16,
                  note='別解の版は全16ページ。10〜12ページ目（座標法の全体像と表）だけを、四角形の対角線2本のたすき掛け（u の X × v の Y − u の Y × v の X）÷ 2 で出す解き方に差し替えた版。ほかのページは本文と同じ画像を使う。',
                  pages=[(10, SH.diag_intro_page(P, AREAS, 'PM-02_diag_zentai', '対角線は2本だけ？', '四角形ならね。表より短いの')),
                         (11, SH.diag_page(P, AREAS[0][1], '（イ）', '座標法と同じ169.90！', '四角形なら対角線が速いのよ')),
                         (12, SH.diag_page(P, AREAS[1][1], '（ロ）', 'こっちも139.19！', '対角線は向かい合う点どうしね'))]),
    dentaku=dict(label='電卓版', title='電卓版：（イ）（ロ）の地積を電卓（F-789SG）で出す', total=len(DK_PAGES), steps=DK_STEPS, checks=DK_CHECKS,
                 note=f'電卓版は全{len(DK_PAGES)}ページの単独で読む版。点を記憶し、四角形の対角線2本の Conjg の積の i の係数を2で割って地積を出す。キーと画面の図は Claude が計算し直して作った正確な図。',
                 pages=[(k, pg) for k, pg in enumerate(DK_PAGES, 1)]),
    pages=[
        tobira('土地分筆登記の申請書', '10番を2つに分ける申請書の空欄は？', '買主さんも申請人ですね！', '……誰の土地？'),
        SH.genzu_page(P, 'PM-02_genzu', '10番を分筆線EFで2つに', [(T, '北が（イ）、南の（ロ）を売るの'), (S, '分筆線はEとFを結ぶ線ですね')],
                      words=['所有者：山田太郎', '（ロ）を田中花子に売る', '測量：令和8年10月8日']),
        tsumazuki('申請人は田中花子さんも！', '待ちなさい！', '事実関係の8を読んで。花子さんは？', '本件の申請には関与しない……',
                  ['分筆の申請人', '＝ 所有権の登記名義人だけ', '買主はまだ登記名義人ではない'],
                  'On the card, a land register page with the owner name highlighted, and a buyer standing outside a dotted line.', '申請人は誰か'),
        SH.field_page(P, 'purpose', '登記の目的は何て書くの？', '土地を分けるから土地分筆登記よ'),
        SH.field_page(P, 'attach', '登記識別情報は要らない？', '注の3。今回は出さないと決まってるの',
                      extra=['（登記識別情報・印鑑証明書は出さない）']),
        SH.field_page(P, 'applicant', '山田太郎さんだけでいい？', '分筆は登記名義人しかできないの'),
        SH.copy_page(P, ['date', 'agent'], '日付と提出先も写すだけ？', '問題文どおり。写し間違いに注意'),
        SH.field_page(P, 'tax', '1,000円じゃないの？', '分筆「後」の個数。2個で2,000円',
                      extra=['分筆後の個数 2個 × 1,000円']),
        SH.table_page(P, 'land', ['分筆前'], '分筆前の地積も計算する？', 'いいえ。登記記録のとおり書くの', 'PM-02_hyou_mae',
                      title='土地の表示：分筆前の行', narr='注の2の①：登記記録のとおり'),
        SH.zahyou_intro_page(P, AREAS, 'PM-02_zahyou_zentai', '（ロ）も同じ回り方？', 'そう。F→E→C→D→Fよ'),
        SH.zahyou_page(P, AREAS[0][1], 'PM-02_zahyou_i', '（イ）', '169.9084だから169.91？', '地積は切り捨て。169.90よ'),
        SH.zahyou_page(P, AREAS[1][1], 'PM-02_zahyou_ro', '（ロ）', '139.1996は139.19ですね', 'そう。宅地は小数第2位まで'),
        SH.table_page(P, 'land', ['（イ）'], '所在と地目は書かない？', '変わる地番と地積だけ。①③を付けて', 'PM-02_hyou_i',
                      title='土地の表示：（イ）の行', narr='注の2の②：変わる欄だけ'),
        SH.table_page(P, 'land', ['（ロ）'], '（ロ）は全部書くんですね', '新しい土地だから全部書くの', 'PM-02_hyou_ro',
                      title='土地の表示：（ロ）の行', narr='注の2の③：全部書く'),
        SH.kansei_page(P, 'PM-02_kansei', '空欄が全部うまった！', '地番と原因の書き分けを見直して'),
        matome('この問題のポイント', ['申請人は登記名義人の山田太郎だけ', '登録免許税は分筆後の2個で2,000円', '分筆前の行は登記記録の地積', '（イ）は変わる地番・地積と①③の原因', '地積は座標法で出して切り捨て'],
               '買主に引っかからない！', '本番もまず登記名義人を見るのよ'),
    ],
)
