"""オープンクエスチョン勉強法の機械チェック。使い方：python3 note-unei/open-question/src/check.py [回のフォルダ名 ...]
省くと data.py の全部の回を確かめる。NG があれば終了コード1。
確かめること：
 1. 本文の過去問の肢（**R07-Q16 イ** の行・「…」の行・「→ 答え：×」の行）が data.py の past と同じ並び・同じ数で、
    肢の文が問題バンク（tools/drill/data/items.json）の文（頭の〔…〕【…】を除く）とそのまま一致し、
    答えの○×がバンクの truth と一致する（正誤を勝手に変えないため）
 2. 本文の引用（「> 」の行）が note-articles/laws/ の原文にそのままある
 3. 「書かないこと」（senryaku.md 3.）と、個人の演習結果を思わせる語が本文にない
 4. 図のPNGがあり、Instagram用は 1080×1440
 5. 投稿メモの「【要確認】の付いたNか所」と本文の【要確認】の数が一致する（残っていれば警告）
 6. 見出し画像のプロンプトが2つ（note用・Instagram用）あり、data.py の header の3行（タイトル2行・副題）がどちらにも入り、数字・英字がない
 7. 本文の「第N条」（法令名つきは その法令、規則も含む）が原文の見出しにある
"""
import sys, os, re, json
SRC = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(SRC)
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, SRC)
from data import KAI

NG_WORDS = ["合格するまで更新", "合格するまで追記", "予備校の解答例と照合", "教材としてまとめたものではな", "学習の過程の記録にすぎない",
            "誤答", "正答率", "回間違え", "回まちがえ", "回目で正解", "自己採点", "点数は", "ドリルの記録"]

def norm(s):
    return re.sub(r"[\s　]+", "", s)

def strip_head(s):
    while True:
        m = re.match(r"^(〔[^〕]*〕|【[^】]*】)", s)
        if not m: return s
        s = s[m.end():]

def body_of(t):
    a = t.index("## 本文"); b = t.index("（本文ここまで）")
    return t[a:b]

