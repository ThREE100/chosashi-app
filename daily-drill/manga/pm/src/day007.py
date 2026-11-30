"""毎日ドリル 第7日（夜）記述式（PM-07：距離と面積の条件から分筆線の端点を求める）の学習まんがの台本。
座標・答えは evening/problems/PM-07.json から。本文＝方向角と三角形の面積（½ × 2辺 × sin）で点Fを出す、別解＝対角線のたすき掛けで面積を t の一次式にする、
電卓版＝本文と同じ式を F-789SG で。途中の数は calc で問題データから計算し直す（calc.py）。"""
from manga_kata import S, T, tobira, tsumazuki, matome
import shinsei as SH
import dentaku as DK

P = SH.problem('PM-07')
FIG_W, FIG_H = 944, 661
FIG_S = (708, 496)
BLUE, GREEN, PURPLE = '#1f5fbf', '#1e8a4c', '#7a3fb0'

# 式（calc.py の名前：A〜D は問題の座標、E・F は答えの座標）
S1 = '(0.5 * abs(B - A) * abs(E - A) * sin(argd(E - A) - argd(B - A)))'
S2 = f'(280 - {S1})'
BF = f'(2 * {S2} / (abs(E - B) * sin(argd(E - B) - argd(C - B))))'
CALC = [
    ('argd(D - A)', '178°33′42.89″'), ('A + polar(9.5, argd(D - A))', '530.7029… ＋ 300.2384…i'),
    ('abs(B - A)', '26.1122…'), ('abs(E - A)', '9.5030…'), ('argd(B - A)', '91°45′20.31″'), ('argd(E - A)', '178°33′10.21″'),
    ('argd(E - A) - argd(B - A)', '86°47′49.89″'), (S1, '123.879'), (S2, '156.121'),
    ('abs(E - B)', '27.2842…'), ('argd(E - B) + 360', '251°24′20.43″'), ('argd(C - B)', '178°04′29.34″'),
    ('argd(E - B) + 360 - argd(C - B)', '73°19′51.09″'), ('sin(argd(E - B) - argd(C - B))', '0.9579…'), (BF, '11.9460…'),
    (f'B + polar({BF}, argd(C - B))', '527.4606… ＋ 326.5013…i'),
    ('floor2(624.345) - 280', '344.34'), ('abs(F - E)', '26.4591…'), ('F - E', '−3.24 ＋ 26.26i'),
    # 別解
    ('(conj(B - A) * (E - B)).imag', '247.758'), ('(conj(C - B) * (E - B)).imag', '622.428'),
    ('(560 - (conj(B - A) * (E - B)).imag) / (conj(C - B) * (E - B)).imag', '0.5016…'),
    ('B + (560 - (conj(B - A) * (E - B)).imag) / (conj(C - B) * (E - B)).imag * (C - B)', '527.4606… ＋ 326.5013…i'),
    ('(conj(F - A) * (E - B)).imag', '560.0064'), ('area2(A, B, C, D)', '1248.6900'),
]

F_MONDAI = dict(name='PM-07_mondai', kind='mondai', rect=(40, 110, FIG_W, FIG_H))
F_E = dict(name='PM-07_e', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
           points=['A', 'B', 'C', 'D', 'E'], lines=[dict(a='A', b='B', style='solid'), dict(a='B', b='C', style='solid'), dict(a='C', b='D', style='solid'), dict(a='A', b='E', style='bold'), dict(a='E', b='D', style='solid')],
           angles=[dict(at='A', to='D', color=BLUE, r=55, text='arg(D − A)', tdx=30, tdy=120)])
F_ABE = dict(name='PM-07_abe', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
             points=['A', 'B', 'E'], lines=[dict(a='A', b='B', style='solid'), dict(a='A', b='E', style='solid'), dict(a='B', b='E', style='bold')],
             angles=[dict(at='A', to='B', color=BLUE, r=50, text='arg(B − A)', tdx=130, tdy=40),
                     dict(at='A', to='E', color=GREEN, r=80, text='arg(E − A)', tdx=20, tdy=140)])
F_EBF = dict(name='PM-07_ebf', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[dict(xy=[544.0, 326.1], text='')],
             points=['B', 'C', 'E', 'F'], lines=[dict(a='B', b='E', style='solid'), dict(a='B', b='C', style='solid'), dict(a='E', b='F', style='bold')],
             angles=[dict(at='B', to='E', color=GREEN, r=50, text='arg(E − B)', tdx=-30, tdy=-30, anchor='end'),
                     dict(at='B', to='C', color=BLUE, r=80, text='arg(C − B)', tdx=30, tdy=150)])
