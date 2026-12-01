"""台本（src/kai/*.py）から記事（article.md）と見出し画像プロンプト（header-prompts.md）を作る。手で直さない。
使い方：python3 note-unei/open-question/src/build.py [slug ...]（省くと全部）→ make_figs.py → check.py
本文中の <<法:132:1:6>> は条文の原文の引用（法:条:項:号、号を省くと項の本文、末尾に :w で号まで全部）に置き換わる。
"""
import json, os, re, sys
SRC = os.path.dirname(os.path.abspath(__file__)); HERE = os.path.dirname(SRC); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, SRC)
import lawq
from kai import load_all

BANK = {x["id"]: x for x in json.load(open(os.path.join(ROOT, "tools/drill/data/items.json"), encoding="utf-8"))["items"]}
ERA = {"H": "平成", "R": "令和"}

def nendo(q):
    m = re.match(r"([HR])(\d+)-Q(\d+)", q)
    y = int(m.group(2)); return f"{ERA[m.group(1)]}{'元' if y == 1 and m.group(1)=='R' else y}年度 第{int(m.group(3))}問"

PH = re.compile(r"<<([^:>]+):([0-9の]+)(?::(\d+))?(?::(\d+))?(:w)?>>")

PH2 = re.compile(r"<<別表:([0-9の]+):(登記|申請情報|添付情報)(?::([イロハニホヘトチリヌルヲ]))?(:w)?>>")

def expand(s, used):
    def r2(m):
        used.add("別表")
        return lawq.betsu_block(m.group(1), m.group(2), m.group(3), bool(m.group(4)))
    s = PH2.sub(r2, s)
    def r(m):
        law, n, kou, gou, w = m.group(1), m.group(2), int(m.group(3) or 1), m.group(4), bool(m.group(5))
        used.add(law)
        return lawq.block(law, n, kou, int(gou) if gou else None, w)
    return PH.sub(r, s)

def disp_label(lab):
    """⑥正・⑥誤のようにバンクの記号が正誤を含むときは、正誤を伏せる（答えを先に見せない）"""
    return re.sub(r"[正誤]$", "", lab)

def strip_head(s):
    while True:
        m = re.match(r"^(〔[^〕]*〕|【[^】]*】)", s)
        if not m: return s
        s = s[m.end():]

