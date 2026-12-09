"""令和8年度 第21問（土地）計算編「K点の出し方」の学習まんがの台本（記述式の学習まんがの試作の1本目）。
原作：note-articles-Kijyutsu/R8/Q21/note_R8_dai21mon_tochi_kaiwa_kaisetsu.md の第3章（問2、「K点に全く手が出なかった人へ」の節を含む）。
座標・答えは ../data/R8-Q21.json（原作の照合スクリプトと同じ値。src/check.py が突き合わせる）。
本文＝教材の見せ方（点と方向角、tan ＋ i）、別解＝補助線と三角形の面積の比（Conjg の積の i の係数）、電卓版＝F-789SG のキー。

はめ込み方式（2026-12-09 ユーザー指示）：図・計算式・数・電卓のキーと表示は、全部 Claude が作った画像（figs.py の図、
shiki.py の式の板、dentaku の図）にして、ページの白い枠に paste_fig.py で貼る。画像生成AI（Codex など）が描く吹き出し・
ナレーション・絵の中の語には、数字も式も入れない（check.py が確かめる）。コマと枠の位置は koma.py がページの px で決める。"""
from manga_kata import S, T
from koma import page, fig_b, board_b, talk_b, scene_b, row_b
import dentaku as DK

ID = 'R8-Q21-K'

XR = '((J*(tan(argd(L-J))+1j) - D*(tan(argd(I-D))+1j)) / ((tan(argd(L-J))+1j) - (tan(argd(I-D))+1j))).real'
CALC = [
    ('L - J', '−18.68 − 1.15i'),
    ('I.real - H.real', '12.48'),
    ('M.real + 6.05', '492.10'),
    ('H + (I - H) * 6.05 / 12.48', '492.10 ＋ 491.3098…i'),
    ('K.real - 505.37', '0.86'),
    ('argd(L - J)', '−176°28′37.69″'),
    ('argd(L - J) + 360', '183°31′22.31″'),
    ('argd(I - D)', '161°52′27.48″'),
    ('tan(argd(L - J))', '0.0615…'),
    ('tan(argd(I - D))', '−0.3273…'),
    ('(L - J).imag / (L - J).real', '0.0615…'),
    ('(I - D).imag / (I - D).real', '−0.3273…'),
    ('(I - D).imag', '4.01'),
    ('(I - D).real', '−12.25'),
    ('J*(tan(argd(L-J))+1j) - D*(tan(argd(I-D))+1j)', '196.8775… ＋ 190.9432…i'),
    ('(J*(tan(argd(L-J))+1j) - D*(tan(argd(I-D))+1j)) / ((tan(argd(L-J))+1j) - (tan(argd(I-D))+1j))', '506.2288… ＋ 490.9701…i'),
    (XR, '506.2288…'),
    (f'{XR} - J.real', '−4.5511…'),
    (f'-({XR} - J.real) * tan(argd(L - J))', '0.2801…'),
    (f'J.imag + ({XR} - J.real) * tan(argd(L - J))', '492.1798…'),
    ('cross(D - J, I - D) / cross(L - J, I - D)', '0.24'),
    ('cross(J - D, L - J) / cross(I - D, L - J)', '0.37'),
    ('cross(K - D, I - D)', '0.007'),
    # 別解（補助線と面積の比）
    ('conj(J - D) * (I - D)', '7.0977 ＋ 21.6825i'),
    ('conj(L - D) * (I - D)', '231.3162 − 67.3118i'),
    ('cross(J - D, I - D)', '21.6825'),
    ('-cross(L - D, I - D)', '67.3118'),
    ('cross(J - D, I - D) - cross(L - D, I - D)', '88.9943'),
    ('cross(J - D, I - D) / abs(I - D)', '1.68'),
    ('-cross(L - D, I - D) / abs(I - D)', '5.22'),
    ('cross(J - D, I - D) / (cross(J - D, I - D) - cross(L - D, I - D))', '0.2436…'),
    ('J + (L - J) * cross(J - D, I - D) / (cross(J - D, I - D) - cross(L - D, I - D))', '506.2288… ＋ 492.1798…i'),
    ('cross(L - J, I - D)', '−88.9943'),
]


def n(name):
    return f'{ID}_{name}'


