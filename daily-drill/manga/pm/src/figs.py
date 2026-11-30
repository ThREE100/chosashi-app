"""毎日ドリル（夜）の学習まんがに差し込む図を、問題データ（evening/problems/PM-NN.json の fig）から正確に作る。
図は daily-drill/figure.py の svg_generic（ドリルの問題・解答ページと同じ作図）で描き、SVG と PNG の両方を fig/ に保存する。
命名：fig/<問題ID>_<種類>.svg / .png（例 PM-01_mondai）。PNG は漫画の枠の2倍の大きさ（枠 944×661 なら 1888×1322）。
使い方：python3 daily-drill/manga/pm/src/figs.py [日 ...]（台本の fig を全部作る。Chromium で SVG を PNG に書き出す）"""
import json
import os
import sys
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import DD, FIG, problem, scripts  # noqa: E402
from dentaku import KEY_W, _key_rows, keys_height  # noqa: E402
sys.path.insert(0, DD)
import figure  # noqa: E402
import draw_forms  # noqa: E402,F401

VH = 700   # 図の縦（viewBox 1000×700）。枠は 944×661（同じ縦横比）


def _coord_labels(fig, pts_xy, pos):
    """答えの点に座標（X, Y）を書き足す（svg_generic と同じ縮尺を作り直して位置を出す）。pts_xy: {名: (値X, 値Y) の文字列}。
    pos: {名: (dx, dy)}（台本の coord_pos。dx が負なら右寄せ）。ラベルが重ならない位置を台本で決め、画像を目で確かめる。"""
    P = {k: tuple(v['xy']) for k, v in fig['points'].items()}
    extra = [tuple(t['xy']) for t in fig.get('texts', [])]
    if 'road' in fig:
        extra += [tuple(fig['road']['a']), tuple(fig['road']['b'])]
    h0 = figure.H
    figure.H = VH
    try:
        f = figure.Fig(list(P.values()) + extra)
        out = []
        for nm, (x, y) in pts_xy.items():
            px, py = f.xy(P[nm])
            dx, dy = pos.get(nm, (16, 42))
            out.append(f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" font-size="28" fill="{figure.ACC}" font-weight="700" '
                       f'text-anchor="{"end" if dx < 0 else "start"}" stroke="#fff" stroke-width="7" paint-order="stroke" '
                       f'stroke-linejoin="round">{E(f"（{x}, {y}）")}</text>')
        return ''.join(out)
    finally:
        figure.H = h0


def make_svg(spec, P):
    """spec: 台本の fig（name, kind, rect, …）。kind：mondai＝問題の図、kotae＝答えの図（座標つき）、sub＝問題の図の一部（points・lines を絞る）。
    sub の texts を渡すと、問題の図の文字（市道・地番）の代わりにその文字を置く（例：ベクトルの名前）。road=False で道路を描かない。"""
    fig = P.get('fig')
    kind = spec['kind']
    if kind == 'mondai':
        return figure.svg_generic(fig, reveal=False, vh=VH)
    if kind == 'kotae':
        s = figure.svg_generic(fig, reveal=True, vh=VH)
        ans = {a['label'].replace('点', '').split('（')[0]: a['value'] for a in P['answers'] if a['kind'] == 'xy'}
        return s.replace('</svg>', _coord_labels(fig, ans, spec.get('coord_pos', {})) + '</svg>')
    if kind == 'sub':
        keep = spec['points']
        lp = spec.get('label_pos', {})
        sub = dict(points={k: dict(fig['points'][k], kind=spec.get('kinds', {}).get(k, fig['points'][k]['kind']),
                                   **(dict(dx=lp[k][0], dy=lp[k][1]) if k in lp else {})) for k in keep},
                   polys=[pg for pg in fig.get('polys', []) if all(n in keep for n in pg['pts'])],
                   lines=spec['lines'], texts=spec.get('texts', fig.get('texts', [])))
        if 'road' in fig and spec.get('road', True):
            sub['road'] = fig['road']
        svg = figure.svg_generic(sub, reveal=True, vh=VH)
        if spec.get('angles') or spec.get('legend'):
            svg = svg.replace('</svg>', _angles(sub, spec) + '</svg>')
        return svg
    if kind == 'keys':
        return keys_svg(spec['rows'])
    if kind == 'genzu':
        return genzu_svg(P)
    if kind == 'form':
        return form_svg(P, spec.get('items'), spec.get('hl'), spec.get('blank_after', False))
    if kind == 'zahyou':
        return zahyou_svg(P, spec['pts'], spec.get('title', ''), spec.get('rule', 'floor2'))
    if kind == 'draw':
        return draw_svg(P, spec.get('part', 0))
    if kind == 'quad':
        return quad_svg(P, spec)
    if kind == 'plan':
        return plan_svg(spec['plan'])
    raise ValueError(kind)