def article(k):
    used = set(k.get("laws_extra", []))
    L = []; A = L.append
    A(f"# オープンクエスチョン勉強法：{k['theme']}（草案）\n")
    A("## 投稿メモ（noteには貼らない）\n")
    A(f"- タイトル：【土地家屋調査士試験】{k['catch']}～○×の前に「目次」をつくるオープンクエスチョン勉強法～")
    A("- 公開：**無料**（オープンクエスチョン勉強法のシリーズ。`00-mokuji.md` の" + f"{k['field']} {k['no']}）")
    A("- 見出し画像：`header-prompts.md`（note用1280×670、Instagram用1080×1440。人物はキャラクターシート_I-01〜03の1人）")
    A("- 本文の図：`zu01_mokuji_kuuran_note.png`（空欄の目次。読者が書き込む用）、`zu02_mokuji_kotae_note.png`（答えの目次）。Instagram用は `_ig.png`（3:4）")
    A("- ハッシュタグ：" + " ".join("#" + t for t in ["土地家屋調査士", "調査士試験"] + k["tags"] + ["勉強法"]))
    A("- 貼ったあと：本文の `★` の付いた名前に、該当する記事・マガジンのリンクを設定して `★` を消す。")
    n_yk = sum(s.count("【要確認】") for s in [k["yokaku"]])
    A(f"- **【要確認】の付いた{n_yk}か所は、あなた自身の実感を書いてもらう場所です。** 自分の言葉で書いてから【要確認】を消して投稿してください（作り話の体験を載せないため。回数などの演習結果は書かない）。")
    A("- 過去問の肢の文と正誤は、一問一答の問題バンク（`tools/drill/data/items.json`）から写し、解説は各年度の記事の結論に合わせた。`src/check.py` で照合している。")
    A("- 条文の引用（「> 」の行）は `note-articles/laws/` の原文から `src/lawq.py` で取り出している（手で打っていない）。\n")
    A("## 本文\n")
    A("こんにちは、みもっさんです。令和9年度の土地家屋調査士試験に向けて、勉強を立て直しているところです。\n")
    A(k["intro"] + "\n")
    A("### なぜ○×だけでは足りないのか\n")
    A(k["why"] + "\n")
    A(k["yokaku"] + "\n")
    A("### この記事の使い方（3ステップ）\n")
    A(f"1. **目次を見る**：{k['theme']}の全体を、項目と数だけで眺めます（中身はまだ見なくてかまいません）。")
    A(f"2. **問いに答える**：記事を閉じたつもりで、{len(k['qs'])}つの問いに紙かスマホのメモで答えます。答えは少し離して置いてあります。")
    A("3. **過去問で位置を確かめる**：本試験の肢が、目次の「どの番号」を聞いているだけなのかを確かめます。\n")
    A(f"## STEP 1　知識の目次（{k['theme']}）\n")
    A("まずは骨組みだけです。カッコの数が、あとで言えるようにしたい数です。\n")
    for i, (h, items) in enumerate(k["mokuji"], 1):
        hh = re.sub(r"^\d+　", "", h)
        A(f"{i}. {hh}")
        for j, (qq, _) in enumerate(items, 1):
            A(f"   - ({j}) {qq}")
    A("\n（図：`zu01_mokuji_kuuran_note.png`。空欄の目次です。保存して、書き込んで使ってください）\n")
    A("## STEP 2　オープンクエスチョン（記事を閉じたつもりで）\n")
    A("ここからは、答えを見ずに書き出してみてください。全部書けなくてかまいません。**書けなかった番号**が、あなたの復習する場所です。\n")
    for i, x in enumerate(k["qs"], 1):
        A(f"- **問{i}** {x['q']}")
    A("\n（ここで手を止めて、書き出してから下へ進んでください）\n\n　\n\n　\n")
    for i, x in enumerate(k["qs"], 1):
        A(f"### 問{i}の答え：{x['title']}\n")
        A(expand(x["a"].strip(), used) + "\n")
        A("**なぜこうなるのか。** " + expand(x["naze"].strip(), used) + "\n")
    A("（図：`zu02_mokuji_kotae_note.png`。答えを書き込んだ目次です。空欄の目次と見比べてください）\n")
    A("## STEP 3　過去問で「目次のどこか」を確かめる\n")
    A("ここからは本試験の肢です。答えを出したら、**目次の何番を聞いているだけか**を確かめてください。肢の文は本試験のとおり、正誤は現行の法令で確かめたものです。\n")
    for iid, pos, cm in k["past"]:
        x = BANK[iid]; s = x["sources"][0]
        lab = disp_label(s["label"])
        if x.get("premise"):
            A("（この問の前提）" + x["premise"].replace("\n", "").strip())
        A(f"**{s['q']} {lab}**（{nendo(s['q'])} {lab}{'の空欄' if lab != s['label'] else ''}）")
        A(f"「{strip_head(x['statement'])}」")
        A(f"→ 答え：{'○' if x['truth'] else '×'}　目次の位置：**{pos}**")
        A(expand(cm.strip(), used) + "\n")
    A(f"{len(k['past'])}肢とも、STEP 1 の目次のどこかを言い換えたり、肯定と否定を入れ替えたりしたものです。**目次が言えれば、肢は「目次のどこの話か」を探す作業になります。**\n")
    if k.get("kijutsu"):
        A("## 記述式で出たとき\n")
        A(expand(k["kijutsu"].strip(), used) + "\n")
    A("## まとめ\n")
    for s in k["matome"]: A(f"- {s}")
    A("\n空欄の目次（`zu01_mokuji_kuuran_note.png`）を保存して、1週間後にもう一度書き込んでみてください。書けなかった番号だけを読み返せば足ります。\n")
    A("### 次回\n")
    A("同じやり方で、ほかのテーマも続けます。「このテーマでやってほしい」というものがあれば、コメントで教えてください。\n")
    A(f"{k['theme']}の肢を年度ごとにまとめて読みたい方は、★択一式 年度別の全肢解説のマガジンからどうぞ。\n")
    A("この記事が役に立ったら、スキとフォローをしてもらえると、次の記事を書く励みになります。\n")
    A("（本文ここまで）\n")
    A("## 確認事項（noteには貼らない）\n")
    A("- 引用した条文の法令：" + "、".join(lawq.NAME[u] for u in sorted(used)) + "（`note-articles/laws/` の原文から取り出し、`src/check.py` で照合）。")
    A(f"- 過去問{len(k['past'])}肢の正誤は問題バンクの値どおりで、解説は各年度の記事の結論と同じ（`src/check.py` で照合）。")
    for s in k.get("kakunin", []): A(f"- {s}")
    k["_laws"] = sorted(used)
    return "\n".join(L) + "\n"

