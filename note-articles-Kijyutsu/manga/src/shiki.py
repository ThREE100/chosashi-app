"""式の板（kind='shiki'）：計算式・数・「入力 → 表示」の表・まとめの板を、Claude が SVG で正確に描く（はめ込み方式）。
画像生成AIには数・式を一切描かせず、ページの白い枠にこの画像を paste_fig.py で貼る。

fig = dict(name, kind='shiki', rows=[行, …], rect=(x, y, w, h))   rect は koma.py が決める
行の形：
  '文'                      ふつうの行
  ('hl', '文')              黄色の帯（答え・大事な行）
  ('head', '文')            見出し（太字・下に線）
  ('red', '文')             赤（わざと見せる誤り）
  ('blue', '文')            青（正しい向き・確かめ）
  ('note', '文')            小さめの灰色（補足）
  ('frac', '分子', '分母')  分数
  ('table', ['入力', '表示'], [[a, b], …])   表（最後の行に黄色の帯。4つ目に False を渡すと帯なし）
"""
from xml.sax.saxutils import escape

NAVY, YEL, RED, BLUE, GRAY = '#1b2a4a', '#fff3a3', '#c0392b', '#1f5fbf', '#5b6475'
FONT = "font-family=\"'Noto Sans CJK JP','Noto Sans JP',sans-serif\""
MAX_F, PAD = 50, 28


def vw(t):
    """文字の幅（em）"""
    w = 0.0
    for ch in t:
        if ch == ' ':
            w += 0.32
        elif ord(ch) < 128:
            w += 0.62
        else:
            w += 1.0
    return w


def _norm(r):
    return ('plain', r) if isinstance(r, str) else r


def texts(fig):
    """板の中の文字（チェック用）"""
    out = []
    for r in map(_norm, fig['rows']):
        if r[0] == 'table':
            out += list(r[1]) + [c for row in r[2] for c in row]
        elif r[0] == 'frac':
            out += [r[1], r[2]]
        else:
            out.append(r[1])
    return out


def _units(r):
    """(高さ em, 幅 em)"""
    k = r[0]
    if k == 'frac':
        return 3.3, max(vw(r[1]), vw(r[2])) + 1.0
    if k == 'table':
        cw = [max(vw(x) for x in col) + 1.2 for col in zip(r[1], *r[2])]
        return 1.75 * (len(r[2]) + 1) + 0.3, sum(cw)
    if k == 'note':
        return 1.4 * 0.8, vw(r[1]) * 0.8
    if k == 'head':
        return 1.85, vw(r[1]) * 1.08
    return 1.6, vw(r[1]) + (0.8 if k == 'hl' else 0)


def need_height(rows, width):
    """この幅で文字が MAX_F になる高さ（幅で文字が小さくなるときは、その文字の大きさでの高さ）"""
    rows = list(map(_norm, rows))
    us = [_units(r) for r in rows]
    hu = sum(u[0] for u in us) + 0.35 * (len(rows) - 1)
    f = min(MAX_F, (width - 2 * PAD) / max(u[1] for u in us))
    return hu * f + 2 * PAD


def font_size(fig):
    w, h = fig['rect'][2], fig['rect'][3]
    rows = list(map(_norm, fig['rows']))
    us = [_units(r) for r in rows]
    gap = 0.35 * (len(rows) - 1)
    return min(MAX_F, (w - 2 * PAD) / max(u[1] for u in us), (h - 2 * PAD) / (sum(u[0] for u in us) + gap))


def _t(x, y, s, f, color=NAVY, anchor='middle', weight='normal'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{f:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'dominant-baseline="central" font-weight="{weight}" {FONT}>{escape(s)}</text>')


def make_svg(fig):
    w, h = fig['rect'][2], fig['rect'][3]
    rows = list(map(_norm, fig['rows']))
    f = font_size(fig)
    us = [_units(r) for r in rows]
    total = (sum(u[0] for u in us) + 0.35 * (len(rows) - 1)) * f
    y = (h - total) / 2
    cx = w / 2
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>',
         f'<rect x="3" y="3" width="{w - 6}" height="{h - 6}" rx="14" fill="#fffdf6" stroke="{NAVY}" stroke-width="4"/>']
    for r, (uh, uw) in zip(rows, us):
        k, hh = r[0], uh * f
        mid = y + hh / 2
        if k == 'frac':
            o.append(_t(cx, y + 0.85 * f, r[1], f))
            o.append(f'<line x1="{cx - uw * f / 2:.1f}" y1="{y + 1.65 * f:.1f}" x2="{cx + uw * f / 2:.1f}" y2="{y + 1.65 * f:.1f}" stroke="{NAVY}" stroke-width="3"/>')
            o.append(_t(cx, y + 2.45 * f, r[2], f))
        elif k == 'table':
            cols = list(zip(r[1], *r[2]))
            cw = [(max(vw(x) for x in col) + 1.2) * f for col in cols]
            x0 = cx - sum(cw) / 2
            rh = 1.75 * f
            for i, row in enumerate([r[1]] + r[2]):
                ry = y + i * rh
                if i == 0:
                    o.append(f'<rect x="{x0:.1f}" y="{ry:.1f}" width="{sum(cw):.1f}" height="{rh:.1f}" fill="#e8edf6"/>')
                elif i == len(r[2]) and (len(r) < 4 or r[3]):
                    o.append(f'<rect x="{x0:.1f}" y="{ry:.1f}" width="{sum(cw):.1f}" height="{rh:.1f}" fill="{YEL}"/>')
                xx = x0
                for c, wc in zip(row, cw):
                    o.append(_t(xx + wc / 2, ry + rh / 2, c, f, weight='bold' if i == 0 else 'normal'))
                    xx += wc
            n = len(r[2]) + 1
            o.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{sum(cw):.1f}" height="{n * rh:.1f}" fill="none" stroke="{NAVY}" stroke-width="2.5"/>')
            for i in range(1, n):
                o.append(f'<line x1="{x0:.1f}" y1="{y + i * rh:.1f}" x2="{x0 + sum(cw):.1f}" y2="{y + i * rh:.1f}" stroke="{NAVY}" stroke-width="1.5"/>')
            o.append(f'<line x1="{x0 + cw[0]:.1f}" y1="{y:.1f}" x2="{x0 + cw[0]:.1f}" y2="{y + n * rh:.1f}" stroke="{NAVY}" stroke-width="1.5"/>')
        elif k == 'hl':
            bw = uw * f
            o.append(f'<rect x="{cx - bw / 2:.1f}" y="{y + 0.12 * f:.1f}" width="{bw:.1f}" height="{hh - 0.24 * f:.1f}" rx="6" fill="{YEL}"/>')
            o.append(_t(cx, mid, r[1], f, weight='bold'))
        elif k == 'head':
            o.append(_t(cx, mid - 0.1 * f, r[1], f * 1.08, weight='bold'))
            lw = uw * f
            o.append(f'<line x1="{cx - lw / 2:.1f}" y1="{y + hh - 0.12 * f:.1f}" x2="{cx + lw / 2:.1f}" y2="{y + hh - 0.12 * f:.1f}" stroke="#f0b400" stroke-width="4"/>')
        elif k == 'note':
            o.append(_t(cx, mid, r[1], f * 0.8, color=GRAY))
        else:
            o.append(_t(cx, mid, r[1], f, color={'red': RED, 'blue': BLUE}.get(k, NAVY)))
        y += hh + 0.35 * f
    o.append('</svg>')
    return '\n'.join(o)