def plan_svg(pl):
    """問題データに図がない回の、寸法どおりの間取りの図（監査 2026-11-30 第17日で追加）。
    pl：rects＝[{x, y, w, h, label, fill}]（メートル。x は東、y は北）、dims＝[{a, b, text, off}]（寸法線。off は図の外側へのずらし〈px〉）、
    notes＝[{xy, text}]（引き出しの文字）。寸法の数は問題データの値を書く（台本で手で計算しない）。"""
    rs = pl['rects']
    x0 = min(r['x'] for r in rs); x1 = max(r['x'] + r['w'] for r in rs)
    y0 = min(r['y'] for r in rs); y1 = max(r['y'] + r['h'] for r in rs)
    W, M = 1000, 130
    k = min((W - 2 * M) / (x1 - x0), 460 / (y1 - y0))
    bot = max([M] + [d.get('off', 40) + 70 for d in pl.get('dims', []) if d['a'][1] == d['b'][1] and d.get('off', 40) > 0])   # 下の寸法線が切れないように
    H = round((y1 - y0) * k + M + bot)
    ox = (W - (x1 - x0) * k) / 2
    for d in pl.get('dims', []):        # 左の寸法の文字が枠から切れないように、図を右へずらす
        if d['a'][0] == d['b'][0] and d.get('off', 40) < 0 and d['a'][0] == x0:
            ox = max(ox, 24 - d['off'] + 12 + _vlen(d['text']) * 30)
    X = lambda x: ox + (x - x0) * k
    Y = lambda y: M + (y1 - y) * k
    ink = figure.INK
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {FONT}>',
           f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="#fff" stroke="#cfd8d4" stroke-width="3"/>']
    for r in rs:
        dash = ' stroke-dasharray="12 8"' if r.get('dash') else ''
        out.append(f'<rect x="{X(r["x"]):.1f}" y="{Y(r["y"] + r["h"]):.1f}" width="{r["w"] * k:.1f}" height="{r["h"] * k:.1f}" '
                   f'fill="{r.get("fill", "#e8f3ef")}" stroke="{r.get("stroke", ink)}" stroke-width="{r.get("sw", 3)}"{dash}/>')
        if r.get('label'):
            ls = r['label'].split('\n'); fs = r.get('size', 36)
            for i, ln in enumerate(ls):
                yy = Y(r['y'] + r['h'] / 2) + 12 + (i - (len(ls) - 1) / 2) * fs * 1.25
                out.append(f'<text x="{X(r["x"] + r["w"] / 2):.1f}" y="{yy:.1f}" font-size="{fs}" '
                           f'font-weight="700" fill="{r.get("color", ink)}" text-anchor="middle">{E(ln)}</text>')
    for d in pl.get('dims', []):
        (ax, ay), (bx, by) = d['a'], d['b']
        off = d.get('off', 40)
        if ay == by:          # 横の寸法（上下にずらす）
            yy = Y(ay) + off
            out.append(f'<line x1="{X(ax):.1f}" y1="{yy:.1f}" x2="{X(bx):.1f}" y2="{yy:.1f}" stroke="#2f6fd6" stroke-width="3"/>')
            for xx in (X(ax), X(bx)):
                out.append(f'<line x1="{xx:.1f}" y1="{yy - 12:.1f}" x2="{xx:.1f}" y2="{yy + 12:.1f}" stroke="#2f6fd6" stroke-width="3"/>')
            ty = yy + (34 if off > 0 else -12)
            out.append(f'<text x="{(X(ax) + X(bx)) / 2:.1f}" y="{ty:.1f}" font-size="30" font-weight="700" fill="#2f6fd6" text-anchor="middle">{E(d["text"])}</text>')
        else:                 # 縦の寸法（左右にずらす）
            xx = X(ax) + off
            out.append(f'<line x1="{xx:.1f}" y1="{Y(ay):.1f}" x2="{xx:.1f}" y2="{Y(by):.1f}" stroke="#2f6fd6" stroke-width="3"/>')
            for yy in (Y(ay), Y(by)):
                out.append(f'<line x1="{xx - 12:.1f}" y1="{yy:.1f}" x2="{xx + 12:.1f}" y2="{yy:.1f}" stroke="#2f6fd6" stroke-width="3"/>')
            tx = xx + (12 if off > 0 else -12)
            out.append(f'<text x="{tx:.1f}" y="{(Y(ay) + Y(by)) / 2 + 10:.1f}" font-size="30" font-weight="700" fill="#2f6fd6" '
                       f'text-anchor="{"start" if off > 0 else "end"}">{E(d["text"])}</text>')
    for n in pl.get('notes', []):
        (nx, ny), (tx, ty) = n['xy'], n['at']
        out.append(f'<line x1="{X(nx):.1f}" y1="{Y(ny):.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{ink}" stroke-width="2"/>')
        out.append(f'<text x="{tx:.1f}" y="{ty - 8:.1f}" font-size="28" font-weight="700" fill="{ink}" text-anchor="middle">{E(n["text"])}</text>')
    out.append(f'<text x="{W - 60}" y="60" font-size="30" font-weight="700" fill="{ink}" text-anchor="middle">北</text>'
               f'<line x1="{W - 60}" y1="120" x2="{W - 60}" y2="72" stroke="{ink}" stroke-width="4"/>'
               f'<path d="M{W - 70},84 L{W - 60},66 L{W - 50},84 Z" fill="{ink}"/>')
    out.append('</svg>')
    return ''.join(out)