def board_page(caption, aim, name, rows, talk, narration=None, art='The student and the teacher talk at a whiteboard.'):
    """式の板1枚＋会話の帯"""
    return page(caption, aim, [board_b(n(name), rows, narration), talk_b(talk, art)])


def fig_board_page(caption, aim, fig, fig_narr, name, rows, talk, narration=None, art='The student points up at the figure; the teacher nods.'):
    """正確な図＋式の板＋会話の帯"""
    return page(caption, aim, [fig_b(fig, fig_narr), board_b(n(name), rows, narration), talk_b(talk, art)])


def stop_page(caption, s_line, name, rows, t_ask, s_reply):
    """つまずき：生徒の誤答と先生のストップ（上の2コマ）→ 式の板（誤りと正しい読み）→ 会話"""
    return page(f'つまずき：{caption}', '生徒が誤答し、先生が止める。読者も一緒に立ち止まる。', [
        row_b([scene_b('The student points at the question card confidently.', 'student only', [(S, s_line)]),
               scene_b('The bird teacher flaps both wings in a dramatic STOP gesture, with speed lines.', 'teacher only', [(T, '待ちなさい！')])], h=270),
        board_b(n(name), rows),
        talk_b([(T, t_ask), (S, s_reply)], 'The teacher points at the board; the student sweats and leans back in surprise.')])


def title_page(title, question, s_line, t_line):
    return page('扉：' + title, '問いを1枚の絵で見せ、生徒が自信満々で罠に向かう姿で興味を引く。', [
        scene_b('Title page. The student sits at a study desk holding a big question card, smiling confidently. The bird teacher peeks in '
                'from the right edge with narrowed eyes. Large title lettering at the top in dark navy with the key word on a yellow '
                'highlighter band; the question is written on the card.', 'student at center-left (large), teacher peeking from the right edge',
                words=[title, question]),
        talk_b([(S, s_line), (T, t_line)], 'The student gives a confident thumbs-up; the teacher crosses his wings, unimpressed.')])


def summary_page(name, head, rows, s_end, t_end):
    return page(f'まとめ：{head}', '結論・覚え方を1ページにまとめ、生徒が自分の言葉で言い直す。', [
        board_b(n(name), [('head', head)] + rows),
        talk_b([(S, s_end), (T, t_end)], 'The student, relieved and determined, holds her pencil up; the teacher smiles warmly with wings on hips.')])


# ---- 図の指定（rect は koma.py が決める） ----------------------------------------
F_MONDAI = dict(name=n('mondai'), kind='mondai')
F_L = dict(name=n('L'), kind='sub', road=False, points=['H', 'I', 'M', 'L'],
           texts=[dict(xy=[489.1, 494.2], text='6.05（北へ）')],
           lines=[dict(a='H', b='I', style='bold'), dict(a='M', b='L', style='bold'), dict(a='H', b='M', style='solid')])
F_ZENTAI = dict(name=n('zentai'), kind='sub', road=False, points=['J', 'L', 'D', 'I', 'K', 'H', 'M'],
                lines=[dict(a='J', b='L', style='bold'), dict(a='D', b='I', style='bold'), dict(a='I', b='H', style='solid'),
                       dict(a='H', b='M', style='solid'), dict(a='M', b='L', style='solid'), dict(a='D', b='J', style='solid')])
F_HOUKOU_A = dict(name=n('houkou_a'), kind='sub', road=False,
                  points=['J', 'L', 'K'], texts=[dict(xy=[514.4, 492.46], text=' ')], lines=[dict(a='J', b='L', style='bold')],
                  angles=[dict(at='J', to='L', color='#1f5fbf', r=70, text='α', tdx=90, tdy=10)],
                  legend=[dict(x=560, y=640, color='#1f5fbf', text='J→L の向き')])
F_HOUKOU_B = dict(name=n('houkou_b'), kind='sub', road=False,
                  points=['D', 'I', 'K'], texts=[dict(xy=[513.6, 490.69], text=' ')], lines=[dict(a='D', b='I', style='bold')],
                  angles=[dict(at='D', to='I', color='#1e8a4c', r=70, text='β', tdx=-60, tdy=-20, anchor='end')],
                  legend=[dict(x=560, y=640, color='#1e8a4c', text='D→I の向き')])