HP = open(os.path.join(HERE, "01-hikkai-tokutei", "header-prompts.md"), encoding="utf-8").read()

def header(k, num):
    t1, t2, sub = k["header"]
    kanji = "、".join(dict.fromkeys(c for c in t1 + t2 + sub if "一" <= c <= "鿿"))
    def one(block):
        b = block
        b = b.replace("筆界特定の却下事由", t1).replace("九つ全部、言えますか", t2).replace("答える前に目次をつくる勉強法", sub)
        b = b.replace("the phrase 全部 is red-orange", f"the phrase {k['red']} is red-orange")
        b = re.sub(r"paying special attention to the kanji [^;]*;", f"paying special attention to the kanji {kanji};", b)
        b = re.sub(r"POSE: .*?; do not copy any pose", "POSE: " + k["pose"] + "; do not copy any pose", b, flags=re.S)
        b = re.sub(r"EXPRESSION: .*?\. Keep her fully", "EXPRESSION: " + k["expr"] + ". Keep her fully", b, flags=re.S)
        b = re.sub(r"Left side: .*?\n", "Left side: " + k["left"] + " (no writing, no numbers).\n", b)
        b = re.sub(r"Right side: .*?\n", "Right side: the cork board with the blank index cards in an outline layout, " + k["right"] + " (no writing, no numbers).\n", b)
        return b
    blocks = re.findall(r"```\n(.*?)```", HP, re.S)
    out = [f"# オープンクエスチョン勉強法「{k['theme']}」見出し画像プロンプト\n",
           "第1回（`01-hikkai-tokutei/header-prompts.md`）と同じ型（人物1人、キャラクターシート_I-01〜03を添付、白紙のカードを目次の形に並べたコルクボードのある朝の勉強部屋）から `src/build.py` で作った。ポーズ・表情・左右の場面だけを回ごとに変えている。画像に入れる文字は、タイトル2行と副題だけで、数字・英字は入れない。\n",
           "使い方：ChatGPT（画像生成）にキャラクターシート_I-01〜03の3枚を添付してから、下のプロンプトを1つずつ貼る。できた画像は「ファイル名：」の名前に付け直す。\n",
           "## note用（1280×670）\n", f"ファイル名：`openq_{k['slug']}_header_note.png`\n", "```\n" + one(blocks[0]) + "```\n",
           "## Instagram用（1080×1440）\n", f"ファイル名：`openq_{k['slug']}_header_ig.png`\n", "```\n" + one(blocks[1]) + "```\n"]
    return "\n".join(out)

def build(k, num=0):
    d = os.path.join(HERE, k["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "article.md"), "w", encoding="utf-8").write(article(k))
    open(os.path.join(d, "header-prompts.md"), "w", encoding="utf-8").write(header(k, num))

if __name__ == "__main__":
    ks = load_all()
    for s in (sys.argv[1:] or list(ks)):
        build(ks[s]); print("built", s)
