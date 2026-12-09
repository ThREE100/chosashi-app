"""はめ込み方式のページの組み立て：コマの位置（ページの px）と、図・式の板を貼る枠（rect）を自動で決める。
ページ 1024×1536。コマは x 24〜1000、y 24〜1512、コマの間 16px。図のあるコマは、上にナレーションの帯（60px）を取り、残りを枠にする。

ブロック（上から順に積む）：
  fig_b(fig, narration)            正確な図（figs.py の図・電卓のキー）。高さは図の縦横比から決まる
  board_b(name, rows, narration)   式の板（shiki.py）。残りの高さを分け合う
  talk_b(talk, art)                会話の帯（高さ 220 固定）
  scene_b(art, chars, talk, words) 絵だけのコマ（数・式なし）。h を省くと残りを分け合う
  row_b([ブロック, ブロック])       左右に並べる
"""
import copy
import dentaku as DK
import shiki

W, H = 1024, 1536
X0, X1, Y0, Y1, GAP, PAD, BAND = 24, 1000, 24, 1512, 16, 16, 60
TALK_H, TALK_MAX = 220, 480
FIG_ART = 'A plain panel with a white background; only the paste-in rectangle is inside it.'


def fig_b(fig, narration=None):
    return dict(t='fig', fig=fig, narration=narration)


def board_b(name, rows, narration=None, weight=1.0):
    return dict(t='fig', fig=dict(name=name, kind='shiki', rows=rows), narration=narration, weight=weight)


def talk_b(talk, art='The student and the teacher talk.', chars='student left, teacher right', h=TALK_H):
    return dict(t='talk', talk=talk, art=art, chars=chars, h=h)


def scene_b(art, chars=None, talk=None, words=None, h=None, weight=1.0):
    return dict(t='scene', art=art, chars=chars, talk=talk or [], words=words or [], h=h, weight=weight)


def row_b(blocks, h=None):
    return dict(t='row', blocks=blocks, h=h)


def _natural(b, width):
    """固定の高さ（None なら残りを分け合う）"""
    if b['t'] == 'row':
        if b.get('h'):
            return b['h']
        ns = [_natural(c, (width - GAP) / 2) for c in b['blocks']]
        return max(ns) if all(n is not None for n in ns) else None
    if b['t'] == 'talk':
        return b['h']
    if b['t'] == 'scene':
        return b.get('h')
    f = b['fig']
    band = BAND if b.get('narration') else PAD
    inner = width - 2 * PAD
    if f['kind'] == 'keys':
        return DK.keys_rect(f['rows'], y=0)[3] + band + PAD
    if f['kind'] == 'shiki':
        return max(220, round(shiki.need_height(f['rows'], inner))) + band + PAD
    return round(inner * 0.7) + band + PAD          # figs.py の図は 1000×700


def _panel(b, box, size):
    x0, y0, x1, y1 = box
    if b['t'] in ('talk', 'scene'):
        p = dict(size=size, art=b['art'], box=box)
        if b.get('chars'):
            p['chars'] = b['chars']
        if b.get('talk'):
            p['talk'] = b['talk']
        if b.get('words'):
            p['words'] = b['words']
        return p
    f = copy.deepcopy(b['fig'])
    fy = y0 + (BAND if b.get('narration') else PAD)
    if f['kind'] == 'keys':
        f['rect'] = DK.keys_rect(f['rows'], y=fy)
        if f['rect'][0] != x0 + PAD or f['rect'][2] != x1 - x0 - 2 * PAD:
            raise ValueError(f"電卓のキーの図 {f['name']} は全幅のコマに置く")
    else:
        f['rect'] = (x0 + PAD, fy, x1 - x0 - 2 * PAD, y1 - PAD - fy)
    p = dict(size=size, art=FIG_ART, box=box, fig=f)
    if b.get('narration'):
        p['narration'] = b['narration']
    return p


def page(caption, aim, blocks):
    """高さ：図・キー・式の板は中身の高さ、会話の帯は 220。余りは、高さを決めていない絵のコマ → 会話の帯 → 最初のブロックの順に足す。
    入りきらないときは式の板を縮める（文字が小さくなりすぎたら check.py が NG にする）。"""
    n = len(blocks)
    nat = [_natural(b, X1 - X0) for b in blocks]
    free = Y1 - Y0 - GAP * (n - 1)
    rest = free - sum(x for x in nat if x is not None)
    flex = [b.get('weight', 1.0) for b, x in zip(blocks, nat) if x is None]
    if flex and rest < 150 * len(flex):
        raise ValueError(f'{caption}：絵のコマが入りきらない（残り {rest}px）')
    if rest < 0:
        sh = [i for i, b in enumerate(blocks) if b['t'] == 'fig' and b['fig']['kind'] == 'shiki']
        over = -rest
        tot = sum(nat[i] for i in sh)
        if not sh or tot - over < 200 * len(sh):
            raise ValueError(f'{caption}：コマが入りきらない（{over}px はみ出す）')
        for i in sh:
            nat[i] -= over * nat[i] / tot
        rest = 0
    if not flex and rest > 0:            # 余りは会話の帯を 480px まで広げ、残りは式の板・図に分ける
        talk = [i for i, b in enumerate(blocks) if b['t'] == 'talk']
        if talk:
            add = min(rest, TALK_MAX - nat[talk[-1]])
            nat[talk[-1]] += add
            rest -= add
        grow = [i for i, b in enumerate(blocks) if b['t'] == 'fig' and b['fig']['kind'] == 'shiki']
        for i in grow:                   # 式の板は中身の1.3倍まで（それ以上は空白が増えるだけ）
            add = min(rest / len(grow), nat[i] * 0.3)
            nat[i] += add
            rest -= add
        if rest > 0:
            i0 = talk[-1] if talk else next(i for i, b in enumerate(blocks) if b['t'] != 'talk')
            nat[i0] += rest
    hs = [x if x is not None else rest * b.get('weight', 1.0) / sum(flex) for b, x in zip(blocks, nat)]
    panels, y = [], Y0
    for i, (b, h) in enumerate(zip(blocks, hs)):
        y1 = round(y + h)
        if b['t'] == 'row':
            k = len(b['blocks'])
            wi = (X1 - X0 - GAP * (k - 1)) / k
            for j, c in enumerate(b['blocks']):
                xa = round(X0 + j * (wi + GAP))
                panels.append(_panel(c, (xa, round(y), round(xa + wi), y1), f"row {i + 1}, {'left' if j == 0 else 'right'} half"))
        else:
            panels.append(_panel(b, (X0, round(y), X1, y1), f"row {i + 1}, full width"))
        y = y1 + GAP
    layout = (f"{len(panels)} panels in {n} rows. Each panel's exact position is given in page pixels; keep those borders. "
              "Inside a panel with a paste-in rectangle, draw nothing but a plain white background.")
    return dict(caption=caption, aim=aim, layout=layout, panels=panels)
