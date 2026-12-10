"""令和8年度 第21問（土地）全体像編「何がいつ起き、何の登記をするか」の学習まんがの台本。
原作：note-articles-Kijyutsu/R8/Q21/note_R8_dai21mon_tochi_kaiwa_kaisetsu.md の第1章（時系列・土地・注の仕分け）、
第4章（本件登記1は分合筆の1件、合筆の制限、C点を待たずに申請できる理由）、第8章の冒頭（本件登記2は3筆の分筆）。
土地・日付・設問・注の仕分け・税額は ../data/R8-Q21.json の facts（src/check.py が原作の本文と突き合わせる）。

はめ込み方式：日付・地番・面積・税額・条は全部、式の板（shiki.py）か図（kcommon.zu_svg）にして白い枠に貼る。
画像生成AIが描く吹き出し・絵の中の語には数字を入れない（「最初の登記」「あとの登記」と言う）。"""
import json
import os
from manga_kata import S, T
from koma import page, fig_b, board_b, talk_b, scene_b
import kpages as KP

ID = 'R8-Q21-Z'
_K = KP.make(ID)
n, board_page, fig_board_page, stop_page, title_page, summary_page = (
    _K.n, _K.board_page, _K.fig_board_page, _K.stop_page, _K.title_page, _K.summary_page)
FACTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'R8-Q21.json'), encoding='utf-8'))['facts']

KOU, OTSU, URU, SAN, MIGI = '#e8f4f0', '#fdf2e3', '#fbe3c4', '#fff3a8', '#dcebfb'
ALL = ['E', 'F', 'D', 'I', 'H', 'B', 'C', 'M', 'J', 'K', 'L']
UNK = {'C': 'unknown', 'K': 'unknown', 'L': 'unknown'}

# ---- 図（問題の座標のまま。区画と線だけ台本で決める） ----------------------------------
F_ZENTAI = dict(name=n('zentai'), kind='zu', points=ALL, kinds=UNK,
                polys=[dict(pts=['E', 'D', 'I', 'H', 'F'], fill=KOU, label='甲土地（2番19）', label_xy=[498.0, 481.0]),
                       dict(pts=['D', 'C', 'B', 'M', 'H', 'I'], fill=OTSU, label='乙土地（2番42）', label_xy=[506.0, 501.5])],
                lines=[dict(a='J', b='K', style='bold'), dict(a='K', b='L', style='bold'), dict(a='L', b='M', style='bold')],
                texts=[dict(xy=[495.0, 500.5], text='売る部分（東側）')])
F_TOUKI1 = dict(name=n('touki1'), kind='zu', points=ALL, kinds=UNK,
                polys=[dict(pts=['E', 'D', 'K', 'L', 'H', 'F'], fill=KOU, label='甲土地', label_xy=[493.0, 480.0]),
                       dict(pts=['D', 'C', 'B', 'M', 'H', 'L', 'K'], fill=OTSU, label='乙土地', label_xy=[498.0, 501.0]),
                       dict(pts=['I', 'K', 'L'], fill=SAN)],
                lines=[dict(a='K', b='L', style='bold')],
                texts=[dict(xy=[499.5, 487.0], text='移る三角形')])
F_TOUKI2 = dict(name=n('touki2'), kind='zu', points=[p for p in ALL if p != 'I'], kinds=UNK,
                polys=[dict(pts=['E', 'D', 'K', 'L', 'H', 'F'], fill='#f1f3f2', label='甲土地', label_xy=[498.0, 481.0]),
                       dict(pts=['B', 'C', 'J', 'K', 'L', 'M'], fill=URU, label='売る部分', label_xy=[498.0, 500.0]),
                       dict(pts=['D', 'J', 'K'], fill=MIGI), dict(pts=['H', 'L', 'M'], fill=MIGI)],
                lines=[dict(a='J', b='K', style='bold'), dict(a='K', b='L', style='bold'), dict(a='L', b='M', style='bold')],
                texts=[dict(xy=[513.6, 488.0], text='北の三角形'), dict(xy=[483.2, 489.4], text='南の三角形')])
F_ZU_8 = dict(name=n('zu_8gatsu'), kind='zu', points=['E', 'F', 'D', 'I', 'H', 'K', 'L'], kinds=UNK,
              polys=[dict(pts=['E', 'D', 'I', 'H', 'F'], fill=KOU, label='描くのは甲土地だけ', label_xy=[497.0, 482.5]), dict(pts=['I', 'K', 'L'], fill=SAN)],
              lines=[dict(a='K', b='L', style='bold')])


def jikei_rows(lo, hi):
    return [list(r) for r in FACTS['jikei'][lo:hi]]


