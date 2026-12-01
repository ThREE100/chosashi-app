"""条文の原文から引用の行を取り出す（記事の「> 」の行は手で打たず、ここから作る）。
q("法", 132, gou=6) → 第132条第1項第6号の行。q("民法", 177) → 第1項の本文。kou=2 で第2項。
whole=True で項の本文＋号をすべて。"""
import os, re
LAWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../note-articles/laws")
FILES = {"法": ["fudousan-touki-hou.md"], "調査士法": ["chousashi-hou.md"], "区分所有法": ["kubunshoyuu-hou.md"],
         "民法": ["minpou-1-soukyoku-bukken.md", "minpou-2-saiken.md", "minpou-3-shinzoku-souzoku.md"],
         "令": ["fudousan-touki-rei.md"],
         "別表": ["fudousan-touki-rei-betsuhyou.md"],
         "調査士規則": ["chousashi-hou-sekourule.md"],
         "規則": ["fudousan-touki-kisoku-1.md", "fudousan-touki-kisoku-2.md", "fudousan-touki-kisoku-3.md"]}
KANJI_HEAD = {"規則"}  # 見出しが「第百五条」のように漢数字の法令
NAME = {"法": "不動産登記法", "調査士法": "土地家屋調査士法", "区分所有法": "区分所有法", "民法": "民法", "令": "不動産登記令", "規則": "不動産登記規則", "別表": "不動産登記令別表", "調査士規則": "土地家屋調査士法施行規則"}
KAN = "一二三四五六七八九十"
ZEN = "０１２３４５６７８９"
_cache = {}

def _text(f):
    if f not in _cache:
        _cache[f] = open(os.path.join(LAWS, f), encoding="utf-8").read()
    return _cache[f]

def kan(n):
    n = int(n); d = "〇一二三四五六七八九"; out = ""
    for v, u in ((100, "百"), (10, "十")):
        q, n = divmod(n, v)
        if q: out += ("" if q == 1 else d[q]) + u
    return out + (d[n] if n else "")

def body(law, n):
    base, _, eda = str(n).partition("の")
    if law in KANJI_HEAD:
        base = kan(base); eda = kan(eda) if eda else eda
        head = "第%s条" % base + ("の%s" % eda if eda else "(?![の〇一二三四五六七八九十百])")
    else:
        head = "第%s条" % base + ("の%s" % eda if eda else "(?![の0-9])")
    for f in FILES[law]:
        m = re.search(r"^#+ " + head + r"(?![0-9])[^\n]*\n(.*?)(?=^#+ |\Z)", _text(f), re.S | re.M)
        if m:
            lines = [l.rstrip() for l in m.group(1).splitlines() if l.strip()]
            cap = r"（(?:[^（）]|（[^（）]*）)*）"  # 見出しのかっこ（「（心裡（り）留保）」のように中にかっこがあってもよい）
            while lines and re.fullmatch(cap, lines[0].strip()): lines.pop(0)
            while lines and re.fullmatch(cap, lines[-1].strip()): lines.pop()
            return lines
    raise KeyError(f"{law}第{n}条が原文にない")

def _kou_no(line):
    s = line.strip()
    m = re.match(r"^(\d+)(?:\.\s|\s)", s)
    if m: return int(m.group(1))
    m = re.match(r"^([%s]+)　" % ZEN, s)
    if m: return int("".join(str(ZEN.index(c)) for c in m.group(1)))
    return None

def _gou_no(line):
    s = line.strip().lstrip("-").strip()
    m = re.match(r"^([%s]+)[　 ]" % KAN, s)
    if not m or line.startswith("    "): return None
    k = m.group(1); v = 0
    if k == "十": return 10
    if k.startswith("十"): return 10 + KAN.index(k[1]) + 1
    if "十" in k: a, _, b = k.partition("十"); return (KAN.index(a) + 1) * 10 + (KAN.index(b) + 1 if b else 0)
    return KAN.index(k) + 1

def q(law, n, kou=1, gou=None, whole=False):
    lines = body(law, n); paras = {1: []}; cur = 1
    for l in lines:
        k = _kou_no(l)
        if k and k == cur + 1: cur = k; paras[cur] = []
        paras[cur].append(l)
    p = paras[kou]
    if gou is None:
        return p if whole else [p[0]]
    out = []; on = False
    for l in p:
        g = _gou_no(l)
        if g is not None: on = (g == gou)
        if on: out.append(l)
    if not out: raise KeyError(f"{law}第{n}条第{kou}項第{gou}号がない")
    return out[:1] if not whole else out

def cite(law, n, kou=1, gou=None):
    s = f"{NAME[law]}第{n}条".replace("第", "第", 1)
    if "の" in str(n): b, _, e = str(n).partition("の"); s = f"{NAME[law]}第{b}条の{e}"
    if kou != 1 or gou: s += f"第{kou}項"
    if gou: s += f"第{gou}号"
    return s

def block(law, n, kou=1, gou=None, whole=False):
    ls = [l.strip().lstrip("-").strip() for l in q(law, n, kou, gou, whole)]
    if kou == 1 and ls and re.match(r"^1 ", ls[0]): ls[0] = ls[0][2:]  # 規則の第1項の頭の「1 」は付けない
    return "\n\n".join("> " + l for l in ls)


def betsu(n, ran, item=None, whole=False):
    """不動産登記令別表の n の項の欄（登記・申請情報・添付情報）。item はイ・ロ…。whole で（１）（２）の細目まで。"""
    t = _text("fudousan-touki-rei-betsuhyou.md")
    m = re.search(r"^#### %s\n(.*?)(?=^#### |^### |\Z)" % kan(n), t, re.S | re.M)
    if not m: raise KeyError(f"別表{n}の項がない")
    blk = m.group(1)
    m2 = re.search(r"^- \*\*%s\*\*: ?(.*?)(?=^- \*\*|\Z)" % ran, blk, re.S | re.M)
    if not m2: raise KeyError(f"別表{n}の項に{ran}欄がない")
    lines = [l.strip() for l in m2.group(1).splitlines() if l.strip()]
    lines = [l[2:] if l.startswith("- ") else l for l in lines]
    if item is None: return lines
    out = []; on = False
    for l in lines:
        if re.match(r"^[イロハニホヘトチリヌルヲ]　", l): on = l.startswith(item + "　")
        if on and (not out or whole or not l.startswith("（")): out.append(l)
    if not out: raise KeyError(f"別表{n}の項{ran}欄{item}がない")
    return out if whole else out[:1]

def betsu_block(n, ran, item=None, whole=False):
    return "\n\n".join("> " + l for l in betsu(n, ran, item, whole))