F_KOTAE = dict(name=n('kotae'), kind='kotae', coord_pos={'K': (16, 42), 'L': (16, 42)})
F_HOJO = dict(name=n('hojosen'), kind='sub', road=False,
              points=['J', 'L', 'I', 'K', 'J′', 'L′'], kinds={'J′': 'ref', 'L′': 'ref'},
              label_pos={'J′': (-18, 8), 'J': (14, -10)},
              texts=[dict(xy=[509.4, 496.2], text='高さ1.68'), dict(xy=[490.6, 495.9], text='高さ5.22')],
              lines=[dict(a='J', b='L', style='bold'), dict(a='J′', b='L′', style='bold'),
                     dict(a='J', b='J′', style='dash'), dict(a='L', b='L′', style='dash')])

# ---- 本文 --------------------------------------------------------------------
HONKAI = [  # 9〜13ページ目（別解はここを差し替える）
    page('交点②：2本の向きを方向角で表す', '直線JLと直線DIを「通る点と方向角」で表す。方向角は北（X軸）から時計回り。', [
        row_b([fig_b(F_HOUKOU_A, 'J→Lの向きがα'), fig_b(F_HOUKOU_B, 'D→Iの向きがβ')]),
        board_b(n('b_houkou'), [('note', '方向角は arg で出す'), 'α ＝ arg(L − J) ＝ −176°28′37.69″', '　＝ 183°31′22.31″（360°を足す）',
                                ('hl', 'β ＝ arg(I − D) ＝ 161°52′27.48″')]),
        talk_b([(S, 'マイナスの角でもいいの？'), (T, 'ひと回り足した向きと同じよ')], 'The student points at the figures; the teacher nods.')]),
    board_page('交点③：方向角を tan ＋ i に直す', '方向角を tan(方向角) ＋ i に直し、tan は Yの差 ÷ Xの差で検算できることを見せる。',
               'b_tan', [('head', 'tan ＝ Xが1進むとYがどれだけ動くか'), 'a ＝ tanα ＋ i ＝ 0.0615… ＋ i', 'b ＝ tanβ ＋ i ＝ −0.3273… ＋ i',
                         ('note', '検算：tan は Yの差 ÷ Xの差'), '−1.15 ÷ (−18.68) ＝ 0.0615…', '4.01 ÷ (−12.25) ＝ −0.3273…'],
               [(S, '傾きは引き算と割り算で確かめられる！'), (T, 'そう。だから検算が楽なの')], narration='方向角を傾きに直す'),
    board_page('交点④：直線の式から X の式へ', '直線の式を2本書き、Y を消して X の式を作る。点に tan ＋ i を掛けると右辺が実部に出ることを見せる。',
               'b_shiki', [('head', '傾きを使った直線の式が2本'), 'Jの線：Y − 492.46 ＝ tanα ×（X − 510.78）', 'Dの線：Y − 490.69 ＝ tanβ ×（X − 510.78）',
                           ('note', 'Yを消して、点に a・b を掛ける'), ('hl', 'X ＝ Real((J × a − D × b) ÷ (a − b))'), 'J × a の実部 ＝ 510.78 × tanα − 492.46'],
               [(S, '点に掛けるだけで右辺が出る！'), (T, 'だから i を足しておくの')], narration='直線の式からXの式へ'),
    board_page('交点⑤：X を電卓で出す', 'X の式を分数の形と「入力 → 表示」の3行で示し、最後に実部を取る。',
               'b_x', [('note', 'X は、この分数の実部'), ('frac', 'J × a − D × b', 'a − b'),
                       ('table', ['入力', '表示'], [['J × a − D × b', '196.8775… ＋ 190.9432…i'], ['Ans ÷ (a − b)', '506.2288… ＋ 490.9701…i'],
                                                  ['Real(Ans)', '506.2288…']])],
               [(S, '虚部は使わず、実部がX'), (T, 'そう。分数ひとつで済むの')], narration='Xを電卓で出す'),
    board_page('交点⑥：Y を計算してK点', '求めた X を、傾きの小さい直線JLの式に入れて Y を出し、四捨五入してK点にする。',
               'b_y', [('head', 'Yは傾きの小さいJLの式で'), 'Y ＝ 492.46 ＋ (X − 510.78) × tanα', '＝ 492.46 ＋ (−4.5511…) × 0.0615…',
                       '＝ 492.46 − 0.2801… ＝ 492.1798…', ('note', '問題文の注3：小数第3位を四捨五入'), ('hl', 'K ＝ (506.23, 492.18)')],
               [(S, 'K点の座標が出た！'), (T, '注のとおり四捨五入ね')], narration='YからK点へ'),
]