PAGES = [
    title_page('全体を整理する', '電卓の前に、何がいつ起きたか', 'すぐ座標を計算します！', '先に並べるものがあるわ'),
    page('図で見る：甲土地と乙土地', '北を上にして座標どおりに描き直すと、く字の筆界と、売る部分の形が見える。', [
        fig_b(F_ZENTAI, '北を上にして座標どおりに'),
        scene_b('The teacher points up at the figure with one wing; the student leans in, eyes wide.', 'student left, teacher right',
                [(T, '西が甲土地、東が乙土地'), (S, '間の筆界が「く」の字！')]),
        talk_b([(S, '売るのは、太い線より東ですね'), (T, 'とがった先を切り落とす線よ')], 'The student traces the bold line in the air; the teacher nods.')]),
    board_page('土地の登記記録', '本件の2筆を、地番・地目・地積・使い方で押さえる。乙土地の家庭菜園は、あとの合筆の制限で効く。',
               'b_tochi', [('head', '佐藤佑介が持つ2筆'), *FACTS['tochi'][:2], ('note', FACTS['tochi'][2]),
                           ('hl', 'どちらも登記記録は宅地')],
               [(S, '乙土地は家庭菜園なんですね'), (T, '登記記録の地目も見ておくの')], narration='本件の二筆'),
    board_page('時系列①：相続から表題登記まで', '持分の取得と住所の変更が、あとの申請書（記号欄・申請人の住所）につながることを予告する。',
               'b_jikei1', [('table', ['日付', 'できごと'], jikei_rows(0, 6), False)],
               [(S, '持分を二回で取ったんですね'), (T, '申請書の記号欄で効くわよ')], narration='相続から表題登記まで'),
    board_page('時系列②：売買から二つの登記まで', '売買契約のあとに登記が2回あり、その間にC点の筆界が決まることを見せる。',
               'b_jikei2', [('table', ['日付', 'できごと'], jikei_rows(6, 10), False)],
               [(S, '登記が二回もある！'), (T, '間にC点の話が挟まるのよ')], narration='売買から二つの登記まで'),
    board_page('設問との対応', '問1〜問5が、1本の時系列のどこに当たるかを先に決める。',
               'b_toi', [('table', ['設問', '中身'], [list(r) for r in FACTS['toi']], False),
                         ('note', '問1は知識。問2・問3は最初の登記、問4・問5はあとの登記')],
               [(S, '問二と問三は最初の登記！'), (T, 'そう。並べれば迷わないの')], narration='設問と時系列をつなぐ'),
    board_page('座標の一覧を眺める', '座標が同じ点の組から、真東向きの線と、点がどの線の上にあるかを読む。',
               'b_zahyou', [('head', 'X座標が同じ点の組'), 'D・J：X ＝ 510.78', 'B・H・F・M：X ＝ 486.05',
                            ('note', 'X が同じ ＝ 真東に並ぶ線'), ('blue', '調査図素図の注2：H・M は B と F の直線上'),
                            ('blue', '調査図素図の注3：J は C と D の直線上')],
               [(S, '同じ数の点は一直線！'), (T, '描き直す前のいい手がかりよ')], narration='数が同じ点を探す'),
    page('注の仕分け', '番号がかぶる2系統の注を、言い分けて仕分ける。', [
        board_b(n('b_chuu1'), [('head', '問題文の注'), ('table', ['仕分け', '注'], [list(r) for r in FACTS['chuu_mondai']], False)]),
        board_b(n('b_chuu2'), [('head', '調査図素図の注（点の条件）'), ('table', ['注', '条件'], [list(r) for r in FACTS['chuu_chousazu']], False)]),
        talk_b([(S, '番号がかぶってる！'), (T, 'どっちの注か、必ず言うの')], 'The student sorts two stacks of note cards; the teacher points at each stack.')]),
    stop_page('最初の登記は何件？', '分筆と合筆の二件です！', 'b_tsumazuki_ken',
              [('head', '登録免許税が最も少なくなる方法で'), ('red', FACTS['zeigaku'][0]), ('blue', FACTS['zeigaku'][1]),
               ('note', '不動産登記規則第35条第1号：一の申請情報で'), ('hl', '登記の目的 ＝ 土地分合筆登記　金2,000円')],
              '税が一番少ないのは？', '分合筆の一件です！'),
    fig_board_page('最初の登記：三角形を乙土地へ', '甲土地の三角形を切り離して乙土地と一筆にまとめる。三角形は地番をもらわないまま移る。',
                   F_TOUKI1, '三角形が甲土地から乙土地へ',
                   'b_touki1', [('head', '最初の登記（令和8年8月20日）'), '甲土地から三角形 I・K・L を切り離し、乙土地へ',
                                ('hl', '三角形は地番をもらわないまま乙土地に入る')],
                   [(S, '分けて、すぐ合わせる！'), (T, 'だから一件で済むのよ')]),
    stop_page('家庭菜園は畑？', '畑だから合筆できません！', 'b_tsumazuki_chimoku',
              [('head', '不動産登記法第41条（合筆の制限）'), ('red', '乙土地は畑 → 地目が違う（第2号）、ではない'),
               ('blue', '自宅の庭続きの家庭菜園は宅地（準則第68条第3号）'),
               ('table', ['号', '甲土地・乙土地'], [['第1号 接続', '接している'], ['第2号 地目・地番区域', '宅地・宅地、A町二丁目'],
                                                  ['第3号・第4号 名義人・持分', '佐藤佑介だけ'], ['第5号 所有権の登記', 'どちらもある'], ['第6号 ほかの権利', '乙区は登記事項なし']], False)],
              '畑として耕すと書いてある？', '書いてません。庭続きです'),
    page('なぜC点を待たずに申請できた？', '分合筆の地積測量図は分筆される甲土地だけを描くので、まだ決まっていないC点が要らないことを見せる。', [
        fig_b(F_ZU_8, '最初の登記の地積測量図は甲土地だけ'),
        board_b(n('b_c_matanai'), [('head', '地積測量図に描く範囲'), '最初の登記（分合筆）：分筆される甲土地だけ（不動産登記規則第78条）',
                                   'あとの登記（乙土地の分筆）：乙土地の全体 → C点が要る',
                                   'C点の筆界が一致：令和8年10月19日', ('hl', 'C点を待たずに最初の登記を申請できた')]),
        talk_b([(S, 'C点はあとの登記で要る！'), (T, 'だから先に申請できたの')], 'The student compares the two figures; the teacher nods.')]),
    stop_page('あとの登記は何筆？', '東と西の二筆に分けます！', 'b_tsumazuki_hissuu',
              [('head', '太い線の西に残るもの'), '北の三角形 D・J・K　と　南の三角形 H・L・M', ('red', '二つまとめて1筆、ではない'),
               ('blue', '間の K・L は甲土地との筆界。二つは離れている'), ('hl', '売る部分＋三角形2つ ＝ 3筆の分筆')],
              '二つの三角形、つながってる？', '離れてる……三筆だ！'),
    fig_board_page('あとの登記：三角形は別々の筆', '離れた2つの三角形は1筆にできず、売る部分と合わせて3筆に分ける。地番の付け方は図面編で扱う。',
                   F_TOUKI2, '売る部分と、離れた三角形二つ',
                   'b_touki2', [('head', 'あとの登記（令和8年11月5日）'), '登記の目的：土地分筆登記', FACTS['zeigaku'][2],
                                ('note', '新しい地番は問題文の注7。図面編で')],
                   [(S, '三角形は別々のまま残る'), (T, '離れた土地は一筆にできないわ')]),
    summary_page('matome', '全体像のポイント', ['電卓の前に、時系列と設問を並べる', '注は「問題文の注」「調査図素図の注」と言い分ける',
                                    '最初の登記は分合筆の1件（金2,000円）', '家庭菜園も庭続きなら宅地。合筆できる',
                                    'C点が要るのは、あとの登記だけ', ('hl', 'あとの登記は、離れた三角形2つで3筆')],
                 '並べてから解けば迷わない！', '次は計算編。K点よ'),
]

