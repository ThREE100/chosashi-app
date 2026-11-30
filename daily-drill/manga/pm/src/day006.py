"""毎日ドリル 第6日（夜）記述式（PM-06：建物表題部変更登記〈増築〉の申請書）の学習まんがの台本。
答え・根拠は evening/problems/PM-06.json の form から（shinsei.py が読む）。床面積は普通の四則計算なので、本文の中で式と電卓のキーを見せる。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH

P = SH.problem('PM-06')

MANGA = dict(
    day=6, problem='PM-06', catch='増築後の床面積は全体で1回だけ切り捨て',
    intro='増築による建物表題部変更登記の申請書を、欄ごとに「何を・なぜ」書くかで追います。増築後の1階の床面積を、全体で計算してから1回だけ切り捨てること、出窓を床面積に入れないこと、原因に③だけを冠記することが山場です。床面積は普通の掛け算・足し算なので、電卓のキーも同じページに添えました。',
    header=('毎晩ドリル　漫画で解説', '増築の表題部変更登記', '床面積は全体で1回だけ切り捨て'),
    header_scene='a two-story Japanese house with a new one-story room added on the east side, a floor plan sheet, and an application form',
    wrong_values=['72.86'],
    refs=[('notes', 2, '増築後の各階の床面積'), ('facts', 4, '出窓'), ('notes', 3, '変更しない事項の欄は空欄')],
    pages=[
        tobira('増築の表題部変更登記', '東に居室を増築した建物の申請書は？', '前の床面積に足すだけ！', '……どこで切り捨てる？'),
        SH.genzu_page(P, 'PM-06_genzu', '各階平面図（斜線が増築部分）', [(T, '1階の東に増築したの'), (S, '2階は変わらないんですね')]),
        tsumazuki('57.96 ＋ 14.90 で72.86！', '待ちなさい！', '切り捨てた数どうしを足していい？', '全体で計算してから……',
                  ['増築後の1階を全体で計算', '最後に1回だけ切り捨て'],
                  'On the card, two crossed-out partial results being added, and one whole floor outline with a single result circled in blue.', '床面積の切り捨て'),
        SH.field_page(P, 'purpose', '登記の目的は？', '床面積が変わるので建物表題部変更登記'),
        SH.field_page(P, 'attach', '住所証明情報は？', '別表十四の項にないの。表題登記と違う'),
        SH.field_page(P, 'applicant', '工務店さんは申請人？', '所有者の高橋誠さんだけよ'),
        SH.copy_page(P, ['date', 'agent'], 'ここは写すだけですね', 'そう。写し間違いだけ注意'),
        SH.field_page(P, 'kaoku', '家屋番号は書くの？', 'もうある建物だから15番3と書くの'),
        SH.fig_board_page(P, 'PM-06_menseki', '床面積：増築後の1階', '増築後の1階を、図の寸法で全体で計算し、1回だけ切り捨てる。出窓は入れない。', '増築後の1階を全体で',
                          ['もとの部分 9.10 × 6.37 ＝ 57.967', '斜線の増築部分 2.73 × 5.46 ＝ 14.9058', '合計 72.8728 → 72.87', '電卓：9.1 [×] 6.37 [+] 2.73 [×] 5.46 [=]'],
                          [(S, '出窓は入れない？'), (T, '高さ1.2m、床から0.9m。入れないの')]),
        SH.table_page(P, 'bld', ['変更前'], '変更前は登記記録どおり？', 'そう。1階57.96、2階41.40よ', 'PM-06_hyou_mae',
                      title='建物の表示：変更前の行', narr='注の3の①：登記記録のとおり'),
        SH.table_page(P, 'bld', ['変更後'], '2階も書くの？', '床面積の欄は各階をまとめて書くの', 'PM-06_hyou_ato',
                      title='建物の表示：変更後の行', narr='変わる床面積と③の原因だけ',
                      note_words=['原因の日付は工事が完了した10月3日']),
        SH.kansei_page(P, 'PM-06_kansei', '③だけ付ければいいんだ', '種類・構造は変わってないものね'),
        matome('この問題のポイント', ['増築後の1階は全体で1回だけ切り捨て', '出窓は床面積に入れない', '原因は③、日付は工事完了の日', '家屋番号は15番3と書く', '住所証明情報は要らない'],
               '足してから切り捨て、覚えた！', '部分ごとに丸めないのが鉄則よ'),
    ],
)
