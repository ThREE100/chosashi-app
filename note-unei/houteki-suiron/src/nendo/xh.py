"""カード作成の省略記法（nendoフォルダ内の年度ファイルから使う）。
X(q, label, title, topic, w, d1, d2, d3, d4, d5, files=[], src='先例')
各スロットは None（空欄）または (表示, 肢の語[, 種類, 罠, 注]) のタプル。
種類は 'same'（省略時）/'changed'/'added'/'subset'/'outside'。
"""
from common import R, C

SLOTS = ['どんなとき', '誰が', '何を', 'いつまでに', '義務か']


def _row(slot, v, src):
    if v is None:
        return R(slot)
    if len(v) > 5 and v[5]:
        src = v[5]
    disp, shi = v[0], v[1]
    kind = v[2] if len(v) > 2 else 'same'
    trap = v[3] if len(v) > 3 else None
    note = v[4] if len(v) > 4 else None
    if kind == 'added' and slot == 'いつまでに':
        return R(slot, None, shi, 'added', trap=trap, lph=note)
    if kind == 'same':
        return R(slot, disp, shi, src=src)
    kw = {'trap': trap, 'src': src}
    if note:
        kw['note'] = note
    return R(slot, disp, shi, kind, **kw)


def X(q, label, title, topic, s1, s2, s3, s4, s5, files=(), src='先例', trap=None, kai=(), hosoku=None):
    rows = [_row(n, v, src) for n, v in zip(SLOTS, (s1, s2, s3, s4, s5))]
    if trap is None:
        for v in (s1, s2, s3, s4, s5):
            if v and len(v) > 3 and v[3]:
                trap = v[3]
                break
    return C(q, label, title, topic, list(files), rows, trap=trap, kai=kai, hosoku=hosoku)
