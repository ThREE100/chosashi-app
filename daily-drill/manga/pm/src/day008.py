"""毎日ドリル 第8日（夜）記述式（PM-08：放射・2直線の交点・辺の上の点、分筆後の地積と地積更正の要否）の学習まんがの台本。
座標・答えは evening/problems/PM-08.json から。本文＝放射（方向角 ＋ 水平角）、交点は点と方向角・tan ＋ i、地積は座標法の表、
別解＝たすき掛けの比で交点、長さ1の矢印で辺の上の点、対角線のたすき掛けで地積、電卓版＝本文と同じ式を F-789SG で。
途中の数は calc で問題データから計算し直す（calc.py）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH
import dentaku as DK

P = SH.problem('PM-08')
FIG_W, FIG_H = 944, 661
FIG_S = (708, 496)
BLUE, GREEN, PURPLE = '#1f5fbf', '#1e8a4c', '#7a3fb0'

H_ = '(40 + 51 / 60 + 46 / 3600)'
a_ = '(tan(argd(K2 - K1)) + 1j)'
b_ = '(tan(argd(S - C)) + 1j)'
DX = f'((K1 * {a_} - C * {b_}) / ({a_} - {b_})).real'
IKE, RO = ['A', 'E', 'F', 'D'], ['E', 'B', 'C', 'F']
CALC = [
    ('argd(T2 - T1) + 360', '270°58′15.68″'), (f'argd(T2 - T1) + 360 + {H_}', '311°50′01.68″'),
    (f'T1 + polar(16.64, argd(T2 - T1) + {H_})', '541.2984… ＋ 318.0018…i'),
    ('K2 - K1', '−11.20 − 0.02i'), ('argd(K2 - K1) + 360', '180°06′08.33″'), ('tan(argd(K2 - K1))', '0.0017…'),
    ('S - C', '−0.40 − 5.80i'), ('argd(S - C) + 360', '266°03′17.33″'), ('tan(argd(S - C))', '14.5'),
    (DX, '540.0628…'), (f'(({DX} - K1) * {a_}).real', '300.0608…'),
    ('argd(B - A)', '91°53′17.48″'), ('A + polar(7.6, argd(B - A))', '559.9495… ＋ 307.6958…i'),
    ('argd(C - D)', '86°02′45.76″'), ('D + polar(7.1, argd(C - D))', '540.5495… ＋ 307.1431…i'),
    ('145.07 + 202.17', '347.24'), ('347.24 - 344.50', '2.74'),
    # 別解
    ('cross(C - K1, S - C)', '94.744'), ('cross(K2 - K1, S - C)', '64.952'), ('cross(C - K1, S - C) / cross(K2 - K1, S - C)', '1.4586…'),
    ('K1 + cross(C - K1, S - C) / cross(K2 - K1, S - C) * (K2 - K1)', '540.0628… ＋ 300.0608…i'),
    ('abs(B - A)', '18.2098…'), ('(B - A) / abs(B - A)', '−0.0329… ＋ 0.9994…i'),
    ('abs(C - D)', '17.9828…'), ('(C - D) / abs(C - D)', '0.0689… ＋ 0.9976…i'),
] + SH.area_calc(P, IKE) + SH.area_calc(P, RO) + SH.diag_calc(P, IKE) + SH.diag_calc(P, RO)

F_C = dict(name='PM-08_houshaku', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['T1', 'T2', 'C'], label_pos={'T1': (20, 50)}, lines=[dict(a='T1', b='T2', style='solid'), dict(a='T1', b='C', style='bold')],
           angles=[dict(at='T1', to='T2', color=BLUE, r=50, text='arg(T2 − T1)', tdx=-70, tdy=90, anchor='end'),
                   dict(at='T1', to='C', color=GREEN, r=80, text='＋ 40°51′46″', tdx=0, tdy=-170, anchor='middle')])
F_D = dict(name='PM-08_kouten_d', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['K1', 'K2', 'S', 'C', 'D'], lines=[dict(a='K1', b='D', style='solid'), dict(a='C', b='D', style='solid'), dict(a='K2', b='D', style='bold'), dict(a='S', b='D', style='bold')],
           angles=[dict(at='K1', to='K2', color=BLUE, r=50, text='a（K1→K2）', tdx=30, tdy=40),
                   dict(at='C', to='S', color=GREEN, r=50, text='b（C→S）', tdx=-30, tdy=80, anchor='end')])
F_EF = dict(name='PM-08_ef', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
            points=['A', 'B', 'C', 'D', 'E', 'F'], lines=[dict(a='A', b='B', style='solid'), dict(a='B', b='C', style='solid'), dict(a='C', b='D', style='solid'),
                                                          dict(a='D', b='A', style='solid'), dict(a='E', b='F', style='bold')])


def wb(caption, aim, narr, words, talk, fig=None):
    """図（あれば）・ホワイトボード・会話のページ"""
    panels = []
    if fig:
        panels.append(dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration=narr, fig=fig))
        panels.append(dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the result line is highlighted in yellow.', words=words))
        lay = 'Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.'
    else:
        panels.append(dict(size='large, top 65 percent', art='A whiteboard with short formula lines in dark navy; the result line is highlighted in yellow.', narration=narr, words=words))
        lay = 'Two panels: one large whiteboard panel filling the top 65 percent, and a short strip at the bottom.'
    panels.append(dict(size='short strip, bottom', art='The student writes in her notebook; the teacher points with one wing.', chars='student left, teacher right', talk=talk))
    return dict(caption=caption, aim=aim, layout=lay, panels=panels)


GAIYOU = dict(caption='全体像：4つの点から地積更正の要否まで', aim='細かい計算の前に、何を・どの順で出すかの全体像をつかむ。',
              layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
              panels=[dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration='C → D → E・F → 地積 → 公差',
                           fig=dict(name='PM-08_gaiyou', kind='mondai', rect=(40, 110, FIG_W, FIG_H))),
                      dict(size='wide, middle', art='A whiteboard with six numbered short lines in dark navy.',
                           words=['① C：T1からの放射', '② D：K1K2とCSの交点', '③ E・F：辺の上の点', '④ （イ）（ロ）を座標法で',
                                  '⑤ 合計と登記記録の差', '⑥ 誤差の限度と比べる']),
                      dict(size='short strip, bottom', art='The student counts the steps on her fingers; the teacher nods.', chars='student left, teacher right',
                           talk=[(S, 'Dに C が要るんですね'), (T, 'だから C から出すの')])])

PAGES = [
    tobira('地積更正は要る？', '分筆後の地積と登記記録の差は？', '差2.74なら甲3で大丈夫！', '……どの地域？'),
    dict(caption='図で見る：本件土地と既知点', aim='問題の図で、与えられた点・求める点・既知点を見分ける。',
         layout='Three panels: one tall panel filling the top 60 percent holding an exact figure, a wide panel in the middle, and a short strip at the bottom.',
         panels=[dict(size='tall, top 60 percent', art='A clean panel with only the attached exact figure in it.', narration='黒丸が与えられた点、白丸が求める点',
                      fig=dict(name='PM-08_mondai', kind='mondai', rect=(40, 110, FIG_W, FIG_H))),
                 dict(size='wide, middle', art='The teacher points at the boundary marks K1, K2 and S with one wing; the student leans in.', chars='student left, teacher right',
                      talk=[(T, 'K1・K2・Sは隣の測量図の点'), (S, 'ブロック塀は使わない！')]),
                 dict(size='short strip, bottom', art='The teacher holds up one feather like a pointer.', chars='teacher only',
                      talk=[(T, '注の4。塀は筆界の根拠にしないの')])]),
    tsumazuki('差2.74は甲3の3.45以内！', '待ちなさい！', '本件土地はどの地域？', '市街地地域……甲2だ',
              ['市街地地域 → 甲2まで', '344.50の行：甲2は1.72', '2.74 ＞ 1.72 → 更正が必要'],
              'On the card, a small table with two columns; the 甲2 column is circled in blue and the 甲3 column is crossed out in red.', '誤差の限度の列'),
    GAIYOU,
    wb('①：点C（放射）', 'T1からT2への方向角に水平角を足した向きへ、16.64m進んで C を出す。', 'C ＝ T1 ＋ 16.64∠(方向角 ＋ 水平角)',
       ['arg(T2 − T1) ＝ 270°58′15.68″', '＋ 40°51′46″ ＝ 311°50′01.68″', 'C ＝ 541.2984… ＋ 318.0018…i', 'C（541.30, 318.00）'],
       [(S, '時計回りだから足す'), (T, 'そう。後視からの角よ')], fig=F_C),
    wb('②：2本の線の向き', 'K1K2 と CS の方向角と tan を出し、a・b を作る。', 'a ＝ tan ＋ i（K1→K2）、b（C→S）',
       ['K2 − K1 ＝ −11.20 − 0.02i', '180°06′08.33″、tan ＝ 0.0017…', 'S − C ＝ −0.40 − 5.80i', '266°03′17.33″、tan ＝ 14.5'],
       [(S, '西の筆界はほぼ真南'), (T, 'tanが小さい線でYを出すの')], fig=F_D),
    wb('②：点Dの座標', '交点の式で X を出し、傾きの小さい K1K2 の線の式で Y を出す。', 'D ＝ K1K2 と CS の交点',
       ['X ＝ Real((K1 × a − C × b) ÷ (a − b))', '＝ 540.0628…', 'Y ＝ Real((X − K1) × a) ＝ 300.0608…', 'D（540.06, 300.06）'],
       [(S, 'C は四捨五入した値？'), (T, 'そう。求めた座標で進むの')]),
    wb('③：点E・点F', '辺の向きに決まった長さだけ進めて、E・F を出し、四捨五入する。', 'E ＝ A ＋ 7.60∠arg(B − A)',
       ['arg(B − A) ＝ 91°53′17.48″', 'E（559.95, 307.70）', 'arg(C − D) ＝ 86°02′45.76″', 'F（540.55, 307.14）'],
       [(S, 'Fは D から測る？'), (T, '条件の4。D から C へ7.10mよ')], fig=F_EF),
    SH.zahyou_intro_page(P, [('（イ）', IKE), ('（ロ）', RO)], 'PM-08_zahyou_zentai', '（ロ）も同じ回り方？', '（ロ）は E→B→C→F→E よ'),
    SH.zahyou_page(P, IKE, 'PM-08_zahyou_i', '（イ）', '145.0758は145.07？', 'そう。切り捨てよ'),
    SH.zahyou_page(P, RO, 'PM-08_zahyou_ro', '（ロ）', '202.1745だから202.17', '座標は小数第2位の値でね'),
    wb('⑤⑥：地積更正の要否', '分筆後の合計と登記記録の差を、甲2の誤差の限度と比べる。', '差が限度を超えたら更正が必要',
       ['145.07 ＋ 202.17 ＝ 347.24', '347.24 − 344.50 ＝ 2.74', '甲2（344.50の行）＝ 1.72', '2.74 ＞ 1.72 → 必要'],
       [(S, '表の行は登記記録の地積？'), (T, '注の2。344.50の行を見るの')]),
    SH.board_page('登記の目的', '地積の更正が必要なので、分筆と一の申請情報でまとめた登記の目的を書く。', '注の3：一の申請情報で',
                  ['地積に関する更正の登記：必要', '登記の目的：', '土地地積更正・分筆登記'],
                  [(S, '分筆だけじゃダメ？'), (T, '更正が必要ならまとめて書くの')]),
    dict(caption='答えの図', aim='求めた4つの点を、正確な答えの図と座標で確かめる。',
         layout='Two panels: one large panel filling the top 70 percent holding an exact figure, and a wide panel at the bottom.',
         panels=[dict(size='large, top 70 percent', art='A clean panel with only the attached exact figure in it.', narration='赤丸が求めた点（X, Y）',
                      fig=dict(name='PM-08_kotae', kind='kotae', rect=(40, 110, FIG_W, FIG_H),
                               coord_pos={'C': (24, -24), 'D': (-24, 70), 'E': (24, 52), 'F': (-24, 150)})),
                 dict(size='wide, bottom', art='The student holds up her answer sheet happily; the teacher gives a wing thumbs-up.', chars='student left, teacher right',
                      talk=[(S, '4つの点がそろった'), (T, '公差の判断まで一続きよ')])]),
    matome('この問題のポイント', ['放射は後視の方向角に水平角を足す', 'Dは2本の筆界の線の交点', 'E・Fは辺の向きに進める', '地積は座標法で切り捨て', '市街地地域は甲2で比べる'],
           '甲3の罠、もう平気！', '地域から列を決めるのよ'),
]

BETSUKAI = [
    wb('別解①：交点をたすき掛けの比で', 'D を「K1 から K2 − K1 の向きに t 倍進んだ点」とし、たすき掛けの比で t を出す。', 'D ＝ K1 ＋ t × (K2 − K1)',
       ['t ＝ (C − K1 と S − C のたすき掛け)', '　÷ (K2 − K1 と S − C のたすき掛け)', '＝ 94.744 ÷ 64.952 ＝ 1.4586…', 'D ＝ 540.0628… ＋ 300.0608…i'],
       [(S, 'tが1より大きい'), (T, 'K2より南の延長だからよ')], fig=F_D),
    wb('別解②：長さ1の矢印でE・F', '辺の向きを長さ1の矢印にして、決まった長さを掛けて足す。', 'E＝A＋(B−A)÷Abs(B−A)×7.60',
       ['Abs(B − A) ＝ 18.2098…', '矢印 ＝ −0.0329… ＋ 0.9994…i', 'Abs(C − D) ＝ 17.9828…', '矢印 ＝ 0.0689… ＋ 0.9976…i'],
       [(S, '角度を使わないんだ'), (T, '答えは本文と同じよ')], fig=F_EF),
    wb('別解③：E・Fの座標', '矢印に長さを掛けて足し、四捨五入する。', 'F＝D＋(C−D)÷Abs(C−D)×7.10',
       ['E ＝ 559.9495… ＋ 307.6958…i', 'F ＝ 540.5495… ＋ 307.1431…i', 'E（559.95, 307.70）', 'F（540.55, 307.14）'],
       [(S, '同じ点になった！'), (T, 'どちらでも解けるように')]),
    SH.diag_page(P, IKE, '（イ）', '座標法と同じ145.07！', '対角線は AF と ED よ'),
    SH.diag_page(P, RO, '（ロ）', 'こっちも202.17！', '向かい合う点どうしね'),
]

# 電卓版：本文と同じ式を F-789SG で
DK_STEPS = [
    dict(title='記憶T1', toks=['530.2', '+', '330.4', 'i'], sto='X', point='T1'),
    dict(title='記憶T2', toks=['530.6', '+', '306.8', 'i'], sto='Y', point='T2'),
    dict(title='C', toks=['X', '+', '16.64', 'ang', '(', 'arg', 'Y', '-', 'X', ')', '+', 'dms:40,51,46', ')']),
    dict(title='記憶C', toks=['541.3', '+', '318', 'i'], sto='C', point='C'),
    dict(title='記憶K1', toks=['556.4', '+', '300.09', 'i'], sto='A', point='K1'),
    dict(title='記憶K2', toks=['545.2', '+', '300.07', 'i'], sto='B', point='K2'),
    dict(title='記憶S', toks=['540.9', '+', '312.2', 'i'], sto='D', point='S'),
    dict(title='a', toks=['tan', 'arg', 'B', '-', 'A', ')', ')', '+', 'i'], sto='X'),
    dict(title='b', toks=['tan', 'arg', 'D', '-', 'C', ')', ')', '+', 'i'], sto='Y'),
    dict(title='DのX', toks=['real', '(', 'A', '*', 'X', '-', 'C', '*', 'Y', ')', '/', '(', 'X', '-', 'Y', ')', ')'], sto='E'),
    dict(title='DのY', toks=['real', '(', 'E', '-', 'A', ')', '*', 'X', ')']),
    dict(title='記憶D', toks=['540.06', '+', '300.06', 'i'], sto='D', point='D'),
    dict(title='記憶A', toks=['560.2', '+', '300.1', 'i'], sto='A', point='A'),
    dict(title='記憶B', toks=['559.6', '+', '318.3', 'i'], sto='B', point='B'),
    dict(title='E', toks=['A', '+', '7.6', 'ang', '(', 'arg', 'B', '-', 'A', ')', ')']),
    dict(title='記憶E', toks=['559.95', '+', '307.7', 'i'], sto='E', point='E'),
    dict(title='F', toks=['D', '+', '7.1', 'ang', '(', 'arg', 'C', '-', 'D', ')', ')']),
    dict(title='記憶F', toks=['540.55', '+', '307.14', 'i'], sto='F', point='F'),
    dict(title='（イ）', toks=['conj', 'F', '-', 'A', ')', '*', '(', 'D', '-', 'E', ')']),
    dict(title='（ロ）', toks=['conj', 'C', '-', 'E', ')', '*', '(', 'F', '-', 'B', ')']),
]
DK_RUN, _ = DK.run(DK_STEPS, {})


def dkp(caption, aim, narr, titles, name, words, talk, screen=True):
    return SH.dk_page(caption, aim, narr, SH.dk_fig(name, DK_RUN, titles, screen=screen), words, talk)


DENTAKU = [
    tobira('電卓で点と地積を出す', '本文と同じ式を電卓で', '点が11個もある！', '記憶は使い回すの'),
    SH.board_page('電卓①：記憶の使い道', '記憶の文字を、どの段階で何に使うかを先に決める。', '使い終わった記憶に上書きする',
                  ['X・Y ＝ T1・T2 → a・b', 'A・B・D ＝ K1・K2・S', '→ あとで A・B・D に入れ直す', 'C・E・F ＝ 求めた点'],
                  [(S, '上書きして大丈夫？'), (T, 'もう使わない点だけにするの')]),
    dkp('電卓②：点C（放射）', 'T1 を X、T2 を Y に入れ、X ＋ 16.64∠(arg(Y − X) ＋ 40°51′46″) を計算する。', '[°′″]で度分秒を入れる',
        ['記憶T1', '記憶T2', 'C', '記憶C'], 'PM-08_dk_c', ['C（541.30, 318.00）'], [(S, '角度の足し算も中で？'), (T, '括弧の中でまとめるの')]),
    dkp('電卓③：K1・K2・S と a・b', 'K1・K2・S を A・B・D に入れ、a・b を X・Y に上書きする。', 'a ＝ tan(arg(B − A)) ＋ i',
        ['記憶K1', '記憶K2', '記憶S', 'a', 'b'], 'PM-08_dk_ab', ['b は C → S の向き'], [(S, 'X・Yはもう T1・T2 じゃない'), (T, 'C を出したから使わないの')]),
    dkp('電卓④：点D', '交点の式で X を出して E に入れ、K1K2 の線の式で Y を出す。', 'DのX＝Real((A×X−C×Y)÷(X−Y))',
        ['DのX', 'DのY', '記憶D'], 'PM-08_dk_d', ['D（540.06, 300.06）'], [(S, 'Eを仮置きに使った'), (T, 'Eはまだ空いてるからよ')]),
    dkp('電卓⑤：A・B を入れ直して E', 'A・B を本件土地の点に入れ直し、A ＋ 7.6∠(arg(B − A)) を計算する。', 'E ＝ A ＋ 7.60∠arg(B − A)',
        ['記憶A', '記憶B', 'E', '記憶E'], 'PM-08_dk_e', ['E（559.95, 307.70）'], [(S, 'Aを入れ直し忘れたら？'), (T, 'K1 から測ってしまうわ')]),
    dkp('電卓⑥：点F', 'D ＋ 7.1∠(arg(C − D)) を計算し、四捨五入した F を記憶する。', 'F ＝ D ＋ 7.10∠arg(C − D)', ['F', '記憶F'], 'PM-08_dk_f',
        ['F（540.55, 307.14）'], [(S, 'Dはもう S じゃない？'), (T, '④で D を入れ直したの')]),
    dkp('電卓⑦：（イ）（ロ）の地積', '対角線のたすき掛けの i の係数を2で割り、切り捨てる。', '倍面積 ＝ Conjg × の i の係数',
        ['（イ）', '（ロ）'], 'PM-08_dk_chiseki', ['（イ）145.07、（ロ）202.17', '合計 347.24 → 差 2.74'], [(S, '座標法の表より速い'), (T, '四角形なら対角線よ')]),
    matome('電卓で出す順', ['T1・T2 で C を放射', 'K1・K2・S で a・b、交点 D', 'A・B を入れ直して E・F', '対角線で地積、切り捨て', '差を甲2と比べる'],
           'キーの順が言える！', '記憶の入れ直しに注意よ'),
]

MANGA = dict(
    day=8, problem='PM-08', catch='市街地地域は甲2で比べる',
    intro='放射で南東の角C、隣の測量図の点を結ぶ2本の線の交点で南西の角D、辺の上の点で分筆線の端E・Fを出し、（イ）（ロ）の地積を座標法で求めて、登記記録との差から地積更正の要否を判断します。細かい計算の前に全体像のページを置きました。最後に、たすき掛けの比・長さ1の矢印・対角線で出す別解と、電卓（F-789SG）の版も載せています。',
    header=('毎晩ドリル　漫画で解説', '分筆と地積更正の要否', '市街地地域は甲2で比べる'),
    header_scene='a plot of land with surveying instruments on a tripod, boundary stakes, and a small table of tolerances on a clipboard',
    wrong_values=['3.45'],
    refs=[('conditions', 5, '甲2まで'), ('notes', 2, '登記記録の地積に対応するもの'), ('notes', 4, 'ブロック塀の位置は、筆界の判断に用いない')],
    calc=CALC,
    betsukai=dict(title='別解：たすき掛けの比・長さ1の矢印・対角線で出す', total=len(PAGES),
                  note=f'別解の版は全{len(PAGES)}ページ。7〜11ページ目（交点・辺の上の点・座標法の全体像と表）を、たすき掛けの比で交点、長さ1の矢印で辺の上の点、対角線のたすき掛けで地積を出す解き方に差し替えた版。ほかのページは本文と同じ画像を使う。',
                  pages=[(7 + k, pg) for k, pg in enumerate(BETSUKAI)]),
    dentaku=dict(label='電卓版', title='電卓版：点C・D・E・Fと地積を電卓（F-789SG）で出す', total=len(DENTAKU), steps=DK_STEPS,
                 checks=[('C', 'r2(v.real)', '541.30'), ('C', 'r2(v.imag)', '318.00'), ('DのX', 'r2(v.real)', '540.06'), ('DのY', 'r2(v.real)', '300.06'),
                         ('E', 'r2(v.real)', '559.95'), ('E', 'r2(v.imag)', '307.70'), ('F', 'r2(v.real)', '540.55'), ('F', 'r2(v.imag)', '307.14'),
                         ('（イ）', 'floor2(abs(v.imag) / 2)', '145.07'), ('（ロ）', 'floor2(abs(v.imag) / 2)', '202.17')],
                 note=f'電卓版は全{len(DENTAKU)}ページの単独で読む版。本文と同じ式（放射、点と方向角・tan ＋ i の交点、辺の向きの点）と、対角線で地積を出す手順を、夜のドリルと同じ関数電卓（キヤノン F-789SG。複素数モード、角度は度）のキー・画面の式・表示で見せる。',
                 pages=[(k, pg) for k, pg in enumerate(DENTAKU, 1)]),
    pages=PAGES,
)
