"""問題バンクから肢の候補を探す（作るときの道具）。python3 find.py 正規表現 [--subject 民法] [--n 40]
basis・statement・topic を正規表現で探し、verified のものだけ並べる。"""
import json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
B = json.load(open(os.path.join(ROOT, "tools/drill/data/items.json"), encoding="utf-8"))["items"]
args = sys.argv[1:]; subj = None; n = 40; ids = False
if "--subject" in args: i = args.index("--subject"); subj = args[i+1]; del args[i:i+2]
if "--n" in args: i = args.index("--n"); n = int(args[i+1]); del args[i:i+2]
if "--id" in args: args.remove("--id"); ids = True
pat = re.compile(args[0])
k = 0
for x in B:
    if x.get("status") != "verified": continue
    if subj and subj not in x["subject"]: continue
    hay = x["id"] if ids else x.get("basis", "") + " " + x["statement"] + " " + x["topic"]
    if not pat.search(hay): continue
    s = x["sources"][0]
    print(f'{x["id"]} {"○" if x["truth"] else "×"} {s["q"]} {s["label"]} | {x["statement"][:120]} || {x.get("basis","")[:90]}')
    k += 1
    if k >= n: break
