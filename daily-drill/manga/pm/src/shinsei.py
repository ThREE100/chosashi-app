"""毎日ドリル（夜）の申請書の回（shinsei2）と、座標から面積を出すページの組み立て部品。
台本（src/dayNNN.py）は、問題データ（evening/problems/PM-NN.json）の form の答え・根拠をここで読み、
欄ごとのページ・表の行のページ・座標法のページ・電卓版・別解を作る。台本に書くのは、生徒と先生の短い会話・つまずき・まとめだけ。
答え・座標・面積は問題データから入れる（手で写さない）。途中の数は calc に入れて calc.py が計算し直す。"""
import math
from manga_kata import S, T, tobira, tsumazuki, matome
from common import problem, points
import dentaku as DK
import figs as FG

FIG_W = 944
LAW_SHORT = {'不動産登記法': '法', '不動産登記令': '令', '不動産登記令別表': '令別表', '不動産登記規則': '規則',
             '不動産登記事務取扱手続準則': '準則', '登録免許税法': '登録免許税法', '民法': '民法', '建物の区分所有等に関する法律': '区分所有法'}


def _num(v, d=2):
    return f'{v:.{d}f}'.replace('-', '−')


def basis_line(it, n=2):
    """根拠の条文を短く（ナレーション用、28字まで）"""
    out = []
    for b in it.get('basis', []):
        law = LAW_SHORT.get(b['law'], b['law'])
        art = b['article'] + ('の項' if b['law'] == '不動産登記令別表' else '')
        w = law + art if law.endswith('別表') or law == '登録免許税法' else law + art
        if w not in out:
            out.append(w)
    s = '根拠：' + '・'.join(out[:n])
    return s if len(s) <= 28 else s[:27] + '…'


def item(P, iid):
    return next(it for it in P['form']['items'] if it['id'] == iid)


def split_answer(a):
    return [x for part in a.split('\n') for x in part.split('、') if x]


def field_page(P, iid, s, t, title=None, narr=None, extra=None, art=None):
    """欄1つのページ：上にホワイトボード（欄の名前と答え）、下に会話。"""
    it = item(P, iid)
    words = [f'【{it["label"]}】'] + split_answer(it['answer']) + (extra or [])
    return dict(caption=title or f'{it["label"]}', aim=f'「{it["label"]}」の欄に何を書くかと、その理由をつかむ。',
                layout='Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.',
                panels=[dict(size='large, top 65 percent', art=art or 'A clean whiteboard: the field name in a small gray box at the top, then the answer in large dark navy letters, one item per line; the answer lines are highlighted in yellow.',
                             narration=narr or basis_line(it), words=words),
                        dict(size='wide, bottom', art='The student asks with her pencil raised; the teacher answers with one wing pointing at the board.',
                             chars='student left, teacher right', talk=[(S, s), (T, t)])])


def copy_page(P, ids, s, t, title='書き写す欄'):
    """問題文のとおり書き写す欄（申請日・代理人など）をまとめて1ページ。"""
    words = []
    for iid in ids:
        it = item(P, iid)
        words += [f'【{it["label"]}】'] + split_answer(it['answer'])
    return dict(caption=title, aim='問題文に書いてあるとおりに写す欄をまとめて確かめる。',
                layout='Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.',
                panels=[dict(size='large, top 65 percent', art='A clean whiteboard with two short blocks, each with a small gray field-name box and the text in dark navy.',
                             narration='問題文のとおりに写す', words=words),
                        dict(size='wide, bottom', art='The student copies carefully from the question sheet; the teacher nods.',
                             chars='student left, teacher right', talk=[(S, s), (T, t)])])


def table_fig(P, tid, name, hl_rows=(), y=110, extra=(), blank_after=True):
    spec = dict(name=name, kind='form', items=[tid, *extra], hl=[[t, r] for t in [tid, *extra] for r in hl_rows], blank_after=blank_after)
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=y, w=FIG_W)
    return spec


def row_words(P, tid, rname):
    it = item(P, tid)
    r = next(x for x in it['rows'] if x['name'] == rname)
    cols = it['cols'][1:] if it['cols'][0] == '' else it['cols']
    out = []
    for c, v in zip(cols, r['cells']):
        if v:
            out.append(f'{c}：' + v.replace('\n', '　'))
    return out