F_DIAG = dict(name='PM-07_taikaku', kind='sub', rect=(158, 110) + FIG_S, road=False, texts=[],
              points=['A', 'B', 'C', 'E', 'F'], lines=[dict(a='A', b='B', style='solid'), dict(a='B', b='C', style='solid'), dict(a='E', b='F', style='solid'),
                                                       dict(a='A', b='E', style='solid'), dict(a='A', b='F', style='bold'), dict(a='B', b='E', style='bold')])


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


GAIYOU = dict(caption='全体像：Eを決めて、残りの面積でFを決める', aim='細かい計算の前に、何を・どの順で出すかの全体像をつかむ。',
              layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
              panels=[dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration='（イ）＝四角形ABFEを280.00に',
                           fig=dict(name='PM-07_gaiyou', kind='mondai', rect=(40, 110, FIG_W, FIG_H))),
                      dict(size='wide, middle', art='A whiteboard with six numbered short lines in dark navy.',
                           words=['① Eは辺AD上、Aから9.50m', '② 三角形ABEの面積', '③ 残り＝三角形EBFの面積', '④ BFの長さ → 点F',
                                  '⑤ 座標法で検算', '⑥ （ロ）の地積とEFの長さ']),
                      dict(size='short strip, bottom', art='The student draws a diagonal BE on her notebook; the teacher nods.', chars='student left, teacher right',
                           talk=[(S, 'BEで2つの三角形に？'), (T, 'そう。片方は先に決まるの')])])

