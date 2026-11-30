"""毎日ドリル 第9日（夜）記述式（PM-09：分筆の地積測量図の作図）の学習まんがの台本。
座標・答えは evening/problems/PM-09.json から。本文＝辺の長さは √(Xの差² ＋ Yの差²)、地積は座標法の表、作図は書くものの順に。
別解＝地積を対角線のたすき掛けで、電卓版＝点を記憶して Abs と対角線で出す（F-789SG）。完成形の図はドリルの解答と同じ作図。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH
import dentaku as DK

P = SH.problem('PM-09')
I1, I2 = ['A', 'B', 'F', 'E'], ['E', 'F', 'C', 'D']
SIDES = ['AB', 'BF', 'FC', 'CD', 'DE', 'EA', 'EF']
Z = SH.points_c(P)


def side(a, b):
    d = Z[b] - Z[a]
    return f'{a}{b}：√({abs(d.real):.2f}² ＋ {abs(d.imag):.2f}²) ＝ {abs(d):.4f}'[:-1] + '… → ' + f'{abs(d):.2f}'


CALC = [c for a, b in SIDES for c in [(f'abs(({b} - {a}).real)', f'{abs((Z[b] - Z[a]).real):.2f}'), (f'abs(({b} - {a}).imag)', f'{abs((Z[b] - Z[a]).imag):.2f}'),
                                       (f'abs({b} - {a})', f'{abs(Z[b] - Z[a]):.4f}'[:-1] + '…')]]
CALC += SH.area_calc(P, I1) + SH.area_calc(P, I2) + SH.diag_calc(P, I1) + SH.diag_calc(P, I2)
CALC += [('159.24 + 176.11', '335.35'), ('335.75 - 335.35', '0.40'), ('19.41 * 4', '77.64'), ('8.13 * 4', '32.52'), ('9.17 * 4', '36.68')]

DK_PAGES, DK_STEPS, DK_CHECKS, DK_CALC = SH.dk_area_pages(
    P, 'PM-09', [('12番1', I1), ('12番2', I2)], [(S, '記憶の文字と点の名前が同じ！'), (T, '今日は A〜F の6つにそろうの')],
    ('長さも面積も電卓で！', '記憶さえすれば一気よ'), order='ABCDEF')
LEN_STEPS = [dict(title=f'辺{a}{b}', toks=['abs', b, '-', a, ')']) for a, b in SIDES]
DK_STEPS = DK_STEPS + LEN_STEPS
DK_RUN, _ = DK.run(DK_STEPS, {})
DK_PAGES.insert(-1, SH.dk_page('電卓版：辺の長さ①', '記憶した点の差の Abs で、外周の4本の長さを出し、四捨五入する。', 'Abs(後の点 − 前の点)',
                               SH.dk_fig('PM-09_dk_hen1', DK_RUN, [s['title'] for s in LEN_STEPS[:4]]),
                               ['AB 19.41、BF 8.13', 'FC 9.17、CD 19.41'],
                               [(S, '√の式より速い！'), (T, 'Absが三平方をしてくれるの')]))
DK_PAGES.insert(-1, SH.dk_page('電卓版：辺の長さ②', '残りの3本（分筆線EFを含む）も同じように出す。', '分筆線EFも忘れずに',
                               SH.dk_fig('PM-09_dk_hen2', DK_RUN, [s['title'] for s in LEN_STEPS[4:]]),
                               ['DE 9.00、EA 8.30', 'EF 19.40'],
                               [(S, '9.00は0も書く？'), (T, '小数第2位までそろえるの')]))
DK_PAGES[-1] = matome('電卓で長さと地積を出す順', ['[MODE] [2] で複素数モード', '点を X ＋ Yi で A〜F に記憶', 'Conjg(対角線) × 対角線、i の係数 ÷ 2', 'Abs(後の点 − 前の点) で辺の長さ'],
                      '長さも面積も電卓で！', '記憶さえすれば一気よ')
DK_PAGES.insert(0, tobira('電卓で長さと地積を出す', '7本の辺と2つの地積を電卓で', '三平方を7回も？', 'Absなら一発よ'))
DK_CHECKS += [(f'辺{a}{b}', 'r2(v.real)', f'{abs(Z[b] - Z[a]):.2f}') for a, b in SIDES]

PAGES = [
    tobira('地積測量図を描く', '分筆の地積測量図に書くものは？', '基準点は描かなくていい！', '……条件の4は？'),
    SH.genzu_page(P, 'PM-09_genzu', '12番を分筆線EFで2つに', [(T, '北が12番1、南が12番2よ'), (S, 'T1・T2は市道の上ですね')],
                  words=['A〜F：座標値あり', 'E・F：金属標を設置', '縮尺250分の1（1m＝4mm）']),
    tsumazuki('T1・T2は描かなくていい！', '待ちなさい！', '条件の4を読んで。何を記録する？', '位置・名称・座標値……',
              ['基準にした点 T1・T2', '位置・名称・座標値を', '地積測量図に記録する'],
              'On the card, a small map with two triangle marks labeled with coordinate values, circled in blue.', '基本三角点等'),
    SH.board_page('縮尺の換算', '縮尺250分の1では1mが4mm。辺の長さを用紙の上の長さに直してから描く。', '250分の1：1m ＝ 4mm',
                  ['AB 19.41m → 77.64mm', 'BF 8.13m → 32.52mm', 'FC 9.17m → 36.68mm', '用紙は実物と同じ大きさ'],
                  [(S, '4倍すればいい？'), (T, 'mをmmに直して4倍よ')]),
    SH.fig_board_page(P, 'PM-09_hen_1', '辺の長さ①：外周の北と東', '座標の差から三平方の定理で長さを出し、小数第3位を四捨五入する。どの辺かは図で確かめる。', '√(Xの差² ＋ Yの差²)',
                      [side('A', 'B'), side('B', 'F'), side('F', 'C')],
                      [(S, 'ABとCDは同じ長さ？'), (T, '計算して確かめるのよ')], max_h=420),
    SH.fig_board_page(P, 'PM-09_hen_2', '辺の長さ②：南・西と分筆線', '残りの4本も同じ式で出す。分筆線EFも書く。', '7本すべて小数第2位まで',
                      [side('C', 'D'), side('D', 'E'), side('E', 'A'), side('E', 'F')],
                      [(S, 'EFも図に書く？'), (T, '分筆線も筆界になるからよ')], max_h=420),
    SH.zahyou_intro_page(P, [('12番1', I1), ('12番2', I2)], 'PM-09_zahyou_zentai', '12番2も同じ回り方？', 'E→F→C→D→Eよ'),
    SH.zahyou_page(P, I1, 'PM-09_zahyou_1', '12番1', '159.2474は159.24？', 'そう。切り捨てよ'),
    SH.zahyou_page(P, I2, 'PM-09_zahyou_2', '12番2', '176.1151は176.11', '座標法と書くのも忘れずに'),
    SH.board_page('分筆後の地積の確かめ', '分筆後の合計と登記記録の地積を比べ、条件の5で更正が要らないことを確かめる。', '合計と登記記録の差',
                  ['159.24 ＋ 176.11 ＝ 335.35', '登記記録 335.75 との差 0.40', '条件の5：甲2の範囲内', '→ 地積の更正は要らない'],
                  [(S, '差が小さくて安心'), (T, '本番は表で確かめるのよ')]),
    SH.board_page('書くもの①：枠と土地', '規則第77条で地積測量図に書くものを、枠・土地の順に確かめる。', '枠と土地の形',
                  ['所在：A市B町四丁目', '地番：12番1、12番2', '方位（北）と縮尺 1/250', '隣接地：市道・11番・13番・14番'],
                  [(S, '北は地番がない？'), (T, '市道と書くの')]),
    SH.board_page('書くもの②：数と記号', '辺の長さ・地積・座標値・境界標・基準点・測量の年月日を書く。', '数と記号を書き落とさない',
                  ['辺の長さ7本、地積と求積方法（座標法）', '筆界点 A〜F の座標値', '境界標の符号と種類', 'T1・T2、測量 令和8年10月22日'],
                  [(S, '書くものが多い！'), (T, '規則の順に指で追うのよ')]),
    SH.draw_page(P, 'PM-09_kansei', '全部書けた！', '縮尺の長さを定規で確かめて'),
    matome('この問題のポイント', ['縮尺250分の1は1m＝4mm', '辺の長さは座標から、7本とも', '地積は座標法で切り捨て', '基準点 T1・T2 の位置・名称・座標値', '境界標の符号と種類、測量の年月日'],
           '基準点の罠、もう平気！', '規則第77条を順に追うのよ'),
]

MANGA = dict(
    day=9, problem='PM-09', catch='基準点も地積測量図に書く',
    intro='分筆の地積測量図を、縮尺250分の1で作図します。辺の長さを座標から三平方の定理で、地積を座標法の表で出してから、規則第77条で書くものを枠・土地・数・記号の順に確かめ、最後に完成形の図で見直します。地積を対角線のたすき掛けで出す別解と、長さと地積を電卓（F-789SG）で出す版も載せました。',
    header=('毎晩ドリル　漫画で解説', '分筆の地積測量図の作図', '基準点も地積測量図に書く'),
    header_scene='a drafting desk with a ruler, a pencil and a land survey drawing of a rectangle split by a red line',
    refs=[('conditions', 4, '位置・名称・座標値を記録する'), ('notes', 2, '縮尺250分の1'), ('conditions', 5, '小数第2位未満を切り捨てる')],
    calc=CALC + DK_CALC,
    betsukai=dict(title='別解：地積を対角線のたすき掛けで出す', total=len(PAGES),
                  note=f'別解の版は全{len(PAGES)}ページ。7〜9ページ目（座標法の全体像と表）だけを、四角形の対角線2本のたすき掛け（Conjg(対角線) × 対角線 の i の係数）÷ 2 で出す解き方に差し替えた版。ほかのページは本文と同じ画像を使う。',
                  pages=[(7, SH.diag_intro_page(P, [('12番1', I1), ('12番2', I2)], 'PM-09_diag_zentai', '対角線は2本だけ？', '四角形ならね。表より短いの')),
                         (8, SH.diag_page(P, I1, '12番1', '座標法と同じ159.24！', '四角形なら対角線が速いの')),
                         (9, SH.diag_page(P, I2, '12番2', 'こっちも176.11！', '対角線は向かい合う点どうしね'))]),
    dentaku=dict(label='電卓版', title='電卓版：辺の長さと地積を電卓（F-789SG）で出す', total=len(DK_PAGES), steps=DK_STEPS, checks=DK_CHECKS,
                 note=f'電卓版は全{len(DK_PAGES)}ページの単独で読む版。点A〜Fを同じ文字の記憶に入れ、Abs で辺の長さ、四角形の対角線2本の Conjg の積の i の係数を2で割って地積を出す。キーと画面の図は Claude が計算し直して作った正確な図。',
                 pages=[(k, pg) for k, pg in enumerate(DK_PAGES, 1)]),
    pages=PAGES,
)