QUAD_FILLS = ['#e8f3ef', '#fdf2e3', '#eef0fb', '#f7ecf3']


def quad_svg(P, spec):
    """区画と矢印の図（監査 2026-11-30 で追加）。座標は問題データから。
    spec：polys＝[{pts, label}]（描く区画）、arrows＝[{a, b, color, text}]（対角線などの矢印。色は青＝u、緑＝v）、
    order＝[点の名前…]（座標法で回る順。辺の途中に向きの矢じりと、①②…の番号を置く）。"""
    import math
    from common import points
    z = points(P)
    names = []
    for pg in spec['polys']:
        for n in pg['pts']:
            if n not in names:
                names.append(n)
    unk = spec.get('unknown', [])          # まだ求めていない点（赤の白抜き）
    sub = dict(points={n: dict(xy=tuple(z[n]), kind='unknown' if n in unk else 'given', **spec.get('label_pos', {}).get(n, {})) for n in names},
               polys=[dict(pts=pg['pts'], fill=QUAD_FILLS[k % 4],
                          label='' if any(set([a['a'], a['b']]) <= set(pg['pts']) for a in spec.get('arrows', [])) else pg.get('label', ''))
                     for k, pg in enumerate(spec['polys'])],
               lines=[], texts=[])
    # 矢印の端の点の名前は、矢印の外側（始点は矢印の逆向き、終点は矢印の向き）に置いて、矢じりと重ねない
    for ar in spec.get('arrows', []):
        (xa, ya), (xb, yb) = z[ar['a']], z[ar['b']]
        ang = math.atan2(-(xb - xa), (yb - ya))          # 画面の向き（右＝東、下＝南）
        for n, a_ in ((ar['b'], ang), (ar['a'], ang + math.pi)):
            if n not in spec.get('label_pos', {}):
                sub['points'][n]['dx'] = round(32 * math.cos(a_)) + (0 if math.cos(a_) >= 0 else -4)
                sub['points'][n]['dy'] = round(32 * math.sin(a_)) + 12
    svg = figure.svg_generic(sub, reveal=not unk, vh=VH)
    h0 = figure.H
    figure.H = VH
    try:
        f = figure.Fig([tuple(z[n]) for n in names])
        out = []

        def head(x, y, ang, c, size=22):
            a1, a2 = ang + math.radians(150), ang - math.radians(150)
            return (f'<polygon points="{x:.1f},{y:.1f} {x + size * math.cos(a1):.1f},{y + size * math.sin(a1):.1f} '
                    f'{x + size * math.cos(a2):.1f},{y + size * math.sin(a2):.1f}" fill="{c}"/>')
        for ar in spec.get('arrows', []):
            (x0, y0), (x1, y1) = f.xy(z[ar['a']]), f.xy(z[ar['b']])
            ang = math.atan2(y1 - y0, x1 - x0)
            L = math.hypot(x1 - x0, y1 - y0)
            sx, sy = x0 + 16 * math.cos(ang), y0 + 16 * math.sin(ang)
            ex, ey = x0 + (L - 34) * math.cos(ang), y0 + (L - 34) * math.sin(ang)
            out.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{ar["color"]}" stroke-width="6" stroke-linecap="round"/>')
            out.append(head(x0 + (L - 20) * math.cos(ang), y0 + (L - 20) * math.sin(ang), ang, ar["color"], 26))
            t = ar.get('t', 0.35)
            mx, my = x0 + L * t * math.cos(ang), y0 + L * t * math.sin(ang)
            nx, ny = -math.sin(ang), math.cos(ang)
            d = ar.get('side', 1) * 34
            out.append(f'<text x="{mx + nx * d:.1f}" y="{my + ny * d + 9:.1f}" font-size="30" fill="{ar["color"]}" font-weight="700" '
                       f'text-anchor="middle" stroke="#fff" stroke-width="7" paint-order="stroke">{E(ar["text"])}</text>')
        od = spec.get('order')
        if od:
            c = '#c0392b'
            for k in range(len(od)):
                (x0, y0), (x1, y1) = f.xy(z[od[k]]), f.xy(z[od[(k + 1) % len(od)]])
                ang = math.atan2(y1 - y0, x1 - x0)
                mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                out.append(head(mx + 12 * math.cos(ang), my + 12 * math.sin(ang), ang, c, 26))
            x0, y0 = f.xy(z[od[0]])
            out.append(f'<text x="{x0:.1f}" y="{y0 + 52:.1f}" font-size="26" fill="{c}" font-weight="700" text-anchor="middle" '
                       f'stroke="#fff" stroke-width="7" paint-order="stroke">スタート</text>')
        return svg.replace('</svg>', ''.join(out) + '</svg>')
    finally:
        figure.H = h0