PAGES = [
    tobira('面積で分筆線を決める', '（イ）が280.00になる点Fは？', 'Fは辺BCの真ん中！', '……面積は？'),
    dict(caption='図で見る：本件土地と分筆線', aim='問題の図で、与えられた点・求める点・分筆線を見分ける。',
         layout='Three panels: one tall panel filling the top 60 percent holding an exact figure, a wide panel in the middle, and a short strip at the bottom.',
         panels=[dict(size='tall, top 60 percent', art='A clean panel with only the attached exact figure in it.', narration='黒丸が与えられた点、白丸が求める点', fig=F_MONDAI),
                 dict(size='wide, middle', art='The teacher points at the line EF with one wing; the student leans in.', chars='student left, teacher right',
                      talk=[(T, '北が（イ）、南が（ロ）よ'), (S, 'Eは辺AD、Fは辺BCの上')]),
                 dict(size='short strip, bottom', art='The teacher holds up one feather like a pointer.', chars='teacher only',
                      talk=[(T, 'Fは面積の条件で決まるの')])]),
    tsumazuki('EはAのXから9.50引く！', '待ちなさい！', '条件の2を読んで。どっちへ？', '点Dの方向へ……',
              ['ADは少し東へ傾いている', 'Xだけ引くとAD上にない', '向き ＝ arg(D − A)'],
              'On the card, a slightly tilted line AD with a short blue arrow along it; a crossed-out arrow pointing straight south in red.', '辺の上の点の出し方'),
    GAIYOU,
    wb('①：点E', 'ADの方向角に向けて、Aから9.50m進んだ点Eを出し、四捨五入する。', 'E ＝ A ＋ 9.50∠arg(D − A)',
       ['arg(D − A) ＝ 178°33′42.89″', 'E ＝ 530.7029… ＋ 300.2384…i', 'E（530.70, 300.24）'],
       [(S, 'Yも少し増えるんだ'), (T, 'ADが傾いてるからよ')], fig=F_E),
    wb('②：三角形ABEの面積', 'AB・AEの長さと、Aでの角（2つの方向角の差）から、½ × 2辺 × sin で面積を出す。', '½ × AB × AE × sin∠A',
       ['AB ＝ 26.1122…、AE ＝ 9.5030…', '∠A ＝ arg(E − A) − arg(B − A)', '＝ 178°33′10.21″ − 91°45′20.31″', '＝ 86°47′49.89″', '三角形ABE ＝ 123.879'],
       [(S, '9.50じゃなく9.5030？'), (T, '四捨五入したEで測り直すの')], fig=F_ABE),
    wb('③：残りの三角形EBF', '（イ）280.00から三角形ABEを引き、三角形EBFに持たせる面積を出す。', '（イ）＝ 三角形ABE ＋ 三角形EBF',
       ['三角形EBF ＝ 280 − 123.879', '＝ 156.121'],
       [(S, 'BEで切るのがコツ？'), (T, 'Fの入る三角形を残すのよ')]),
    wb('④：Bでの角', 'BE・BCの方向角の差から、Bでの角とその sin を出す。', '∠B ＝ arg(E − B) − arg(C − B)',
       ['BE ＝ 27.2842…', 'arg(E − B) ＝ 251°24′20.43″', 'arg(C − B) ＝ 178°04′29.34″', '∠B ＝ 73°19′51.09″、sin ＝ 0.9579…'],
       [(S, 'arg がマイナスのときは？'), (T, '360°を足してから引くのよ')], fig=F_EBF),
    wb('④：BFの長さと点F', '三角形EBF ＝ ½ × BE × BF × sin∠B を BF について解き、BCの向きに進めて F を出す。', 'BF ＝ 2×156.121÷(BE×sin∠B)',
       ['BF ＝ 11.9460…', 'F ＝ B ＋ BF∠arg(C − B)', '＝ 527.4606… ＋ 326.5013…i', 'F（527.46, 326.50）'],
       [(S, '真ん中じゃなかった！'), (T, '目分量で決めないことよ')]),
    SH.zahyou_intro_page(P, [('（イ）', ['A', 'B', 'F', 'E'])], 'PM-07_zahyou_zentai', '求めたFで回るんですね', 'そう。四捨五入した座標でね'),
    SH.zahyou_page(P, ['A', 'B', 'F', 'E'], 'PM-07_zahyou_ike', '（イ）', '280.0032！', '丸めた座標だからよ',
                   narr='⑤ 求めたE・Fで検算'),
    SH.zahyou_page(P, ['A', 'B', 'C', 'D'], 'PM-07_zahyou_mae', '分筆前', '624.34を切り捨て？', '注のとおり切り捨てよ'),
    wb('⑥：（ロ）の地積とEFの長さ', '（ロ）は分筆前の地積から280.00を引き、EFは求めた座標から長さを出す。', '（ロ）は引き算で出す',
       ['（ロ）＝ 624.34 − 280.00 ＝ 344.34 ㎡', 'F − E ＝ −3.24 ＋ 26.26i', 'EF ＝ Abs(F − E) ＝ 26.4591…', 'EF ＝ 26.46 m'],
       [(S, '（ロ）も座標法で出す？'), (T, '条件の4、引き算と決まってるの')]),
    dict(caption='答えの図', aim='求めた2つの点を、正確な答えの図と座標で確かめる。',
         layout='Two panels: one large panel filling the top 70 percent holding an exact figure, and a wide panel at the bottom.',
         panels=[dict(size='large, top 70 percent', art='A clean panel with only the attached exact figure in it.', narration='赤丸が求めた点（X, Y）',
                      fig=dict(name='PM-07_kotae', kind='kotae', rect=(40, 110, FIG_W, FIG_H), coord_pos={'E': (24, 80), 'F': (-24, 130)})),
                 dict(size='wide, bottom', art='The student holds up her answer sheet happily; the teacher gives a wing thumbs-up.', chars='student left, teacher right',
                      talk=[(S, '（イ）がちょうど280.00'), (T, '面積の条件が決め手よ')])]),
    matome('この問題のポイント', ['Eは辺の向き arg(D − A) で進める', 'BEで2つの三角形に分ける', '½ × 2辺 × sin でBFを解く', '（ロ）は分筆前の地積から引く', 'EFは求めた座標から'],
           '目分量のF、もうしない！', '面積の条件は式にするのよ'),
]

