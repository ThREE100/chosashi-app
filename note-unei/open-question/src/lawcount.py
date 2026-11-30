"""条文の第1項の号の数を数える（目次の「全N号」の照合用）。"""
import os, re
LAWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../note-articles/laws")
FILES = {"法": ["fudousan-touki-hou.md"], "調査士法": ["chousashi-hou.md"], "区分所有法": ["kubunshoyuu-hou.md"],
         "民法": ["minpou-1-soukyoku-bukken.md", "minpou-2-saiken.md", "minpou-3-shinzoku-souzoku.md"],
         "令": ["fudousan-touki-rei.md"]}
KAN = "一二三四五六七八九十"

def article(law, n):
    for f in FILES[law]:
        t = open(os.path.join(LAWS, f), encoding="utf-8").read()
        base, _, eda = str(n).partition("の")
        head = "第%s条" % base + ("の%s" % eda if eda else "(?![の0-9])")
        m = re.search(r"^#+ " + head + r"(?![0-9])[^\n]*\n(.*?)(?=^#+ 第[0-9]|\Z)", t, re.S | re.M)
        if m: return m.group(1)
    return None

def gou_count(law, n):
    a = article(law, n)
    if a is None: return None
    k = 0
    for line in a.splitlines():
        s = line.strip().lstrip("-").strip()
        if re.match(r"^(２|2\.)", s): break
        if re.match(r"^[%s]+　" % KAN, s): k += 1
    return k
