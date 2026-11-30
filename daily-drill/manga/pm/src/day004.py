"""毎日ドリル 第4日（夜）記述式（PM-04：平行で離れた直線・2直線の交点・垂線の足・距離）の学習まんがの台本。
座標・答えは evening/problems/PM-04.json から。本文＝点と方向角・tan ＋ i（第1日と同じ教材の流れ）、別解＝単位ベクトルとたすき掛けの比、電卓版＝本文と同じ式を F-789SG で。
途中の数は calc で問題データから計算し直す（calc.py）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH
import dentaku as DK

P = SH.problem('PM-04')
FIG_W, FIG_H = 944, 661
FIG_S = (708, 496)
BLUE, GREEN, PURPLE = '#1f5fbf', '#1e8a4c', '#7a3fb0'

# 式（calc.py の名前：点の名前は問題データの座標。H・I・J は答えの座標）
AP = '(A + polar(1.2, argd(B - A) - 90))'
a_ = '(tan(argd(B - A)) + 1j)'
b_ = '(tan(argd(D - C)) + 1j)'
g_ = '(tan(argd(F - E)) + 1j)'
p_ = '(tan(argd(B - A) + 90) + 1j)'
HX = f'(({AP} * {a_} - C * {b_}) / ({a_} - {b_})).real'
IX = f'(({AP} * {a_} - E * {g_}) / ({a_} - {g_})).real'
JX = f'((H * {a_} - K * {p_}) / ({a_} - {p_})).real'
CALC = [
    ('B - A', '−20.80 − 0.42i'), ('argd(B - A)', '−178°50′35.60″'), ('argd(B - A) + 360', '181°09′24.40″'),
    ('tan(argd(B - A))', '0.0201…'), ('argd(B - A) - 90 + 360', '91°09′24.40″'), (AP, '530.0757… ＋ 301.7497…i'),
    ('D - C', '−0.40 ＋ 33.80i'), ('argd(D - C)', '90°40′40.89″'), ('tan(argd(D - C))', '−84.5'),
    (HX, '531.4410…'), (f'(({HX} - {AP}) * {a_}).real', '301.7773…'),
    ('F - E', '−0.30 ＋ 33.90i'), ('argd(F - E)', '90°30′25.30″'), ('tan(argd(F - E))', '−113'),
    (IX, '508.2547…'), (f'(({IX} - {AP}) * {a_}).real', '301.3091…'),
    ('argd(B - A) + 90', '−88°50′35.60″'), ('argd(B - A) + 90 + 360', '271°09′24.40″'), ('tan(argd(B - A) + 90)', '−49.5238…'),
    (JX, '519.8919…'), (f'(({JX} - H) * {a_}).real', '301.5468…'),
    ('K - J', '−0.09 ＋ 4.55i'), ('abs(K - J)', '4.5508…'),
    # 別解
    ('abs(B - A)', '20.8042…'), ('(B - A) / abs(B - A)', '−0.9997… − 0.0201…i'), ('-1j * (B - A) / abs(B - A)', '−0.0201… ＋ 0.9997…i'),
    (f'cross(C - {AP}, D - C)', '46.1589…'), ('cross(B - A, D - C)', '−703.208'), (f'cross(C - {AP}, D - C) / cross(B - A, D - C)', '−0.0656…'),
    (f'{AP} + cross(C - {AP}, D - C) / cross(B - A, D - C) * (B - A)', '531.4410… ＋ 301.7773…i'),
    (f'cross(E - {AP}, F - E)', '−739.8636…'), ('cross(B - A, F - E)', '−705.246'), (f'cross(E - {AP}, F - E) / cross(B - A, F - E)', '1.0490…'),
    (f'{AP} + cross(E - {AP}, F - E) / cross(B - A, F - E) * (B - A)', '508.2547… ＋ 301.3091…i'),
    ('K - H', '−11.64 ＋ 4.32i'), ('I - H', '−23.19 − 0.47i'), ('(K - H) / (I - H)', '0.4979… − 0.1963…i'),
    ('H + (I - H) * ((K - H) / (I - H)).real', '519.8922… ＋ 301.5459…i'),
]


def wb(caption, aim, narr, words, talk, fig=None, top_words=None):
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


F_HOUKOU = dict(name='PM-04_houkou', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
                points=['A', 'B', 'C', 'D', 'E', 'F'], lines=[dict(a='A', b='B', style='bold'), dict(a='C', b='D', style='solid'), dict(a='E', b='F', style='solid')],
                angles=[dict(at='A', to='B', color=BLUE, r=55, text='α（A→B）', tdx=30, tdy=110)],
                legend=[dict(x=520, y=340, color=BLUE, text='a ＝ tanα ＋ i')])
# β は H を出すページ（8ページ目）で初めて出す（監査 2026-11-30：5ページ目で先に見せない）
F_H = dict(name='PM-04_kouten_h', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['A', 'B', 'C', 'D', 'H', 'I'], lines=[dict(a='A', b='B', style='solid'), dict(a='C', b='D', style='solid'), dict(a='H', b='I', style='bold')],
           angles=[dict(at='C', to='D', color=GREEN, r=55, text='β（C→D）', tdx=260, tdy=42)],
           legend=[dict(x=520, y=340, color=GREEN, text='b ＝ tanβ ＋ i')])
F_H0 = dict(F_H, name='PM-04_kouten_h0', angles=[], legend=[])   # 別解用（方向角を使わない）
F_I = dict(name='PM-04_kouten_i', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['A', 'B', 'E', 'F', 'H', 'I'], lines=[dict(a='A', b='B', style='solid'), dict(a='E', b='F', style='solid'), dict(a='H', b='I', style='bold')])
F_J = dict(name='PM-04_suisen', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['H', 'I', 'K', 'J'], lines=[dict(a='H', b='I', style='solid'), dict(a='K', b='J', style='bold')],
           angles=[dict(at='K', to='J', color=PURPLE, r=50, text='α ＋ 90°', tdx=40, tdy=-30)])

F_IG = dict(F_I, name='PM-04_kouten_ig', angles=[dict(at='E', to='F', color=GREEN, r=55, text='γ（E→F）', tdx=260, tdy=-22)],
            legend=[dict(x=520, y=340, color=GREEN, text='c ＝ tanγ ＋ i')])

GAIYOU = dict(caption='全体像：3つの点と距離を出す道すじ', aim='細かい計算の前に、何を・どの順で出すかの全体像をつかむ。',
              layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
              panels=[dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration='西の筆界はABを東へ1.20m動かした線',
                           fig=dict(name='PM-04_gaiyou', kind='mondai', rect=(40, 110, FIG_W, FIG_H))),
                      dict(size='wide, middle', art='A whiteboard with six numbered short lines in dark navy.',
                           words=['① ABの方向角αとtan', '② ABを直角に1.20m動かした点A′', '③ H＝A′の線とCDの交点', '④ I＝A′の線とEFの交点',
                                  '⑤ J＝Kから直角に下ろした足', '⑥ KJの距離']),
                      dict(size='short strip, bottom', art='The student counts the steps on her fingers; the teacher nods.', chars='student left, teacher right',
                           talk=[(S, '交点が3回も！'), (T, '同じ式を3回使うだけよ')])])

PAGES = [
    tobira('3つの点と距離を出す', '点H・I・Jと、点KからHIまでの距離は？', 'Yに1.20足せば終わり！', '……ABは真南北？'),
    dict(caption='図で見る：求める点と、ずらした線', aim='問題の図で、与えられた点・求める点・ずらした線を見分ける。',
         layout='Three panels: one tall panel filling the top 60 percent holding an exact figure, a wide panel in the middle, and a short strip at the bottom.',
         panels=[dict(size='tall, top 60 percent', art='A clean panel with only the attached exact figure in it.', narration='黒丸が与えられた点、白丸が求める点',
                      fig=dict(name='PM-04_mondai', kind='mondai', rect=(40, 110, FIG_W, FIG_H))),
                 dict(size='wide, middle', art='The teacher points at the dashed line with one wing; the student leans in.', chars='student left, teacher right',
                      talk=[(T, '赤い点線がABを東へずらした線'), (S, 'その線の上にHとIがある！')]),
                 dict(size='short strip, bottom', art='The teacher holds up one feather like a pointer.', chars='teacher only',
                      talk=[(T, 'Jは、KからHIに下ろした足よ')])]),
    tsumazuki('AのYに1.20を足します！', '待ちなさい！', '注の1を読んで。どう測る？', '直線ABに直角に……',
              ['「離れた」は直角に測る', 'ABは少し傾いている', 'Yだけ足すとずれる'],
              'On the card, a slightly tilted line AB with a short arrow drawn at a right angle from it in blue; a crossed-out arrow pointing straight east in red.', '離れの測り方'),
    GAIYOU,
    wb('①：ABの方向角α', 'ABの向きを arg で出し、tanα ＝ Yの差 ÷ Xの差 で確かめる。', 'AからBへの向き＝方向角α',
       ['B − A ＝ −20.80 − 0.42i', 'α ＝ arg(B − A) ＝ −178°50′35.60″', '（＝ 181°09′24.40″）', 'tanα ＝ (−0.42) ÷ (−20.80) ＝ 0.0201…'],
       [(S, 'ほとんど真南ですね'), (T, 'でも少し傾いてる。それが罠よ')], fig=F_HOUKOU),
    wb('②：直角に1.20m動かした点A′', 'Aから、ABに直角で東の向き（α − 90°）に1.20m進んだ点A′を出す。', '東へ直角＝ α − 90°',
       ['向き ＝ α − 90° ＝ 91°09′24.40″', 'A′ ＝ A ＋ 1.20∠91°09′24.40″', '＝ 530.0757… ＋ 301.7497…i', 'Yだけ足すと 530.10 ＋ 301.75i（ずれる）'],
       [(S, 'Xも少し動くんだ'), (T, 'A′の線はABと同じ向きαよ')]),
    wb('道具：tan ＋ i で交点のX', '交点の X を、第1日と同じ「点 ×（tan ＋ i）」の式で出す形を確かめる。', '第1日と同じ道具を使う',
       ['点 × (tan ＋ i) の実部 ＝ X × tan − Y', 'X ＝ Real((点1 × a − 点2 × b) ÷ (a − b))', 'Y ＝ Real((X − 点1) × a)'],
       [(S, 'Yは傾きの小さい線の式？'), (T, 'そう。今日はA′の線（a）で出すの')]),
    wb('③：点H（CDの向き）', 'CDの方向角βとtanβを出す。', 'CDは市道との境界',
       ['D − C ＝ −0.40 ＋ 33.80i', 'β ＝ arg(D − C) ＝ 90°40′40.89″', 'tanβ ＝ 33.80 ÷ (−0.40) ＝ −84.5', 'b ＝ −84.5 ＋ i'],
       [(S, 'tanがすごく大きい！'), (T, 'ほぼ東向きだから。Xは平気よ')], fig=F_H),
    wb('③：点Hの座標', '交点の式で H の X を出し、A′の線の式で Y を出して四捨五入する。', 'H ＝ A′の線とCDの交点',
       ['X ＝ Real((A′ × a − C × b) ÷ (a − b))', '＝ 531.4410…', 'Y ＝ Real((X − A′) × a) ＝ 301.7773…', 'H（531.44, 301.78）'],
       [(S, 'YはCDの式で出さない？'), (T, '傾きが大きい線は誤差が効くの')]),
    wb('④：点I（EFの向き）', 'EFの方向角γとtanγを出す。', 'EFは23番との筆界',
       ['F − E ＝ −0.30 ＋ 33.90i', 'γ ＝ arg(F − E) ＝ 90°30′25.30″', 'tanγ ＝ 33.90 ÷ (−0.30) ＝ −113', 'c ＝ −113 ＋ i'],
       [(S, 'Hと同じ形ですね'), (T, 'CをEに、bをcにかえるだけ')], fig=F_IG),
    wb('④：点Iの座標', '交点の式で I の X、A′の線の式で Y を出し、四捨五入する。', 'I ＝ A′の線とEFの交点',
       ['X ＝ Real((A′ × a − E × c) ÷ (a − c))', '＝ 508.2547…', 'Y ＝ Real((X − A′) × a) ＝ 301.3091…', 'I（508.25, 301.31）'],
       [(S, 'HIが西の筆界ですね'), (T, 'そう。次はKから下ろすの')]),
    wb('⑤：垂線の向き', 'Kを通り、HIに直角な線の向き（α ＋ 90°）と tan を出す。', 'Kから直角に下ろす線',
       ['向き ＝ α ＋ 90° ＝ −88°50′35.60″', '（＝ 271°09′24.40″）', 'tan ＝ −49.5238…', 'p ＝ −49.5238… ＋ i'],
       [(S, '真西に下ろせばいい？'), (T, 'HIが傾いてるから、直角の向きよ')], fig=F_J),
    wb('⑤：点Jの座標', 'HIの線（Hと向きα）とKの線（向きα ＋ 90°）の交点で J を出す。', 'J ＝ HIとKの直角の線の交点',
       ['X ＝ Real((H × a − K × p) ÷ (a − p))', '＝ 519.8919…', 'Y ＝ Real((X − H) × a) ＝ 301.5468…', 'J（519.89, 301.55）'],
       [(S, '垂線の足も交点なんだ'), (T, '同じ道具で出せるでしょ')]),
    wb('⑥：KからHIまでの距離', 'KとJの差から距離を出し、小数第3位を四捨五入する。', 'Jは求めた座標（小数第2位）で',
       ['K − J ＝ −0.09 ＋ 4.55i', '√(0.09² ＋ 4.55²) ＝ 4.5508…', '距離 4.55 m'],
       [(S, '4.55ちょうどに近い'), (T, '注の2、求めた座標から出すのよ')]),
    dict(caption='答えの図', aim='求めた3つの点を、正確な答えの図と座標で確かめる。',
         layout='Two panels: one large panel filling the top 70 percent holding an exact figure, and a wide panel at the bottom.',
         panels=[dict(size='large, top 70 percent', art='A clean panel with only the attached exact figure in it.', narration='赤丸が求めた点（X, Y）',
                      fig=dict(name='PM-04_kotae', kind='kotae', rect=(40, 110, FIG_W, FIG_H), coord_pos={'H': (30, 52), 'I': (30, -20), 'J': (-24, 52)})),
                 dict(size='wide, bottom', art='The student holds up her answer sheet happily; the teacher gives a wing thumbs-up.', chars='student left, teacher right',
                      talk=[(S, 'H・I・JがAB と平行に並んだ'), (T, 'それが検算になるの')])]),
    matome('この問題のポイント', ['「離れた」は直線に直角に測る', 'A′ ＝ A ＋ 1.20∠(α − 90°)', '交点は点と方向角、tan ＋ i', '垂線の足は α ＋ 90° の線との交点', '距離は求めた座標から'],
           'Yだけ足す罠、もう平気！', '傾いた線は向きで考えるのよ'),
]

BETSUKAI = [
    wb('別解①：ABの向きの長さ1の矢印', 'ABの向きを長さ1の矢印 u にし、東向きの直角の矢印 n を作る。', 'u ＝ (B − A) ÷ Abs(B − A)',
       ['Abs(B − A) ＝ 20.8042…', 'u ＝ −0.9997… − 0.0201…i', 'n ＝ −i × u ＝ −0.0201… ＋ 0.9997…i'],
       [(S, '−iを掛けると東向き？'), (T, '南向きの矢印を左に回すのよ')]),
    wb('別解②：点A′', 'A に 1.20 × n を足して A′ を出す（本文と同じ点になる）。', 'A′ ＝ A ＋ 1.20 × n',
       ['A′ ＝ A ＋ 1.20 × (−i) × u', '＝ 530.0757… ＋ 301.7497…i'], [(S, '本文と同じ点だ！'), (T, '角度を使わない出し方よ')]),
    wb('別解③：交点を比 t で出す', '交点を「A′ から B − A の向きに t 倍進んだ点」と考え、たすき掛けの比で t を出す。', 'H ＝ A′ ＋ t × (B − A)',
       ['t ＝ (C − A′とD − Cのたすき掛け)', '　÷ (B − AとD − Cのたすき掛け)', 'たすき掛け ＝ Conjg(a) × b の i の係数'],
       [(S, '第1日の別解と同じ形！'), (T, 'そう。平行ならたすき掛けは0よ')], fig=F_H0),
    wb('別解④：点H', 'H の t を出し、A′ に t ×（B − A）を足す。', '分子と分母のたすき掛け',
       ['分子 46.1589…、分母 −703.208', 't ＝ −0.0656…', 'H ＝ 531.4410… ＋ 301.7773…i'], [(S, 'tがマイナス？'), (T, 'Aより北の延長にあるからよ')]),
    wb('別解⑤：点I（式の形）', 'I も同じ形で出す。C・D を E・F に替える。', 'I ＝ A′ ＋ t × (B − A)',
       ['t ＝ (E − A′とF − Eのたすき掛け)', '　÷ (B − AとF − Eのたすき掛け)'], [(S, '入れ替えるだけですね'), (T, '点の名前を取り違えないで')], fig=F_I),
    wb('別解⑥：点I', 'I の t を出し、A′ に t ×（B − A）を足す。', '分子と分母のたすき掛け',
       ['分子 −739.8636…、分母 −705.246', 't ＝ 1.0490…', 'I ＝ 508.2547… ＋ 301.3091…i'], [(S, 'tが1より少し大きい'), (T, 'Bより少し南の延長だからよ')]),
    wb('別解⑦：垂線の足の考え方', 'K を「HからIへの割合」w で表し、その実部の分だけ H から進んだ点が J。', 'w ＝ (K − H) ÷ (I − H)',
       ['K − H ＝ −11.64 ＋ 4.32i', 'I − H ＝ −23.19 − 0.47i', 'w ＝ 0.4979… − 0.1963…i'], [(S, '実部と虚部の意味は？'), (T, '実部が線に沿った割合よ')], fig=F_J),
    wb('別解⑧：点J', 'H に (I − H) × Re(w) を足して J を出す。', 'J ＝ H ＋ (I − H) × Re(w)',
       ['Re(w) ＝ 0.4979…', 'J ＝ 519.8922… ＋ 301.5459…i', 'J（519.89, 301.55）'], [(S, '本文と同じ答え！'), (T, '虚部はHIから離れる分よ')]),
    matome('別解のポイント', ['直角の矢印は −i × u', 'A′ ＝ A ＋ 1.20 × n', '交点は たすき掛けの比 t', '垂線の足は w の実部'],
           '角度なしでも出せた！', '向きの式と両方使えると強いわ'),
]

# 電卓版：本文と同じ式（点と方向角、tan ＋ i）を F-789SG で
DK_STEPS = [
    dict(title='記憶A', toks=['530.1', '+', '300.55', 'i'], sto='A', point='A'),
    dict(title='記憶B', toks=['509.3', '+', '300.13', 'i'], sto='B', point='B'),
    dict(title='記憶C', toks=['531.5', '+', '296.8', 'i'], sto='C', point='C'),
    dict(title='記憶D', toks=['531.1', '+', '330.6', 'i'], sto='D', point='D'),
    dict(title='記憶E', toks=['508.3', '+', '296.2', 'i'], sto='E', point='E'),
    dict(title='記憶F', toks=['508', '+', '330.1', 'i'], sto='F', point='F'),
    dict(title='記憶K', toks=['519.8', '+', '306.1', 'i'], sto='Y', point='K'),
    dict(title='a', toks=['tan', 'arg', 'B', '-', 'A', ')', ')', '+', 'i'], sto='X'),
    dict(title='A′', toks=['A', '+', '1.2', 'ang', '(', 'arg', 'B', '-', 'A', ')', '-', '90', ')'], sto='A'),
    dict(title='b', toks=['tan', 'arg', 'D', '-', 'C', ')', ')', '+', 'i'], sto='B'),
    dict(title='HのX', toks=['real', '(', 'A', '*', 'X', '-', 'C', '*', 'B', ')', '/', '(', 'X', '-', 'B', ')', ')'], sto='D'),
    dict(title='HのY', toks=['real', '(', 'D', '-', 'A', ')', '*', 'X', ')']),
    dict(title='記憶H', toks=['531.44', '+', '301.78', 'i'], sto='C', point='H'),
    dict(title='c', toks=['tan', 'arg', 'F', '-', 'E', ')', ')', '+', 'i'], sto='B'),
    dict(title='IのX', toks=['real', '(', 'A', '*', 'X', '-', 'E', '*', 'B', ')', '/', '(', 'X', '-', 'B', ')', ')'], sto='D'),
    dict(title='IのY', toks=['real', '(', 'D', '-', 'A', ')', '*', 'X', ')']),
    dict(title='p', toks=['(', '0', '-', '1', ')', '/', '(', 'X', '-', 'i', ')', '+', 'i'], sto='B'),
    dict(title='JのX', toks=['real', '(', 'C', '*', 'X', '-', 'Y', '*', 'B', ')', '/', '(', 'X', '-', 'B', ')', ')'], sto='D'),
    dict(title='JのY', toks=['real', '(', 'D', '-', 'C', ')', '*', 'X', ')']),
    dict(title='記憶J', toks=['519.89', '+', '301.55', 'i'], sto='E', point='J'),
    dict(title='距離', toks=['abs', 'Y', '-', 'E', ')']),
]
DK_RUN, _ = DK.run(DK_STEPS, {})


def dkf(name, titles, screen=True):
    return SH.dk_fig(name, DK_RUN, titles, screen=screen)


def dkp(caption, aim, narr, titles, name, words, talk, screen=True):
    return SH.dk_page(caption, aim, narr, dkf(name, titles, screen), words, talk)


DENTAKU = [
    tobira('電卓で交点と距離を出す', '本文と同じ式を電卓で', '式が長くて打てるかな', '記憶を使えば短いわ'),
    dkp('電卓①：点を記憶する', '複素数モードにして、7つの点を記憶する。K は Y に入れる。', '点は X ＋ Yi で記憶',
        ['記憶A', '記憶B', '記憶C', '記憶D', '記憶E', '記憶F', '記憶K'], 'PM-04_dk_kioku', ['[MODE] [2]：複素数モード', '点A〜F → 記憶A〜F（同じ文字）', '点K → 記憶Y'],
        [(S, 'Xは空けておくの？'), (T, 'Xには a（tanα ＋ i）を入れるの')], screen=False),
    SH.board_page('電卓②：記憶の使い道', '記憶の文字を、計算の途中で何に使い回すかを先に決める。', '使い終わった記憶に上書きする',
                  ['X ＝ a（ABの tanα ＋ i）', 'A ＝ A′（Aに上書き）', 'B ＝ b → c → p（上書き）', 'C ＝ H、D ＝ 交点のX、E ＝ J'],
                  [(S, '上書きして大丈夫？'), (T, 'もう使わない点だけにするのよ')]),
    dkp('電卓③：a を X に', 'tan(arg(B − A)) ＋ i を計算して X に記憶する。', 'a ＝ tanα ＋ i', ['a'], 'PM-04_dk_a',
        ['tanα ＝ 0.0201…'], [(S, '[tan]の後に[Apps][3]？'), (T, 'そう。arg の中に B − A よ')]),
    dkp('電卓④：A′ を A に', 'A ＋ 1.2∠(arg(B − A) − 90) を計算して A に上書きする。', 'A′ ＝ A ＋ 1.20∠(α − 90°)', ['A′'], 'PM-04_dk_ap',
        ['A′ ＝ 530.0757… ＋ 301.7497…i'], [(S, '[∠]の後ろに角度？'), (T, '括弧でまとめて入れるのよ')]),
    dkp('電卓⑤：b を B に、H の X', 'CDの b を B に入れ、交点の式で H の X を出して D に記憶する。', 'HのX＝Real((A×X−C×B)÷(X−B))',
        ['b', 'HのX'], 'PM-04_dk_hx', ['H の X ＝ 531.4410…'], [(S, 'BはもうBじゃない？'), (T, 'そう、今は b が入ってるの')]),
    dkp('電卓⑥：H の Y と記憶', 'A′ の線の式で Y を出し、四捨五入した H を C に記憶する。', 'Y ＝ Real((D − A) × X)', ['HのY', '記憶H'], 'PM-04_dk_hy',
        ['H（531.44, 301.78）'], [(S, '四捨五入して入れ直す？'), (T, '答えの座標で次に進むのよ')]),
    dkp('電卓⑦：c を B に、I の X', 'EFの c を B に上書きし、交点の式で I の X を出す。', 'IのX＝Real((A×X−E×B)÷(X−B))',
        ['c', 'IのX'], 'PM-04_dk_ix', ['I の X ＝ 508.2547…'], [(S, 'CがEに変わっただけ'), (T, '同じキーの並びよ')]),
    dkp('電卓⑧：I の Y', 'A′ の線の式で I の Y を出す。', 'Y ＝ Real((D − A) × X)', ['IのY'], 'PM-04_dk_iy',
        ['I（508.25, 301.31）'], [(S, 'Iはもう記憶しない？'), (T, 'Jは H と向きで出せるからよ')]),
    dkp('電卓⑨：直角の向き p', '直角な線の tan ＝ −1 ÷ tanα を使い、p ＝ −1 ÷ (X − i) ＋ i を B に入れる。', 'X − i ＝ tanα', ['p'], 'PM-04_dk_p',
        ['tan(α ＋ 90°) ＝ −1 ÷ tanα', 'p ＝ −49.5238… ＋ i'], [(S, 'X − i で tanα？'), (T, 'X ＝ tanα ＋ i だからよ')]),
    dkp('電卓⑩：J の X と Y', 'HIの線（C と X）と K の線（Y と B）の交点で J を出す。', 'JのX＝Real((C×X−Y×B)÷(X−B))',
        ['JのX', 'JのY'], 'PM-04_dk_j', ['J（519.89, 301.55）'], [(S, 'Yは記憶のKですね'), (T, '記憶Yと座標のYを混ぜないで')]),
    dkp('電卓⑪：距離', '四捨五入した J を E に入れ、Abs(Y − E) で距離を出す。', '距離 ＝ Abs(K − J)', ['記憶J', '距離'], 'PM-04_dk_kyori',
        ['4.5508… → 4.55 m'], [(S, 'Absで一発！'), (T, '求めた座標から出すのが約束よ')]),
    tsumazuki('記憶Yは点のY座標？', '待ちなさい！', '記憶Yには何を入れた？', '点Kでした……',
              ['記憶 X ＝ a', '記憶 Y ＝ 点K', '座標の X・Y とは別もの'],
              'On the card, labeled memory boxes in blue and a separate coordinate pair in gray.', '記憶の文字と座標の文字'),
    matome('電卓で出す順', ['点を記憶（K は Y）', 'a を X、A′ を A に', 'b・c・p を B に入れ替えて交点', 'H・J は四捨五入して記憶', 'Abs で距離'],
           'キーの順が言える！', '本文の式と同じ順よ'),
]

MANGA = dict(
    day=4, problem='PM-04', catch='離れは直角に、垂線の足も交点で',
    intro='直線ABを東へ1.20m「直角に」ずらした線と、市道・南の筆界との交点で点H・I、建物の角Kから下ろした垂線の足で点Jを出します。本文は第1日と同じ「点と方向角、tan ＋ i」の解き方で、細かい計算の前に全体像のページを置きました。最後に、長さ1の矢印とたすき掛けの比で出す別解と、電卓（F-789SG）の版も載せています。',
    header=('毎晩ドリル　漫画で解説', '平行な線・交点・垂線の足', '離れは直角に　垂線の足も交点で'),
    header_scene='a retaining wall with a concrete strip, boundary stakes, and a building corner seen from above',
    wrong_values=['530.10', '301.75'],
    refs=[('notes', 1, '直角に測った距離'), ('conditions', 3, '垂線の足'), ('notes', 2, '求めた点の座標値（小数第2位）から求め')],
    calc=CALC, consts=['90'],
    betsukai=dict(title='別解：長さ1の矢印とたすき掛けの比で出す', total=len(PAGES),
                  note=f'別解の版は全{len(PAGES)}ページ。5〜13ページ目（方向角と tan ＋ i で出すところ）を、長さ1の矢印（単位ベクトル）・たすき掛けの比・割合 w の実部で出す解き方に差し替えた版。ほかのページは本文と同じ画像を使う。',
                  pages=[(5 + k, pg) for k, pg in enumerate(BETSUKAI)]),
    dentaku=dict(label='電卓版', title='電卓版：交点・垂線の足・距離を電卓（F-789SG）で出す', total=len(DENTAKU), steps=DK_STEPS,
                 checks=[('HのX', 'r2(v.real)', '531.44'), ('HのY', 'r2(v.real)', '301.78'), ('IのX', 'r2(v.real)', '508.25'), ('IのY', 'r2(v.real)', '301.31'),
                         ('JのX', 'r2(v.real)', '519.89'), ('JのY', 'r2(v.real)', '301.55'), ('距離', 'r2(v.real)', '4.55')],
                 note=f'電卓版は全{len(DENTAKU)}ページの単独で読む版。本文と同じ式（点と方向角、tan ＋ i）で H・I・J と距離を出す手順を、夜のドリルと同じ関数電卓（キヤノン F-789SG。複素数モード、角度は度）のキー・画面の式・表示で見せる。',
                 pages=[(k, pg) for k, pg in enumerate(DENTAKU, 1)]),
    pages=PAGES,
)
