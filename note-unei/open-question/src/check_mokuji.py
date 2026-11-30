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
print(f"条の参照 {n} 件：NG {len(ng)}件")
for x in ng: print("  NG", x)
sys.exit(1 if ng else 0)