PAGES = [
    title_page('K点を求める', 'K点の座標を求めなさい', 'K点の座標を探します！', '……どこにも書いてないわよ'),
    page('図で見る：K点とL点はどこ？', '問題の図（正確な図）で、座標のある点と、座標が省略されたK点・L点を見分ける。', [
        fig_b(F_MONDAI, '甲土地と乙土地'),
        scene_b('The teacher points up at the figure with one wing; the student leans in.', 'student left, teacher right',
                [(T, '黒丸は座標がある点。赤い白丸は？'), (S, 'KとL。座標が省略されてます')]),
        talk_b([(S, 'どこから手をつければ……'), (T, '決め方は必ず注にあるの')], 'The student scratches her head, puzzled.')]),
    board_page('着眼点①：注の文を図形の言葉に訳す', '調査図素図の注4を、日本語のまま眺めずに図形の言葉に訳すと「2直線の交点」になることをつかむ。',
               'b_chakugan1', [('head', '調査図素図の注4'), 'K点は、J点とL点を結ぶ直線上で、', 'かつ、D点とI点を結ぶ直線上の点',
                               ('note', '図形の言葉に訳すと'), '直線JLの上　＋　直線DIの上', ('hl', '→ 2直線の交点')],
               [(S, '直線上が二つ……交点だ！'), (T, 'そう。訳せば型が見えるの')], narration='注の文を図形の言葉に訳す'),
    board_page('着眼点②：条件を2つ数え、芋づるでたどる', '点は条件2つで決まること、条件に座標のない点が混ざれば先に出すこと（芋づる）を見せ、計算の順番を決める。',
               'b_chakugan2', [('head', '点はXとYの2つ。条件も2つ'), 'K：JL上 ＋ DI上 → 交点', 'L：HI上 ＋ MからX軸方向に6.05m',
                               ('note', '求める点から逆にたどる'), ('hl', 'K ← L ← H・I・M')],
               [(S, 'Lの座標がない！先にLだ'), (T, '余白に矢印で書いておくの')], narration='条件を数えて、芋づるでたどる'),
    stop_page('L点の向き', 'Hから斜めに進みます！', 'b_tsumazuki_L',
              [('head', '調査図素図の注5'), ('red', 'Hから斜めに6.05m → (491.40, 490.94) ではない'), ('blue', 'MからX軸方向に6.05m'), ('hl', 'X軸方向 ＝ 北（真北）')],
              '注を読んで。どこから、どの向き？', 'Mから、X軸方向……真北！'),
    fig_board_page('L点：Mから真北に6.05m', 'LのX座標を先に決め、そのX座標になるHI上の点としてLを出す。', F_L, 'HI上で、Mの真北の点がL',
                   'b_L', [('note', 'HからIでXは12.48増える'), 'LのX ＝ 486.05 ＋ 6.05 ＝ 492.10', 'L ＝ H ＋ (I − H) × 6.05 ÷ 12.48',
                           '＝ 492.10 ＋ 491.3098…i', ('hl', 'L ＝ (492.10, 491.31)')],
                   [(S, 'Mの真北だから、Yが同じ！'), (T, 'そう。Y座標はMと同じね')]),
    stop_page('ほとんど真南', 'Jの真南でDIと交わる点！', 'b_tsumazuki_K',
              [('head', 'LとJの差を見る'), 'L − J ＝ −18.68 − 1.15i', ('note', 'LからJへは、北へ18.68、東へ1.15'),
               ('red', 'Jの真南の点 (505.37, 492.46) ではない'), ('blue', 'JLは真南から少し傾いている')],
              'LとJの差を見て。本当に真南？', '少し傾いてる……'),
    fig_board_page('交点①：全体像', '交点を出す道すじ（方向角 → tan ＋ i → X → Y → 確かめ）を、計算に入る前に見せる。', F_ZENTAI, '直線JLと直線DIが交わる点がK',
                   'b_zentai', [('head', '交点の道すじ'), '① 方向角　② tan ＋ i', '③ X　④ Y　⑤ 図と検算で確かめる'],
                   [(S, '求めるのはXとYの二つ'), (T, 'だから線の式も二本使うの')]),
    *HONKAI,
    page('答えの図：K点を確かめる', '求めたK点を正確な図で確かめ、t（線分の内側か）とDI上の検算で安心して書けることを見せる。', [
        talk_b([(S, '真南の点より、だいぶ北！'), (T, 'ほとんど、ではだめなのよ')], 'The student compares two cards; the teacher nods.'),
        fig_b(F_KOTAE, '求めたK点を図で確かめる'),
        board_b(n('b_kensan'), [('head', '検算'), 'JL上 0.24、DI上 0.37 → どちらも線分の内側', 'Conjg(K − D) × (I − D) のiの係数 0.007',
                                ('note', 'Jの真南の点より北へ0.86')])]),
    board_page('本番で手が止まったら', '初めて見る形でも手が動く6つの手順と、3分で浮かばなければ続けるか移るかを決めることを見せる。',
               'b_tejun', [('head', '手が止まったら、この6つ'), '① その点の文を全部抜き出す', '② 図形の言葉に訳す', '③ 条件を2つそろえる（芋づる）',
                           '④ 大きく描いて延ばす・補助線', '⑤ 型に当てる', '⑥ 見当と検算'],
               [(S, '三分考えて浮かばなかったら？'), (T, '続けるか移るか、その場で決めて')]),
    summary_page('matome', 'K点のポイント', ['注の文を図形の言葉に訳す', '条件を2つ数え、K ← L ← H・I・M', 'LはMから真北（X軸方向）に6.05m',
                                  'JLは真南ではない。交点の式で', ('hl', 'K ＝ (506.23, 492.18)')],
                 '注を訳せば型が見える！', '本番もまず注を抜き出すのよ'),
]