def genzu_svg(P):
    """申請書の回・作図の回の問題の図（ドリルの問題ページと同じ作図）。"""
    if P.get('fig'):
        return figure.svg_generic(P['fig'], vh=VH)
    if P.get('plan'):
        return figure.svg_plan(P)
    if P['kind'] == 'draw':
        return figure.svg_generic(draw_genzu_fig(P), reveal=False, vh=VH)
    return figure.svg_land(P)


def draw_genzu_fig(P):
    """作図の回の問題の図（答案用紙の白紙ではなく、表の座標から描いた土地・建物の形）。座標値は図に書かず、問題の表で読む。"""
    sp = P['spec']
    if P['draw'] == 'chiseki':
        pts = {k: dict(xy=v, kind='given') for k, v in sp['pts'].items()}
        pts.update({k: dict(xy=v, kind='ref') for k, v in sp.get('datum', {}).items()})
        fills = ['#e8f3ef', '#fdf2e3']
        polys = [dict(pts=lot['poly'], fill=fills[k % 2], label='') for k, lot in enumerate(sp['lots'])]
        lines = [dict(a=sp['split'][0], b=sp['split'][1], style='bold')]
        d = list(sp.get('datum', {}))
        lines += [dict(a=d[k], b=d[k + 1], style='faint') for k in range(len(d) - 1)]
        texts = [dict(xy=xy, text=t) for t, xy in sp['adj']]
        return dict(points=pts, polys=polys, lines=lines, texts=texts)
    site = dict(zip('ABCD', sp['site']))
    b1 = dict(zip('abcdef', sp['bld1']))
    pts = {k: dict(xy=v, kind='ref') for k, v in site.items()}
    pts.update({k: dict(xy=v, kind='given') for k, v in b1.items()})
    b2 = sp['bld2']                       # g・h・i・j（h・i が2階の北の端）
    pts['h'] = dict(xy=b2[1], kind='given', dx=-14, dy=-10)
    pts['i'] = dict(xy=b2[2], kind='given')
    polys = [dict(pts=list('ABCD'), fill='#f6f8f7', label=''), dict(pts=list('abcdef'), fill='#e8f3ef', label='')]
    lines = [dict(a='h', b='i', style='dash')]
    texts = [dict(xy=xy, text=t) for t, xy in sp['adj']] + [dict(xy=sp['lot_xy'], text=sp['lot'])]
    return dict(points=pts, polys=polys, lines=lines, texts=texts)


def draw_svg(P, part=0):
    """作図の回の模範の作図（ドリルの解答と同じ）。part：建物図面＝0、各階平面図＝1"""
    import draw_forms
    if P['draw'] == 'chiseki':
        return draw_forms.chiseki_solved(P['spec'])
    return draw_forms.tatemono_solved(P['spec'])[part]


def svg_ratio(svg):
    """SVG の viewBox の縦÷横"""
    import re
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', svg)
    return float(m.group(2)) / float(m.group(1))


FW = 1000          # 申請書の図の横（viewBox）
FONT = 'font-family="Noto Sans JP, Hiragino Sans, Yu Gothic, Meiryo, sans-serif"'


def _vw(ch):
    """1文字の見た目の幅（全角＝1、半角の英数字・記号＝0.55）"""
    return 0.55 if ord(ch) < 0x2000 else 1.0


def _vlen(t):
    return sum(_vw(c) for c in t)


def _tokens(ln):
    """折り返してよい切れ目（全角・半角の空白、読点の後）で区切った語"""
    import re
    return [t for t in re.findall(r'[^\s　、，,]*[\s　、，,]?', ln) if t]


def _wrap(t, n):
    """見た目の幅 n（全角の文字数）で折り返す（改行はそのまま）。語（空白・読点で区切った塊）の途中では切らず、
    1語が n より長いときだけ文字の途中で切る（「62.93」が「62.9／3」にならないように）。"""
    out = []
    for ln in str(t).split('\n'):
        cur, w, k0 = '', 0.0, len(out)
        for tok in _tokens(ln) or ['']:
            tw = _vlen(tok.rstrip())
            if cur and w + tw > n + 1e-9:
                out.append(cur.rstrip())
                cur, w = '', 0.0
            if _vlen(tok.rstrip()) > n + 1e-9:          # 長すぎる語は文字で切る
                for c in tok:
                    if w + _vw(c) > n + 1e-9 and cur and c not in '、。，,）)」』':   # 閉じ括弧・読点は行頭に置かない
                        out.append(cur)
                        cur, w = '', 0.0
                    cur += c
                    w += _vw(c)
            else:
                cur += tok
                w += _vlen(tok)
        cur = cur.rstrip()
        if len(out) > k0 and len(cur) == 1 and _vw(cur) == 1 and len(out[-1]) > 2 and not out[-1].endswith(' '):   # 1文字だけ次の行に残さない（「建\n物」→「建物」を下の行に）
            cur = out[-1][-1] + cur
            out[-1] = out[-1][:-1]
        out.append(cur)
    return out