BETSUKAI = [
    wb('別解①：対角線で四角形の面積', '四角形ABFEの倍面積を、対角線AF・BEのたすき掛け（Conjg × の i の係数）で表す。', '倍面積＝Conjg(F−A)×(E−B)',
       ['u ＝ F − A（青の矢印）', 'v ＝ E − B（緑の矢印）', 'Fだけが決まっていない'], [(S, '対角線2本で面積が？'), (T, '四角形ならこれで出るの')],
       fig=SH.quad_fig(P, 'PM-07_taikaku', [('（イ）', ['A', 'B', 'F', 'E'])], arrows=SH.diag_arrows(['A', 'B', 'F', 'E']), max_h=496, unknown=['F'])),
    wb('別解②：Fを t で表す', 'F ＝ B ＋ t × (C − B) とおくと、倍面積は t の一次式になる。', '倍面積 ＝ p ＋ t × q',
       ['F − A ＝ (B − A) ＋ t × (C − B)', 'p ＝ Conjg(B − A) × (E − B) の i の係数', 'q ＝ Conjg(C − B) × (E − B) の i の係数'],
       [(S, 'tは BC の割合？'), (T, 'そう。0ならB、1ならCよ')]),
    wb('別解③：t と点F', 'p と q を出し、倍面積が 560（＝ 280 × 2）になる t を解く。', 'p ＋ t × q ＝ 560',
       ['p ＝ 247.758、q ＝ 622.428', 't ＝ (560 − 247.758) ÷ 622.428', '＝ 0.5016…', 'F ＝ 527.4606… ＋ 326.5013…i'],
       [(S, '本文と同じF！'), (T, '角度なしで一発でしょ')]),
    wb('別解④：たすき掛けで検算', '求めた F で倍面積をもう一度出し、280.00 を確かめる。', 'Conjg(F − A) × (E − B)',
       ['i の係数 ＝ 560.0064', '÷ 2 ＝ 280.0032', '座標法と同じ'], [(S, '座標法の表より速い'), (T, '四角形なら対角線が楽よ')]),
]

# 電卓版：本文と同じ式（方向角と ½ × 2辺 × sin）を F-789SG で
DK_STEPS = [
    dict(title='記憶A', toks=['540.2', '+', '300', 'i'], sto='A', point='A'),
    dict(title='記憶B', toks=['539.4', '+', '326.1', 'i'], sto='B', point='B'),
    dict(title='記憶C', toks=['515.6', '+', '326.9', 'i'], sto='C', point='C'),
    dict(title='記憶D', toks=['516.3', '+', '300.6', 'i'], sto='D', point='D'),
    dict(title='E', toks=['A', '+', '9.5', 'ang', '(', 'arg', 'D', '-', 'A', ')', ')']),
    dict(title='記憶E', toks=['530.7', '+', '300.24', 'i'], sto='E', point='E'),
    dict(title='三角形ABE', toks=['0.5', '*', 'abs', 'B', '-', 'A', ')', '*', 'abs', 'E', '-', 'A', ')', '*', 'sin', 'arg', 'E', '-', 'A', ')', '-', 'arg', 'B', '-', 'A', ')', ')'], sto='X'),
    dict(title='三角形EBF', toks=['280', '-', 'X'], sto='Y'),
    dict(title='BF', toks=['2', '*', 'Y', '/', '(', 'abs', 'E', '-', 'B', ')', '*', 'sin', 'arg', 'E', '-', 'B', ')', '-', 'arg', 'C', '-', 'B', ')', ')', ')'], sto='X'),
    dict(title='F', toks=['B', '+', 'X', 'ang', '(', 'arg', 'C', '-', 'B', ')', ')']),
    dict(title='記憶F', toks=['527.46', '+', '326.5', 'i'], sto='F', point='F'),
    dict(title='検算', toks=['conj', 'F', '-', 'A', ')', '*', '(', 'E', '-', 'B', ')']),
    dict(title='EF', toks=['abs', 'F', '-', 'E', ')']),
]
DK_RUN, _ = DK.run(DK_STEPS, {})


def dkp(caption, aim, narr, titles, name, words, talk, screen=True):
    return SH.dk_page(caption, aim, narr, SH.dk_fig(name, DK_RUN, titles, screen=screen), words, talk)