# ---- 別解：補助線と三角形の面積の比（本文の8〜13ページ目と差し替える） ----------------
BETSUKAI = [
    board_page('別解①：K ＝ J ＋ t × (L − J)', 'KをJからLへ t だけ進んだ点と考え、t を出せばよいことをつかむ。',
               'b_betsu1', [('head', 'KはJからLへ、全体の何割か'), ('hl', 'K ＝ J ＋ t × (L − J)'), 't ＝ JK ÷ JL'],
               [(S, 'tさえ分かればKが出る？'), (T, 'そう。補助線で作るの')], narration='KはJからLへ進んだ途中の点'),
    fig_board_page('別解②：直線DIへの垂線を引く', '直線DIを延ばし、JとLから垂線を下ろすと、JK：KL が高さの比になることを見せる。', F_HOJO, 'DIを延ばしてJ・Lから垂線',
                   'b_betsu2', [('head', '相似な直角三角形が2つ'), 'JK：KL ＝ Jの高さ：Lの高さ', ('hl', '＝ 1.68 ： 5.22')],
                   [(S, '高さはどう出すの？'), (T, '三角形の面積で比べるの')]),
    board_page('別解③：高さの比は面積の比', '底辺が同じDIなら面積の比は高さの比。面積の2倍を Conjg の積の i の係数で出す。',
               'b_betsu3', [('head', '面積の2倍 ＝ iの係数'), 'Conjg(J − D) × (I − D)', '＝ 7.0977 ＋ 21.6825i', 'Conjg(L − D) × (I − D)',
                            '＝ 231.3162 − 67.3118i', ('note', 'iの係数の符号が逆 → JとLはDIの反対側')],
               [(S, '符号が逆。JとLは反対側'), (T, 'だからJLはDIをまたぐの')], narration='底辺が同じなら、面積の比は高さの比'),
    board_page('別解④：t を出してK点', '大きさの比で t を作り、K ＝ J ＋ (L − J) × t でK点を出す。',
               'b_betsu4', [('head', 't ＝ J側 ÷ 両側の合計'), 't ＝ 21.6825 ÷ (21.6825 ＋ 67.3118)', '＝ 21.6825 ÷ 88.9943 ＝ 0.2436…',
                            'K ＝ J ＋ (L − J) × t', '＝ 506.2288… ＋ 492.1798…i', ('hl', 'K ＝ (506.23, 492.18)')],
               [(S, '本文と同じK点！'), (T, '四捨五入すれば同じね')], narration='比から t を作ってK点へ'),
    board_page('別解⑤：交点の式とのつながり', '分母の 88.9943 が交点の式 Conjg(L − J) × (I − D) の i の係数と同じで、交点の式は高さの比を1行にしたものだと見せる。',
               'b_betsu5', [('head', '交点の式の分母'), 'Conjg(L − J) × (I − D) のiの係数', ('hl', '＝ −88.9943'), ('note', '大きさは両側の合計と同じ')],
               [(S, '式を忘れても作り直せる！'), (T, '補助線と面積の比でね')], narration='交点の式は、高さの比を一行にしたもの'),
]