def _label_lines(lab, n):
    """欄の名前を語の途中で切らずに折り返す：かっこの前・後ろで切り、長い部分は「の」の後ろで切る（監査 2026-11-30 第11日）。"""
    import re
    if _vlen(lab) <= n:
        return [lab]
    parts = [p for p in re.split(r'(?=（)|(?<=）)', lab) if p]
    out = []
    for p in parts:
        while _vlen(p) > n + 1e-9:
            m = max(1, max([i for i in range(1, len(p) + 1) if _vlen(p[:i]) <= n + 1e-9] or [1]))   # n の幅に入る文字数
            k = max([i + 1 for i, ch in enumerate(p[:m]) if ch in 'の・、 　' and i + 1 < len(p)] or [m])
            out.append(p[:k].rstrip()); p = p[k:].lstrip()
        if p:
            out.append(p)
    return out


def form_svg(P, items=None, hl=None, blank_after=False):
    """申請書の記入例の図（答えは問題データの form から。手で書かない）。items：描く欄の id（None で全部）、hl：黄色で強調する欄の id。
    blank_after：表の強調した行より後ろの行を空欄で描く（まだ説明していない行の答えを先に見せない。監査 2026-11-30）。"""
    f = P['form']
    its = [it for it in f['items'] if items is None or it['id'] in items]
    out, y = [], 20
    fs = 24
    if items is None:
        out.append(f'<text x="{FW / 2}" y="62" font-size="38" font-weight="700" fill="{figure.INK}" text-anchor="middle">{E(f["title"])}</text>')
        y = 92
    LW = 230
    for it in its:
        bg = '#fff6b8' if hl and it['id'] in hl else '#fff'
        if it['kind'] == 'field':
            lines = _wrap(it['answer'], 24)
            lab = it['label']                 # 欄の名前は、かっこの前で切る（「申請人（住所・氏\n名）」にしない。監査 2026-11-30）
            labs = _label_lines(lab, 8)
            h = max(22 + 36 * len(lines), 20 + 30 * len(labs))
            out.append(f'<rect x="20" y="{y}" width="{FW - 40}" height="{h}" fill="{bg}" stroke="{figure.INK}" stroke-width="2"/>')
            out.append(f'<line x1="{20 + LW}" y1="{y}" x2="{20 + LW}" y2="{y + h}" stroke="{figure.INK}" stroke-width="2"/>')
            for k, ln in enumerate(labs):
                out.append(f'<text x="34" y="{y + 40 + 30 * k}" font-size="23" font-weight="700" fill="{figure.INK}">{E(ln)}</text>')
            for k, ln in enumerate(lines):
                out.append(f'<text x="{40 + LW}" y="{y + 42 + 36 * k}" font-size="{fs + 4}" fill="{figure.INK}">{E(ln)}</text>')
            y += h
        else:
            out.append(f'<text x="24" y="{y + 34}" font-size="26" font-weight="700" fill="{figure.INK}">{E(it["label"])}</text>')
            y += 46
            cols = it['cols']
            rn = cols[0] == ''
            names = [r['name'] for r in it['rows']]
            # 列の幅：見出しと中身の長さから（全体 960）
            def clen(j):
                vals = [cols[j]] + [(r['name'] if rn and j == 0 else r['cells'][j - rn] if (j - rn) >= 0 else '') for r in it['rows']]
                return max(3, max(max((_vlen(x) for x in str(v).split('\n')), default=0) for v in vals))
            def tlen(j):                  # 切れない語のいちばん長いもの（列をこれより狭くしない）
                vals = [(r['name'] if rn and j == 0 else r['cells'][j - rn] if (j - rn) >= 0 else '') for r in it['rows']]
                def unit(ln):             # 全角6字までの行（「1階　62.93」など）は切らない。長い行は語の単位で
                    if rn and j == 0:     # 行の名前（「符号1の附属建物（変更前）」）は、かっこ・「の」の後ろで切ってよい（監査 第16日）
                        return max(_vlen(x) for x in _label_lines(ln, 6))
                    return _vlen(ln) if _vlen(ln) <= 6 else max([0.0] + [_vlen(tk.rstrip()) for tk in _tokens(ln)])
                hd = cols[j].split('（')[0]       # 見出しのかっこの前の語（「家屋番\n号」と切らない。監査 2026-11-30）
                return max([2.0, _vlen(hd)] + [unit(ln) for v in vals for ln in str(v).split('\n')])
            CW = 23                       # 1文字の幅（font-size 22）
            need = [clen(j) * CW + 20 for j in range(len(cols))]
            mins = [min(need[j], tlen(j) * CW + 20) for j in range(len(cols))]
            while sum(need) > 960:        # 収まらないときは、語より広い列のうちいちばん広い列を詰める（折り返す）
                cand = [j for j in range(len(cols)) if need[j] - CW / 2 >= mins[j]]
                if not cand:
                    break
                j = max(cand, key=lambda k: need[k])
                need[j] -= CW / 2
            sc = min(1.0, 960 / sum(need))  # 語を切らずに収まらないときは、表の文字を小さくする
            extra = 960 - sum(need)
            ws = [w + extra * w / sum(need) for w in need]
            cap = [max(2.0, (w - 16) / (CW * sc), tlen(j) if sc < 1 else 0) for j, w in enumerate(ws)]   # 字を小さくしたときは、切れない語の幅までは1行に
            tfs = 22 * sc
            def head(c, n):               # 見出しは列の幅で折り返す（かっこの前で切る）
                return _wrap(c.replace('（', '\n（') if _vlen(c) > n else c, n)
            heads, hfs = [], []
            for j, c in enumerate(cols):        # 見出しの語（かっこの前）が列に入らないときは、切らずに字を小さくする
                n = max(2, int((ws[j] - 12) / 21))
                w0 = _vlen(c.split('（')[0])
                short = w0 > n and w0 <= 5          # 「家屋番号」のような短い1語だけ、切らずに字を小さくする
                hfs.append(max(14, int((ws[j] - 10) / w0)) if short else 20)
                heads.append(head(c, max(n, int(w0)) if short else n))
            hh = 14 + 26 * max(len(hd) for hd in heads)
            x = 20
            for j, c in enumerate(cols):
                out.append(f'<rect x="{x:.1f}" y="{y}" width="{ws[j]:.1f}" height="{hh}" fill="#eef2f0" stroke="{figure.INK}" stroke-width="2"/>')
                for k, ln in enumerate(heads[j]):
                    out.append(f'<text x="{x + ws[j] / 2:.1f}" y="{y + 30 + 26 * k}" font-size="{hfs[j]}" font-weight="700" fill="{figure.INK}" text-anchor="middle">{E(ln)}</text>')
                x += ws[j]
            y += hh
            hls = [tuple(x) if isinstance(x, (list, tuple)) else (x, None) for x in (hl or [])]
            last = max([k for k, r in enumerate(it['rows']) if (it['id'], r['name']) in hls], default=None)
            for ri, r in enumerate(it['rows']):
                vals = ([r['name']] if rn else []) + r['cells']
                if blank_after and last is not None and ri > last:
                    vals = ([r['name']] if rn else []) + ['' for _ in r['cells']]
                wl = [([x for ln in str(v).split('\n') for x in _label_lines(ln, cap[j])] if rn and j == 0 else _wrap(v, cap[j])) for j, v in enumerate(vals)]
                h = 16 + 30 * max(len(w) for w in wl)
                rbg = '#fff6b8' if hl and (it['id'], r['name']) in [tuple(x) if isinstance(x, (list, tuple)) else (x, None) for x in hl] else bg
                x = 20
                for j, w in enumerate(wl):
                    out.append(f'<rect x="{x:.1f}" y="{y}" width="{ws[j]:.1f}" height="{h}" fill="{rbg}" stroke="{figure.INK}" stroke-width="2"/>')
                    for k, ln in enumerate(w):
                        out.append(f'<text x="{x + 8:.1f}" y="{y + 32 + 30 * k}" font-size="{tfs:.1f}" fill="{figure.INK}">{E(ln)}</text>')
                    x += ws[j]
                y += h
            y += 14
        y += 8
    H = y + 12
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {H}" {FONT}>'
            f'<rect x="2" y="2" width="{FW - 4}" height="{H - 4}" rx="14" fill="#fff" stroke="#cfd8d4" stroke-width="3"/>' + ''.join(out) + '</svg>')


