"""シリーズの目次（00-mokuji.md）の機械チェック。〔 〕の中の条が原文にあり、「全N号」が第1項の号の数と合うか。"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lawcount import article, gou_count
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "00-mokuji.md")
t = open(P, encoding="utf-8").read()
ng = []; n = 0
for br in re.findall(r"〔([^〕]+)〕", t):
    law = None
    for m in re.finditer(r"(区分所有法|調査士法|民法|法|令)?第(\d+)条(の\d+)?(・全(\d+)号)?", br):
        law = m.group(1) or law
        num = m.group(2) + (m.group(3) or "")
        n += 1
        if article(law, num) is None:
            ng.append(f"{law}第{num}条が原文にない"); continue
        if m.group(5) and gou_count(law, num) != int(m.group(5)):
            ng.append(f"{law}第{num}条：全{m.group(5)}号と書いたが原文は{gou_count(law, num)}号")
# ★の小項目と元にした肢（tsumazuki.py）の対応
import json
from tsumazuki import TSUMAZUKI
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
bank = {x["id"] for x in json.load(open(os.path.join(ROOT, "tools/drill/data/items.json"), encoding="utf-8"))["items"]}
field = None; stars = set(); items = 0
for line in t.splitlines():
    m = re.match(r"^## Ⅰ|^## Ⅱ|^## Ⅲ", line)
    if m: field = {"Ⅰ": "民法", "Ⅱ": "調査士法", "Ⅲ": "不動産登記法"}[line[3]]
    m = re.match(r"^- (\d+-\d+)　(★)?", line)
    if m and field:
        items += 1
        if m.group(2): stars.add(f"{field}:{m.group(1)}")
if stars != set(TSUMAZUKI): ng.append(f"★と tsumazuki.py が合わない：{sorted(stars ^ set(TSUMAZUKI))}")
for k, v in TSUMAZUKI.items():
    for i in v:
        if i not in bank: ng.append(f"{k}：{i} がバンクにない")
m = re.search(r"小項目は全(\d+)本（★は(\d+)本）", t)
if not m or (int(m.group(1)), int(m.group(2))) != (items, len(stars)):
    ng.append(f"本数の記載が合わない（数えると全{items}本・★{len(stars)}本）")
for w in ["回間違", "回まちが", "誤答", "正答率"]:
    if w in t: ng.append(f"個人の結果を思わせる語：{w}")
print(f"条の参照 {n} 件・小項目 {items} 本（★{len(stars)}）：NG {len(ng)}件")
for x in ng: print("  NG", x)
sys.exit(1 if ng else 0)