MANGA = dict(
    id=ID, problem='R8-Q21', dir='R8/Q21', base='r8-q21-zentai-manga', nendo='R8', toi=21, hen='全体像編　何がいつ起き、何の登記をするか',
    gensaku='`note-articles-Kijyutsu/R8/Q21/note_R8_dai21mon_tochi_kaiwa_kaisetsu.md` の第1章・第4章・第8章の冒頭',
    intro='令和8年度の第21問を、電卓をたたく前の整理から漫画で追います。2筆の土地と1本の時系列、問1〜問5の対応、2系統の注の仕分けを先に済ませると、8月の本件登記1が分合筆の1件になること、乙土地の家庭菜園が合筆のじゃまをしないこと、C点の筆界が決まる前に申請できた理由、11月の本件登記2が3筆の分筆になることが見えてきます。',
    header=('記述式　漫画で解説', '令和8年度 第21問 全体像', '何がいつ、何の登記か'),
    header_scene='a land survey map with two neighboring lots and a bent boundary, a timeline of dated sticky notes, and a calculator set aside on a desk',
    answers=['本件登記1の登記の目的（問3）', '本件登記1の登録免許税（問3）'],
    steps=['電卓の前に、土地（甲土地2番19・乙土地2番42）と時系列（7月14日の売買契約、8月20日の本件登記1、10月19日のC点の筆界の一致、11月5日の本件登記2）を並べ、問1〜問5を時系列に当てはめる。',
           '注は「問題文の注1〜8」と「調査図素図の注1〜5」の2系統。番号がかぶるので言い分ける。',
           '本件登記1は、甲土地の三角形I・K・Lを分筆して乙土地に合筆する分合筆の1件（不動産登記規則第35条第1号）。登録免許税は分合筆後の2筆で金2,000円。',
           '乙土地の家庭菜園は自宅の庭続きで宅地（準則第68条第3号）。合筆の制限（不動産登記法第41条）に当たらない。',
           '分合筆の地積測量図は分筆される甲土地だけを描く（不動産登記規則第78条）ので、C点の筆界が決まる前の8月に申請できた。',
           '本件登記2は、J・K・L・Mの線の西に残る離れた2つの三角形を別々の筆にする3筆の分筆（土地分筆登記、3,000円）。'],
    refs=[],
    pages=PAGES,
)