def zahyou_rows(P, names):
    """座標法の表の数（点・X・Y・次のY−前のY・X×差）。座標は問題データの値。"""
    from common import points
    pts = points(P)
    n = len(names)
    rows = []
    for k, nm in enumerate(names):
        x, y = pts[nm]
        dy = pts[names[(k + 1) % n]][1] - pts[names[k - 1]][1]
        rows.append((nm, x, y, round(dy, 6), round(x * dy, 6)))
    return rows


def zahyou_svg(P, names, title='', rule='floor2'):
    """座標法の表の図。地積の端数は rule（floor2＝小数第2位未満切捨て、floor0＝1㎡未満切捨て）。"""
    import math
    rows = zahyou_rows(P, names)
    tot = round(sum(r[4] for r in rows), 6)
    area = abs(tot) / 2
    fin = math.floor(area * 100 + 1e-9) / 100 if rule == 'floor2' else math.floor(area + 1e-9)
    def n(v, d):
        s_ = f'{v:.{d}f}'
        return s_.replace('-', '−')
    cols = ['点', 'X（北）', 'Y（東）', '次のY − 前のY', 'X ×（次のY − 前のY）']
    ws = [110, 170, 170, 230, 280]
    out = [f'<text x="30" y="56" font-size="30" font-weight="700" fill="{figure.INK}">{E(title)}</text>']
    y = 80
    x = 20
    for c, w in zip(cols, ws):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="#eef2f0" stroke="{figure.INK}" stroke-width="2"/>'
                   f'<text x="{x + w / 2}" y="{y + 34}" font-size="23" font-weight="700" fill="{figure.INK}" text-anchor="middle">{E(c)}</text>')
        x += w
    y += 50
    for nm, X, Y, dy, pr in rows:
        x = 20
        for v, w in zip([nm, n(X, 2), n(Y, 2), n(dy, 2), n(pr, 4)], ws):
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="#fff" stroke="{figure.INK}" stroke-width="2"/>'
                       f'<text x="{x + w - 16 if v != nm else x + w / 2}" y="{y + 34}" font-size="26" fill="{figure.INK}" text-anchor="{"end" if v != nm else "middle"}">{E(v)}</text>')
            x += w
        y += 50
    dsum = round(sum(r[3] for r in rows), 6) + 0.0
    lines = [('次のY − 前のY の合計（0なら表の写し間違いなし）', n(abs(dsum), 2)), ('倍面積（合計）', n(tot, 4)), ('面積（÷ 2）', n(area, 6).rstrip('0').rstrip('.')),
             ('地積（' + ('小数第2位未満を切り捨て' if rule == 'floor2' else '1㎡未満を切り捨て') + '）', (f'{fin:.2f}' if rule == 'floor2' else f'{fin}') + ' ㎡')]
    for lab, v in lines:
        out.append(f'<rect x="20" y="{y}" width="960" height="52" fill="{"#fff6b8" if lab.startswith("地積") else "#fff"}" stroke="{figure.INK}" stroke-width="2"/>'
                   f'<text x="40" y="{y + 35}" font-size="25" font-weight="700" fill="{figure.INK}">{E(lab)}</text>'
                   f'<text x="960" y="{y + 35}" font-size="28" font-weight="700" fill="{figure.INK}" text-anchor="end">{E(v)}</text>')
        y += 52
    H = y + 24
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {H}" {FONT}>'
            f'<rect x="2" y="2" width="{FW - 4}" height="{H - 4}" rx="14" fill="#fff" stroke="#cfd8d4" stroke-width="3"/>' + ''.join(out) + '</svg>')