def check(slug):
    ng = []
    k = KAI[slug]
    d = os.path.join(HERE, slug)
    art = open(os.path.join(d, "article.md"), encoding="utf-8").read()
    body = body_of(art)
    hold_t = open(os.path.join(ROOT, "tools/drill/REVIEW_HOLD.md"), encoding="utf-8").read()
    HOLD = set()
    for row in re.findall(r"^\| *(D[^|]*)\|", hold_t, re.M):  # 表の1列目だけ（説明文の ID は数えない）
        for a, b in re.findall(r"D(\d{4})(?:〜D(\d{4}))?", row):
            HOLD |= {f"D{n:04d}" for n in range(int(a), int(b or a) + 1)}
    bank = {x["id"]: x for x in json.load(open(os.path.join(ROOT, "tools/drill/data/items.json"), encoding="utf-8"))["items"]}

    # 1. 過去問の肢
    found = re.findall(r"^\*\*([HR]\d{2}-Q\d{2}) (\S+)\*\*.*\n「(.+)」\n→ 答え：(○|×)　目次の位置：", body, re.M)
    if len(found) != len(k["past"]):
        ng.append(f"過去問の肢の数：本文 {len(found)}／data.py {len(k['past'])}")
    for (q, lab, stmt, ans), (iid, pq, plab, pans, _) in zip(found, k["past"]):
        x = bank.get(iid)
        if not x: ng.append(f"{iid} がバンクにない"); continue
        src = x["sources"][0]
        plab = re.sub(r"[正誤]$", "", plab)
        if (q, lab) != (pq, plab) or (src["q"], re.sub(r"[正誤]$", "", src["label"])) != (pq, plab):
            ng.append(f"{iid}：出典の記号が違う（本文 {q} {lab}／data {pq} {plab}／バンク {src['q']} {src['label']}）")
        if norm(stmt) != norm(strip_head(x["statement"])):
            ng.append(f"{iid}（{q} {lab}）：肢の文がバンクと違う")
        if ans != pans or (ans == "○") != bool(x["truth"]):
            ng.append(f"{iid}（{q} {lab}）：答え {ans} がバンクの正誤（{'○' if x['truth'] else '×'}）と違う")
        if x.get("figure_missing"):
            ng.append(f"{iid}：図のない肢（バンクの figure_missing）は使わない")
        if x.get("status") != "verified":
            ng.append(f"{iid}：バンクの status が verified でない")
        if iid in HOLD:
            ng.append(f"{iid}：REVIEW_HOLD.md で保留中の肢は使わない")

    # 2. 条文の引用
    lawtxt = "".join(norm(open(os.path.join(ROOT, "note-articles/laws", f), encoding="utf-8").read()) for f in k["laws"])
    for line in body.splitlines():
        if line.startswith("> "):
            q = norm(line[2:].lstrip("-"))
            if q not in lawtxt:
                ng.append(f"引用が原文にない：{line[:40]}")
            if re.fullmatch(r"（.*）", line[2:].strip()):
                ng.append(f"引用が条の見出しだけになっている：{line[:40]}")

    # 3. 書かない語
    for w in NG_WORDS:
        if w in body: ng.append(f"書かない語：{w}")

    # 4. 図
    from PIL import Image
    for name in ["zu01_mokuji_kuuran", "zu02_mokuji_kotae"]:
        for sfx in ("note", "ig"):
            p = os.path.join(d, f"{name}_{sfx}.png")
            if not os.path.exists(p): ng.append(f"図がない：{os.path.basename(p)}"); continue
            if sfx == "ig" and Image.open(p).size != (1080, 1440): ng.append(f"Instagram用の寸法が違う：{os.path.basename(p)}")
            if sfx == "note" and f"{name}_note.png" not in body: ng.append(f"本文に図の名前がない：{name}_note.png")

    # 5. 【要確認】
    m = re.search(r"【要確認】の付いた(\d+)か所", art)
    n = body.count("【要確認】")
    if not m or int(m.group(1)) != n:
        ng.append(f"【要確認】の数が投稿メモと合わない（本文 {n}）")
    elif n:
        print(f"  警告：{slug} に【要確認】が{n}か所残っている（投稿前にユーザーが直す）")

    # 6. 見出し画像の文字
    hp = os.path.join(d, "header-prompts.md")
    if not os.path.exists(hp): ng.append("header-prompts.md がない")
    else:
        h = open(hp, encoding="utf-8").read()
        blocks = re.findall(r"```\n(.*?)```", h, re.S)
        if len(blocks) != 2: ng.append(f"見出し画像のプロンプトが2つでない（{len(blocks)}）")
        for b in blocks:
            for s in k["header"]:
                if s not in b: ng.append(f"見出し画像のプロンプトに文字がない：{s}")
        for s in k["header"]:
            if re.search(r"[0-9０-９A-Za-zＡ-Ｚａ-ｚ]", s): ng.append(f"画像の文字に数字・英字：{s}")

    # 7. 本文の「第N条」が、その法令の原文にある（規則・準則・登録免許税法・令別表は原文の形が違うので対象外。法令名のない条は、この回で使う法令か分野の法令で探す）
    import lawq
    PRE = {"不動産登記法": "法", "法": "法", "民法": "民法", "土地家屋調査士法": "調査士法", "調査士法": "調査士法",
           "区分所有法": "区分所有法", "不動産登記令": "令", "令": "令", "規則": "規則", "不動産登記規則": "規則", "施行規則": "調査士規則", "土地家屋調査士法施行規則": "調査士規則"}
    FIELD = {"民法": "民法", "調査士法": "調査士法", "土地家屋調査士法": "調査士法", "不動産登記法": "法"}
    cand = [FIELD.get(k.get("field", "不動産登記法"), "法")] + list(k.get("_used", []))
    for m in re.finditer(r"(土地家屋調査士法施行規則|施行規則|不動産登記法|土地家屋調査士法|調査士法|区分所有法|不動産登記令|不動産登記規則|規則|準則|登録免許税法|民法|同法|令|法)?第(\d+)条(?:の(\d+)(?![つ本か件人]))?", body):
        pre, a, e = m.group(1), m.group(2), m.group(3)
        n = a + ("の" + e if e else "")
        if pre in ("準則", "登録免許税法", "同法"): continue
        if body[max(0, m.start() - 2):m.start()].endswith("別表"): continue
        laws = [PRE[pre]] if pre else cand
        ok = False
        for law in laws:
            try: lawq.body(law, n); ok = True; break
            except KeyError: pass
        if not ok: ng.append(f"{pre or ''}第{n}条が原文の見出しにない")

    # 9. 目次の見出しの「全N」と、その中の項目の数が合う（例外・違いを入れるときは見出しに「と例外」「との違い」などと書く。kai の回だけ）
    if "_used" in k:
        for h, items in k["mokuji"]:
            m = re.search(r"全(\d+)", h)
            if m and int(m.group(1)) != len(items) and not re.search(r"と(例外|の?違い|付け足し)", h):
                ng.append(f"目次の見出し「{h}」の全{m.group(1)}と項目の数{len(items)}が合わない")

    # 10. 過去問の位置「N-(k)」が目次にある（N番目のまとまりに k 個以上の項目がある。kai の回だけ）
    if "_used" in k:
        for p in k["past"]:
            for a, b in re.findall(r"(\d+)-\((\d+)\)", p[4]):
                a, b = int(a), int(b)
                if a > len(k["mokuji"]) or b > len(k["mokuji"][a - 1][1]):
                    ng.append(f"{p[0]}：目次の位置 {a}-({b}) が目次にない")
                else:
                    name = k["mokuji"][a - 1][1][b - 1][0]
                    m2 = re.search(r"%d-\(%d\)\s*(\S+)" % (a, b), p[4])
                    others = [it[0] for i, it in enumerate(k["mokuji"][a - 1][1]) if i != b - 1]
                    if m2 and m2.group(1) != name and m2.group(1) in others:
                        # 名前は同じまとまりの別の項目のもの＝番号がずれている（目次の項目を足したときに起きる）
                        ng.append(f"{p[0]}：目次の位置 {a}-({b}) の名前「{m2.group(1)}」は同じまとまりの別の項目の名前（番号がずれている）")

    # 8. ★の回は、tsumazuki.py の肢をすべて過去問に入れている（題材にした肢を落とさない）
    from tsumazuki import TSUMAZUKI
    key = f"{k.get('field', '不動産登記法')}:{k.get('no', '')}"
    used_ids = {p[0] for p in k["past"]}
    for iid in TSUMAZUKI.get(key, []):
        if iid not in used_ids: ng.append(f"★の題材の肢 {iid} が過去問にない")

    return ng

if __name__ == "__main__":
    bad = 0
    for s in (sys.argv[1:] or list(KAI)):
        ng = check(s)
        print(f"{s}：NG {len(ng)}件")
        for x in ng: print("  NG", x)
        bad += len(ng)
    sys.exit(1 if bad else 0)