def table_page(P, tid, rows, s, t, figname, title=None, narr=None, show_words=True, note_words=None, extra=()):
    """表の行のページ：上に表の図（その行を黄色に）、中にその行の中身、下に会話。rows：行の名前のリスト。
    extra：1行だけの小さい表を、同じ図にもう1つ並べるときの表のid（図が低すぎないように）。"""
    it = item(P, tid)
    f = table_fig(P, tid, figname, rows, extra=extra)
    words = []
    if show_words:
        for rn in rows:
            words += ([f'【{rn}の行】'] if rn else []) + row_words(P, tid, rn)
        for x in extra:
            words += [f'【{item(P, x)["label"]}】'] + row_words(P, x, item(P, x)['rows'][0]['name'])
    words += note_words or []
    big = f['rect'][3] > 560
    panels = [dict(size='large, top', art='A clean panel with only the attached exact figure (a part of the application form) in it.',
                   narration=narr or basis_line(it), fig=f)]
    if words:
        panels.append(dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the values are highlighted in yellow.', words=words))
    panels.append(dict(size='short strip, bottom', art='The student points at the highlighted row; the teacher explains.', chars='student left, teacher right',
                       talk=[(S, s), (T, t)]))
    lay = ('Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.'
           if words else 'Two panels: one large panel on top holding an exact figure, and a short strip at the bottom.')
    if big and words:
        lay = 'Three panels: one large panel on top holding an exact figure, a narrow whiteboard panel in the middle, and a short strip at the bottom.'
    return dict(caption=title or f'{it["label"]}', aim=f'「{it["label"]}」の表の行ごとの書き方をつかむ。', layout=lay, panels=panels)


def kansei_page(P, name, s, t, title='答えの完成形'):
    spec = dict(name=name, kind='form')
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    if spec['rect'][3] > 1150:
        w = round(FIG_W * 1150 / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=110, w=w)
    return dict(caption=title, aim='記入を終えた申請書の全体を、正確な図で見直す。',
                layout='Two panels: one very large panel holding an exact figure filling most of the page, and a short strip at the bottom.',
                panels=[dict(size='very large, top', art='A clean panel with only the attached exact figure (the completed application form) in it.',
                             narration='記入し終えた申請書', fig=spec),
                        dict(size='short strip, bottom', art='The student holds up her finished sheet; the teacher gives a small nod.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def draw_page(P, name, s, t, part=0, title='答えの完成形：作図', narr='縮尺どおりに描いた完成形'):
    """作図の回の模範の作図（ドリルの解答と同じ図。part：建物図面＝0、各階平面図＝1）"""
    spec = dict(name=name, kind='draw', part=part)
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    if spec['rect'][3] > 1150:
        w = round(FIG_W * 1150 / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=110, w=w)
    return dict(caption=title, aim='書くものをすべて書き込んだ完成形を、正確な図で見直す。',
                layout='Two panels: one very large panel holding an exact figure filling most of the page, and a short strip at the bottom.',
                panels=[dict(size='very large, top', art='A clean panel with only the attached exact figure (the completed drawing on the answer sheet) in it.',
                             narration=narr, fig=spec),
                        dict(size='short strip, bottom', art='The student holds a ruler and a pencil proudly; the teacher gives a small nod.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def genzu_page(P, name, narr, talk, words=None):
    spec = dict(name=name, kind='genzu')
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    if spec['rect'][3] > 900:
        w = round(FIG_W * 900 / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=110, w=w)
    panels = [dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration=narr, fig=spec)]
    if words:
        panels.append(dict(size='wide, middle', art='A whiteboard listing the facts in short lines in dark navy; key words highlighted in yellow.', words=words))
    panels.append(dict(size='wide, bottom', art='The teacher points up at the figure with one wing; the student leans in.', chars='student left, teacher right', talk=talk))
    return dict(caption='図で見る：問題の土地・建物', aim='問題の図（正確な図）で、何がどこにあるかをつかむ。',
                layout='Three panels: one large panel on top holding an exact figure, a wide panel in the middle, and a wide panel at the bottom.' if words
                else 'Two panels: one large panel on top holding an exact figure, and a wide panel at the bottom.', panels=panels)


def fig_board_page(P, name, caption, aim, narr, words, talk, max_h=560):
    """問題の図（genzu と同じ図）を上に置いて、ボードで計算を見せるページ（床面積の掛け算など、図の寸法を使う計算）。監査 2026-11-30。"""
    spec = dict(name=name, kind='genzu')
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    if spec['rect'][3] > max_h:
        w = round(FIG_W * max_h / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=110, w=w)
    return dict(caption=caption, aim=aim,
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration=narr, fig=spec),
                        dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the result is highlighted in yellow.', words=words),
                        dict(size='short strip, bottom', art='The student points at the figure; the teacher nods.', chars='student left, teacher right', talk=talk)])


def plan_board_page(P, name, plan, caption, aim, narr, words, talk, max_h=520):
    """問題データに図がない回で、寸法どおりの間取りの図（figs.plan_svg）を上に置き、ボードで計算を見せるページ（監査 2026-11-30 第17日）。"""
    spec = dict(name=name, kind='plan', plan=plan)
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    if spec['rect'][3] > max_h:
        w = round(FIG_W * max_h / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=110, w=w)
    return dict(caption=caption, aim=aim,
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure in it.', narration=narr, fig=spec),
                        dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the result is highlighted in yellow.', words=words),
                        dict(size='short strip, bottom', art='The student points at the figure; the teacher nods.', chars='student left, teacher right', talk=talk)])


def board_page(caption, aim, narr, words, talk, art='A clean whiteboard with short lines in dark navy; the key words are highlighted in yellow.'):
    """ホワイトボード1枚と会話のページ（事実の整理・時系列など）"""
    return dict(caption=caption, aim=aim,
                layout='Two panels: one large whiteboard panel filling the top 65 percent, and one wide panel at the bottom.',
                panels=[dict(size='large, top 65 percent', art=art, narration=narr, words=words),
                        dict(size='wide, bottom', art='The student nods while taking notes; the teacher raises one wing.', chars='student left, teacher right', talk=talk)])


# ---------- 座標から面積（本文：座標法、別解：対角線のたすき掛け、電卓版：F-789SG） ----------

def floor2(v):
    return math.floor(v * 100 + 1e-9) / 100


def area_info(P, pts):
    z = points(P)
    zs = [complex(*z[n]) for n in pts]
    a2 = sum((zs[k].conjugate() * zs[(k + 1) % len(zs)]).imag for k in range(len(zs)))
    return a2, abs(a2) / 2


def area_calc(P, pts, rule='floor2'):
    """座標法のページに出す数を calc に入れる（式, 文字）"""
    a2, a = area_info(P, pts)
    args = ', '.join(pts)
    out = [(f'area2({args})', _num(a2, 4)), (f'abs(area2({args})) / 2', _num(a, 4))]
    return out


def zahyou_page(P, pts, figname, label, s, t, narr=None, rule='floor2'):
    """本文：座標法の表（図）で、1つの区画の地積を出す。"""
    a2, a = area_info(P, pts)
    fin = floor2(a) if rule == 'floor2' else math.floor(a + 1e-9)
    spec = dict(name=figname, kind='zahyou', pts=list(pts), title=f'{label}：{"→".join(pts)}→{pts[0]}', rule=rule)
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=110, w=FIG_W)
    words = [f'倍面積 {_num(a2, 4)}', f'÷ 2 ＝ {_num(a, 4)}', f'{label} ＝ ' + (f'{fin:.2f}' if rule == 'floor2' else f'{fin}') + ' ㎡']
    return dict(caption=f'座標法：{label}の地積', aim=f'{label}の地積を、座標法の表（次の点のY − 前の点のY を X に掛けて合計）で出し、端数を処理する。',
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure (a calculation table) in it.',
                             narration=narr or '点を順に回って、X ×（次のY − 前のY）', fig=spec),
                        dict(size='wide, middle', art='A whiteboard with three short lines in dark navy; the last line is highlighted in yellow.', words=words),
                        dict(size='short strip, bottom', art='The student checks the table with her finger; the teacher nods.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def quad_fig(P, name, polys, arrows=(), order=None, y=110, max_h=560, label_pos=None, unknown=()):
    """区画と矢印の正確な図（figs.quad_svg）。高さが max_h を超えるときは横幅を縮めて中央に置く。"""
    spec = dict(name=name, kind='quad', polys=[dict(pts=list(p_), label=l_) for l_, p_ in polys], arrows=list(arrows), order=order,
                label_pos=label_pos or {}, unknown=list(unknown))
    spec['rect'] = FG.fig_rect(P, spec, x=40, y=y, w=FIG_W)
    if spec['rect'][3] > max_h:
        w = round(FIG_W * max_h / spec['rect'][3])
        spec['rect'] = FG.fig_rect(P, spec, x=(1024 - w) // 2, y=y, w=w)
    return spec


def diag_arrows(pts):
    A, B, C, D = pts
    return [dict(a=A, b=C, color='#2f6fd6', text='u'), dict(a=B, b=D, color='#2e9a4e', text='v', side=-1)]


def zahyou_intro_page(P, areas, figname, s, t, rule='floor2'):
    """座標法の全体像（表の前に置く）：回る順番の図と、表の4つの段。監査 2026-11-30（第1日の「全体像」「回る順番」の知見）。"""
    lab, pts = areas[0]
    f = quad_fig(P, figname, areas, order=list(pts))
    words = [f'① 点を順に回る：{"→".join(pts)}→{pts[0]}', '② 次のY − 前のY（合計0で検算）', '③ X に掛けて足す ＝ 倍面積',
             '④ ÷ 2 して' + ('小数第2位未満を切り捨て' if rule == 'floor2' else '1㎡未満を切り捨て')]
    return dict(caption='座標法の全体像', aim='表の計算に入る前に、回る順番と4つの段（Yの差→Xに掛けて合計→÷2→切り捨て）を図で見通す。',
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure (the parcels, with red arrowheads showing the order to go around) in it.',
                             narration=f'{lab}を赤い矢じりの順に1周', fig=f),
                        dict(size='wide, middle', art='A whiteboard with four short numbered lines in dark navy; the first line is highlighted in yellow.', words=words),
                        dict(size='short strip, bottom', art='The student traces the arrows with her finger; the teacher nods.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def diag_intro_page(P, areas, figname, s, t, rule='floor2'):
    """別解の全体像（座標法の全体像のページと差し替える）：対角線2本の矢印 u・v の図と、4つの段。"""
    lab, pts = areas[0]
    f = quad_fig(P, figname, areas, arrows=diag_arrows(pts))
    A, B, C, D = pts
    words = [f'① 向かい合う点を結ぶ：{A}と{C}、{B}と{D}', f'② 矢印にする：u ＝ {C} − {A}、v ＝ {D} − {B}', '③ u の X × v の Y − u の Y × v の X ＝ 倍面積',
             '④ ÷ 2 して' + ('小数第2位未満を切り捨て' if rule == 'floor2' else '1㎡未満を切り捨て')]
    return dict(caption='別解の全体像：対角線のたすき掛け', aim='四角形の面積を、対角線2本の矢印（u・v）のたすき掛けで出す道すじを、図で見通す。',
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure (the parcels, with a blue arrow u and a green arrow v on the diagonals) in it.',
                             narration=f'{lab}の対角線を青と緑の矢印に', fig=f),
                        dict(size='wide, middle', art='A whiteboard with four short numbered lines in dark navy; u is written in blue and v in green.', words=words),
                        dict(size='short strip, bottom', art='The student traces the two arrows; the teacher nods.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def diag_page(P, pts, label, s, t, rule='floor2', figname=None):
    """別解：四角形の対角線2本のたすき掛け（Conjg(対角線1) × 対角線2 の i の係数）÷ 2"""
    z = points(P)
    a, b, c, d = [complex(*z[n]) for n in pts]
    u, v = c - a, d - b
    cr = u.real * v.imag - u.imag * v.real
    ar = abs(cr) / 2
    fin = floor2(ar) if rule == 'floor2' else math.floor(ar + 1e-9)
    A, B, C, D = pts
    words = [f'u ＝ {C} − {A} ＝ {_cx(u)}', f'v ＝ {D} − {B} ＝ {_cx(v)}',
             f'{_num(u.real)} × {_paren(v.imag)} − {_paren(u.imag)} × {_paren(v.real)}', f'＝ {_num(cr, 4)}',
             f'÷ 2 → {label} ' + (f'{fin:.2f}' if rule == 'floor2' else f'{fin}') + ' ㎡']
    f = quad_fig(P, figname or f'{P["id"]}_diag_{"".join(pts)}', [(label, pts)], arrows=diag_arrows(pts), max_h=500)
    return dict(caption=f'別解：{label}を対角線で出す', aim='四角形の面積を、対角線2本の矢印のたすき掛け（平行四辺形の面積）の半分で出す。座標法と同じ数になることを確かめる。',
                layout='Three panels: one large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                panels=[dict(size='large, top', art='A clean panel with only the attached exact figure (the parcel with its two diagonals as a blue arrow u and a green arrow v) in it.',
                             narration='四角形は、対角線2本のたすき掛け÷2', fig=f),
                        dict(size='wide, middle', art='A whiteboard with the calculation lines in dark navy; u is written in blue, v in green, and the last line is highlighted in yellow.', words=words),
                        dict(size='short strip, bottom', art='The student compares with the table answer; the teacher nods.', chars='student left, teacher right',
                             talk=[(S, s), (T, t)])])


def diag_calc(P, pts):
    A, B, C, D = pts
    return [(f'{C} - {A}', _cx(points_c(P)[C] - points_c(P)[A])), (f'{D} - {B}', _cx(points_c(P)[D] - points_c(P)[B])),
            (f'cross({C} - {A}, {D} - {B})', _num(cross_of(P, pts), 4)), (f'abs(cross({C} - {A}, {D} - {B})) / 2', _num(abs(cross_of(P, pts)) / 2, 4))]


def points_c(P):
    return {k: complex(*v) for k, v in points(P).items()}


def cross_of(P, pts):
    z = points_c(P)
    u, v = z[pts[2]] - z[pts[0]], z[pts[3]] - z[pts[1]]
    return u.real * v.imag - u.imag * v.real


def _cx(z):
    re_, im = _num(z.real), z.imag
    return f'{re_} {"＋" if im >= 0 else "−"} {abs(im):.2f}i'


def _paren(v):
    return f'({_num(v)})' if v < 0 else _num(v)


# ---------- 電卓版（F-789SG） ----------
MEM = ['A', 'B', 'C', 'D', 'E', 'F', 'X', 'Y']


def dk_mem_steps(P, names):
    """点を記憶する手順。名前→記憶の文字の対応も返す。"""
    z = points(P)
    steps, m = [], {}
    for k, n in enumerate(names):
        x, y = z[n]
        m[n] = MEM[k]
        steps.append(dict(title=f'記憶{n}', toks=[_t(x), '+', _t(y), 'i'], sto=MEM[k], point=n))
    if len(names) > len(MEM):
        raise ValueError('記憶の文字が足りない')
    return steps, m


def _t(v):
    s_ = f'{v:.2f}'.rstrip('0').rstrip('.')
    return s_


def dk_area_step(m, pts, title):
    A, B, C, D = [m[n] for n in pts]
    return dict(title=title, toks=['conj', C, '-', A, ')', '*', '(', D, '-', B, ')'])


def dk_fig(name, steps_run, titles, y=110, screen=True):
    rows = [dict(keys=r['keys'], screen=r['screen'], display=r['display']) if screen else dict(keys=r['keys'])
            for r in steps_run if r['title'] in titles]
    return dict(name=name, kind='keys', steps=list(titles), screen=screen, rows=rows, rect=DK.keys_rect(rows, y=y))


def dk_page(caption, aim, narr, fig, words, talk, top_fig=True):
    panels = [dict(size='large, top', art='A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.',
                   narration=narr, fig=fig)]
    if words:
        panels.append(dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the key value is highlighted in yellow.', words=words))
    panels.append(dict(size='short strip, bottom', art='The student presses keys on a calculator; the teacher watches and nods.', chars='student left, teacher right', talk=talk))
    return dict(caption=caption, aim=aim,
                layout='Three panels: a large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.' if words
                else 'Two panels: a large panel on top holding an exact figure, and a short strip at the bottom.', panels=panels)


def dk_area_pages(P, prefix, areas, intro_talk, end_talk, title='電卓版：座標から地積を出す（F-789SG）', order=None):
    """areas：[(ラベル, 点の名前4つ)]。点を記憶 → 区画ごとに Conjg(対角線) × 対角線 → i の係数 ÷ 2。
    order：点を記憶する順（例 'ABCDEF' なら点Aを記憶A…と同じ文字にそろう）。省くと区画に出てくる順。
    返り値：(pages, steps, checks, calc)。checks＝[(手順の名前, 式, 答え)]（照合スクリプトが確かめる）。"""
    names = list(order or [])
    for _, pts in areas:
        for n in pts:
            if n not in names:
                names.append(n)
    if order is None and all(n in MEM[:6] for n in names):
        names = sorted(names)          # 点Aを記憶A…と同じ文字にそろえる（監査 2026-11-30：取り違えを防ぐ）
    mem, m = dk_mem_steps(P, names)
    same = all(m[n] == n for n in names)
    if any('同じ' in x[1] for x in intro_talk) and not same:
        raise ValueError('記憶の文字が点の名前と違うのに、会話が「同じ」と言っている')
    steps = list(mem)
    for lab, pts in areas:
        steps.append(dk_area_step(m, pts, f'倍面積{lab}'))
    run, _ = DK.run(steps, {})
    pages = []
    pages.append(dict(caption='電卓版①：モードと点の記憶', aim='複素数モードにして、点の座標を X ＋ Yi の形で記憶する。',
                      layout='Three panels: a large panel on top holding an exact figure, a wide whiteboard panel in the middle, and a short strip at the bottom.',
                      panels=[dict(size='large, top', art='A clean panel with only the attached exact figure (calculator keys) in it.',
                                   narration='点は X ＋ Yi。[SHIFT] [STO] で記憶',
                                   fig=dk_fig(f'{prefix}_dk_kioku', run, [s['title'] for s in mem], screen=False)),
                              dict(size='wide, middle', art='A whiteboard with short lines in dark navy; the mode line is highlighted in yellow.',
                                   words=['[MODE] [2]：複素数モード'] + [f'点{n} → 記憶{m[n]}' for n in names]),
                              dict(size='short strip, bottom', art='The student types carefully; the teacher watches.', chars='student left, teacher right',
                                   talk=intro_talk)]))
    checks, calc = [], []
    for k, (lab, pts) in enumerate(areas):
        r = next(x for x in run if x['title'] == f'倍面積{lab}')
        a2 = abs(r['value'].imag)
        ans = floor2(a2 / 2)
        A, B, C, D = pts
        qf = quad_fig(P, f'{prefix}_dk_diag_{k + 1}', [(lab, pts)], arrows=diag_arrows(pts), max_h=400)
        kf = dk_fig(f'{prefix}_dk_{k + 1}', run, [f'倍面積{lab}'], y=qf['rect'][1] + qf['rect'][3] + 24)
        talk = ([(S, '実数の部分は使わない？'), (T, 'そう。i の係数だけを見るの')] if k == 0 else
                [(S, f'記憶の文字で打つんですね'), (T, f'u は {C} − {A}、記憶{m[C]}と記憶{m[A]}よ')] if m[C] != C else
                [(S, '対角線は向かい合う点どうし？'), (T, f'そう。{A}と{C}、{B}と{D}よ')])
        pages.append(dict(caption=f'電卓版{"②③④⑤⑥"[k]}：{lab}の倍面積', aim=f'{lab}の倍面積を、対角線2本の Conjg の積の i の係数で出し、2で割って地積にする。',
                          layout='Four panels: a panel on top holding an exact figure of the parcel, a panel holding an exact figure of the calculator keys, a wide whiteboard panel, and a short strip at the bottom.',
                          panels=[dict(size='top', art='A clean panel with only the attached exact figure (the parcel with a blue arrow u and a green arrow v on its diagonals) in it.',
                                       narration=f'u ＝ {C} − {A}、v ＝ {D} − {B}', fig=qf),
                                  dict(size='middle', art='A clean panel with only the attached exact figure (calculator keys and the calculator screen) in it.', fig=kf),
                                  dict(size='wide, lower middle', art='A whiteboard with short lines in dark navy; the key value is highlighted in yellow.',
                                       words=[f'i の係数 {_num(r["value"].imag, 4)}', f'÷ 2 ＝ {_num(a2 / 2, 4)}', f'{lab} {ans:.2f} ㎡（切り捨て）']),
                                  dict(size='short strip, bottom', art='The student presses keys on a calculator; the teacher watches and nods.', chars='student left, teacher right', talk=talk)]))
        checks.append((f'倍面積{lab}', 'floor2(abs(v.imag) / 2)', f'{ans:.2f}'))
        calc += [(f'cross({C} - {A}, {D} - {B})', _num(r['value'].imag, 4)), (f'abs(cross({C} - {A}, {D} - {B})) / 2', _num(a2 / 2, 4))]
    pages.append(matome('電卓で地積を出す順', ['[MODE] [2] で複素数モード', '点を X ＋ Yi で A〜F に記憶', 'Conjg(対角線) × 対角線', 'i の係数 ÷ 2、端数は切り捨て'],
                        end_talk[0], end_talk[1]))
    return pages, steps, checks, calc