def fig_rect(P, spec, x=40, y=110, w=944):
    """図の枠（縦横比を SVG に合わせる）"""
    r = svg_ratio(make_svg(dict(spec, rect=(x, y, w, 100)), P))
    return (x, y, w, round(w * r))


def keys_svg(rows):
    """電卓版のキーの図：キー（角の丸い枠）と、その下に電卓の画面（入力した式と表示）。キー列・式・表示は dentaku.py が計算したもの。"""
    H = keys_height(rows)
    font = 'font-family="Noto Sans JP, Hiragino Sans, Yu Gothic, Meiryo, sans-serif"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {KEY_W} {H}" {font}>',
           f'<rect x="2" y="2" width="{KEY_W - 4}" height="{H - 4}" rx="18" fill="#fff" stroke="#d5dbd8" stroke-width="3"/>']
    y = 24
    for r in rows:
        for line in _key_rows(r['keys']):
            for x, k, w in line:
                if k.startswith('#'):
                    out.append(f'<text x="{x + w / 2:.1f}" y="{y + 40}" font-size="32" font-weight="700" fill="{figure.INK}" text-anchor="middle">{E(k[1:])}</text>')
                else:
                    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="10" fill="#eef2f0" stroke="{figure.INK}" stroke-width="2.5"/>'
                               f'<text x="{x + w / 2:.1f}" y="{y + 37}" font-size="27" font-weight="700" fill="{figure.INK}" text-anchor="middle">{E(k)}</text>')
            y += 66
        if r.get('screen'):
            out.append(f'<rect x="30" y="{y + 4}" width="{KEY_W - 60}" height="104" rx="10" fill="#e3ece5" stroke="#5f7a6a" stroke-width="3"/>')
            out.append(f'<text x="50" y="{y + 44}" font-size="28" fill="{figure.INK}">{E(r["screen"])}</text>')
            out.append(f'<text x="{KEY_W - 50}" y="{y + 92}" font-size="34" font-weight="700" fill="{figure.INK}" text-anchor="end">{E(r["display"])}</text>')
            y += 118
        y += 22
    out.append('</svg>')
    return ''.join(out)