DENTAKU = [
    tobira('電卓で点Fを出す', '本文と同じ式を電卓で', 'sin も電卓で出せる？', '[sin]のキーがあるわ'),
    dkp('電卓①：点を記憶する', '複素数モードにして、A〜D を記憶する。', '点は X ＋ Yi で記憶', ['記憶A', '記憶B', '記憶C', '記憶D'], 'PM-07_dk_kioku',
        ['[MODE] [2]：複素数モード', '角度の単位は度', '点A〜D → 記憶A〜D（同じ文字）'], [(S, 'E と F は後で？'), (T, '求めてから四捨五入して入れるの')], screen=False),
    dkp('電卓②：点E', 'A ＋ 9.5∠(arg(D − A)) を計算し、四捨五入した E を E に記憶する。', 'E ＝ A ＋ 9.50∠arg(D − A)', ['E', '記憶E'], 'PM-07_dk_e',
        ['E（530.70, 300.24）'], [(S, '[∠]の後ろに括弧？'), (T, '角度の式は括弧でまとめるの')]),
    dkp('電卓③：三角形ABE', '½ × AB × AE × sin(Aでの角) を計算し、X に記憶する。', '½ × AB × AE × sin∠A', ['三角形ABE'], 'PM-07_dk_abe',
        ['三角形ABE ＝ 123.879'], [(S, '長い式ですね'), (T, 'Abs が2つ、arg が2つよ')]),
    dkp('電卓④：残りの面積', '280 − X を計算して Y に記憶する。', '三角形EBF ＝ 280 − X', ['三角形EBF'], 'PM-07_dk_ebf',
        ['三角形EBF ＝ 156.121'], [(S, 'Yは座標のY？'), (T, '記憶の文字よ。混ぜないで')]),
    dkp('電卓⑤：BF', '2 × Y ÷ (BE × sin(Bでの角)) を計算し、X に上書きする。', 'BF ＝ 2 × Y ÷ (BE × sin∠B)', ['BF'], 'PM-07_dk_bf',
        ['BF ＝ 11.9460…'], [(S, 'arg は E − B が先？'), (T, 'sin が正になる順よ')]),
    dkp('電卓⑥：点F', 'B ＋ X∠(arg(C − B)) を計算し、四捨五入した F を F に記憶する。', 'F ＝ B ＋ BF∠arg(C − B)', ['F', '記憶F'], 'PM-07_dk_f',
        ['F（527.46, 326.50）'], [(S, '[F]の記憶もある？'), (T, 'A〜F と X・Y があるの')]),
    dkp('電卓⑦：検算とEFの長さ', '対角線のたすき掛けで倍面積を確かめ、Abs(F − E) で EF を出す。', '倍面積 ÷ 2 ＝ 280.0032', ['検算', 'EF'], 'PM-07_dk_ef',
        ['i の係数 560.0064 ÷ 2', 'EF ＝ 26.4591… → 26.46 m'], [(S, '検算まで電卓で！'), (T, '時間があれば必ずやるの')]),
    matome('電卓で出す順', ['A〜D を記憶', 'E を出して四捨五入して記憶', '三角形ABE → X、残り → Y', 'BF → X、F を出して記憶', '検算と Abs で長さ'],
           'キーの順が言える！', '本文の式と同じ順よ'),
]

MANGA = dict(
    day=7, problem='PM-07', catch='Fは面積の条件で決める',
    intro='辺AD上の点Eを方向角で出し、（イ）がちょうど280.00平方メートルになるように辺BC上の点Fを決めます。本文は対角線BEで2つの三角形に分け、残りの面積から ½ × 2辺 × sin でBFを解く流れで、細かい計算の前に全体像のページを置きました。最後に、対角線のたすき掛けで面積を t の一次式にする別解と、電卓（F-789SG）の版も載せています。',
    header=('毎晩ドリル　漫画で解説', '面積の条件で分筆線を決める', 'Fは面積の条件で決める'),
    header_scene='a rectangular plot of land with a red dividing line, boundary stakes, and a calculator on a clipboard',
    wrong_values=['300.00'],
    refs=[('conditions', 2, '点Aから点Dの方向へ9.50メートル'), ('conditions', 4, '差し引いて求める'), ('notes', 3, '求めた座標値（小数第2位）から求め')],
    calc=CALC, consts=['560', '360'],
    betsukai=dict(title='別解：対角線のたすき掛けで面積を t の一次式にする', total=len(PAGES),
                  note=f'別解の版は全{len(PAGES)}ページ。6〜9ページ目（三角形に分けて ½ × 2辺 × sin で出すところ）を、四角形の対角線のたすき掛けで倍面積を t の一次式にして解く方法に差し替えた版。ほかのページは本文と同じ画像を使う。',
                  pages=[(6 + k, pg) for k, pg in enumerate(BETSUKAI)]),
    dentaku=dict(label='電卓版', title='電卓版：点E・点F・EFの長さを電卓（F-789SG）で出す', total=len(DENTAKU), steps=DK_STEPS,
                 checks=[('E', 'r2(v.real)', '530.70'), ('E', 'r2(v.imag)', '300.24'), ('F', 'r2(v.real)', '527.46'), ('F', 'r2(v.imag)', '326.50'), ('EF', 'r2(v.real)', '26.46')],
                 note=f'電卓版は全{len(DENTAKU)}ページの単独で読む版。本文と同じ式（方向角と ½ × 2辺 × sin）で E・F と EF の長さを出す手順を、夜のドリルと同じ関数電卓（キヤノン F-789SG。複素数モード、角度は度）のキー・画面の式・表示で見せる。',
                 pages=[(k, pg) for k, pg in enumerate(DENTAKU, 1)]),
    pages=PAGES,
)
