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
    fig = P['fig']
    kind = spec['kind']
    if kind == 'mondai':
        return figure.svg_generic(fig, reveal=False, vh=VH)
    if kind == 'kotae':
        s = figure.svg_generic(fig, reveal=True, vh=VH)
        ans = {a['label'].replace('点', ''): a['value'] for a in P['answers'] if a['kind'] == 'xy'}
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
    raise ValueError(kind)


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
        for a in spec.get('angles', []):
            c, r = a['color'], a.get('r', 60)
            za, zb = complex(*P[a['at']]), complex(*P[a['to']])
            deg = math.degrees(cmath.phase(zb - za)) % 360          # 北（X）から時計回り
            x0, y0 = f.xy(P[a['at']])
            t = math.radians(deg)
            dx, dy = math.sin(t), -math.cos(t)                       # 画面での向き
            out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0:.1f}" y2="{y0 - r - 40:.1f}" stroke="{c}" stroke-width="3" stroke-dasharray="8 6"/>')
            out.append(head(x0, y0 - r - 44, -math.pi / 2, c, 14))
            out.append(f'<text x="{x0:.1f}" y="{y0 - r - 54:.1f}" font-size="22" fill="{c}" font-weight="700" text-anchor="middle" '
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