# ---- 電卓版 ------------------------------------------------------------------
DK_STEPS = [
    dict(title='H', point='H', toks=['486.05', '+', '488.12', 'i'], sto='A'),
    dict(title='I', point='I', toks=['498.53', '+', '494.70', 'i'], sto='C'),
    dict(title='L計算', toks=['A', '+', '(', 'C', '-', 'A', ')', '*', '6.05', '/', '12.48']),
    dict(title='L', point='L', toks=['492.10', '+', '491.31', 'i'], sto='B'),
    dict(title='D', point='D', toks=['510.78', '+', '490.69', 'i'], sto='D'),
    dict(title='J', point='J', toks=['510.78', '+', '492.46', 'i'], sto='F'),
    dict(title='a', toks=['tan', 'arg', 'B', '-', 'F', ')', ')', '+', 'i'], sto='X'),
    dict(title='b', toks=['tan', 'arg', 'C', '-', 'D', ')', ')', '+', 'i'], sto='Y'),
    dict(title='分子', toks=['F', '*', 'X', '-', 'D', '*', 'Y']),
    dict(title='割る', toks=['/', '(', 'X', '-', 'Y', ')']),
    dict(title='Xの実部', toks=['real', 'ans', ')'], sto='E'),
    dict(title='Yの掛け算', toks=['(', 'E', '-', 'F', ')', '*', 'X']),
    dict(title='Yの実部', toks=['real', 'ans', ')']),
]
DK_RUN, _ = DK.run(DK_STEPS, {})


def dk_fig(name, titles, screen=True):
    rows = [dict(keys=r['keys'], screen=r['screen'], display=r['display']) if screen else dict(keys=r['keys'])
            for r in DK_RUN if r['title'] in titles]
    return dict(name=n(name), kind='keys', steps=list(titles), screen=screen, rows=rows)


def dk_page(caption, aim, bname, rows, fig, talk):
    """式の板（何を押すか）→ キーと画面の図 → 会話"""
    return page(caption, aim, [board_b(n(bname), rows), fig_b(fig),
                               talk_b(talk, 'The student presses keys on a scientific calculator; the teacher watches and nods.')])


