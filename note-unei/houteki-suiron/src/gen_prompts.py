"""3つの試作の画像生成プロンプト（ChatGPT用、note用とInstagram用）を作る。

使い方：python3 note-unei/houteki-suiron/src/gen_prompts.py
  先に3つのデータを機械チェックし（NG が1件でもあれば書き出さない）、prompts/ に Markdown を書き出す。
  生成物は手で直さない（data*.py を直して作り直す）。
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import data, data_flow as F, data_map as M
from build import check as check_slot, bank, norm, TRAP_NAME, RED

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
sys.path.insert(0, os.path.join(ROOT, 'note-unei/instagram'))
from header_lock_text import HEADER_LOCK_PARA, FINAL_SENTENCE
OUT = os.path.join(os.path.dirname(__file__), '..', 'prompts')
BLUE, RED_C = '#2F6FB5', '#C8432F'


def law_text(fn, head=None):
    t = open(os.path.join(ROOT, 'note-articles/laws', fn), encoding='utf-8').read()
    if head:
        i = t.index(head)
        j = t.find('\n##### ', i + 1)
        t = t[i:j if j > 0 else None]
    return norm(t)


# ---------- チェック ----------
def check_flow(by):
    ng = []
    law = law_text(F.LAW_FILE, F.LAW_ART)
    N = F.NODES
    for k, n in N.items():
        if n.get('law') and norm(n['law']) not in law:
            ng.append(f'{k}: 条文の言葉が規則第16条の原文にない')
        if n['type'] == 'diamond':
            for b in ('yes', 'no'):
                if n.get(b) not in N:
                    ng.append(f'{k}: {b} の行き先がない')
            if n['yes'] == n['no']:
                ng.append(f'{k}: はい・いいえが同じ行き先')
        elif n['type'] == 'end':
            if 'next' in n:
                ng.append(f'{k}: 結論ノードから先へ進んでいる')
        elif n.get('next') not in N:
            ng.append(f'{k}: 次のノードがない')
    # 閉路（前に戻る矢印）と、たどり着けないノード
    def outs(k):
        n = N[k]
        return [n['yes'], n['no']] if n['type'] == 'diamond' else ([n['next']] if 'next' in n else [])
    seen, stack = set(), set()
    def dfs(k):
        if k in stack:
            ng.append(f'{k}: 前に戻る矢印（閉路）がある'); return
        if k in seen:
            return
        seen.add(k); stack.add(k)
        for o in outs(k):
            dfs(o)
        stack.discard(k)
    dfs(F.START)
    for k in N:
        if k not in seen:
            ng.append(f'{k}: 始まりからたどり着けない')
    labels = []
    for s in F.SHI:
        it = by[(F.Q, s['label'])]
        st = norm(it['statement'])
        if norm(s['shi_term']) not in st:
            ng.append(f"{s['label']}: 肢の言葉がバンクの文にない")
        if s['kind'] == 'term':
            if norm(s['law_term']) not in law or norm(s['law_term']) not in norm(N[s['at']].get('law', '')):
                ng.append(f"{s['label']}: law_term がノードの条文の言葉にない")
            v = norm(s['law_term']) in norm(s['shi_term'])
        else:
            def skip(k):   # 分岐でも結論でもないノード（始まり・箱）は、そのまま次へ進む
                while N[k]['type'] in ('start', 'box'):
                    k = N[k]['next']
                return k
            cur = skip(F.START)
            for node, b in s['path']:
                if node != cur:
                    ng.append(f"{s['label']}: 道が流れ図とつながらない（{cur}→{node}）"); break
                cur = N[node][b]
                if N[cur]['type'] == 'box' and (node, b) != s['path'][-1]:
                    cur = skip(cur)
            v = N[cur]['can'] == s['claim']
        if v != it['truth']:
            ng.append(f"{s['label']}: 流れ図から出した正誤 {v} とバンクの正誤 {it['truth']} が違う")
        labels.append(s['label'])
    if labels != list('アイウエオ'):
        ng.append('肢がア〜オそろっていない')
    return ng


def check_map(by):
    ng = []
    law = law_text(M.LAW_FILE, '##### 第十六条')
    shi = json.load(open(os.path.join(ROOT, 'note-unei/jobun-gyakubiki/data/shi.json'), encoding='utf-8'))
    false16 = {tuple(s['id'].rsplit('-', 1)) for s in shi if M.CITE in s['cites'] and s['truth'] is False}
    placed = set()
    for sl in M.SLOTS:
        if norm(sl['law']) not in law:
            ng.append(f"{sl['name']}: 条文の言葉が原文にない")
        for q, l, _ in sl['shi']:
            if (q, l) in placed:
                ng.append(f'{q}-{l}: 2つの枠に入っている')
            placed.add((q, l))
            if (q, l) not in false16:
                ng.append(f'{q}-{l}: 規則第16条を引く誤りの肢ではない')
    rest = false16 - placed
    if rest != set(M.EXCLUDED):
        ng.append(f'枠にも除外にも入っていない肢・余分な除外：{sorted(rest ^ set(M.EXCLUDED))}')
    return ng


# ---------- プロンプトの共通部分 ----------
SIZES = {
    'note': ('note用', '1080x1920 pixels, portrait 9:16 (a tall explainer graphic for a note article)',
             'a margin of 54 px on the left and right and 72 px at the top and bottom'),
    'ig': ('Instagram用', 'EXACTLY 1080x1440 pixels, portrait 3:4 (an Instagram feed post; NOT 9:16)',
           'a margin of 54 px on the left and right and 72 px at the top and bottom'),
}

COMMON_TAIL = f'''COLOR RULE (critical): blue ({BLUE}) always means はい / matches the law / the procedure goes ahead, and red
({RED_C}) always means いいえ / does not match the law / rejected (却下). In a flowchart, the arrow labelled はい is
blue and the arrow labelled いいえ is red, whatever box it leads to; the outline of each box follows its own meaning. Never use green for はい or for a correct item. Use soft pastel tints of the same
blue and red as card backgrounds; keep the text dark.

NO NUMBERING: do not draw any figure number (図1 etc.), numbered circle or numbered badge anywhere. Do not draw any
footer, account name, URL, hashtag, logo, watermark or call-to-action text.

CRITICAL TEXT REQUIREMENT: All text must be rendered in standard Japanese only — hiragana, katakana, and Jōyō
(regular Japanese) kanji. Do NOT use Simplified Chinese characters or Traditional Chinese characters under any
circumstances, even if a character looks similar; every glyph must match the standard Japanese Jōyō form
stroke-for-stroke. Do NOT render Korean Hangul or any stray or decorative glyphs. Reproduce the exact text strings
given in 「」 in this prompt verbatim — do not paraphrase, translate, summarize, shorten, or substitute any characters, and do
not add any text that is not given in this prompt. Pay special attention to the kanji 誤・訂・錯・記・登・継・権・義・務・却・該,
which have visually similar Simplified Chinese counterparts — always draw the standard Japanese form.

DIAGRAM TEXT RULE (critical): the only text allowed inside the diagram is the specified words (絵の中に入れる文字は、
指定した語だけ). This is an instruction, never text to draw. Inside boxes, diamonds, arrows, papers and icons, render
ONLY the words written in 「」 in this prompt, each one large, clear and exactly as written. Do not invent labels.

BACKGROUND REQUIREMENT: the whole canvas has an opaque, plain cream background (#F7F3EE). No transparency, no
checkerboard, no photo or textured background.'''


def frame(size, body, final_extra, header=None, final_sentence=None):
    header = header or HEADER_LOCK_PARA
    final_sentence = final_sentence or FINAL_SENTENCE
    name, canvas, margin = SIZES[size]
    return f'''Create a Japanese-language infographic, {canvas}, clean flat-design style with soft pastel
colors, rounded boxes, thin dark outlines, generous white space, and large legible text.

FORMAT ({name}): the canvas is {canvas.split(',')[0]}. Keep every text and every shape inside {margin};
fill the margin with the opaque background only. The layout must fit the canvas height: shrink the
illustrations and the gaps, never the text, and never let any text run outside its box.

{header}

{body}

{COMMON_TAIL}

Final check: before finishing, confirm that every Japanese string matches the 「」 text exactly character by
character, that no Simplified or Traditional Chinese glyph appears, that blue means match/はい and red means
mismatch/いいえ everywhere, that there is no figure number and no footer. {final_sentence} {final_extra}'''


def q(s):
    return f'「{s}」'


# ---------- 1. Instagram の単発図解（並べ比べ） ----------
def prompt_slot(c, verdict):
    rows = []
    for r in c['rows']:
        red = r['kind'] in RED
        law = r['law'] or ('（期限の定めはない）' if r['slot'] == 'いつまでに' else '（書かれていない）')
        shi = r['shi'] or '（書かれていない）'
        mk = '×' if red else '○'
        col = f'red ({RED_C}) outline and pale red fill, the 肢 text in bold red' if red else f'blue ({BLUE}) outline and white fill'
        note = f'\n    small grey note under the 肢 text: {q(r["note"])}' if r.get('note') else ''
        rows.append(f'''  Row {q(r['slot'])}: {col}.
    left cell (条文の言葉): {q(law)}
    centre mark: a large {q(mk)} in {'red' if red else 'blue'}
    right cell (肢の言葉): {q(shi)}{note}''')
    reds = [r['slot'] for r in c['rows'] if r['kind'] in RED]
    if verdict:
        concl = [q('5つの枠がすべて条文と一致'), q('この肢は正しい') + f' (the word 正しい in blue)']
    else:
        concl = [q('ずれた枠：' + '・'.join(reds)), q('ひっかけの型：' + TRAP_NAME[c['trap']]),
                 q('この肢は誤り') + ' (the word 誤り in red)']
    body = f'''Title line 1: {q(c['title'])}
Title line 2: {q(c['topic'])}
Subtitle: {q(c['src'])}

LAYOUT: directly under the header, a row of three small rounded chips joined by arrows (→), reading left to right:
{q('条文を枠に分ける')} → {q('肢を同じ枠に入れる')} → {q('ずれた枠を探す')}. Each chip text stays on ONE line.

Then a comparison table of exactly 5 horizontal rows (one rounded card per row, equal gaps). Above the table, two
small grey column labels: {q('条文の言葉')} over the left cells and {q('肢の言葉')} over the right cells.
Each row has 4 parts from left to right: the frame name in bold (about 150 px wide), the law text (left cell),
a large mark ○ or × in the middle, and the 肢 text (right cell). Text in the cells is about 26 px (note version
may be 30 px); the frame name about 28 px bold.
{chr(10).join(rows)}

At the bottom, one conclusion box with a thick dark outline, centred text in {len(concl)} lines:
{chr(10).join('  ' + x for x in concl)}

No people or characters. Small flat icons are allowed only in the empty corners (a law book next to 条文の言葉,
a question sheet next to 肢の言葉) and must not contain any letters.'''
    return body


# ---------- 2. 作図ガイドの判定の流れ図 ----------
def prompt_flow():
    N = F.NODES
    def nd(k):
        n = N[k]
        cite = f' with a small grey reference {q(n["cite"])} under it' if n.get('cite') else ''
        return q(n['text']) + cite
    lines = []
    lines.append(f'  START (rounded rectangle, top centre): {q(N["S"]["text"])} → arrow down to B0.')
    b0 = N['B0']
    lines.append(f'  B0 (diamond): {q(b0["text"])}. Two arrows: to the RIGHT labelled {q(b0["yes_label"])} → E15; '
                 f'DOWN/LEFT labelled {q(b0["no_label"])} → P1. (These two arrows are both drawn in dark grey, not blue/red, '
                 'because this diamond is a choice of route, not a yes/no test.)')
    lines.append(f'  E15 (rounded rectangle, right column, blue outline): {nd("E15")}')
    lines.append(f'  P1 (rectangle, left column): {nd("P1")} → arrow down to D1.')
    for k in ('D1', 'D2', 'D3'):
        n = N[k]
        lines.append(f'  {k} (diamond): {nd(k)}. Arrow labelled {q("はい")} in blue → {n["yes"]}; '
                     f'arrow labelled {q("いいえ")} in red → {n["no"]}.')
    for k in ('E13_2', 'M2', 'M1', 'E13_6', 'E12'):
        n = N[k]
        kind = 'rounded rectangle (end)' if n['type'] == 'end' else 'rectangle'
        out = f' → arrow down to {n["next"]}' if 'next' in n else ''
        col = 'blue outline' if n['can'] else 'red outline'
        lines.append(f'  {k} ({kind}, {col}): {nd(k)}{out}')
    tags = []
    for s in F.SHI:
        if s['kind'] == 'term':
            where = f'pinned next to the box {q(N[s["at"]]["text"])}'
        else:
            node, b = s['path'][-1]
            lab = N[node][b + '_label']
            where = f'pinned on the {q(lab)} arrow leaving the diamond {q(N[node]["text"])}'
        tags.append(f'  Tag {q("肢" + s["label"])} with the short label {q(s["badge"])}: {where}')
    body = f'''Title line 1: {q(F.TITLE)}
Title line 2: {q(F.TOPIC)}
Subtitle: {q(F.SRC)}

ONE shared flowchart (判定の流れ図) for all five choices ア〜オ, read from top to bottom. Two vertical lanes:
the LEFT lane (wide, about 70% of the width) is the route of 所有者の側 (the 申出), the RIGHT lane (about 30%) is the
route of 登記官 (職権). Every arrow goes downward or sideways; NO arrow ever goes back up to an earlier box (no loop).
Every diamond has exactly two outgoing arrows, はい and いいえ, and each goes to its own box written below.
Diamonds contain short text on at most two lines; enlarge the diamond rather than shrinking the text below 26 px.

Boxes and arrows (draw exactly these, with exactly this text). The names START, B0, P1, D1, D2, D3, M1, M2, E12,
E13_2, E13_6 and E15 are only labels used in this instruction to connect the boxes: NEVER draw these names.
{chr(10).join(lines)}

CHOICE TAGS: five small pill-shaped tags, each with a white fill and a thick outline, pinned to the flowchart with a
short thin leader line. The pill shows the 肢 name in bold and the short label after it:
{chr(10).join(tags)}
Do NOT draw ○ or × on the tags (the answer is not shown on this chart; the reader follows the route).

The boxes reached by a route that ends in 却下 have a red outline; the boxes where the correction can go ahead
have a blue outline. No people or characters.'''
    return body


# ---------- 3. 逆引き図鑑の枠 ----------
def prompt_map():
    total = sum(len(s['shi']) for s in M.SLOTS)
    rows = []
    for sl in M.SLOTS:
        items = '\n'.join(f'      - small grey tag {q(f"{yj(qq)} 第{int(qq.split(chr(45))[1][1:])}問 {l}")} '
                          f'followed by the red text {q(t)}' for qq, l, t in sl['shi'])
        rows.append(f'''  Frame {q(sl['name'])} with the small grey reference {q(sl['cite'])} and a count badge {q(f"{len(sl['shi'])}肢")}:
    blue box (条文はこう): {q(short_law(sl))}
    under it, the items that swapped this frame (each line one item):
{items}''')
    body = f'''Title line 1: {q(M.TITLE)}
Title line 2: {q(M.TOPIC)}
Subtitle: {q(M.SRC)}

PURPOSE: a reference chart for one article of law. The article is split into 5 frames (枠). For each frame, a blue
box shows what the law says, and below it the past exam choices that were made WRONG by swapping that frame are
listed in red. A horizontal bar on the right of each frame shows how many choices swapped it (bar length proportional
to the count; the longest bar = {max(len(s['shi']) for s in M.SLOTS)}肢).

Under the header, one centred line: {q(f'規則第16条を引く誤りの肢{total}肢を、ずらした枠で分けると')}

Then 5 stacked frame cards, top to bottom in this order, equal gaps:
{chr(10).join(rows)}

The blue boxes use a blue ({BLUE}) outline and pale blue fill. The listed items use red ({RED_C}) text. Keep each
item on ONE line; if it does not fit, reduce the font size down to 24 px, never wrap. No people or characters.'''
    return body


YJ = {'H': '平成', 'R': '令和'}
def yj(qid):
    y = qid.split('-')[0]
    n = int(y[1:])
    return f'{YJ[y[0]]}{"元" if (y[0] == "R" and n == 1) else n}年度'


def short_law(sl):
    return {'dare': '表題部所有者・所有権の登記名義人・その一般承継人',
            'gimu': '申出をすることができる（義務も期限もない）',
            'chiseki': '地積に錯誤があるときは、地積更正の登記の申請と併せてする',
            'dasu': '誤りを証する情報など。図面は区画・位置・形状の誤りのとき',
            'tokikan': '調べて誤りなら訂正。他の土地も動くなら却下。職権でも訂正できる'}[sl['key']]


def doc(title, intro, body, final_extra):
    out = [f'# {title}', '', intro, '']
    for size in ('note', 'ig'):
        out += [f'## {SIZES[size][0]}（{"1080×1920" if size == "note" else "1080×1440"}）', '', '```',
                frame(size, body, final_extra), '```', '']
    return '\n'.join(out)


def main():
    by = bank()
    ng = []
    c = next(x for x in data.CARDS if x['key'] == 'H28-Q16-ア')
    n1, v = check_slot(c, by)
    ng += ['並べ比べ: ' + m for m in n1]
    ng += ['流れ図: ' + m for m in check_flow(by)]
    ng += ['図鑑の枠: ' + m for m in check_map(by)]
    for m in ng:
        print('NG', m)
    print(f'NG {len(ng)}件')
    if ng:
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    files = {
        '01_narabekurabe_H28-Q16-a.md': doc(
            '並べ比べ図（Instagramの単発図解）　平成28年度 第16問 ア',
            '条文（不動産登記法第47条第2項）と肢を5つの枠に並べ、ずれた枠を赤で示す。正誤は枠の判定から機械で出し、バンクの正誤と一致を確かめた（`src/build.py`）。'
            'レイアウトの見本として `out/slot_H28-Q16-ア.png`（HTMLで描いたもの）をChatGPTに一緒に渡すと、配置が安定する。',
            prompt_slot(c, v), 'Confirm the table has exactly 5 rows in the given order and only the 何を row is red.'),
        '02_sakuzu-flow_R07-Q04.md': doc(
            '作図ガイドの判定の流れ図（データから作る）　令和7年度 第4問',
            '5肢で共有する1本の流れ図。ノード・分岐・行き先は `src/data_flow.py` のデータから書き出した。分岐はすべて「はい・いいえ」の2本で行き先があり、前に戻る矢印がないこと、'
            '各肢の道をたどった結論から出した正誤がバンクと一致することを機械で確かめた。既存の記事（`note-articles/r7-mondai/q04-chizu-teisei.md`）の⑤は変えていない。',
            prompt_flow(), 'Confirm every diamond has exactly two outgoing arrows (はい in blue, いいえ in red) and no arrow points back upward.'),
        '03_gyakubiki-waku_kisoku16.md': doc(
            '逆引き図鑑の「枠」　不動産登記規則第16条（地図訂正）',
            '図鑑の条文ページ（`note-unei/jobun-gyakubiki/`）に足す図の試作。規則第16条を引く誤りの肢14肢のうち11肢を、ずらした枠で分けた（3肢は枠の外：'
            + '、'.join(f'{k[0]} {k[1]}＝{v}' for k, v in M.EXCLUDED.items()) + '）。図鑑のページそのものの作り直しは、この図を確かめてから。',
            prompt_map(), 'Confirm there are exactly 5 frame cards in the given order and every listed item is on one line.'),
    }
    for fn, t in files.items():
        open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(t)
        print('書き出し', fn)
    # 禁止語・図番の確認
    for fn, t in files.items():
        for bad in ('決定木', 'ツリー', '判定木'):
            if bad in t:
                print('NG 禁止語', fn, bad); sys.exit(1)
        if re.search(r'「図\d', t):
            print('NG 図番', fn); sys.exit(1)


if __name__ == '__main__':
    main()
