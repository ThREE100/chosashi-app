"""毎日ドリル（夜）の学習まんが・電卓版：関数電卓（キヤノン F-789SG・複素数モード、角度は度）のキー列と表示を、
キーごとの「画面に出る文字」と「計算の中身」から組み立てて計算し直す（キー列・画面の式・表示を手で書かない）。
キーの名前は夜のドリル・記述式の記事と同じ書き方（[ALPHA] [A]、[SHIFT] [STO] [A]、[Apps] [3]＝arg(、[Apps] [4]＝Conjg(、[Apps] [5]＝Real(、[tan]、[Ans]、[i]）。
使い方：steps = run(手順のリスト, 点の値)。手順は dict(title, toks=[トークン…], sto='A' など)。トークンは下の K の名前か数字の文字列。"""
import cmath
import math


def _tan(z):
    return math.tan(math.radians(z.real))


def _sin(z):
    return math.sin(math.radians(z.real))


def _arg(z):
    return math.degrees(cmath.phase(z))


# トークン → (キー, 画面の文字, Python の式)
K = {
    'tan': (['tan'], 'tan(', '_tan('),
    'sin': (['sin'], 'sin(', '_sin('),
    'arg': (['Apps', '3'], 'arg(', '_arg('),
    'conj': (['Apps', '4'], 'Conjg(', '_conj('),
    'real': (['Apps', '5'], 'Real(', '_real('),
    'ans': (['Ans'], 'Ans', 'Ans'),
    '(': (['('], '(', '('),
    ')': ([')'], ')', ')'),
    '+': (['+'], '+', '+'),
    '-': (['−'], '−', '-'),
    '*': (['×'], '×', '*'),
    '/': (['÷'], '÷', '/'),
    'i': (['i'], 'i', '1j'),
    'abs': (['Abs'], 'Abs(', 'abs('),
    'sqrt': (['√'], '√', '_sqrt'),        # [√] [(] … [)]（夜のドリルのキー列と同じく括弧を自分で開く）
    'ang': (['∠'], '∠', '*_cis'),       # r∠(θ)：後ろの (…) を角度（度）として r × (cos θ ＋ i sin θ)
}
for _v in 'ABCDEFXY':
    K[_v] = (['ALPHA', _v], _v, _v)


def tok(t):
    if t in K:
        return K[t]
    if t.startswith('dms:'):      # 度分秒の入力 'dms:40,51,46' → 40 [°′″] 51 [°′″] 46 [°′″]
        d, m, s_ = t[4:].split(',')
        return (['#' + d, '°′″', '#' + m, '°′″', '#' + s_, '°′″'], f'{d}°{m}°{s_}°', f'({d}+{m}/60+{s_}/3600)')
    float(t)   # 数字だけ（キーの図では囲まずに数字で書く）
    return (['#' + t], t, t)


def fmt_num(v, digits=4):
    """数を「小数第4位まで、続きがあれば …」の形にする（符号は −）。"""
    s = f'{abs(v):.10f}'.rstrip('0').rstrip('.')
    if '.' in s and len(s.split('.')[1]) > digits:
        s = s[:s.index('.') + digits + 1] + '…'
    return ('−' if v < 0 else '') + s


def fmt(z):
    """表示（a ＋ bi の形。虚部が1なら ＋ i、0なら実数だけ）"""
    z = complex(z)
    re_, im = fmt_num(z.real), z.imag
    if abs(im) < 1e-12:
        return re_
    sign = '＋' if im > 0 else '−'
    b = '' if abs(abs(im) - 1) < 1e-12 else fmt_num(abs(im))
    return f'{re_} {sign} {b}i'


def run(steps, mem):
    """steps を順に打って、各手順に keys（キーのリスト）・screen（画面の式）・value・display を足して返す。
    mem：最初に入っている変数（A〜F・X・Y）。手順の toks が '+' や '/' で始まるときは、前の答え（Ans）に続けて計算する（画面は Ans から始まる）。"""
    mem = dict(mem)
    ans = None
    out = []
    for st in steps:
        toks = list(st['toks'])
        keys, scr, py = [], '', ''
        if toks and toks[0] in ('+', '-', '*', '/'):
            scr, py = 'Ans', 'Ans'
        prev = None
        for t in toks:
            k, s, p = tok(t)
            if t == 'i' and prev is not None and prev not in K and not str(prev).startswith('dms:'):
                p = '*1j'   # 数のすぐ後の i（416.21 [i]）
            prev = t
            keys.append(k)
            scr += s
            py += p
        ns = dict(mem, Ans=ans, _sqrt=lambda z: cmath.sqrt(z), _cis=lambda d: cmath.rect(1, math.radians(complex(d).real)), _tan=_tan, _sin=_sin, _arg=_arg, _conj=lambda z: complex(z).conjugate(), _real=lambda z: complex(z).real, abs=abs)
        v = complex(eval(py, {'__builtins__': {}}, ns))
        if st.get('sto'):
            keys.append(['SHIFT', 'STO', st['sto']])
            scr += '→' + st['sto']
            mem[st['sto']] = v
        else:
            keys.append(['='])
        ans = v
        out.append(dict(st, keys=keys, screen=scr, value=v, display=fmt(v)))
    return out, mem


def key_line(keys):
    """キー列を夜のドリルと同じ書き方の文字列に（[ALPHA] [A] …）。"""
    return ' '.join(k[1:] if k.startswith('#') else f'[{k}]' for grp in keys for k in grp)


KEY_W = 1000


def _cap_w(k):
    return 30 + 17 * len(k)


def _key_rows(keys):
    """キーの図：キーを横に並べ、幅 KEY_W に収まらなければ折り返す。[[(x, ラベル)]]"""
    lines, cur, x = [], [], 30
    flat = [k for grp in keys for k in grp]
    for k in flat:
        w = _cap_w(k[1:]) - 12 if k.startswith('#') else _cap_w(k)
        if x + w > KEY_W - 30 and cur:
            lines.append(cur)
            cur, x = [], 30
        cur.append((x, k, w))
        x += w + 10
    lines.append(cur)
    return lines


def keys_height(rows):
    """キーの図の縦（viewBox。台本の rect の高さはこれ × 枠の幅 ÷ 1000）"""
    h = 24
    for r in rows:
        h += 66 * len(_key_rows(r['keys'])) + (118 if r.get('screen') else 0) + 22
    return h


def keys_rect(rows, x=40, y=380, w=944):
    """台本の fig の rect（枠の幅 w に合わせた高さ）"""
    return (x, y, w, round(keys_height(rows) * w / KEY_W))