DENTAKU = [
    title_page('電卓でK点を出す', 'L点とK点を、キーを押す順で', 'K点も電卓で一気に！', '押す順、言えるかしら？'),
    dk_page('電卓①：4つの点を記憶', '複素数モード・角度は度にして、H・I・D・J を A・C・D・F に記憶する。',
            'b_dk1', [('head', '最初にモードと点を入れる'), '複素数モード、角度は度', 'A＝H　C＝I　D＝D　F＝J'], dk_fig('dk_kioku', ['H', 'I', 'D', 'J'], screen=False),
            [(S, 'JはFに入れるのね'), (T, 'Jのキーはないからよ')]),
    dk_page('電卓②：L点を出して記憶', 'L ＝ H ＋ (I − H) × 6.05 ÷ 12.48 を押し、四捨五入した値を打ち直して B に記憶する。',
            'b_dk2', [('head', 'Lは丸めた値を打ち直す'), 'L ＝ A ＋ (C − A) × 6.05 ÷ 12.48', 'B＝L（四捨五入した値）'], dk_fig('dk_L', ['L計算', 'L']),
            [(S, '丸めた値を記憶するのね'), (T, '答えと同じ値で続けるの')]),
    page('電卓③：計算の道すじと記憶の使い道', 'このあとの式と、記憶 X・Y・E に何を入れるかを先に見せる（記憶の X は座標の X ではない）。', [
        board_b(n('b_dk3a'), [('head', '残りの記憶の使い道'), 'X＝a　Y＝b', 'E＝交点のX座標']),
        board_b(n('b_dk3b'), [('hl', '交点のX ＝ Real((F × X − D × Y) ÷ (X − Y))'), ('hl', '交点のY ＝ Real((E − F) × X)')]),
        talk_b([(S, '式の文字がそのままキー！'), (T, '記憶のXは座標のXじゃないわ')], 'The student points at the formulas; the teacher raises one wing in warning.')]),
    dk_page('電卓④：a を X に記憶', 'α を arg で出し、tan ＋ i にして記憶 X に入れる。かっこを2つ閉じる。',
            'b_dk4', [('head', 'a ＝ tan(arg(L − J)) ＋ i'), 'B − F の向き'], dk_fig('dk_a', ['a']),
            [(S, '閉じかっこを二つ押すのね'), (T, '関数二つ分よ')]),
    dk_page('電卓⑤：b を Y に記憶', 'β も同じ手順で tan ＋ i にして記憶 Y に入れる。',
            'b_dk5', [('head', 'b ＝ tan(arg(I − D)) ＋ i'), 'C − D の向き', ('note', '表示 −0.3273… ＋ i は本文の検算と同じ')], dk_fig('dk_b', ['b']),
            [(S, 'bも同じ手順ね'), (T, '本文の検算と同じ数になるわ')]),
    dk_page('電卓⑥：分子 F × X − D × Y', '分子 J × a − D × b を、記憶の文字のまま押す。',
            'b_dk6', [('head', '分子：J × a − D × b'), 'F × X − D × Y'], dk_fig('dk_bunshi', ['分子']),
            [(S, '式のとおりに押すだけ'), (T, '掛け算が先。かっこは要らないわ')]),
    dk_page('電卓⑦：(X − Y) で割る', '答えが出たまま ÷ を押すと Ans に続けて計算できることと、(X − Y) のかっこを見せる。',
            'b_dk7', [('head', '続けて ÷ を押すと Ans から'), '÷ (X − Y)', ('note', 'かっこがないと Ans ÷ X − Y になる')], dk_fig('dk_waru', ['割る']),
            [(S, 'かっこは必ず付けるのね'), (T, '付けないと別の計算になるわ')]),
    dk_page('電卓⑧：実部を E に記憶', 'Real（実部）で交点の X 座標を取り出し、記憶 E に入れる。',
            'b_dk8', [('head', '実部が交点の X 座標'), 'Real ＝ 実部（虚部は捨てる）', 'E に記憶'], dk_fig('dk_jitsubu_x', ['Xの実部']),
            [(S, 'Eに入れておくのね'), (T, '次のYで使うのよ')]),
    dk_page('電卓⑨：(E − F) × X', '交点の Y は、傾きの小さい JL の線から (E − J) × a で出す。',
            'b_dk9', [('head', '交点のYはJLの線から'), '(交点のX − J) × a', 'キーでは (E − F) × X'], dk_fig('dk_kake', ['Yの掛け算']),
            [(S, '虚部は使わない？'), (T, '使わないわ。実部だけ')]),
    page('電卓⑩：実部が Y、K点が出る', 'Real で交点の Y 座標を取り出し、小数第3位を四捨五入してK点にする。', [
        fig_b(dk_fig('dk_jitsubu_y', ['Yの実部']), '実部が交点のY座標'),
        board_b(n('b_dk10'), [('hl', 'K ＝ 506.23 ＋ 492.18i'), ('note', '小数第3位を四捨五入')]),
        talk_b([(S, 'K点が出た！'), (T, '本文の答えと同じね')], 'The student cheers with the calculator raised; the teacher smiles.')]),
    stop_page('記憶のXと座標のX', '記憶のXに交点のXを入れる？', 'b_dk_tsumazuki',
              [('head', '記憶のXと座標のX'), '記憶 X ＝ a（tanα ＋ i）', '記憶 Y ＝ b（tanβ ＋ i）', ('hl', '交点のX座標は E')],
              '記憶のXには何を入れた？', 'aでした！座標じゃない'),
    summary_page('dk_matome', '電卓でK点を出す順', ['H・I を記憶し L を出して B に', 'D・J を D・F に記憶', 'tan(arg(…)) ＋ i を X・Y に',
                                    'F × X − D × Y、÷ (X − Y)、Real → E', '(E − F) × X の実部が Y'],
                 'キーの順が言える！', '本番もこの順よ'),
]