def _angles(sub, spec):
    """方向角の図：angles＝[{at, to, color, r, text, tdx, tdy}] で、点 at から北（X軸）の向きの補助線と、
    北から時計回りに at→to の向きまでの弧（矢じりつき）、at→to の向きの矢印を色で描く。角は座標から計算する（台本に書かない）。
    legend＝[{x, y, color, text}]（viewBox の位置）で、色の意味を書く。"""
    import cmath
    import math
    P = {k: tuple(v['xy']) for k, v in sub['points'].items()}
    extra = [tuple(t['xy']) for t in sub.get('texts', [])]
    if 'road' in sub:
        extra += [tuple(sub['road']['a']), tuple(sub['road']['b'])]
    h0 = figure.H
    figure.H = VH
    try:
        f = figure.Fig(list(P.values()) + extra)
        out = []

        def head(x, y, ang, c, size=16):
            # ang：画面上の向き（ラジアン、x右・y下）
            a1, a2 = ang + math.radians(150), ang - math.radians(150)
            return (f'<polygon points="{x:.1f},{y:.1f} {x + size * math.cos(a1):.1f},{y + size * math.sin(a1):.1f} '
                    f'{x + size * math.cos(a2):.1f},{y + size * math.sin(a2):.1f}" fill="{c}"/>')
        north_done = set()
        for a in spec.get('angles', []):
            c, r = a['color'], a.get('r', 60)
            za, zb = complex(*P[a['at']]), complex(*P[a['to']])
            deg = math.degrees(cmath.phase(zb - za)) % 360          # 北（X）から時計回り
            x0, y0 = f.xy(P[a['at']])
            t = math.radians(deg)
            dx, dy = math.sin(t), -math.cos(t)                       # 画面での向き
            if a['at'] not in north_done:      # 同じ点の北の補助線は1本だけ（いちばん外の弧の半径に合わせる）
                north_done.add(a['at'])
                rn = max(b.get('r', 60) for b in spec['angles'] if b['at'] == a['at'])
                nc = c if sum(b['at'] == a['at'] for b in spec['angles']) == 1 else figure.INK
                out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0:.1f}" y2="{y0 - rn - 40:.1f}" stroke="{nc}" stroke-width="3" stroke-dasharray="8 6"/>')
                out.append(head(x0, y0 - rn - 44, -math.pi / 2, nc, 14))
                out.append(f'<text x="{x0:.1f}" y="{y0 - rn - 54:.1f}" font-size="22" fill="{nc}" font-weight="700" text-anchor="middle" '
                           f'stroke="#fff" stroke-width="6" paint-order="stroke">北（X）</text>')
            ex, ey = x0 + r * dx, y0 + r * dy
            large = 1 if deg > 180 else 0
            out.append(f'<path d="M {x0:.1f} {y0 - r:.1f} A {r} {r} 0 {large} 1 {ex:.1f} {ey:.1f}" fill="none" stroke="{c}" stroke-width="4"/>')
            out.append(head(ex, ey, math.atan2(dy, dx) + math.pi / 2, c))  # 弧の終わりは時計回りの接線の向き
            L = a.get('len', 95)
            out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0 + L * dx:.1f}" y2="{y0 + L * dy:.1f}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>')
            out.append(head(x0 + (L + 8) * dx, y0 + (L + 8) * dy, math.atan2(dy, dx), c, 22))
            out.append(f'<text x="{x0 + a.get("tdx", 0):.1f}" y="{y0 + a.get("tdy", 0):.1f}" font-size="26" fill="{c}" font-weight="700" '
                       f'text-anchor="{a.get("anchor", "start")}" stroke="#fff" stroke-width="7" paint-order="stroke">{E(a["text"])}</text>')
        for g in spec.get('legend', []):
            out.append(f'<line x1="{g["x"]:.1f}" y1="{g["y"] - 8:.1f}" x2="{g["x"] + 40:.1f}" y2="{g["y"] - 8:.1f}" stroke="{g["color"]}" stroke-width="7" stroke-linecap="round"/>')
            out.append(f'<text x="{g["x"] + 52:.1f}" y="{g["y"]:.1f}" font-size="26" fill="{g["color"]}" font-weight="700">{E(g["text"])}</text>')
        return ''.join(out)
    finally:
        figure.H = h0


def specs():
    """[(台本, fig の指定)]"""
    out = []
    for M in scripts():
        pages = M['pages'] + [pg for key in ('betsukai', 'dentaku') for _, pg in (M.get(key) or {}).get('pages', [])]
        for pg in pages:
            for p in pg['panels']:
                if p.get('fig') and p['fig']['name'] not in [f['name'] for m, f in out if m is M]:
                    out.append((M, p['fig']))
    return out


def write_all(days=()):
    from playwright.sync_api import sync_playwright
    todo = [(M, f) for M, f in specs() if not days or M['day'] in days]
    with sync_playwright() as pw:
        import glob
        exe = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') + glob.glob('/opt/pw-browsers/chromium'))
        br = pw.chromium.launch(executable_path=exe[0]) if exe else pw.chromium.launch()
        pg = br.new_page()
        for M, f in todo:
            P = problem(M['problem'])
            svg = make_svg(f, P)
            open(os.path.join(FIG, f['name'] + '.svg'), 'w', encoding='utf-8').write(svg)
            w, h = f['rect'][2] * 2, f['rect'][3] * 2
            pg.set_viewport_size({'width': w, 'height': h})
            sized = svg.replace('<svg ', '<svg width="%d" height="%d" preserveAspectRatio="xMidYMid meet" ' % (w, h), 1)
            pg.set_content('<html><body style="margin:0;background:#fff"><div style="width:%dpx;height:%dpx">%s</div></body></html>' % (w, h, sized))
            pg.screenshot(path=os.path.join(FIG, f['name'] + '.png'), clip={'x': 0, 'y': 0, 'width': w, 'height': h})
            print('図', f['name'], f'{w}×{h}')
        br.close()


if __name__ == '__main__':
    write_all({int(x) for x in sys.argv[1:]})