MANGA = dict(
    id=ID, problem='R8-Q21', dir='R8/Q21', base='r8-q21-k-manga', nendo='R8', toi=21, hen='計算編　K点の出し方',
    gensaku='`note-articles-Kijyutsu/R8/Q21/note_R8_dai21mon_tochi_kaiwa_kaisetsu.md` の第3章',
    catch='K点は2直線の交点',
    intro='令和8年度の第21問、問2のK点を漫画で追います。座標が省略された点は、注の文を図形の言葉に訳し、条件を2つ数えると決め方が見えます。K点の前にL点を出す順番、L点が「Mから真北」であること、JLが真南ではないことが山場です。交点は、直線を「点と方向角」で表して tan を使う解き方を本文にし、補助線と三角形の面積の比で出す別解と、電卓（F-789SG）の版も載せました。',
    header=('記述式　漫画で解説', '令和8年度 第21問 K点', 'K点は2直線の交点'),
    header_scene='a land survey map with two straight boundary lines crossing, boundary stakes, and a calculator on a desk',
    steps=['調査図素図の注4を図形の言葉に訳す：K点は直線JLと直線DIの交点。',
           'K点の条件にあるL点の座標がないので、先にL点を出す（K ← L ← H・I・M）。',
           '調査図素図の注5：LはHI上で、Mから真北（X軸方向）に6.05m。LのX ＝ 492.10、L ＝ H ＋ (I − H) × 6.05 ÷ 12.48 ＝ (492.10, 491.31)。',
           'JLは真南ではない（L − J ＝ −18.68 − 1.15i）。交点の式で、X ＝ Real((J × a − D × b) ÷ (a − b))（a ＝ tan(arg(L − J)) ＋ i、b ＝ tan(arg(I − D)) ＋ i）。',
           'Y は傾きの小さいJLの式で出し、小数第3位を四捨五入して K ＝ (506.23, 492.18)。JL上0.24・DI上0.37で線分の内側、DI上の検算もほぼ0。'],
    wrong_values=['491.40', '490.94', '505.37'],
    refs=[('chousazu_notes', '4', '直線上で、かつ'), ('chousazu_notes', '5', 'X軸方向に6.05m'), ('mondai_notes', '3', '小数第3位を四捨五入')],
    calc=CALC,
    # 問題データにない定数（理由つき）：360＝マイナスの方向角を0〜360°の向きに直す
    consts=['360'],
    betsukai=dict(title='別解：補助線と三角形の面積の比で t を出す', total=len(PAGES) - 1,
                  note=f'別解の版は全{len(PAGES) - 1}ページ。本文の8〜13ページ目（交点の全体像と、方向角・tan ＋ i の計算）を、直線DIを延ばしてJ・Lから垂線を下ろし、高さの比（三角形の面積の比）で K ＝ J ＋ (L − J) × t の t を出す5ページ（別解の版の8〜12ページ目）に差し替えた版。1〜7ページ目は本文の1〜7ページ目、13〜15ページ目は本文の14〜16ページ目と同じ画像を使う。式を忘れても補助線1本で作り直せる。',
                  pages=[(8 + i, pg) for i, pg in enumerate(BETSUKAI)]),
    dentaku=dict(label='電卓版', title='電卓版：L点とK点を電卓（F-789SG）で出す', total=len(DENTAKU), steps=DK_STEPS,
                 checks=[('L計算', 'r2(v.real) + "," + r2(v.imag)', '492.10,491.31'), ('Xの実部', 'r2(v.real)', '506.23'), ('Yの実部', 'r2(v.real)', '492.18')],
                 note=f'電卓版は全{len(DENTAKU)}ページの単独で読む版。本文と同じ式（L点は比、K点は点と方向角・tan ＋ i）を、記述式の記事と同じ関数電卓（キヤノン F-789SG。複素数モード、角度は度）のキー・画面の式・表示で見せる。キーと画面の図は、Claude が式を計算し直して作った正確な図。',
                 pages=[(k, pg) for k, pg in enumerate(DENTAKU, 1)]),
    pages=PAGES,
)
